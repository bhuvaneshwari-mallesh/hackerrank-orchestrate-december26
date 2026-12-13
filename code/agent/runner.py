"""Resumable full-dataset run, keyed by case_id.

Per-case results are written as one JSON file per case under runs/<run_id>/cases/.
A relaunch skips any case already written, so a free-tier daily cap costs only
the cases still outstanding. output.csv is assembled from those files, so the
CSV is always a product of the run and never hand-edited."""
from __future__ import annotations

import csv
import json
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
    """Atomic write so an interrupted run never leaves a half-written case."""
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
) -> dict[str, int]:
    done = completed_cases(paths) if resume else set()
    stats = {"solved": 0, "skipped": 0, "failed": 0}
    for case_id in case_ids:
        if case_id in done:
            stats["skipped"] += 1
            continue
        try:
            save_case(paths, case_id, solve(case_id))
            stats["solved"] += 1
        except Exception:
            stats["failed"] += 1
            if on_error == "stop":
                raise
    return stats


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
                else:
                    out[col] = val
            writer.writerow(out)
    return len(case_ids)
