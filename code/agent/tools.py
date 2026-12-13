"""The deterministic tool layer the agent is allowed to see.

Every number the model reads comes from here. The model never does arithmetic
and never writes a metric itself. No tool inspects the question text, and no
tool branches on a case_id or campaign_id."""
from __future__ import annotations

import math
from pathlib import Path
from typing import Any

from .config import DATASET_DIR
from .data import CONFIRMED, PENDING, UNAVAILABLE, Dataset, dataset


def _case(ds: Dataset, case_id: str) -> tuple[dict[str, Any], str]:
    req = ds.request(case_id)
    return req, req["as_of"]


# ---------------------------------------------------------------- get_brief

def get_brief(case_id: str, ds: Dataset | None = None) -> dict[str, Any]:
    ds = ds or dataset()
    req, _ = _case(ds, case_id)
    brief = ds.briefs.get(req["campaign_id"], {})
    return {
        "case_id": case_id,
        "campaign_id": req["campaign_id"],
        "question": req["question"],
        "as_of": req["as_of"],
        "decision_deadline": req["decision_deadline"],
        "budget_usd": req["budget_usd"],
        "objective": req["objective"],
        "success_event": req["success_event"],
        "outcome_value_usd": req["outcome_value_usd"],
        "incentive_cost_usd": req["incentive_cost_usd"],
        "secondary_metric": req["secondary_metric"],
        "secondary_operator": req["secondary_operator"],
        "secondary_limit_pct": req["secondary_limit_pct"],
        "brief_file": brief.get("brief_file"),
        "brief_markdown": brief.get("text"),
    }


# ----------------------------------------------------------- list_candidates

def list_candidates(case_id: str, ds: Dataset | None = None) -> dict[str, Any]:
    """Fundable ad x scope pairs. Only scopes tied to this case_id with
    eligible = 1; peer scopes (case_id NULL) are never allocation targets."""
    ds = ds or dataset()
    req, as_of = _case(ds, case_id)
    eligible = ds.scopes(case_id, eligible_only=True)
    all_scopes = ds.scopes(case_id, eligible_only=False)
    scope_ids = [s["scope_id"] for s in eligible]
    candidates = []
    for d in ds.deliveries(scope_ids):
        scope = next(s for s in eligible if s["scope_id"] == d["scope_id"])
        limit = ds.ad_limit(d["scope_id"], d["ad_id"], as_of)
        ad = ds.ad(d["ad_id"]) or {}
        candidates.append({
            "ad_id": d["ad_id"],
            "scope_id": d["scope_id"],
            "delivery_id": d["delivery_id"],
            "delivery_date": d["delivery_date"],
            "observed_spend_usd": d["spend_usd"],
            "impressions": d["impressions"],
            "clicks": d["clicks"],
            "interactions": d["interactions"],
            "video_starts": d["video_starts"],
            "ad_source": ad.get("ad_source"),
            "brand": ad.get("brand"),
            "scope_cap_usd": scope["max_spend_usd"],
            "ad_limit": None if not limit else {
                "limit_id": limit["limit_id"],
                "max_spend_usd": limit["max_spend_usd"],
                "remaining_capacity": limit["remaining_capacity"],
                "effective_on": limit["effective_on"],
                "reason": limit["reason"],
            },
            "allocatable_cap_usd": _cap(scope["max_spend_usd"], limit),
            # Said explicitly because reading the cap as per-ad let two ads in
            # one market each take the whole thing and overspend it.
            "scope_cap_is_shared_across_ads_in_this_scope": True,
        })
    return {
        "case_id": case_id,
        "as_of": as_of,
        "budget_usd": req["budget_usd"],
        "eligible_scopes": eligible,
        "excluded_scopes": [s for s in all_scopes if not s.get("eligible")],
        "candidates": candidates,
    }


def _cap(scope_cap: float | None, limit: dict[str, Any] | None) -> float | None:
    caps = [c for c in (scope_cap, (limit or {}).get("max_spend_usd")) if c is not None]
    return min(caps) if caps else None


# ------------------------------------------------------------- get_metrics

def get_metrics(
    case_id: str,
    ad_id: str,
    scope_id: str,
    ds: Dataset | None = None,
    unit_value_usd: float | None = None,
    incentive_usd: float | None = None,
) -> dict[str, Any]:
    """Primary and secondary for one ad x scope, computed from its deliveries.

    unit_value_usd / incentive_usd are supplied by the caller because some
    requests state per-ad contribution terms in the question rather than in the
    outcome_value_usd column. The arithmetic stays here; only the figure is
    passed in."""
    ds = ds or dataset()
    req, as_of = _case(ds, case_id)
    event = req["success_event"]
    metric = req["secondary_metric"]

    # Track provenance before merging, so the caller can see which source won
    # and the plan validator can catch a net_value case nobody priced.
    if unit_value_usd is not None:
        unit_value_source = "override"
    elif req["outcome_value_usd"] is not None:
        unit_value_usd = req["outcome_value_usd"]
        unit_value_source = "brief_column"
    else:
        unit_value_source = "none"
    if incentive_usd is None:
        incentive_usd = req["incentive_cost_usd"]

    warning = None
    if req["objective"] == "net_value" and unit_value_source == "none":
        warning = (
            "objective is net_value but no outcome_value_usd column and no "
            "unit_value_usd override are available for this ad/scope. Re-read "
            "the question for a per-ad contribution figure (e.g. '$22 per "
            "qualifying unit for ad_A') and pass it as unit_value_usd. "
            "propose_plan will reject a net_value allocation funded without one."
        )

    rows = [d for d in ds.deliveries([scope_id]) if d["ad_id"] == ad_id]
    if not rows:
        return {"case_id": case_id, "ad_id": ad_id, "scope_id": scope_id,
                "error": "no delivery for this ad in this scope"}

    out = []
    for d in rows:
        outcomes = ds.outcome_count(d["delivery_id"], event, as_of)
        sec, sec_row = ds.secondary_rate(d["delivery_id"], metric, as_of)
        spend = float(d["spend_usd"])
        cpo = (round(spend / outcomes.value, 2)
               if outcomes.status == CONFIRMED and outcomes.value else None)
        net = None
        if outcomes.status == CONFIRMED and outcomes.value is not None and unit_value_usd is not None:
            per = unit_value_usd - (incentive_usd or 0.0)
            net = round(outcomes.value * per - spend, 2)
        out.append({
            "delivery_id": d["delivery_id"],
            "delivery_date": d["delivery_date"],
            "spend_usd": spend,
            "qualifying_outcomes": outcomes.value,
            "outcome_status": outcomes.status,
            "outcome_source_id": outcomes.source_id,
            "funnel": [
                {"event": r["event"], "count": r["count"], "report_id": r["report_id"],
                 "reported_on": r["reported_on"], "settles_on": r["settles_on"],
                 "measurement_definition": r["measurement_definition"]}
                for r in ds.outcome_rows(d["delivery_id"], as_of)
            ],
            "cost_per_outcome_usd": cpo,
            "net_value_usd": net,
            "unit_value_used_usd": unit_value_usd,
            "unit_value_source": unit_value_source,
            "incentive_used_usd": incentive_usd,
            "secondary": {
                "name": metric,
                "value": sec.value,
                "unit": "percent",
                "status": sec.status,
                "operator": req["secondary_operator"],
                "limit": req["secondary_limit_pct"],
                "meets_limit": check_limit(sec.value, req["secondary_operator"],
                                           req["secondary_limit_pct"], sec.status),
                "numerator": (sec_row or {}).get("numerator"),
                "denominator": (sec_row or {}).get("denominator"),
                "window_days": (sec_row or {}).get("window_days"),
                "report_id": (sec_row or {}).get("report_id"),
                "settles_on": (sec_row or {}).get("settles_on"),
                # A complete measurement that a later placeholder row is
                # re-cutting: the figure stands, but say so in the rationale.
                "revision_pending": (sec_row or {}).get("revision_pending", False),
                "last_confirmed_value": (sec_row or {}).get("last_confirmed_value"),
                "last_confirmed_report_id": (sec_row or {}).get("last_confirmed_report_id"),
            },
        })
    pooled = pool_deliveries(out, unit_value_usd, incentive_usd,
                             req["secondary_operator"],
                             req["secondary_limit_pct"])
    result = {"case_id": case_id, "ad_id": ad_id, "scope_id": scope_id,
              "as_of": as_of, "success_event": event,
              "unit_value_source": unit_value_source,
              "deliveries": out, "pooled": pooled, "warning": warning}
    if len(out) > 1:
        result["note"] = (
            f"this ad ran in this scope across {len(out)} delivery records. "
            "Rank and report the pair on `pooled`, which totals them; a single "
            "delivery describes only part of the pair."
        )
    return result


def pool_deliveries(rows: list[dict[str, Any]], unit_value_usd: float | None,
                    incentive_usd: float | None, operator: str | None,
                    limit: float | None) -> dict[str, Any]:
    """One (ad, scope) pair's evidence, totalled across its deliveries.

    An ad can run in the same scope across more than one delivery record. The
    funding decision, the scope cap and the ad limit are all per (ad, scope),
    and decision_metrics_json is keyed that way too, so a pair cannot be
    represented by one of its deliveries: reading only the first understates or
    overstates the pair, and which delivery happens to be first is arbitrary.

    The pooled rate is the aggregate -- total spend over total outcomes, and
    total flagged over total reviewed -- never the mean of per-delivery rates,
    which would weight a small delivery equally with a large one.

    No sample case has a duplicated pair, so the published answers do not
    settle this; the treatment follows from the output's own shape. Ten of the
    500 scored cases are affected.
    """
    conf = [r for r in rows if r["outcome_status"] == CONFIRMED
            and r["qualifying_outcomes"] is not None]
    spend_all = round(sum(float(r["spend_usd"]) for r in rows), 2)
    if not conf:
        outcomes, status = None, (rows[0]["outcome_status"] if rows
                                  else "unavailable")
    else:
        outcomes = sum(float(r["qualifying_outcomes"]) for r in conf)
        status = CONFIRMED if len(conf) == len(rows) else "partial_window"
    # Spend is pooled over the deliveries whose outcomes are counted, so the
    # rate's numerator and denominator cover the same deliveries.
    spend = round(sum(float(r["spend_usd"]) for r in conf), 2) if conf else spend_all
    cpo = (round(spend / outcomes, 2)
           if outcomes else None)
    net = None
    if outcomes is not None and unit_value_usd is not None:
        net = round(outcomes * (unit_value_usd - (incentive_usd or 0.0))
                    - spend, 2)
    sec_rows = [r["secondary"] for r in rows]
    usable = [x for x in sec_rows if x["status"] == CONFIRMED
              and x.get("numerator") is not None
              and x.get("denominator")]
    if usable and len(usable) == len(sec_rows):
        num = sum(float(x["numerator"]) for x in usable)
        den = sum(float(x["denominator"]) for x in usable)
        rate = round(num / den * 100, 2) if den else None
        sec_status = CONFIRMED
    else:
        num = den = rate = None
        sec_status = (sec_rows[0]["status"] if sec_rows else "unavailable")
    return {
        "delivery_ids": [r["delivery_id"] for r in rows],
        "delivery_count": len(rows),
        "spend_usd": spend,
        "spend_usd_all_deliveries": spend_all,
        "qualifying_outcomes": outcomes,
        "outcome_status": status,
        "outcome_source_ids": [r["outcome_source_id"] for r in rows
                               if r.get("outcome_source_id")],
        "cost_per_outcome_usd": cpo,
        "net_value_usd": net,
        "unit_value_used_usd": unit_value_usd,
        "incentive_used_usd": incentive_usd,
        "secondary": {
            "name": sec_rows[0]["name"] if sec_rows else None,
            "value": rate, "unit": "percent", "status": sec_status,
            "operator": operator, "limit": limit,
            "meets_limit": check_limit(rate, operator, limit, sec_status),
            "numerator": num, "denominator": den,
            # The funding gate stays per delivery: a pair whose pooled rate
            # passes can still contain a measured delivery that failed, and
            # the pooled mean would hide it. Pooling is how the pair is
            # REPORTED; this flag is what disqualifies it.
            "any_delivery_fails_limit": any(
                x["meets_limit"] is False for x in sec_rows),
            "report_ids": [x.get("report_id") for x in sec_rows
                           if x.get("report_id")],
        },
    }


def check_limit(value: float | None, operator: str | None,
                limit: float | None, status: str = CONFIRMED) -> bool | None:
    """None when the evidence cannot establish a pass or a fail."""
    if value is None or limit is None or not operator or status != CONFIRMED:
        return None
    if operator == "<=":
        return value <= limit
    if operator == ">=":
        return value >= limit
    if operator == "<":
        return value < limit
    if operator == ">":
        return value > limit
    return None


def pooled_secondary(pairs: list[tuple[float, float]], operator: str,
                     limit: float) -> dict[str, Any]:
    """Combined rate over several cohorts, for requests that apply the limit to
    the rollout rather than to each placement."""
    num = sum(p[0] for p in pairs)
    den = sum(p[1] for p in pairs)
    value = round(num / den * 100, 2) if den else None
    return {"numerator": num, "denominator": den, "value": value,
            "operator": operator, "limit": limit,
            "meets_limit": check_limit(value, operator, limit,
                                       CONFIRMED if den else UNAVAILABLE)}


def project_outcomes(quoted_budget_usd: float, historical_spend_usd: float,
                     historical_outcomes: float) -> int | None:
    """floor(quoted / historical_spend * historical_outcomes), the projection
    several requests spell out. Floor to a whole outcome."""
    if not historical_spend_usd:
        return None
    return int(math.floor(quoted_budget_usd / historical_spend_usd * historical_outcomes))


# ---------------------------------------------------------- get_comparison

def get_comparison(case_id: str, ds: Dataset | None = None,
                   comparison_id: str | None = None) -> dict[str, Any]:
    ds = ds or dataset()
    req, as_of = _case(ds, case_id)
    scope_ids = [s["scope_id"] for s in ds.scopes(case_id)]
    delivery_ids = [d["delivery_id"] for d in ds.deliveries(scope_ids)]
    rows = (ds.comparison_rows(comparison_id, as_of) if comparison_id
            else ds.ab_rows(delivery_ids, as_of))
    comparisons: dict[str, dict[str, Any]] = {}
    for r in rows:
        comp = comparisons.setdefault(r["comparison_id"], {
            "comparison_id": r["comparison_id"], "reported_on": r["reported_on"], "arms": {}})
        arm = comp["arms"].setdefault(r["arm_id"], {
            "arm_id": r["arm_id"], "deliveries": [],
            "assignment_method": r["assignment_method"],
            "changed_element": r["changed_element"], "held_fixed": r["held_fixed"]})
        d = ds.delivery(r["delivery_id"]) or {}
        outcomes = ds.outcome_count(r["delivery_id"], req["success_event"], as_of)
        sec, sec_row = ds.secondary_rate(r["delivery_id"], req["secondary_metric"], as_of)
        arm["deliveries"].append({
            "delivery_id": r["delivery_id"], "ad_id": d.get("ad_id"),
            "scope_id": d.get("scope_id"), "spend_usd": d.get("spend_usd"),
            "qualifying_outcomes": outcomes.value, "outcome_status": outcomes.status,
            "cost_per_outcome_usd": (round(d["spend_usd"] / outcomes.value, 2)
                                     if outcomes.status == CONFIRMED and outcomes.value else None),
            "secondary_value": sec.value, "secondary_status": sec.status,
            "secondary_numerator": (sec_row or {}).get("numerator"),
            "secondary_denominator": (sec_row or {}).get("denominator"),
            "meets_limit": check_limit(sec.value, req["secondary_operator"],
                                       req["secondary_limit_pct"], sec.status),
        })
    for comp in comparisons.values():
        comp["arms"] = list(comp["arms"].values())
    return {"case_id": case_id, "as_of": as_of,
            "comparisons": list(comparisons.values())}


# ------------------------------------------------------ get_video_segments

def get_video_segments(case_id: str, delivery_id: str,
                       ds: Dataset | None = None) -> dict[str, Any]:
    ds = ds or dataset()
    _, as_of = _case(ds, case_id)
    d = ds.delivery(delivery_id) or {}
    ad = ds.ad(d.get("ad_id", "")) or {}
    segs = []
    for s in ds.video_segments(delivery_id, as_of):
        start, end = s["segment_start_ms"], s["segment_end_ms"]
        held = s["playbacks_at_end"] / s["playbacks_at_start"] if s["playbacks_at_start"] else None
        segs.append({
            "segment_report_id": s["segment_report_id"],
            "segment_start_ms": start, "segment_end_ms": end,
            "window": f"{_ts(start)}-{_ts(end)}",
            "playbacks_at_start": s["playbacks_at_start"],
            "playbacks_at_end": s["playbacks_at_end"],
            "retention": None if held is None else round(held * 100, 2),
            "cta_clicks": s["cta_clicks"], "reported_on": s["reported_on"],
        })
    return {"case_id": case_id, "delivery_id": delivery_id, "ad_id": d.get("ad_id"),
            "media_path": ad.get("media_path"), "segments": segs}


def _ts(ms: int) -> str:
    total = ms // 1000
    return f"{total // 60:02d}:{total % 60:02d}"


# --------------------------------------------------------------- get_creative

def get_creative(ad_id: str, ds: Dataset | None = None) -> dict[str, Any]:
    ds = ds or dataset()
    ad = ds.ad(ad_id)
    if not ad:
        return {"ad_id": ad_id, "error": "unknown ad_id"}
    media = ad.get("media_path") or ""
    path = DATASET_DIR / media if media else None
    return {
        "ad_id": ad_id, "campaign_id": ad["campaign_id"], "brand": ad["brand"],
        "ad_source": ad["ad_source"], "ad_copy": ad["ad_copy"], "cta": ad["cta"],
        "media_path": media,
        "media_kind": _kind(media),
        "media_exists": bool(path and path.exists()),
        "media_abspath": str(path) if path and path.exists() else None,
    }


def _kind(media: str) -> str | None:
    ext = Path(media).suffix.lower()
    if ext in {".jpg", ".jpeg", ".png", ".webp"}:
        return "image"
    if ext in {".mp4", ".mov", ".webm"}:
        return "video"
    return None


def get_peer_benchmarks(case_id: str, ds: Dataset | None = None) -> dict[str, Any]:
    """Peer creatives and peer deliveries, for ideas and benchmarking only."""
    ds = ds or dataset()
    req, as_of = _case(ds, case_id)
    peers = ds.campaign_ads(req["campaign_id"], ad_source="peer")
    peer_scope_ids = [s["scope_id"] for s in ds.peer_scopes()]
    rows = [d for d in ds.deliveries(peer_scope_ids)
            if d["ad_id"] in {p["ad_id"] for p in peers}]
    return {"case_id": case_id, "fundable": False,
            "note": "peer scopes carry no case_id and are never allocation targets",
            "peer_ads": peers,
            "peer_deliveries": [{
                "delivery_id": d["delivery_id"], "ad_id": d["ad_id"],
                "scope_id": d["scope_id"], "spend_usd": d["spend_usd"],
                "impressions": d["impressions"], "clicks": d["clicks"],
                "qualifying_outcomes": ds.outcome_count(
                    d["delivery_id"], req["success_event"], as_of).value,
            } for d in rows]}


def get_all_metrics(
    case_id: str,
    ds: Dataset | None = None,
    unit_values: dict[str, float] | None = None,
    incentives: dict[str, float] | None = None,
) -> dict[str, Any]:
    """Metrics for every eligible ad x scope candidate of this case, in one call.

    Ranking needs the whole candidate set, and the set is small by design, so
    fetching it per pair costs a model round trip each time and resends the
    growing conversation with it. unit_values / incentives map ad_id -> figure
    for the requests that state contribution terms per ad in the question.
    """
    ds = ds or dataset()
    cands = list_candidates(case_id, ds=ds)
    unit_values = unit_values or {}
    incentives = incentives or {}
    seen: set[tuple[str, str]] = set()
    out: list[dict[str, Any]] = []
    for c in cands.get("candidates") or []:
        ad_id, scope_id = c.get("ad_id"), c.get("scope_id")
        if not ad_id or not scope_id or (ad_id, scope_id) in seen:
            continue
        seen.add((ad_id, scope_id))
        out.append(get_metrics(
            case_id, ad_id, scope_id, ds=ds,
            unit_value_usd=unit_values.get(ad_id),
            incentive_usd=incentives.get(ad_id),
        ))
    return {
        "case_id": case_id,
        "as_of": cands.get("as_of"),
        "budget_usd": cands.get("budget_usd"),
        "candidate_count": len(out),
        "metrics": out,
    }


def describe_creative(
    ad_id: str,
    client: Any,
    cache_dir: Any,
    ds: Dataset | None = None,
    case_id: str | None = None,
) -> dict[str, Any]:
    """What the ad's image or video actually shows, via the vision model.

    get_creative gives the copy, the CTA and the file path; this reads the file
    itself. Kept as a separate call so a case that never needs the pixels never
    pays for them, and so the description can be cached per media file.
    """
    from pathlib import Path as _Path
    from .vision import describe_media

    info = get_creative(ad_id, ds=ds)
    if info.get("error"):
        return {"ad_id": ad_id, "error": info["error"]}
    if not info.get("media_exists"):
        return {"ad_id": ad_id, "media_path": info.get("media_path"),
                "error": "no media file on disk for this ad; use its ad_copy "
                         "and cta instead and say the creative was unavailable"}
    out = describe_media(
        info["media_abspath"], info["media_kind"] or "", client,
        _Path(cache_dir), case_id=case_id,
    )
    out.update({"ad_id": ad_id, "ad_copy": info.get("ad_copy"),
                "cta": info.get("cta"), "ad_source": info.get("ad_source")})
    return out
