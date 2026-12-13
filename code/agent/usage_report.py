"""Turn a run's usage ledger into the token and cost report the submission asks for.

Reads the append-only JSONL the client writes for every attempt, successes and
failures alike, so retries and rate-limit errors are counted rather than quietly
dropped. `cost_usd` is what OpenRouter actually charged; on a `:free` slug that
is 0, so the paid-equivalent estimate is reported alongside it and the report
says plainly which is which.
"""
from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path
from typing import Any


def load_ledger(path: Path) -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    if not path.exists():
        return records
    with path.open(encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                records.append(json.loads(line))
            except json.JSONDecodeError:
                continue  # a torn final line must not lose the whole report
    return records


def _num(rec: dict[str, Any], key: str) -> float:
    v = rec.get(key)
    return float(v) if isinstance(v, (int, float)) else 0.0


def summarise(records: list[dict[str, Any]]) -> dict[str, Any]:
    cases = {r.get("case_id") for r in records if r.get("case_id")}
    ok = [r for r in records if r.get("ok")]
    failed = [r for r in records if not r.get("ok")]

    by_purpose: dict[str, dict[str, float]] = defaultdict(
        lambda: {"calls": 0, "prompt": 0, "completion": 0, "reasoning": 0,
                 "cached": 0, "cost": 0.0, "est": 0.0})
    by_model: dict[str, dict[str, float]] = defaultdict(
        lambda: {"calls": 0, "prompt": 0, "completion": 0,
                 "cost": 0.0, "est": 0.0})
    per_case: dict[str, dict[str, float]] = defaultdict(
        lambda: {"calls": 0, "prompt": 0, "completion": 0,
                 "cost": 0.0, "est": 0.0})

    for r in records:
        for bucket, key in ((by_purpose, r.get("purpose") or "unknown"),
                            (by_model, r.get("model") or "unknown"),
                            (per_case, r.get("case_id") or "unknown")):
            b = bucket[key]
            b["calls"] += 1
            b["prompt"] += _num(r, "prompt_tokens")
            b["completion"] += _num(r, "completion_tokens")
            b["cost"] += _num(r, "cost_usd")
            b["est"] += _num(r, "estimated_paid_cost_usd")
            if bucket is by_purpose:
                b["reasoning"] += _num(r, "reasoning_tokens")
                b["cached"] += _num(r, "cached_tokens")

    prompt = sum(_num(r, "prompt_tokens") for r in records)
    completion = sum(_num(r, "completion_tokens") for r in records)
    cost = sum(_num(r, "cost_usd") for r in records)
    est = sum(_num(r, "estimated_paid_cost_usd") for r in records)
    retries = [r for r in records if (r.get("attempt") or 1) > 1]

    return {
        "runs": sorted({r.get("run_id") for r in records if r.get("run_id")}),
        "calls": len(records),
        "calls_ok": len(ok),
        "calls_failed": len(failed),
        "retries": len(retries),
        "cases": len(cases),
        "prompt_tokens": int(prompt),
        "completion_tokens": int(completion),
        "reasoning_tokens": int(sum(_num(r, "reasoning_tokens") for r in records)),
        "cached_tokens": int(sum(_num(r, "cached_tokens") for r in records)),
        "total_tokens": int(prompt + completion),
        "measured_cost_usd": round(cost, 6),
        "paid_equivalent_usd": round(est, 6),
        "by_purpose": {k: dict(v) for k, v in by_purpose.items()},
        "by_model": {k: dict(v) for k, v in by_model.items()},
        "per_case": {k: dict(v) for k, v in per_case.items()},
        "failures": _failure_counts(failed),
    }


def _failure_counts(failed: list[dict[str, Any]]) -> dict[str, int]:
    out: dict[str, int] = defaultdict(int)
    for r in failed:
        out[str(r.get("status") or "no response")] += 1
    return dict(out)


def _per_case_stats(s: dict[str, Any]) -> dict[str, float]:
    """Spread across cases, so one expensive case is visible rather than averaged
    away. A run's cost is driven by its worst cases, not its typical one."""
    rows = [v for k, v in s["per_case"].items() if k != "unknown"]
    if not rows:
        return {}
    calls = sorted(r["calls"] for r in rows)
    costs = sorted(r["est"] or r["cost"] for r in rows)

    def pct(xs: list[float], p: float) -> float:
        if not xs:
            return 0.0
        return xs[min(len(xs) - 1, int(round(p * (len(xs) - 1))))]

    return {
        "cases": len(rows),
        "calls_mean": sum(calls) / len(calls),
        "calls_median": pct(calls, 0.5),
        "calls_p90": pct(calls, 0.9),
        "calls_max": calls[-1],
        "cost_mean": sum(costs) / len(costs),
        "cost_median": pct(costs, 0.5),
        "cost_p90": pct(costs, 0.9),
        "cost_max": costs[-1],
    }


def render_markdown(s: dict[str, Any], *, title: str = "Usage report",
                    project_to: int | None = None,
                    notes: list[str] | None = None) -> str:
    L: list[str] = [f"# {title}", ""]
    if s["calls"] == 0:
        L += ["No model calls were recorded for this run.", ""]
        return "\n".join(L)

    runs = ", ".join(s["runs"]) or "(unnamed)"
    billed = s["measured_cost_usd"]
    free = billed == 0 and s["paid_equivalent_usd"] > 0

    L += ["## Totals", "",
          f"- Run(s): `{runs}`",
          f"- Cases: {s['cases']}",
          f"- Model calls: {s['calls']} "
          f"({s['calls_ok']} succeeded, {s['calls_failed']} failed, "
          f"{s['retries']} were retries)",
          f"- Prompt tokens: {s['prompt_tokens']:,}",
          f"- Completion tokens: {s['completion_tokens']:,} "
          f"(of which {s['reasoning_tokens']:,} reasoning)",
          f"- Cached prompt tokens: {s['cached_tokens']:,}",
          f"- Total tokens: {s['total_tokens']:,}",
          f"- Cost charged by the provider: ${billed:.4f}",
          f"- Paid-equivalent cost at list price: ${s['paid_equivalent_usd']:.4f}",
          ""]
    if free:
        L += ["Charged cost is $0.0000 because this run used `:free` model "
              "slugs. The paid-equivalent figure prices the same token counts "
              "at the paid slugs' list rates and is the number to plan a paid "
              "run against.", ""]

    st = _per_case_stats(s)
    if st:
        L += ["## Per case", "",
              "| | calls | cost (USD) |", "|---|---|---|",
              f"| mean | {st['calls_mean']:.1f} | {st['cost_mean']:.4f} |",
              f"| median | {st['calls_median']:.0f} | {st['cost_median']:.4f} |",
              f"| p90 | {st['calls_p90']:.0f} | {st['cost_p90']:.4f} |",
              f"| max | {st['calls_max']:.0f} | {st['cost_max']:.4f} |",
              ""]

    L += ["## By purpose", "",
          "| purpose | calls | prompt | completion | cost (USD) |",
          "|---|---|---|---|---|"]
    for k, v in sorted(s["by_purpose"].items(), key=lambda kv: -kv[1]["calls"]):
        c = v["cost"] or v["est"]
        L.append(f"| {k} | {v['calls']:.0f} | {v['prompt']:,.0f} | "
                 f"{v['completion']:,.0f} | {c:.4f} |")
    L.append("")

    L += ["## By model", "",
          "| model | calls | prompt | completion | cost (USD) |",
          "|---|---|---|---|---|"]
    for k, v in sorted(s["by_model"].items(), key=lambda kv: -kv[1]["calls"]):
        c = v["cost"] or v["est"]
        L.append(f"| `{k}` | {v['calls']:.0f} | {v['prompt']:,.0f} | "
                 f"{v['completion']:,.0f} | {c:.4f} |")
    L.append("")

    if s["failures"]:
        L += ["## Failed calls", "",
              "| status | count |", "|---|---|"]
        for k, n in sorted(s["failures"].items()):
            L.append(f"| {k} | {n} |")
        L += ["", "Every attempt is logged, so a call that was retried "
                  "successfully still appears here.", ""]

    if project_to and st:
        per = st["cost_mean"]
        L += [f"## Projected to {project_to} cases", "",
              f"- At the mean of ${per:.4f} per case: "
              f"**${per * project_to:.2f}**",
              f"- At the p90 of ${st['cost_p90']:.4f} per case: "
              f"${st['cost_p90'] * project_to:.2f}",
              f"- Calls at the mean of {st['calls_mean']:.1f} per case: "
              f"{st['calls_mean'] * project_to:,.0f}",
              "",
              f"Measured over {st['cases']} case(s), so treat it as an "
              "estimate whose accuracy depends on how well that sample "
              "represents the full set.", ""]

    if notes:
        L += ["## Notes", ""] + [f"- {n}" for n in notes] + [""]
    return "\n".join(L)


def write_report(ledger_path: Path, out_path: Path, *,
                 title: str = "Usage report",
                 project_to: int | None = None,
                 notes: list[str] | None = None) -> dict[str, Any]:
    s = summarise(load_ledger(ledger_path))
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(
        render_markdown(s, title=title, project_to=project_to, notes=notes),
        encoding="utf-8", newline="\n")
    return s
