"""Resumable full-dataset run, keyed by case_id.

Per-case results are written as one JSON file per case under runs/<run_id>/cases/.
A relaunch skips any case already written, so a free-tier daily cap costs only
the cases still outstanding. output.csv is assembled from those files, so the
CSV is always a product of the run and never hand-edited."""
from __future__ import annotations

import csv
import json
import threading
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Iterable

from .config import RUNS_DIR

OUTPUT_COLUMNS = [
    "case_id",
    "allocations_json",
    "unallocated_budget_usd",
    "decision_metrics_json",
    "creative_recommendations_json",
    "comparisons_json",
    "evidence_refs_json",
    "rationale",
]
JSON_COLUMNS = [c for c in OUTPUT_COLUMNS if c.endswith("_json")]


@dataclass
class RunPaths:
    root: Path

    @property
    def cases(self) -> Path:
        return self.root / "cases"

    @property
    def ledger(self) -> Path:
        return self.root / "usage_ledger.jsonl"

    @property
    def traces(self) -> Path:
        return self.root / "traces"

    @property
    def media_cache(self) -> Path:
        """Shared across runs on purpose: a creative's pixels do not change
        between runs, so a description already paid for is reused."""
        return self.root.parent / "_media_cache"

    def case_file(self, case_id: str) -> Path:
        return self.cases / f"{case_id}.json"

    def ensure(self) -> "RunPaths":
        for p in (self.cases, self.traces):
            p.mkdir(parents=True, exist_ok=True)
        return self


def run_paths(run_id: str) -> RunPaths:
    return RunPaths(RUNS_DIR / run_id).ensure()


def completed_cases(paths: RunPaths) -> set[str]:
    return {p.stem for p in paths.cases.glob("*.json")}


def save_case(paths: RunPaths, case_id: str, row: dict[str, Any]) -> None:
    """Atomic write so an interrupted run never leaves a half-written case.

    The temp file is named after the case, so concurrent writers never share
    one. mkdir is idempotent and safe to call from several threads.
    """
    paths.cases.mkdir(parents=True, exist_ok=True)
    tmp = paths.case_file(case_id).with_suffix(".json.tmp")
    tmp.write_text(json.dumps(row, ensure_ascii=False), encoding="utf-8", newline="\n")
    tmp.replace(paths.case_file(case_id))


def execute(
    case_ids: Iterable[str],
    paths: RunPaths,
    solve: Callable[[str], dict[str, Any]],
    *,
    resume: bool = True,
    on_error: str = "stop",
    workers: int = 1,
    progress: Callable[[dict[str, int], str, str], None] | None = None,
) -> dict[str, int]:
    """Solve each outstanding case and save it.

    workers > 1 runs cases concurrently. Cases are independent -- each reads
    the dataset read-only and writes its own per-case file through an atomic
    rename -- so the only shared state is the rate-limit bucket and the usage
    ledger, both of which take their own locks. Ordering is not preserved and
    does not matter: output.csv is assembled from the saved files in the
    requested case order, not in completion order.
    """
    done = completed_cases(paths) if resume else set()
    todo = [c for c in case_ids if c not in done]
    skipped = sum(1 for c in case_ids if c in done)
    stats = {"solved": 0, "skipped": skipped, "failed": 0}
    if not todo:
        return stats
    if workers <= 1:
        for case_id in todo:
            try:
                save_case(paths, case_id, solve(case_id))
                stats["solved"] += 1
                if progress:
                    progress(dict(stats), case_id, "solved")
            except Exception as exc:
                stats["failed"] += 1
                if progress:
                    progress(dict(stats), case_id, f"failed: {exc}")
                if on_error == "stop":
                    raise
        return stats
    return _execute_concurrent(todo, paths, solve, stats,
                               on_error=on_error, workers=workers,
                               progress=progress)


def _execute_concurrent(
    todo: list[str],
    paths: RunPaths,
    solve: Callable[[str], dict[str, Any]],
    stats: dict[str, int],
    *,
    on_error: str,
    workers: int,
    progress: Callable[[dict[str, int], str, str], None] | None,
) -> dict[str, int]:
    lock = threading.Lock()
    stop = threading.Event()
    first_error: list[BaseException] = []

    def run_one(case_id: str) -> None:
        if stop.is_set():
            # on_error="stop": do not start new work after a failure, but let
            # whatever is already running finish and be saved.
            raise _Skipped(case_id)
        save_case(paths, case_id, solve(case_id))

    with ThreadPoolExecutor(max_workers=workers,
                            thread_name_prefix="case") as pool:
        futures = {pool.submit(run_one, c): c for c in todo}
        for fut in as_completed(futures):
            case_id = futures[fut]
            try:
                fut.result()
            except _Skipped:
                with lock:
                    stats["skipped"] += 1
                continue
            except BaseException as exc:  # noqa: BLE001 - recorded, then re-raised
                with lock:
                    stats["failed"] += 1
                    snapshot = dict(stats)
                if on_error == "stop":
                    stop.set()
                    if not first_error:
                        first_error.append(exc)
                if progress:
                    progress(snapshot, case_id, f"failed: {exc}")
                continue
            with lock:
                stats["solved"] += 1
                snapshot = dict(stats)
            if progress:
                progress(snapshot, case_id, "solved")

    if first_error:
        raise first_error[0]
    return stats


class _Skipped(RuntimeError):
    """A queued case that was never started because the run is stopping."""


def write_output_csv(paths: RunPaths, case_ids: list[str], dest: Path) -> int:
    """Assemble output.csv from saved per-case results. UTF-8, LF, compact JSON."""
    missing = [c for c in case_ids if not paths.case_file(c).exists()]
    if missing:
        raise RuntimeError(
            f"{len(missing)} case(s) have no saved result (first: {missing[0]}). "
            "Finish the run before writing output.csv; do not patch rows by hand."
        )
    with Path(dest).open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=OUTPUT_COLUMNS, lineterminator="\n")
        writer.writeheader()
        for case_id in case_ids:
            row = json.loads(paths.case_file(case_id).read_text(encoding="utf-8"))
            out = {"case_id": case_id}
            for col in OUTPUT_COLUMNS[1:]:
                val = row.get(col)
                if col in JSON_COLUMNS:
                    out[col] = json.dumps(
                        val if val is not None else [],
                        ensure_ascii=False, separators=(",", ":"),
                    )
                elif col == "rationale":
                    # Keep every rationale on one physical line. A newline
                    # inside a quoted field is valid CSV, but no published
                    # answer has one, and it breaks any line-based reader.
                    out[col] = " ".join(str(val or "").split())
                else:
                    out[col] = val
            writer.writerow(out)
    return len(case_ids)


def rebuild_saved_rows(run_id: str, ds=None, case_ids=None) -> dict:
    """Re-derive the deterministic columns of saved cases from their traces.

    The model's answers for a case are saved, and these columns are computed
    from the tool results rather than from the model's prose, so a fix to how
    they are derived can be applied to a finished run without asking the model
    anything again. Only decision_metrics_json, evidence_refs_json and
    comparisons_json are touched: the money comes from the validated plan and
    the rationale is the model's own words, so neither is rewritten here.
    """
    from .data import dataset
    from .loop import (_metrics_from_trace, normalise_comparisons,
                       normalise_creative, refs_from_trace,
                       sanitise_comparisons)

    ds = ds or dataset()
    paths = run_paths(run_id)
    changed, skipped, missing = 0, 0, []

    class _T:
        """Carries saved tool calls in the shape the builders expect."""
        def __init__(self, calls):
            self.tool_calls = calls
            self.notes: list[str] = []

    for case_file in sorted(paths.cases.glob("*.json")):
        case_id = case_file.stem
        if case_ids and case_id not in case_ids:
            continue
        saved = json.loads(case_file.read_text(encoding="utf-8"))
        row = saved.get("row") if isinstance(saved.get("row"), dict) else saved
        trace_file = paths.traces / f"{case_id}.json"
        if not trace_file.exists():
            missing.append(case_id)
            continue
        trace = json.loads(trace_file.read_text(encoding="utf-8"))
        calls = trace.get("tool_calls") or []
        t = _T(calls)
        before = (row.get("decision_metrics_json"),
                  row.get("evidence_refs_json"),
                  row.get("comparisons_json"),
                  row.get("creative_recommendations_json"))
        row["decision_metrics_json"] = _metrics_from_trace(case_id, t, ds)
        row["evidence_refs_json"] = refs_from_trace(
            case_id, calls, model_refs=row.get("evidence_refs_json"), ds=ds)
        row["comparisons_json"] = normalise_comparisons(sanitise_comparisons(
            case_id, row.get("comparisons_json"), t, ds=ds))
        row["creative_recommendations_json"] = normalise_creative(
            row.get("creative_recommendations_json"))
        after = (row["decision_metrics_json"], row["evidence_refs_json"],
                 row["comparisons_json"],
                 row["creative_recommendations_json"])
        if before == after:
            skipped += 1
            continue
        if isinstance(saved.get("row"), dict):
            saved["row"] = row
            saved.setdefault("notes", []).extend(t.notes)
        else:
            saved = row
        tmp = case_file.with_suffix(".json.tmp")
        tmp.write_text(json.dumps(saved, ensure_ascii=False), encoding="utf-8")
        tmp.replace(case_file)
        changed += 1
    return {"changed": changed, "unchanged": skipped,
            "traces_missing": missing}
