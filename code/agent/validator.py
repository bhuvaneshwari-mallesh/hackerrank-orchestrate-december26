"""propose_plan's server-side validator.

The model submits allocations; this recomputes every number from the database
and returns violations instead of accepting them. A plan is only accepted once
it is clean, so budget, cap and eligibility breaches cannot reach output.csv."""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .data import Dataset, dataset
from .tools import _cap, check_limit, get_metrics

CENTS = 0.01


@dataclass
class Violation:
    code: str
    message: str
    ad_id: str | None = None
    scope_id: str | None = None


@dataclass
class PlanCheck:
    ok: bool
    allocations: list[dict[str, Any]]
    allocated_usd: float
    unallocated_budget_usd: float
    budget_usd: float
    violations: list[Violation] = field(default_factory=list)
    recomputed_metrics: list[dict[str, Any]] = field(default_factory=list)
    advisories: list[dict[str, Any]] = field(default_factory=list)

    def as_json(self) -> dict[str, Any]:
        return {
            "ok": self.ok,
            "allocations": self.allocations,
            "allocated_usd": self.allocated_usd,
            "unallocated_budget_usd": self.unallocated_budget_usd,
            "budget_usd": self.budget_usd,
            "violations": [v.__dict__ for v in self.violations],
            "recomputed_metrics": self.recomputed_metrics,
            "advisories": self.advisories,
        }


def validate_plan(case_id: str, allocations: list[dict[str, Any]],
                  ds: Dataset | None = None,
                  unit_values: dict[str, float] | None = None) -> PlanCheck:
    ds = ds or dataset()
    req = ds.request(case_id)
    as_of, budget = req["as_of"], float(req["budget_usd"] or 0.0)
    eligible = {s["scope_id"]: s for s in ds.scopes(case_id, eligible_only=True)}
    violations: list[Violation] = []
    per_scope: dict[str, float] = {}
    scope_caps: dict[str, float | None] = {}
    advisories: list[dict[str, Any]] = []
    normalised: list[dict[str, Any]] = []
    metrics: list[dict[str, Any]] = []

    seen: set[tuple[str, str]] = set()
    for raw in allocations or []:
        ad_id = raw.get("ad_variant_id") or raw.get("ad_id")
        scope_id = (raw.get("scope") or {}).get("scope_id") or raw.get("scope_id")
        amount = raw.get("allocation_usd")
        if not ad_id or not scope_id:
            violations.append(Violation("malformed_allocation",
                                        f"allocation needs ad_variant_id and scope_id: {raw!r}"))
            continue
        try:
            amount = float(amount)
        except (TypeError, ValueError):
            violations.append(Violation("malformed_amount",
                                        f"allocation_usd must be numeric, got {amount!r}",
                                        ad_id, scope_id))
            continue

        if (ad_id, scope_id) in seen:
            violations.append(Violation("duplicate_placement",
                                        "the same ad x scope appears twice", ad_id, scope_id))
        seen.add((ad_id, scope_id))

        if amount <= 0:
            violations.append(Violation("non_positive_amount",
                                        "fund a placement with a positive amount or omit it",
                                        ad_id, scope_id))

        scope = eligible.get(scope_id)
        if scope is None:
            all_scope = ds.scope(scope_id)
            if all_scope is None:
                code, msg = "unknown_scope", "scope_id does not exist"
            elif all_scope.get("case_id") is None:
                code, msg = "peer_scope", "peer scope (case_id NULL) is never fundable"
            elif all_scope.get("case_id") != case_id:
                code, msg = "foreign_scope", f"scope belongs to {all_scope['case_id']}"
            else:
                code, msg = "ineligible_scope", "scope is marked eligible = 0"
            violations.append(Violation(code, msg, ad_id, scope_id))
            continue

        if ds.ad(ad_id) is None:
            violations.append(Violation("unknown_ad", "ad_id does not exist", ad_id, scope_id))
            continue

        delivered = [d for d in ds.deliveries([scope_id]) if d["ad_id"] == ad_id]
        if not delivered:
            violations.append(Violation("no_delivery_evidence",
                                        "no delivery record for this ad in this scope",
                                        ad_id, scope_id))

        limit = ds.ad_limit(scope_id, ad_id, as_of)
        cap = _cap(scope["max_spend_usd"], limit)
        per_scope[scope_id] = per_scope.get(scope_id, 0.0) + amount
        scope_caps[scope_id] = scope["max_spend_usd"]
        if cap is not None and amount > cap + CENTS:
            which = []
            if scope["max_spend_usd"] is not None:
                which.append(f"scope cap ${scope['max_spend_usd']:.2f}")
            if limit and limit["max_spend_usd"] is not None:
                which.append(f"{limit['limit_id']} cap ${limit['max_spend_usd']:.2f}")
            violations.append(Violation("over_cap",
                                        f"${amount:.2f} exceeds {' and '.join(which)}",
                                        ad_id, scope_id))

        m = get_metrics(case_id, ad_id, scope_id, ds=ds,
                        unit_value_usd=(unit_values or {}).get(ad_id))
        metrics.append(m)
        deliveries_m = m.get("deliveries") or []

        # Secondary limit is a hard client constraint (problem_statement.md:
        # "respect ... the secondary metric limit"). A placement is fundable
        # only if at least one confirmed delivery passes it, and none of its
        # confirmed deliveries fail it. Funding on pending/unavailable
        # evidence alone is "unsupported spending" and must stay unallocated.
        confirmed = [d["secondary"] for d in deliveries_m if d["secondary"]["status"] == "confirmed"]
        if any(s["meets_limit"] is False for s in confirmed):
            violations.append(Violation("secondary_limit_fails",
                                        "a confirmed delivery for this ad/scope fails "
                                        "the client's secondary limit", ad_id, scope_id))
        elif not any(s["meets_limit"] is True for s in confirmed):
            violations.append(Violation("secondary_limit_unconfirmed",
                                        "no confirmed delivery for this ad/scope passes "
                                        "the secondary limit yet; leave it unallocated "
                                        "until the result settles", ad_id, scope_id))

        # net_value needs a priced outcome. A missing column AND a missing
        # override is exactly the "always/never override" failure mode: catch
        # it here instead of trusting the model noticed get_metrics' warning.
        if req["objective"] == "net_value" and any(
            d["unit_value_source"] == "none" for d in deliveries_m
        ):
            violations.append(Violation("missing_unit_value_for_net_value",
                                        "objective is net_value but no outcome_value_usd "
                                        "column and no unit_value_usd override resolved "
                                        "for this ad; re-read the question for a per-ad "
                                        "contribution figure and pass it in unit_values",
                                        ad_id, scope_id))

        normalised.append({"ad_variant_id": ad_id, "scope": {"scope_id": scope_id},
                           "allocation_usd": amount})

    # A scope's max_spend_usd is the room in that approved market in total,
    # shared by every ad funded there -- not an allowance each ad gets. The
    # published answers settle it: case_16 funds ad_69 at $30 and ad_70 at $45
    # in scope_93, summing to exactly its $75 cap, and no sample row exceeds a
    # scope's figure. Per-ad ceilings live in ad_limits.sqlite, which the
    # problem statement describes separately. Checking each allocation on its
    # own let two ads in one market each take the whole cap and overspend it.
    for scope_id, spent in sorted(per_scope.items()):
        cap = scope_caps.get(scope_id)
        if cap is not None and spent > cap + CENTS:
            violations.append(Violation(
                "over_scope_cap",
                f"allocations in this scope total ${spent:.2f} against a "
                f"${cap:.2f} cap for the market; the cap is the total for the "
                "scope, shared by every ad funded in it",
                None, scope_id))

    # Funding below the room available is legal -- some questions require
    # holding money back -- so it is reported, never a violation. The room is
    # per scope, so it is judged once the whole plan is known.
    for scope_id, spent in sorted(per_scope.items()):
        cap = scope_caps.get(scope_id)
        if cap is not None and spent < cap - CENTS:
            advisories.append({
                "code": "scope_under_cap",
                "scope_id": scope_id,
                "allocated_usd": round(spent, 2),
                "scope_cap_usd": cap,
                "message": (
                    f"funded ${spent:.2f} of the ${cap:.2f} available in this "
                    "market; raise it unless the question gives a reason to "
                    "hold money back, an ad limit caps the ads you are funding "
                    "there, or the budget is spent (do not mistake a past "
                    "delivery's observed_spend_usd for the size of this "
                    "allocation)"),
            })

    allocated = round(sum(a["allocation_usd"] for a in normalised), 2)
    if allocated > budget + CENTS:
        violations.append(Violation("over_budget",
                                    f"allocations total ${allocated:.2f} against a ${budget:.2f} budget"))

    return PlanCheck(
        ok=not violations,
        allocations=normalised,
        allocated_usd=allocated,
        unallocated_budget_usd=round(budget - allocated, 2),
        budget_usd=budget,
        violations=violations,
        recomputed_metrics=metrics,
        advisories=advisories,
    )


def allocatable_cap(case_id: str, ad_id: str, scope_id: str,
                    remaining_budget: float, ds: Dataset | None = None) -> float | None:
    """min(scope cap, ad limit cap, remaining budget) -- the sizing rule the
    worked samples follow."""
    ds = ds or dataset()
    req = ds.request(case_id)
    scope = ds.scope(scope_id) or {}
    limit = ds.ad_limit(scope_id, ad_id, req["as_of"])
    cap = _cap(scope.get("max_spend_usd"), limit)
    caps = [c for c in (cap, remaining_budget) if c is not None]
    return min(caps) if caps else None
