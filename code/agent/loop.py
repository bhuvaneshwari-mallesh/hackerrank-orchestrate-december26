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
    row["evidence_refs_json"] = refs_from_trace(
        case_id, [c.__dict__ if hasattr(c, "__dict__") else c
                  for c in trace.tool_calls],
        model_refs=parsed.get("evidence_refs_json"), ds=ds)
    row["comparisons_json"] = normalise_comparisons(sanitise_comparisons(
        case_id, row.get("comparisons_json"), trace, ds=ds))
    row["creative_recommendations_json"] = normalise_creative(
        row.get("creative_recommendations_json"))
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
    # One record per (ad, scope) pair, which is how the output is keyed and how
    # funding, caps and limits are decided. Where a pair has several delivery
    # records, the pooled totals describe it; emitting one record per delivery
    # would repeat the pair's key and report only part of it under each.
    best: dict[tuple[str, str], tuple[int, dict[str, Any]]] = {}
    order: list[tuple[str, str]] = []
    for idx, res in enumerate(results):
        ad_id, scope_id = res.get("ad_id"), res.get("scope_id")
        if not ad_id or not scope_id:
            continue
        figures = res.get("pooled")
        if not figures:
            rows = res.get("deliveries") or []
            if not rows:
                continue
            figures = rows[0] if len(rows) == 1 else None
            if figures is None:
                continue
        key = (ad_id, scope_id)
        if key not in best:
            order.append(key)
            best[key] = (idx, figures)
            continue
        prev_idx, prev = best[key]
        if _prefer(figures, prev, objective, idx, prev_idx):
            best[key] = (idx, figures)

    for ad_id, scope_id in order:
        _, d = best[(ad_id, scope_id)]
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
        if (d.get("delivery_count") or 1) > 1:
            # Say so in the record, so a reader can see the figures are totals
            # rather than wonder which delivery they came from.
            record["pooled_delivery_ids"] = d.get("delivery_ids")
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


# --------------------------------------------------------------- evidence

def _n(val: Any) -> Any:
    """Read an integral float as the integer it is, for readable prose."""
    if isinstance(val, float) and val.is_integer():
        return int(val)
    return val


def refs_from_trace(case_id: str, trace_calls: list[dict[str, Any]],
                    model_refs: Any = None,
                    ds: Dataset | None = None) -> list[dict[str, Any]]:
    """evidence_refs_json built from the records the run actually read.

    The contract asks for "the record you relied on" in source_id and "the
    claim it supports" in detail. Left to the model, this drifted three ways:
    some rows cited the TOOL used (`get_all_metrics`) rather than a record,
    some listed bare id strings with no claim at all, and the objects that did
    carry a claim put it under `description`. None of that is resolvable
    evidence.

    So the citations are derived here from the tool results in the trace, the
    same way decision_metrics is: every id named is one the run genuinely
    retrieved, and every claim is restated from the figures rather than from
    the model's recollection. A model-supplied entry is kept only when its
    source_id names a record this case can reach, so real detail the model
    wrote is not discarded.
    """
    ds = ds or dataset()
    req = ds.request(case_id)
    as_of = req["as_of"] if req else None
    out: list[dict[str, Any]] = []
    seen: set[str] = set()

    def add(source_id: Any, detail: str) -> None:
        if not isinstance(source_id, str) or not source_id or source_id in seen:
            return
        seen.add(source_id)
        out.append({"source_id": source_id, "detail": detail})

    metrics: list[dict[str, Any]] = []
    for call in trace_calls or []:
        res = call.get("result")
        if not isinstance(res, dict):
            continue
        name = call.get("name")
        if name == "get_all_metrics":
            metrics.extend(res.get("metrics") or [])
        elif name == "get_metrics":
            metrics.append(res)
        elif name == "get_comparison":
            for c in (res.get("comparisons") or
                      ([res] if res.get("comparison_id") else [])):
                bits = []
                for a in c.get("arms") or []:
                    if not isinstance(a, dict):
                        continue
                    for d in a.get("deliveries") or []:
                        bits.append(
                            f"{d.get('ad_id')} {_n(d.get('qualifying_outcomes'))} "
                            f"outcomes on ${d.get('spend_usd')}")
                add(c.get("comparison_id"),
                    "comparison varying "
                    + str(c.get("changed_element") or "an element")
                    + (f"; {'; '.join(bits)}" if bits else "")
                    + (f"; held fixed: {c['held_fixed']}"
                       if c.get("held_fixed") else ""))
        elif name == "get_video_segments":
            for seg in res.get("segments") or []:
                add(seg.get("segment_report_id"),
                    f"{seg.get('ad_id') or 'ad'} segment "
                    f"{seg.get('starts_at') or ''}-{seg.get('ends_at') or ''}: "
                    f"{seg.get('playbacks')} playbacks, "
                    f"{seg.get('cta_clicks')} CTA clicks")

    for m in metrics:
        ad_id, scope_id = m.get("ad_id"), m.get("scope_id")
        p = m.get("pooled") or {}
        rows = m.get("deliveries") or []
        figures = p or (rows[0] if len(rows) == 1 else {})
        where = f"{ad_id} in {scope_id}"
        count = figures.get("qualifying_outcomes")
        spend = figures.get("spend_usd")
        pooled_note = ""
        if (p.get("delivery_count") or 1) > 1:
            pooled_note = (f" (totalled across "
                           f"{', '.join(p.get('delivery_ids') or [])})")
        for sid in (p.get("outcome_source_ids")
                    or ([figures.get("outcome_source_id")]
                        if figures.get("outcome_source_id") else [])):
            if count is None:
                add(sid, f"{where}: {m.get('success_event') or 'outcome'} count "
                         f"not settled at {as_of}{pooled_note}")
            else:
                add(sid, f"{where}: {_n(count)} qualifying "
                         f"{m.get('success_event') or 'outcomes'} on "
                         f"${spend} spend{pooled_note}")
        sec = figures.get("secondary") or {}
        for sid in (sec.get("report_ids")
                    or ([sec.get("report_id")] if sec.get("report_id") else [])):
            if sec.get("value") is None:
                add(sid, f"{where}: {sec.get('name') or 'secondary metric'} "
                         f"{sec.get('status')} at {as_of}")
            else:
                add(sid, f"{where}: {sec.get('name') or 'secondary metric'} "
                         f"{sec.get('value')}% against a "
                         f"{sec.get('operator') or ''}{sec.get('limit')}% limit"
                         + ("" if sec.get("meets_limit") is None else
                            f", {'meets' if sec['meets_limit'] else 'fails'} it"))

    # Keep what the model cited when it names a record, so a claim it wrote
    # about a record nothing above covers is not lost.
    known = _known_ids(case_id, ds)
    if isinstance(model_refs, list):
        for r in model_refs:
            if isinstance(r, str):
                sid, detail = r, ""
            elif isinstance(r, dict):
                sid = r.get("source_id") or r.get("id") or r.get("report_id")
                detail = str(r.get("detail") or r.get("description")
                             or r.get("covers") or "")
            else:
                continue
            if isinstance(sid, str) and sid in known:
                add(sid, detail or "cited by the plan")
    return out


def _known_ids(case_id: str, ds: Dataset) -> set[str]:
    """Record ids this case can legitimately cite."""
    req = ds.request(case_id)
    if not req:
        return set()
    as_of = req["as_of"]
    scopes = ds.scopes(case_id) + ds.peer_scopes()
    scope_ids = [s["scope_id"] for s in scopes]
    dels = ds.deliveries(scope_ids)
    known: set[str] = {case_id}
    known.update(scope_ids)
    for d in dels:
        known.add(d["delivery_id"])
        known.add(d["ad_id"])
        for r in ds.outcome_rows(d["delivery_id"], as_of):
            known.add(r["report_id"])
        sec = ds.secondary_rows(d["delivery_id"], as_of) if hasattr(
            ds, "secondary_rows") else []
        for r in sec:
            known.add(r["report_id"])
    return known


def sanitise_comparisons(case_id: str, comparisons: Any, trace: Any,
                         ds: Dataset | None = None) -> list[dict[str, Any]]:
    """Keep the content, drop a comparison_id that names no record.

    comparison_id is a citation, and a run that reasoned about an evidence
    conflict sometimes coined an id for it (`planning_deck_attribution_check`),
    which reads as a comparison that exists. The observation is usually worth
    keeping, so the id is set to null and the entry marked as the agent's own
    reading rather than a reported comparison; an entry already marked
    proposed keeps its null id, as the published answers write them.
    """
    if not isinstance(comparisons, list):
        return []
    ds = ds or dataset()
    real: set[str] = set()
    for call in (trace.tool_calls if hasattr(trace, "tool_calls") else []):
        res = getattr(call, "result", None)
        if res is None and isinstance(call, dict):
            res = call.get("result")
        if not isinstance(res, dict):
            continue
        for c in res.get("comparisons") or []:
            if isinstance(c, dict) and c.get("comparison_id"):
                real.add(c["comparison_id"])
    out = []
    for c in comparisons:
        if not isinstance(c, dict):
            continue
        c = dict(c)
        cid = c.get("comparison_id")
        status = str(c.get("status") or "").strip().lower()
        if isinstance(cid, str) and cid not in real:
            c["comparison_id"] = None
            if status not in ("proposed", "planned", "recommended"):
                c["status"] = c.get("status") or "agent_reading"
                c["basis"] = ("derived from the delivery-level records cited in "
                              "evidence_refs_json, not a reported comparison")
            if hasattr(trace, "notes"):
                trace.notes.append(
                    f"comparison_id '{cid}' matched no retrieved comparison; "
                    "set to null and marked as the agent's own reading")
        out.append(c)
    return out


# ------------------------------------------------- contract key normalisation

_CREATIVE_AD_KEYS = ("ad_variant_id", "ad_id", "ad", "variant_id")
_CREATIVE_CHANGE_KEYS = ("proposed_change", "recommendation", "change",
                         "suggestion", "proposal")
_CREATIVE_ELEMENT_KEYS = ("element", "component", "part", "creative_element")
_CREATIVE_REF_KEYS = ("reference", "evidence", "basis", "citation")


def normalise_creative(recs: Any) -> list[dict[str, Any]]:
    """Put creative_recommendations_json on the documented keys.

    output_json.md names ad_variant_id, element, proposed_change and
    reference, and uses "a `null` ad ID for a new idea with no base variant".
    The model wrote the same things under ad_id and recommendation, which is a
    rename of documented fields rather than an addition, and inconsistent with
    allocations_json in the same row. Renaming is mechanical and loses nothing.

    `element` is NOT invented where the model did not name one: that would be
    fabricating a claim about which part of the ad to change. The prompt now
    asks for it, so a re-run supplies it.
    """
    if not isinstance(recs, list):
        return []
    out: list[dict[str, Any]] = []
    for r in recs:
        if not isinstance(r, dict):
            continue
        rest = dict(r)
        rec: dict[str, Any] = {}
        for group, target in ((_CREATIVE_AD_KEYS, "ad_variant_id"),
                              (_CREATIVE_ELEMENT_KEYS, "element"),
                              (_CREATIVE_CHANGE_KEYS, "proposed_change"),
                              (_CREATIVE_REF_KEYS, "reference")):
            for k in group:
                if k in rest and rest[k] not in (None, ""):
                    rec[target] = rest.pop(k)
                    break
            for k in group:
                rest.pop(k, None)
        # An entry with no ad named is the documented "new idea" case.
        rec.setdefault("ad_variant_id", None)
        rec.update(rest)          # keep anything extra; additive is allowed
        out.append(rec)
    return out


_COMP_VARIED_KEYS = ("varied", "changed_element", "changed_elements",
                     "element_changed", "variable")
_COMP_STATUS = {
    "analyzed": "analyzed", "analysed": "analyzed", "completed": "analyzed",
    "complete": "analyzed", "reported": "analyzed", "observed": "analyzed",
    "agent_reading": "analyzed", "no_completed_comparisons": "analyzed",
    "proposed": "proposed", "planned": "proposed", "recommended": "proposed",
    "suggested": "proposed", "awaiting_approval": "proposed",
    "not_yet_approved": "proposed", "proposed_awaiting_approval": "proposed",
}


def normalise_comparisons(comps: Any) -> list[dict[str, Any]]:
    """Put comparisons_json on the documented keys and status vocabulary.

    output_json.md documents status, comparison_id, arms, varied, held_fixed,
    finding and decision_rule, with status reading `analyzed` or `proposed`.
    The run wrote `varied` as changed_element and invented several status
    words, this code's own "agent_reading" among them. Both are renames onto
    documented fields.

    Extra keys are left in place: output_json.md invites forecasts and test
    feasibility fields, so they are additive rather than wrong. What is fixed
    here is the documented keys being absent or misspelt.
    """
    if not isinstance(comps, list):
        return []
    out: list[dict[str, Any]] = []
    for c in comps:
        if not isinstance(c, dict):
            continue
        rest = dict(c)
        comp: dict[str, Any] = {}
        raw_status = str(rest.pop("status", "") or "").strip().lower()
        proposed_ish = any(
            k in rest for k in ("proposed_change", "decision_rule", "arms")
        ) and not rest.get("finding")
        comp["status"] = _COMP_STATUS.get(
            raw_status, "proposed" if proposed_ish and not raw_status
            else "analyzed")
        comp["comparison_id"] = rest.pop("comparison_id", None) or None
        for k in _COMP_VARIED_KEYS:
            if k in rest and rest[k] not in (None, ""):
                comp["varied"] = rest.pop(k)
                break
        for k in _COMP_VARIED_KEYS:
            rest.pop(k, None)
        for k in ("arms", "held_fixed", "finding", "decision_rule"):
            if k in rest:
                comp[k] = rest.pop(k)
        comp.update(rest)
        out.append(comp)
    return out
