"""The Option B tool-calling loop: one conversation per case.

The model retrieves evidence through the bound toolset and submits a plan.
Python computes every number and validates every plan, so the loop's job is
only to carry messages, execute tool calls, and enforce the turn/retry budget.
Nothing here reads the question text or branches on case_id."""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from typing import Any, Callable

from .data import Dataset, dataset
from .llm_client import OpenRouterClient
from .prompts import SYSTEM_PROMPT, build_user_message
from .runner import JSON_COLUMNS, OUTPUT_COLUMNS
from .tool_schemas import TOOLS, build_toolset

MAX_TOOL_TURNS = 14          # generous: median case needs ~6
MAX_PLAN_RETRIES = 1         # one retry after a rejection, as the prompt states
MAX_MALFORMED_RETRIES = 2    # separate budget for unparseable final answers


class LoopError(RuntimeError):
    """The loop could not produce a usable plan for this case."""


@dataclass
class CaseTrace:
    """Per-case record of what the model retrieved and what it submitted.
    Written to runs/<run_id>/traces/ and is the evidence-retrieval artifact
    evaluation.md reads."""
    case_id: str
    tool_calls: list[dict[str, Any]] = field(default_factory=list)
    plan_checks: list[dict[str, Any]] = field(default_factory=list)
    final_raw: str | None = None
    turns: int = 0
    notes: list[str] = field(default_factory=list)

    def as_json(self) -> dict[str, Any]:
        return {
            "case_id": self.case_id,
            "turns": self.turns,
            "tool_calls": self.tool_calls,
            "plan_checks": self.plan_checks,
            "final_raw": self.final_raw,
            "notes": self.notes,
        }


def solve_case(
    case_id: str,
    client: OpenRouterClient,
    ds: Dataset | None = None,
    *,
    trace_sink: Callable[[CaseTrace], None] | None = None,
    media_cache_dir: Any = None,
) -> dict[str, Any]:
    """Run one case end to end and return its output.csv row as a dict."""
    ds = ds or dataset()
    funcs = build_toolset(case_id, ds, client=client,
                          media_cache_dir=media_cache_dir)
    trace = CaseTrace(case_id=case_id)

    messages: list[dict[str, Any]] = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": build_user_message(case_id)},
    ]

    accepted_plan: dict[str, Any] | None = None
    plan_rejections = 0
    malformed = 0

    for turn in range(MAX_TOOL_TURNS):
        trace.turns = turn + 1
        body = client.chat(
            messages,
            purpose="tool_turn" if turn else "interpret",
            case_id=case_id,
            tools=TOOLS,
        )
        choice = (body.get("choices") or [{}])[0]
        msg = choice.get("message") or {}
        calls = msg.get("tool_calls") or []
        messages.append({
            "role": "assistant",
            "content": msg.get("content") or "",
            **({"tool_calls": calls} if calls else {}),
        })

        if calls:
            for call in calls:
                name, result = _execute(call, funcs, trace)
                messages.append({
                    "role": "tool",
                    "tool_call_id": call.get("id"),
                    "name": name,
                    "content": json.dumps(result, ensure_ascii=False, default=str),
                })
                if name == "propose_plan":
                    trace.plan_checks.append(result)
                    if result.get("ok"):
                        accepted_plan = result
                    else:
                        plan_rejections += 1
            # Past the retry budget, stop negotiating and take what validates.
            if plan_rejections > MAX_PLAN_RETRIES and accepted_plan is None:
                accepted_plan = _fallback_plan(case_id, trace, funcs)
                messages.append({
                    "role": "user",
                    "content": (
                        "Your plan was rejected more than once. The allocations "
                        "that validate have been kept and the rest left "
                        "unallocated: "
                        + json.dumps(accepted_plan["allocations"], ensure_ascii=False)
                        + f". unallocated_budget_usd is "
                        f"{accepted_plan['unallocated_budget_usd']}. Respond now "
                        "with the final JSON object using exactly these numbers."
                    ),
                })
            continue

        # No tool calls: this should be the final JSON answer.
        raw = (msg.get("content") or "").strip()
        trace.final_raw = raw
        parsed = _parse_final(raw)
        if parsed is None:
            malformed += 1
            trace.notes.append(f"unparseable final answer on turn {turn + 1}")
            if malformed > MAX_MALFORMED_RETRIES:
                raise LoopError(f"{case_id}: model never returned parseable JSON")
            messages.append({
                "role": "user",
                "content": (
                    "That was not valid JSON. Respond with ONLY the JSON object, "
                    "no prose and no markdown fences, with exactly these keys: "
                    + ", ".join(OUTPUT_COLUMNS[1:])
                ),
            })
            continue

        if accepted_plan is None:
            # Never validated. Validate what it claims, then make it restate.
            check = funcs["propose_plan"](
                allocations=parsed.get("allocations_json") or [],
                unit_values=_unit_values_from(parsed),
            )
            trace.plan_checks.append(check)
            if check.get("ok"):
                accepted_plan = check
            else:
                plan_rejections += 1
                if plan_rejections > MAX_PLAN_RETRIES:
                    accepted_plan = _fallback_plan(case_id, trace, funcs)
                messages.append({
                    "role": "user",
                    "content": (
                        "You answered without a validated plan. propose_plan "
                        "returned: " + json.dumps(check, ensure_ascii=False, default=str)
                        + " Fix the allocations it names and respond again."
                    ),
                })
                continue

        row = _build_row(case_id, parsed, accepted_plan, trace, ds)
        if trace_sink:
            trace_sink(trace)
        return row

    # Out of turns.
    if accepted_plan is None:
        accepted_plan = _fallback_plan(case_id, trace, funcs)
    trace.notes.append("turn budget exhausted; row built from the validated plan")
    row = _build_row(case_id, _parse_final(trace.final_raw or "") or {},
                     accepted_plan, trace, ds)
    if trace_sink:
        trace_sink(trace)
    return row


# ------------------------------------------------------------------ helpers

def _execute(call: dict[str, Any], funcs: dict[str, Callable[..., Any]],
             trace: CaseTrace) -> tuple[str, Any]:
    fn = (call.get("function") or {})
    name = fn.get("name") or ""
    raw_args = fn.get("arguments") or "{}"
    try:
        args = json.loads(raw_args) if isinstance(raw_args, str) else dict(raw_args)
    except json.JSONDecodeError:
        args = {}
        trace.notes.append(f"{name}: unparseable arguments {raw_args!r}")
    if name not in funcs:
        result: Any = {"error": f"unknown tool {name!r}"}
    else:
        try:
            result = funcs[name](**args)
        except TypeError as exc:
            result = {"error": f"bad arguments for {name}: {exc}"}
        except Exception as exc:  # a tool failure is data, not a crash
            result = {"error": f"{type(exc).__name__}: {exc}"}
            trace.notes.append(f"{name} raised {type(exc).__name__}")
    trace.tool_calls.append({"name": name, "arguments": args, "result": result})
    return name, result


def _parse_final(raw: str) -> dict[str, Any] | None:
    """Accept a bare object, or one wrapped in prose/fences."""
    if not raw:
        return None
    text = raw.strip()
    if text.startswith("```"):
        text = text.split("```")[1] if "```" in text[3:] else text[3:]
        text = text.removeprefix("json").strip()
    try:
        obj = json.loads(text)
    except json.JSONDecodeError:
        start, end = text.find("{"), text.rfind("}")
        if start == -1 or end <= start:
            return None
        try:
            obj = json.loads(text[start:end + 1])
        except json.JSONDecodeError:
            return None
    return obj if isinstance(obj, dict) else None


def _unit_values_from(parsed: dict[str, Any]) -> dict[str, float] | None:
    """Recover per-ad prices the model used, so revalidation matches its intent."""
    out: dict[str, float] = {}
    for m in parsed.get("decision_metrics_json") or []:
        ad_id = m.get("ad_variant_id")
        val = (m.get("primary") or {}).get("unit_value_usd")
        if ad_id and isinstance(val, (int, float)):
            out[ad_id] = float(val)
    return out or None


def _fallback_plan(case_id: str, trace: CaseTrace,
                   funcs: dict[str, Callable[..., Any]]) -> dict[str, Any]:
    """Keep only the allocations that validate. Worst case: fund nothing and
    leave the whole budget unallocated, which is always a legal plan."""
    best: dict[str, Any] | None = None
    for check in trace.plan_checks:
        allocs = check.get("allocations") or []
        bad = {(v.get("ad_id"), v.get("scope_id")) for v in check.get("violations") or []}
        kept = [a for a in allocs
                if (a["ad_variant_id"], a["scope"]["scope_id"]) not in bad]
        candidate = funcs["_validate_plan"](allocations=kept)
        if candidate.get("ok") and (
            best is None or candidate["allocated_usd"] > best["allocated_usd"]
        ):
            best = candidate
    if best is None:
        best = funcs["_validate_plan"](allocations=[])
    trace.notes.append(
        f"fallback plan kept {len(best['allocations'])} validated allocation(s)")
    return best


def _build_row(case_id: str, parsed: dict[str, Any], plan: dict[str, Any],
               trace: CaseTrace, ds: Dataset) -> dict[str, Any]:
    """Assemble the output.csv row. The validated plan -- not the model's
    restatement -- is authoritative for money."""
    row: dict[str, Any] = {"case_id": case_id}
    for col in JSON_COLUMNS:
        val = parsed.get(col)
        if isinstance(val, list):
            row[col] = val
        else:
            row[col] = []
            if val is not None:
                trace.notes.append(
                    f"{col} was {type(val).__name__}, not a list; replaced with []")
    row["allocations_json"] = plan["allocations"]
    row["unallocated_budget_usd"] = plan["unallocated_budget_usd"]
    row["decision_metrics_json"] = _metrics_from_trace(case_id, trace, ds)
    rationale = parsed.get("rationale")
    row["rationale"] = rationale if isinstance(rationale, str) else ""
    if not row["rationale"]:
        trace.notes.append("model supplied no rationale")
    return row


_PRIMARY_UNIT = {
    "cost_per_outcome": "USD",
    "net_value": "USD",
    "max_confirmed_outcomes": "count",
}


def _primary_from_delivery(objective: str, d: dict[str, Any]) -> dict[str, Any]:
    """The primary metric for one delivery, named by the request's objective.

    The objective names the metric; the value comes from the figure the
    deterministic tool already computed for it. A figure the evidence cannot
    support reads as `unavailable` rather than as a zero.
    """
    if objective == "net_value":
        value = d.get("net_value_usd")
    elif objective == "max_confirmed_outcomes":
        value = d.get("qualifying_outcomes")
        # A count reads as a count, not 19.0.
        if isinstance(value, float) and value.is_integer():
            value = int(value)
    else:
        value = d.get("cost_per_outcome_usd")
    status = d.get("outcome_status") or "unavailable"
    if value is None:
        status = "unavailable"
    return {
        "name": objective,
        "value": value,
        "unit": _PRIMARY_UNIT.get(objective, "USD"),
        "status": status,
    }


def _metrics_from_trace(case_id: str, trace: CaseTrace,
                        ds: Dataset) -> list[dict[str, Any]]:
    """Rebuild decision_metrics_json from the get_metrics results in the trace.

    Same principle as the allocations: the deterministic tool output is
    authoritative, not the model's restatement of it. The model decides which
    candidates to evaluate; the numbers and the contract shape come from here.
    """
    objective = ds.request(case_id).get("objective") or "cost_per_outcome"
    out: list[dict[str, Any]] = []
    results: list[dict[str, Any]] = []
    for call in trace.tool_calls:
        name = call.get("name")
        if name not in ("get_metrics", "get_all_metrics"):
            continue
        res = call.get("result") or {}
        if not isinstance(res, dict) or res.get("error"):
            continue
        # get_all_metrics wraps one record per candidate; get_metrics is one.
        results.extend(res.get("metrics") or []) if name == "get_all_metrics" \
            else results.append(res)
    if not results:
        # The model proposed a plan without retrieving a metric. propose_plan
        # recomputes the funded placements server-side anyway, so report those
        # rather than leaving the contract's metrics field empty. It covers
        # only what was funded, which is why the gate asks for the full set.
        for check in trace.plan_checks:
            results.extend(check.get("recomputed_metrics") or [])
        if results:
            trace.notes.append(
                "decision_metrics came from propose_plan's recomputed figures; "
                "the model proposed without calling get_all_metrics")
    # A pair can be computed more than once: the model may call get_all_metrics
    # for the whole set and then re-run one pair with the per-ad contribution
    # terms its question states. The priced result is the one the decision
    # rests on, so it must win -- keeping the first result would report a null
    # net_value for a placement that was funded on a stated unit value.
    best: dict[tuple[str, str, str], tuple[int, dict[str, Any], str, str]] = {}
    order: list[tuple[str, str, str]] = []
    for idx, res in enumerate(results):
        ad_id, scope_id = res.get("ad_id"), res.get("scope_id")
        if not ad_id or not scope_id:
            continue
        for d in res.get("deliveries") or []:
            key = (ad_id, scope_id, d.get("delivery_id") or "")
            if key not in best:
                order.append(key)
                best[key] = (idx, d, ad_id, scope_id)
                continue
            prev_idx, prev_d, _, _ = best[key]
            if _prefer(d, prev_d, objective, idx, prev_idx):
                best[key] = (idx, d, ad_id, scope_id)

    for key in order:
        _, d, ad_id, scope_id = best[key]
        sec = dict(d.get("secondary") or {})
        outcomes = d.get("qualifying_outcomes")
        if isinstance(outcomes, float) and outcomes.is_integer():
            outcomes = int(outcomes)
        record = {
            "ad_variant_id": ad_id,
            "scope": {"scope_id": scope_id},
            "spend_usd": d.get("spend_usd"),
            "qualifying_outcomes": outcomes,
            "primary": _primary_from_delivery(objective, d),
        }
        if sec:
            record["secondary"] = {
                k: sec.get(k) for k in
                ("name", "value", "unit", "status",
                 "operator", "limit", "meets_limit")
            }
        out.append(record)
    return out


def _prefer(new: dict[str, Any], old: dict[str, Any], objective: str,
            new_idx: int, old_idx: int) -> bool:
    """Should this delivery's figures replace the ones already held?

    A result computed with an explicit unit value beats one computed without,
    whichever arrived first; a figure beats a null; otherwise the later call
    wins, since the model only recomputes a pair to refine it.
    """
    if objective == "net_value":
        new_priced = (new.get("unit_value_source") or "none") != "none"
        old_priced = (old.get("unit_value_source") or "none") != "none"
        if new_priced != old_priced:
            return new_priced
    field = {"net_value": "net_value_usd",
             "max_confirmed_outcomes": "qualifying_outcomes"}.get(
                 objective, "cost_per_outcome_usd")
    new_has = new.get(field) is not None
    old_has = old.get(field) is not None
    if new_has != old_has:
        return new_has
    return new_idx > old_idx
