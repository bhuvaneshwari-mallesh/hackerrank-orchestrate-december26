"""The judged half of the evaluator.

The deterministic checks in checks.py settle everything arithmetic: whether a
figure matches the records, whether a limit was respected, whether the budget
reconciles. What they cannot settle is stated in prose, and the problem
statement asks for exactly those things:

  - does the rationale actually follow from the evidence,
  - do the creative claims follow from what was observed,
  - does a proposed test answer the client's question, and address cost and
    timing where the question specifies them,
  - and which ranking rule the question states, since `objective` is a label
    and the operative rule varies case by case.

The judge is given the recomputed figures rather than the agent's own, so it
cannot be talked into accepting a number that the data contradicts. It never
decides legality; a deterministic fail stands whatever the judge says.
"""
from __future__ import annotations

import json
from typing import Any

JUDGE_SYSTEM = """\
You are auditing one decision made by a media-buying agent, for a report a \
human will read. You are given the client's request, the figures recomputed \
independently from the source records, and what the agent produced.

Judge only what the figures cannot settle: whether the reasoning follows from \
the evidence, whether the claims are supported, and whether the plan answers \
the question that was actually asked. Arithmetic and limit checks have already \
been done; do not re-derive them, and do not overturn them.

Three axes, each "pass", "warn", "fail" or "finding_rejected":

- evidence: did the agent use the right records for this case, at or before \
the cutoff, and cite them? Judge coverage and relevance, not arithmetic.
- reasoning: do the stated conclusions follow from the recomputed figures? Does \
the ranking the agent applied match the rule THIS question states -- which may \
be outright value, value per dollar, a projection, or something else written \
into the question's own words? If the question states a formula or a \
constraint, was it applied? If a test is proposed, does it answer the client's \
question, and does it address cost and timing where the question asks for them?
- decision: does the funded plan follow the client's objective as the question \
defines it? Where the question gives a reason to hold money back or commits \
the budget elsewhere, does the plan respect that?

Rules:
- Quote the words from the question or the figures that drive your verdict.
- "fail" means the output contradicts the evidence or ignores something the \
question requires. "warn" means defensible but questionable. "pass" means \
sound on that axis.
- "finding_rejected" is for one case only: the agent is SOUND on this axis AND \
a deterministic finding listed below is itself wrong. Use it when you would \
otherwise have to write a rebuttal of a finding into a "fail". It says the \
agent was right and the check was not, so never use it to describe a fault of \
the agent's -- that is "fail" or "warn". Say in "why" which finding is wrong \
and why. This does not re-derive arithmetic: it reports that a check drew the \
wrong conclusion from figures you were given.
- Judge what is there. Do not invent a requirement the question does not state, \
and do not penalise an answer for omitting something nobody asked for.
- If the agent reached a sound decision by a different route than you would, \
that is a pass.

Reply with JSON only, no prose outside it:
{"evidence": {"verdict": "...", "why": "..."},
 "reasoning": {"verdict": "...", "why": "..."},
 "decision": {"verdict": "...", "why": "..."},
 "summary": "one sentence a reviewer can read on its own"}
Keep each "why" under 60 words and specific."""


def build_judge_message(case_id: str, request: dict[str, Any],
                        row: dict[str, Any], truth: dict[Any, dict[str, Any]],
                        findings: list[Any]) -> str:
    """Compact, complete, and anchored on the recomputed figures."""
    cands = []
    for (ad_id, scope_id), t in sorted(truth.items()):
        cands.append({
            "ad": ad_id, "scope": scope_id,
            "eligible": t["eligible"],
            "observed_spend_usd": t["spend"],
            "qualifying_outcomes": t["count"],
            "outcome_status": t["outcome_status"],
            "secondary_rate_pct": t["rate"],
            "secondary_status": t["secondary_status"],
            "meets_limit": t["meets_limit"],
            "scope_cap_usd": t["scope_cap"],
            # Without this the judge cannot tell a deliberate hold-back from
            # an under-commitment: several questions ask "can we commit the
            # last $N today?", and the answer is no when the only proven
            # option is capped below N. A scope cap alone is not enough --
            # it is often null while the ad limit binds.
            "ad_limit_cap_usd": t.get("ad_limit_cap"),
            "allocatable_cap_usd": t.get("allocatable_cap"),
        })
    deterministic = [
        {"axis": f.axis, "severity": f.severity, "code": f.code,
         "detail": f.message}
        for f in findings if f.severity in ("fail", "warn")
    ]
    payload = {
        "case_id": case_id,
        "question": request.get("question"),
        "as_of": request.get("as_of"),
        "decision_deadline": request.get("decision_deadline"),
        "objective_label": request.get("objective"),
        "budget_usd": request.get("budget_usd"),
        "success_event": request.get("success_event"),
        "secondary": {
            "metric": request.get("secondary_metric"),
            "operator": request.get("secondary_operator"),
            "limit_pct": request.get("secondary_limit_pct"),
        },
        "request_columns": {
            "outcome_value_usd": request.get("outcome_value_usd") or None,
            "incentive_cost_usd": request.get("incentive_cost_usd") or None,
        },
        "candidates_recomputed_from_source": cands,
        "agent_output": {
            "allocations": _j(row.get("allocations_json")),
            "unallocated_budget_usd": row.get("unallocated_budget_usd"),
            "decision_metrics": _j(row.get("decision_metrics_json")),
            "creative_recommendations": _j(row.get("creative_recommendations_json")),
            "comparisons": _j(row.get("comparisons_json")),
            "evidence_refs": _j(row.get("evidence_refs_json")),
            "rationale": row.get("rationale"),
        },
        "deterministic_findings": deterministic,
    }
    return (
        "Audit this case. A candidate cannot be funded above its "
        "allocatable_cap_usd, so a plan that leaves budget unallocated may be "
        "the only lawful one; judge what the question asks against the caps "
        "and the evidence, not against the budget total. The figures under "
        "`candidates_recomputed_from_source` were recomputed from the source "
        "records and are authoritative; the agent's own numbers appear only "
        "under `agent_output`. The objective_label is a label -- the operative "
        "rule is in the question's words.\n\n"
        + json.dumps(payload, ensure_ascii=False, default=str)
    )


def _j(val: Any) -> Any:
    if isinstance(val, (list, dict)) or val is None:
        return val
    try:
        return json.loads(val)
    except (TypeError, json.JSONDecodeError):
        return val


# "finding_rejected" means the agent is sound on this axis and a deterministic
# finding is wrong. It exists because the judge previously had nowhere to say
# that: pass/warn/fail left it only "fail" for disagreement, so a judgement
# AGREEING with the agent was recorded as the agent failing, and two cases
# were reported as failures when the judge's own words called them correct.
VALID = {"pass", "warn", "fail", "finding_rejected"}
AGENT_SOUND = {"pass", "finding_rejected"}


def parse_judgement(raw: str) -> dict[str, Any] | None:
    """Accept bare JSON, fenced JSON, or JSON embedded in prose."""
    if not raw:
        return None
    text = raw.strip()
    if text.startswith("```"):
        parts = text.split("```")
        text = parts[1] if len(parts) > 1 else text[3:]
        text = text.removeprefix("json").strip()
    obj = None
    try:
        obj = json.loads(text)
    except json.JSONDecodeError:
        a, b = text.find("{"), text.rfind("}")
        if a != -1 and b > a:
            try:
                obj = json.loads(text[a:b + 1])
            except json.JSONDecodeError:
                return None
    if not isinstance(obj, dict):
        return None
    out: dict[str, Any] = {"summary": str(obj.get("summary") or "").strip()}
    for axis in ("evidence", "reasoning", "decision"):
        node = obj.get(axis)
        if isinstance(node, str):
            node = {"verdict": node, "why": ""}
        if not isinstance(node, dict):
            return None
        verdict = str(node.get("verdict") or "").strip().lower()
        if verdict not in VALID:
            return None
        out[axis] = {"verdict": verdict,
                     "why": str(node.get("why") or "").strip()}
    return out


def judge_case(case_id: str, request: dict[str, Any], row: dict[str, Any],
               truth: dict[Any, dict[str, Any]], findings: list[Any],
               client: Any, max_attempts: int = 2,
               model: str | None = None) -> dict[str, Any]:
    """Returns the parsed judgement, or an 'unavailable' marker.

    A judge that cannot be reached must never silently become a pass: the
    report says the case was not judged.
    """
    msg = build_judge_message(case_id, request, row, truth, findings)
    last = ""
    # Both pinned models reason before answering, and the reasoning is charged
    # against max_tokens: too low a ceiling and the whole budget goes to
    # thinking, the content comes back empty and finish_reason is "length".
    # Reasoning on these payloads settles around 4,000 tokens, so the first
    # attempt clears that and a retry gives a harder case more room.
    ceilings = [5000, 8000]
    for attempt in range(1, max_attempts + 1):
        try:
            body = client.chat(
                [{"role": "system", "content": JUDGE_SYSTEM},
                 {"role": "user", "content": msg}],
                # This model reasons before answering and the reasoning is
                # charged against the same budget: at 1400 it spent the lot
                # thinking and returned no content, so every case retried and
                # then gave up. The ceiling has to clear the reasoning with
                # room for the verdict.
                purpose="judge", case_id=case_id, model=model,
                max_tokens=ceilings[min(attempt - 1, len(ceilings) - 1)],
            )
        except Exception as exc:                       # noqa: BLE001
            last = f"{type(exc).__name__}: {exc}"
            break
        raw = ((body.get("choices") or [{}])[0].get("message") or {}).get(
            "content") or ""
        parsed = parse_judgement(raw)
        if parsed:
            return parsed
        last = "unparseable judgement"
        msg = (msg + "\n\nYour previous reply was not valid JSON. Reply with "
                     "the JSON object only.") if attempt < max_attempts else msg
    return {"unavailable": last or "no judgement",
            "summary": f"not judged ({last})"}
