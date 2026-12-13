"""Run the evaluator and write evaluation/evaluation.md.

    python code/evaluation/main.py --run-id full500 --output output.csv
    python code/evaluation/main.py --source sample --no-judge   # calibration

Two layers, reported separately so a reader can tell them apart:

  deterministic - every figure recomputed from the source records, independently
                  of the agent's tools. Settles arithmetic, limits, caps,
                  budget and eligibility. A fail here is not debatable.
  judged        - a model reads the question's own words and says whether the
                  reasoning follows, whether claims are supported, and whether
                  a proposed test answers what was asked. Advisory, and never
                  able to overturn a deterministic fail.

The combined verdict per case is the worse of the two.
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
import threading
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from agent.config import DATASET_DIR, REPO_ROOT, load_settings   # noqa: E402
from agent.llm_client import OpenRouterClient                     # noqa: E402
from agent.runner import run_paths                                # noqa: E402
from agent.usage_ledger import UsageLedger                        # noqa: E402
from evaluation.checks import (AXES, EvalData, _allocatable,
                               evaluate_case)        # noqa: E402
from evaluation.judge import judge_case                            # noqa: E402

ORDER = {"pass": 0, "warn": 1, "fail": 2}
WORST = {v: k for k, v in ORDER.items()}

# The judge may answer "finding_rejected" on an axis: the agent is sound there
# and a deterministic finding is wrong. It ranks as sound, and it also clears
# the deterministic verdict for that axis, which is the whole point -- the
# judge is saying the check, not the agent, got it wrong. A deterministic
# FAIL is never cleared this way: those are recomputed from the records, and
# the report states that the judge cannot overturn them.
FINDING_REJECTED = "finding_rejected"


def _rows(path: Path) -> dict[str, dict]:
    with path.open(encoding="utf-8", newline="") as fh:
        return {r["case_id"]: r for r in csv.DictReader(fh)}


def _requests(name: str) -> dict[str, dict]:
    with (DATASET_DIR / name).open(encoding="utf-8", newline="") as fh:
        return {r["case_id"]: r for r in csv.DictReader(fh)}


def _trace(run_id: str | None, case_id: str) -> dict | None:
    if not run_id:
        return None
    p = run_paths(run_id).traces / f"{case_id}.json"
    if not p.exists():
        return None
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return None


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--output", default=str(REPO_ROOT / "output.csv"),
                    help="the CSV to evaluate")
    ap.add_argument("--source", default="marketing_requests.csv",
                    help="requests CSV; 'sample' is a shorthand")
    ap.add_argument("--run-id", default=None,
                    help="run whose traces should inform the evidence checks")
    ap.add_argument("--out", default=str(REPO_ROOT / "code" / "evaluation" /
                                         "evaluation.md"))
    ap.add_argument("--seed-from", default=None,
                    help="recover judgements from a finished evaluation.md "
                         "into the cache, then exit")
    ap.add_argument("--rejudge", action="store_true",
                    help="ignore saved judgements and judge every case again")
    ap.add_argument("--no-judge", action="store_true",
                    help="deterministic checks only; no model calls")
    ap.add_argument("--profile", choices=["dev", "prod"], default="prod")
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--judge-model", default=None,
                    help="model slug for the judge; defaults to the text model")
    ap.add_argument("--limit", type=int, default=None)
    ap.add_argument("--cases", default=None,
                    help="comma-separated case ids to evaluate")
    ap.add_argument("--judge-cached-only", action="store_true",
                    help="reuse saved judgements and make no new model calls; "
                         "cases without one are reported as not judged")
    args = ap.parse_args()

    if args.seed_from:
        print(seed_judgements_from_report(Path(args.seed_from),
                                          args.run_id or "eval"))
        return 0

    source = ("sample_marketing_requests.csv" if args.source == "sample"
              else args.source)
    reqs = _requests(source)
    rows = _rows(Path(args.output))
    case_ids = [c for c in reqs if c in rows]
    if args.cases:
        wanted = {c.strip() for c in args.cases.split(",") if c.strip()}
        case_ids = [c for c in case_ids if c in wanted]
    if args.limit:
        case_ids = case_ids[: args.limit]
    if not case_ids:
        print(f"no overlap between {args.output} and {source}")
        return 1

    missing = [c for c in reqs if c not in rows]
    print(f"evaluating {len(case_ids)} case(s) from {Path(args.output).name} "
          f"against {source}")
    if missing:
        print(f"WARNING: {len(missing)} scored case(s) absent from the CSV "
              f"(first: {missing[0]})")

    client = None
    judge_model = args.judge_model
    if not args.no_judge and not args.judge_cached_only:
        settings = load_settings(profile=args.profile)
        run_id = f"eval-{datetime.now(timezone.utc):%Y%m%dT%H%M%SZ}"
        ledger = UsageLedger(run_paths(run_id).ledger, run_id)
        client = OpenRouterClient(settings, ledger, workers=args.workers)
        judge_model = args.judge_model or settings.text_model
        print(f"judge={judge_model} ledger={run_id}")

    # A judgement costs a model call, so each is saved as it is made. A later
    # run judges only what is missing -- after a credit top-up, or when a few
    # cases came back unparseable -- instead of paying for all 500 again.
    jdir = run_paths(args.run_id or "eval").root / "judgements"
    cached: dict[str, dict] = {}
    if not args.no_judge and not args.rejudge:
        for f in jdir.glob("*.json"):
            try:
                got = json.loads(f.read_text(encoding="utf-8"))
            except json.JSONDecodeError:
                continue
            if isinstance(got, dict) and "unavailable" not in got:
                cached[f.stem] = got
        if cached:
            print(f"reusing {len(cached)} saved judgement(s); "
                  f"{len(case_ids) - len(cached)} still to judge")

    def save_judgement(case_id: str, judged: dict) -> None:
        if not judged or "unavailable" in judged:
            return
        jdir.mkdir(parents=True, exist_ok=True)
        tmp = jdir / f"{case_id}.json.tmp"
        tmp.write_text(json.dumps(judged, ensure_ascii=False),
                       encoding="utf-8")
        tmp.replace(jdir / f"{case_id}.json")

    local = threading.local()

    def data_for_thread() -> EvalData:
        d = getattr(local, "d", None)
        if d is None:
            d = EvalData()
            local.d = d
        return d

    results: dict[str, dict] = {}
    done = 0
    lock = threading.Lock()

    def work(case_id: str) -> tuple[str, dict]:
        data = data_for_thread()
        row, req = rows[case_id], reqs[case_id]
        verdict = evaluate_case(case_id, row, req, data,
                                trace=_trace(args.run_id, case_id))
        truth = _rebuild_truth(case_id, req, data)
        judged = cached.get(case_id)
        if judged is None and args.judge_cached_only:
            judged = {"unavailable": "no saved judgement for this case"}
        elif judged is None and client is not None:
            judged = judge_case(case_id, req, row, truth, verdict.findings,
                                client, model=judge_model)
            save_judgement(case_id, judged)
        return case_id, {"det": verdict, "judge": judged}

    with ThreadPoolExecutor(max_workers=max(1, args.workers)) as pool:
        futures = {pool.submit(work, c): c for c in case_ids}
        for fut in as_completed(futures):
            cid = futures[fut]
            try:
                cid, payload = fut.result()
                results[cid] = payload
            except Exception as exc:                        # noqa: BLE001
                print(f"  {cid}: evaluator error: {exc}", flush=True)
            with lock:
                done += 1
                if done % 25 == 0 or done == len(case_ids):
                    print(f"  [{done}/{len(case_ids)}]", flush=True)

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(render(results, case_ids, source, args, missing),
                   encoding="utf-8", newline="\n")
    counts = Counter(_combined(results[c]) for c in results)
    print(f"wrote {out}")
    print("verdicts: " + ", ".join(f"{k}={counts.get(k, 0)}"
                                   for k in ("pass", "warn", "fail")))
    return 0


def _rebuild_truth(case_id: str, req: dict, data: EvalData) -> dict:
    """The same recomputation evaluate_case does, for the judge's payload."""
    from evaluation.checks import _num
    scopes = data.case_scopes(case_id)
    eligible = {s["scope_id"] for s in scopes if s["eligible"] == 1}
    by_scope = {s["scope_id"]: s for s in scopes}
    dels = data.deliveries_for([s["scope_id"] for s in scopes])
    as_of, event = req["as_of"], req["success_event"]
    metric, op = req["secondary_metric"], req["secondary_operator"]
    limit = _num(req["secondary_limit_pct"])
    truth = {}
    for d in dels:
        count, ostat, orep = data.outcome_count(d["delivery_id"], event, as_of)
        rate, sstat, srep = data.secondary_rate(d["delivery_id"], metric, as_of)
        meets = None
        if rate is not None and limit is not None:
            meets = rate <= limit + 1e-9 if op == "<=" else rate >= limit - 1e-9
        truth[(d["ad_id"], d["scope_id"])] = {
            "delivery_id": d["delivery_id"], "spend": _num(d["spend_usd"]),
            "count": count, "outcome_status": ostat, "outcome_report": orep,
            "rate": rate, "secondary_status": sstat, "secondary_report": srep,
            "meets_limit": meets, "eligible": d["scope_id"] in eligible,
            "scope_cap": _num(by_scope[d["scope_id"]].get("max_spend_usd")),
            "ad_limit_cap": _num((data.ad_limit(d["scope_id"], d["ad_id"],
                                                as_of) or {}).get("max_spend_usd")),
            "allocatable_cap": _allocatable(
                _num(by_scope[d["scope_id"]].get("max_spend_usd")),
                _num((data.ad_limit(d["scope_id"], d["ad_id"], as_of)
                      or {}).get("max_spend_usd"))),
        }
    return truth


def _axis(payload: dict, axis: str) -> str:
    det = payload["det"].axis_verdict(axis)
    j = payload.get("judge") or {}
    if "unavailable" in j or axis not in j:
        return det
    judged = j[axis]["verdict"]
    if judged == FINDING_REJECTED:
        # The judge is vouching for the agent against a check of ours. That
        # stands for a warn, which is advisory, but not for a deterministic
        # fail, which is recomputed from the records.
        return "fail" if det == "fail" else "pass"
    return WORST[max(ORDER[det], ORDER[judged])]


def _combined(payload: dict) -> str:
    return WORST[max(ORDER[_axis(payload, a)] for a in AXES)]


def render(results: dict, case_ids: list[str], source: str, args,
           missing: list[str]) -> str:
    L: list[str] = []
    ts = datetime.now(timezone.utc).isoformat(timespec="seconds")
    judged = sum(1 for p in results.values()
                 if p.get("judge") and "unavailable" not in p["judge"])
    counts = Counter(_combined(p) for p in results.values())

    L += ["# Evaluation", "",
          f"Generated {ts} from `{Path(args.output).name}` against "
          f"`{source}`.", "",
          "Each case is reviewed on three axes, as the problem statement asks: "
          "**evidence** (were the right records retrieved, from the correct "
          "scope, at or before the cutoff), **reasoning** (are the metrics "
          "computed from the right records, do the creative claims follow, "
          "does a proposed test answer the question) and **decision** (does "
          "the plan follow the objective and respect eligibility, budget and "
          "the secondary limit).", "",
          "Two layers produce each verdict:", "",
          "- **Deterministic.** Every figure is recomputed from the source "
          "records by `code/evaluation/checks.py`, which reads the SQLite "
          "files directly and does not call the agent's own tools. An "
          "evaluator that reused the agent's arithmetic would agree with it "
          "wherever it was wrong, so this layer is written independently. It "
          "settles spend, outcome counts, secondary rates, limit verdicts, "
          "caps, budget reconciliation and eligibility.",
          "- **Judged.** A model reads the question's own words and says "
          "whether the reasoning follows from the recomputed figures, since "
          "`objective` is a label and the operative ranking rule is stated "
          "per case. It is given the recomputed figures, not the agent's, so "
          "it cannot be argued into accepting a number the data contradicts. "
          "It is advisory and cannot overturn a deterministic fail. It can "
          "answer `finding_rejected` on an axis, meaning the agent is sound "
          "there and a deterministic finding is itself wrong; that clears an "
          "advisory warning but never a deterministic fail. Without that "
          "option a judgement agreeing with the agent had to be written as a "
          "rebuttal inside a \"fail\", which read as the agent failing.", "",
          "A case's verdict on an axis is the worse of the two layers, and its "
          "overall verdict is the worst of its three axes.", "",
          "## Summary", "",
          f"- Cases evaluated: **{len(results)}**",
          f"- Judged by model: **{judged}**" +
          ("" if judged == len(results) else
           f" (the remainder show their deterministic verdict only)"),
          f"- Pass: **{counts.get('pass', 0)}** · "
          f"Warn: **{counts.get('warn', 0)}** · "
          f"Fail: **{counts.get('fail', 0)}**", ""]
    if missing:
        L += [f"- **{len(missing)} scored case(s) are absent from the CSV** "
              f"and are not evaluated below: {', '.join(missing[:8])}"
              f"{' ...' if len(missing) > 8 else ''}", ""]

    L += ["### By axis", "",
          "| axis | pass | warn | fail |", "|---|---|---|---|"]
    for axis in AXES:
        c = Counter(_axis(p, axis) for p in results.values())
        L.append(f"| {axis} | {c.get('pass', 0)} | {c.get('warn', 0)} | "
                 f"{c.get('fail', 0)} |")
    L.append("")

    codes = Counter()
    for p in results.values():
        for f in p["det"].findings:
            if f.severity in ("fail", "warn"):
                codes[(f.severity, f.code)] += 1
    if codes:
        L += ["### Most frequent deterministic findings", "",
              "| severity | code | cases |", "|---|---|---|"]
        for (sev, code), n in codes.most_common(15):
            L.append(f"| {sev} | `{code}` | {n} |")
        L.append("")

    failing = [c for c in case_ids
               if c in results and _combined(results[c]) == "fail"]
    if failing:
        L += ["### Cases to look at first", "",
              ", ".join(f"[{c}](#{c})" for c in failing[:40]), ""]

    L += ["---", "", "## Verdicts", ""]
    for cid in case_ids:
        p = results.get(cid)
        if not p:
            continue
        L += _render_case(cid, p)
    return "\n".join(L)


_MARK = {"pass": "pass", "warn": "warn", "fail": "FAIL"}


def _render_case(cid: str, p: dict) -> list[str]:
    det, j = p["det"], (p.get("judge") or {})
    overall = _combined(p)
    L = [f"### {cid}", "",
         f"**Verdict: {_MARK[overall]}** — "
         + " · ".join(f"{a}: {_MARK[_axis(p, a)]}" for a in AXES), ""]
    f = det.facts
    if f:
        L += [f"Objective `{f.get('objective')}` · budget ${f.get('budget')} · "
              f"cutoff {f.get('as_of')} · {f.get('candidates')} candidate(s) · "
              f"{f.get('funded')} funded", ""]
    if "unavailable" in j:
        L += [f"- _not judged: {j['unavailable']}_"]
    elif j.get("summary"):
        L += [f"_{j['summary']}_", ""]
    shown = [x for x in det.findings if x.severity in ("fail", "warn")]
    if shown:
        L.append("Deterministic findings:")
        for x in shown:
            L.append(f"- **{x.severity}** `{x.code}` ({x.axis}): {x.message}")
        L.append("")
    notes = [x for x in det.findings if x.severity == "note"]
    if notes:
        L.append("Notes:")
        for x in notes:
            L.append(f"- `{x.code}` ({x.axis}): {x.message}")
        L.append("")
    for axis in AXES:
        node = j.get(axis)
        if isinstance(node, dict) and node.get("why"):
            mark = node["verdict"]
            if mark == FINDING_REJECTED:
                mark = "agent sound, deterministic finding rejected"
            L.append(f"- _{axis}_ ({mark}): {node['why']}")
    L.append("")
    return L


_AXIS_LINE = re.compile(
    r"^- _(evidence|reasoning|decision)_ \(([a-z_]+)\): (.*)$")


def seed_judgements_from_report(report: Path, run_id: str) -> dict:
    """Recover judgements from a finished evaluation.md into the cache.

    Each judgement cost a model call. The first full judged run wrote them
    only into the report, so this reads them back rather than paying to
    produce them again when a later run needs to fill in the cases that were
    missed.
    """
    if not report.exists():
        return {"recovered": 0, "reason": "no such report"}
    jdir = run_paths(run_id).root / "judgements"
    jdir.mkdir(parents=True, exist_ok=True)
    case_id, summary, axes = None, "", {}
    recovered = 0

    def flush() -> int:
        if not case_id or len(axes) != 3:
            return 0
        payload = dict(axes)
        payload["summary"] = summary
        (jdir / f"{case_id}.json").write_text(
            json.dumps(payload, ensure_ascii=False), encoding="utf-8")
        return 1

    for line in report.read_text(encoding="utf-8").splitlines():
        if line.startswith("### "):
            recovered += flush()
            case_id, summary, axes = line[4:].strip(), "", {}
            continue
        m = _AXIS_LINE.match(line)
        if m and case_id:
            axes[m.group(1)] = {"verdict": m.group(2), "why": m.group(3)}
        elif (line.startswith("_") and line.endswith("_") and case_id
              and not summary and len(line) > 2):
            summary = line.strip("_")
    recovered += flush()
    return {"recovered": recovered, "dir": str(jdir)}


if __name__ == "__main__":
    raise SystemExit(main())
