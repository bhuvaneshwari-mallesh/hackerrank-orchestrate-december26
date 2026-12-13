"""OpenRouter/OpenAI function-calling schemas for the Option B agent loop.

case_id is bound by the harness, not supplied by the model: each run opens one
tool-calling conversation per case, so every tool here is a closure over that
case_id. This keeps the model from reaching into another case's evidence and
keeps "no branching on case_id" a property of the harness, not a prompt rule.

The model only ever sees these tools plus the brief/question text. It proposes
an allocation; propose_plan is the only tool that can accept or reject it, and
it always recomputes from the database -- the model's own arithmetic is never
trusted into output.csv.
"""
from __future__ import annotations

from typing import Any, Callable

from . import tools as T
from .data import Dataset
from .validator import validate_plan

# ---------------------------------------------------------------- schemas

TOOLS: list[dict[str, Any]] = [
    {
        "type": "function",
        "function": {
            "name": "get_brief",
            "description": (
                "Return this case's full request (question text, as_of cutoff, "
                "decision_deadline, budget_usd, objective, success_event, "
                "secondary_metric/operator/limit, and any outcome_value_usd / "
                "incentive_cost_usd columns) plus its campaign brief markdown. "
                "Call this first. Read the question text yourself: the "
                "objective column is a label, not a fixed formula -- some "
                "requests state per-ad contribution values, projection rules, "
                "indivisible-block constraints, or a pooled secondary check "
                "only in this prose."
            ),
            "parameters": {"type": "object", "properties": {}, "additionalProperties": False},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "list_candidates",
            "description": (
                "List every fundable ad x scope placement for this case: only "
                "scopes tied to this case_id with eligible = 1 (never a peer "
                "scope), each delivery's observed spend/impressions/clicks, and "
                "the binding allocatable_cap_usd (min of the scope cap and any "
                "ad-specific limit). Call this before proposing an allocation."
            ),
            "parameters": {"type": "object", "properties": {}, "additionalProperties": False},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_all_metrics",
            "description": (
                "Compute the primary and secondary metric for EVERY eligible "
                "ad x scope candidate of this case in a single call, as of the "
                "cutoff. Use this once, before ranking, instead of calling "
                "get_metrics per pair -- it returns the same figures for the "
                "whole candidate set. Pass unit_values/incentives only when the "
                "question states per-ad contribution terms that differ from the "
                "request's own columns (e.g. wording of the shape '$18 per "
                "qualifying unit for ad_A "
                "and $21 for ad_B'), keyed by ad_id. All arithmetic happens "
                "here -- do not compute cost per outcome or net value yourself."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "unit_values": {
                        "type": "object",
                        "description": (
                            "ad_id -> per-qualifying-outcome value in USD, only "
                            "for ads the question prices explicitly."
                        ),
                        "additionalProperties": {"type": "number"},
                    },
                    "incentives": {
                        "type": "object",
                        "description": (
                            "ad_id -> per-outcome incentive cost in USD, only "
                            "where the question states one."
                        ),
                        "additionalProperties": {"type": "number"},
                    },
                },
                "additionalProperties": False,
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_metrics",
            "description": (
                "Compute the primary and secondary metric for one ad in one "
                "scope, as of this case's cutoff: cost_per_outcome, net_value "
                "(if a unit value applies), the secondary rate, and whether it "
                "meets the client's limit. Pass unit_value_usd/incentive_usd "
                "only when the question states a per-ad contribution term that "
                "differs from the request's own outcome_value_usd/"
                "incentive_cost_usd columns (e.g. wording of the shape '$18 "
                "per qualifying unit for "
                "ad_A and $21 for ad_B'). All arithmetic happens here -- do "
                "not compute cost per outcome or net value yourself."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "ad_id": {"type": "string", "description": "e.g. 'ad_12'"},
                    "scope_id": {"type": "string", "description": "e.g. 'scope_110'"},
                    "unit_value_usd": {
                        "type": "number",
                        "description": (
                            "Per-qualifying-outcome value in USD, only when the "
                            "question states one for this specific ad."
                        ),
                    },
                    "incentive_usd": {
                        "type": "number",
                        "description": (
                            "Per-outcome incentive cost in USD, only when the "
                            "question states one for this specific ad."
                        ),
                    },
                },
                "required": ["ad_id", "scope_id"],
                "additionalProperties": False,
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_comparison",
            "description": (
                "Return completed A/B comparisons reachable from this case's "
                "eligible scopes (or one named comparison_id): each arm's "
                "deliveries with recomputed cost_per_outcome, secondary rate, "
                "and meets_limit, plus the recorded assignment_method, "
                "changed_element, and held_fixed text. Use this before "
                "crediting a specific creative element -- only when a "
                "comparison isolates that element, not when arms differ in "
                "several ways at once."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "comparison_id": {
                        "type": "string",
                        "description": "Optional. Omit to discover all comparisons reachable from this case.",
                    },
                },
                "additionalProperties": False,
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_video_segments",
            "description": (
                "Return timestamped segment engagement (playback retention, "
                "CTA clicks, window in mm:ss from the start of the linked "
                "original video) for one delivery's video. Use this to decide "
                "whether a late-opening scene should be tested earlier, and to "
                "cite the exact timestamp window in creative_recommendations_json."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "delivery_id": {"type": "string", "description": "e.g. 'delivery_01'"},
                },
                "required": ["delivery_id"],
                "additionalProperties": False,
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_creative",
            "description": (
                "Return one ad's copy, CTA, brand, ad_source (campaign/peer), "
                "and its media file's path/kind (image or video) and whether "
                "it exists on disk. Call this to read the actual copy, or "
                "before asking to view the image/video -- the harness attaches "
                "the media file to the next turn only after this call confirms "
                "it exists."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "ad_id": {"type": "string", "description": "e.g. 'ad_13'. Works for campaign or peer ads."},
                },
                "required": ["ad_id"],
                "additionalProperties": False,
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "describe_creative",
            "description": (
                "Look at what this ad's image or video actually shows, using "
                "the vision model, and get a concrete description of the "
                "subject, on-image text, framing and style (for a video, also "
                "what changes across it and when). Use it when the question "
                "turns on a creative element -- which image or scene or on-image "
                "wording to credit, or what to change in a next test -- and "
                "get_creative's ad_copy and cta are not enough to answer it. "
                "Cite what you saw. Skip it when the question is purely about "
                "the numbers; it costs an extra model call."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "ad_id": {"type": "string", "description": "e.g. 'ad_12'"},
                },
                "required": ["ad_id"],
                "additionalProperties": False,
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_peer_benchmarks",
            "description": (
                "Return peer (competitor) ads and deliveries for this case's "
                "campaign, for ideas and benchmarking only -- peer scopes carry "
                "no case_id and are never an allocation target. Use a peer "
                "result as a benchmark only when its goal, audience, and "
                "measurement window are comparable to this case."
            ),
            "parameters": {"type": "object", "properties": {}, "additionalProperties": False},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "propose_plan",
            "description": (
                "Submit a candidate allocation for server-side validation. "
                "Recomputes every number from the database -- eligibility, "
                "scope/ad-limit caps, budget, and the metrics for each funded "
                "placement -- and returns ok=false with specific violations "
                "instead of accepting an invalid plan. Call this to check a "
                "plan before finalizing; an empty allocations list is valid and "
                "leaves the whole budget unallocated. You get one retry after "
                "a rejection with the violations attached."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "allocations": {
                        "type": "array",
                        "description": "Use [] to fund nothing and leave the budget unallocated.",
                        "items": {
                            "type": "object",
                            "properties": {
                                "ad_variant_id": {"type": "string"},
                                "scope": {
                                    "type": "object",
                                    "properties": {"scope_id": {"type": "string"}},
                                    "required": ["scope_id"],
                                    "additionalProperties": False,
                                },
                                "allocation_usd": {"type": "number"},
                            },
                            "required": ["ad_variant_id", "scope", "allocation_usd"],
                            "additionalProperties": False,
                        },
                    },
                    "unit_values": {
                        "type": "object",
                        "description": (
                            "Optional map of ad_id -> per-outcome USD value, only "
                            "for cases where the question states per-ad "
                            "contribution terms (net_value cases without a "
                            "populated outcome_value_usd column)."
                        ),
                        "additionalProperties": {"type": "number"},
                    },
                },
                "required": ["allocations"],
                "additionalProperties": False,
            },
        },
    },
]

TOOL_NAMES = [t["function"]["name"] for t in TOOLS]


# ------------------------------------------------------------- dispatch

def build_toolset(case_id: str, ds: Dataset, client: Any = None,
                  media_cache_dir: Any = None) -> dict[str, Callable[..., dict[str, Any]]]:
    """Bind every tool to this one case_id. The model never supplies case_id;
    it cannot reach another case's evidence through these functions."""
    # Tracks whether this case's candidates have actually been evaluated.
    # A plan proposed before any metric was retrieved is a ranking made blind,
    # even when every allocation happens to be legal, so propose_plan sends it
    # back once. One-shot on purpose: the gate exists to prompt retrieval, not
    # to turn an otherwise legal plan into a funded-nothing fallback if the
    # model never complies.
    state = {"metrics_retrieved": False, "gate_fired": False}

    def _mark(result: dict[str, Any]) -> dict[str, Any]:
        state["metrics_retrieved"] = True
        return result

    def _propose(allocations, unit_values=None, **kw):
        check = validate_plan(case_id, allocations, ds=ds,
                              unit_values=unit_values).as_json()
        if (allocations and not state["metrics_retrieved"]
                and not state["gate_fired"]):
            state["gate_fired"] = True
            check["ok"] = False
            check["violations"] = [{
                "code": "metrics_not_retrieved",
                "message": (
                    "no metric has been retrieved for this case, so these "
                    "allocations were chosen without comparing the candidates. "
                    "Call get_all_metrics, compare every candidate on the "
                    "ranking rule this question states, then propose again. "
                    "The metrics for the placements you named are in "
                    "recomputed_metrics below, but they do not cover the "
                    "candidates you did not fund."),
                "ad_id": None, "scope_id": None,
            }] + check["violations"]
        return check

    return {
        "get_brief": lambda **kw: T.get_brief(case_id, ds=ds),
        "list_candidates": lambda **kw: T.list_candidates(case_id, ds=ds),
        "get_all_metrics": lambda unit_values=None, incentives=None, **kw: _mark(
            T.get_all_metrics(case_id, ds=ds, unit_values=unit_values,
                              incentives=incentives)
        ),
        "get_metrics": lambda ad_id, scope_id, unit_value_usd=None, incentive_usd=None, **kw: _mark(
            T.get_metrics(case_id, ad_id, scope_id, ds=ds,
                          unit_value_usd=unit_value_usd, incentive_usd=incentive_usd)
        ),
        "get_comparison": lambda comparison_id=None, **kw: (
            T.get_comparison(case_id, ds=ds, comparison_id=comparison_id)
        ),
        "get_video_segments": lambda delivery_id, **kw: (
            T.get_video_segments(case_id, delivery_id, ds=ds)
        ),
        "get_creative": lambda ad_id, **kw: T.get_creative(ad_id, ds=ds),
        "describe_creative": lambda ad_id, **kw: (
            T.describe_creative(ad_id, client, media_cache_dir, ds=ds,
                                case_id=case_id)
            if client is not None and media_cache_dir is not None else
            {"ad_id": ad_id, "error": "vision is not available in this run"}
        ),
        "get_peer_benchmarks": lambda **kw: T.get_peer_benchmarks(case_id, ds=ds),
        "propose_plan": _propose,
        # Ungated, and deliberately absent from TOOLS so the model cannot
        # reach it: the loop uses this to validate a final answer that skipped
        # propose_plan, and to build a fallback. The gate is there to make the
        # model retrieve evidence, not to block the loop's own safety checks.
        "_validate_plan": lambda allocations, unit_values=None, **kw: (
            validate_plan(case_id, allocations, ds=ds,
                          unit_values=unit_values).as_json()
        ),
    }
