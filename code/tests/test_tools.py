"""Reproduce the published worked plans with the deterministic layer alone.

No model is involved: every figure here comes from SQLite + arithmetic. The
worked samples in dataset/sample_output.csv are the fixtures."""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from agent.config import DATASET_DIR                     # noqa: E402
from agent.data import dataset                           # noqa: E402
from agent.tools import get_brief, get_metrics, list_candidates, project_outcomes  # noqa: E402
from agent.validator import allocatable_cap, validate_plan  # noqa: E402

CASES = ["case_01", "case_12", "case_27", "case_03"]

PRIMARY_FIELD = {
    "cost_per_outcome": "cost_per_outcome_usd",
    "net_value": "net_value_usd",
    "max_confirmed_outcomes": "qualifying_outcomes",
}


@pytest.fixture(scope="module")
def ds():
    return dataset()


@pytest.fixture(scope="module")
def worked():
    with (DATASET_DIR / "sample_output.csv").open(encoding="utf-8") as fh:
        return {r["case_id"]: r for r in csv.DictReader(fh)}


def _computed(ds, case_id, ad_id, scope_id):
    m = get_metrics(case_id, ad_id, scope_id, ds=ds)
    assert m.get("deliveries"), f"no deliveries for {ad_id}/{scope_id}"
    return m["deliveries"]


@pytest.mark.parametrize("case_id", CASES)
def test_reproduces_worked_primary_and_secondary(ds, worked, case_id):
    brief = get_brief(case_id, ds=ds)
    field = PRIMARY_FIELD[brief["objective"]]
    expected = json.loads(worked[case_id]["decision_metrics_json"])
    checked = 0
    for entry in expected:
        ad_id = entry["ad_variant_id"]
        scope_id = entry["scope"]["scope_id"]
        want_primary = entry["primary"]
        want_sec = entry["secondary"]
        rows = _computed(ds, case_id, ad_id, scope_id)
        # Match the delivery whose spend the worked plan reported when it gave one.
        if "spend_usd" in entry:
            rows = [r for r in rows if r["spend_usd"] == entry["spend_usd"]] or rows
        assert any(
            r[field] == want_primary["value"]
            and r["secondary"]["value"] == want_sec["value"]
            and r["secondary"]["meets_limit"] == want_sec["meets_limit"]
            for r in rows
        ), (f"{case_id} {ad_id}/{scope_id}: expected primary "
            f"{want_primary['value']} secondary {want_sec['value']} "
            f"(meets={want_sec['meets_limit']}), computed "
            f"{[(r[field], r['secondary']['value'], r['secondary']['meets_limit']) for r in rows]}")
        checked += 1
    assert checked == len(expected)


def test_case_01_spot_values(ds):
    """The four Boston/Seattle figures verified by hand against the field guide."""
    want = {
        ("ad_13", "scope_110"): (6.0, 12.0, False),
        ("ad_12", "scope_110"): (9.0, 4.0, True),
        ("ad_13", "scope_29"): (6.0, 3.33, True),
        ("ad_12", "scope_29"): (10.0, None, None),
    }
    for (ad_id, scope_id), (cpo, sec, meets) in want.items():
        row = _computed(ds, "case_01", ad_id, scope_id)[0]
        assert row["cost_per_outcome_usd"] == cpo
        assert row["secondary"]["value"] == sec
        assert row["secondary"]["meets_limit"] is meets
    pending = _computed(ds, "case_01", "ad_12", "scope_29")[0]["secondary"]
    assert pending["status"] == "pending", "settles_on after as_of must read as pending"


def test_net_value_formula(ds):
    """outcomes x unit value - observed spend, per the worked net_value plans."""
    row = _computed(ds, "case_12", "ad_51", "scope_46")[0]
    assert row["qualifying_outcomes"] == 19 and row["spend_usd"] == 58.0
    assert row["unit_value_used_usd"] == 26.0
    assert row["net_value_usd"] == 436.0
    row = _computed(ds, "case_27", "ad_126", "scope_26")[0]
    assert (row["qualifying_outcomes"], row["spend_usd"], row["net_value_usd"]) == (19, 71.0, 727.0)


def test_per_ad_unit_value_override(ds):
    """Prose-priced cases pass the figure in; the arithmetic stays deterministic."""
    row = get_metrics("case_12", "ad_51", "scope_46", ds=ds, unit_value_usd=22.0)["deliveries"][0]
    assert row["net_value_usd"] == round(19 * 22.0 - 58.0, 2)


def test_candidates_exclude_peer_and_ineligible(ds):
    for case_id in CASES:
        info = list_candidates(case_id, ds=ds)
        own = {s["scope_id"] for s in info["eligible_scopes"]}
        assert own, f"{case_id} has no eligible scope"
        for s in info["eligible_scopes"]:
            assert s["case_id"] == case_id and s["eligible"] == 1
        for c in info["candidates"]:
            assert c["scope_id"] in own
    peer_ids = {s["scope_id"] for s in ds.peer_scopes()}
    assert peer_ids and all(ds.scope(p)["case_id"] is None for p in peer_ids)


def test_cap_sizing_matches_worked_allocations(ds):
    # case_01: ad_limit_01 binds tighter ($55) than scope_110's $70 cap.
    assert allocatable_cap("case_01", "ad_12", "scope_110", 180.0, ds=ds) == 55.0
    assert allocatable_cap("case_01", "ad_13", "scope_29", 125.0, ds=ds) == 110.0
    # case_12: full scope cap, then the budget remainder.
    assert allocatable_cap("case_12", "ad_53", "scope_101", 125.0, ds=ds) == 75.0
    assert allocatable_cap("case_12", "ad_53", "scope_46", 50.0, ds=ds) == 50.0
    # case_03 / case_27: allocations equal their scope caps.
    assert allocatable_cap("case_03", "ad_06", "scope_76", 185.0, ds=ds) == 73.0
    assert allocatable_cap("case_27", "ad_124", "scope_26", 197.0, ds=ds) == 84.0


@pytest.mark.parametrize("case_id", CASES)
def test_validator_accepts_worked_plan(ds, worked, case_id):
    allocations = json.loads(worked[case_id]["allocations_json"])
    check = validate_plan(case_id, allocations, ds=ds)
    assert check.ok, [v.__dict__ for v in check.violations]
    assert check.unallocated_budget_usd == float(worked[case_id]["unallocated_budget_usd"])


def test_validator_rejects_bad_plans(ds):
    codes = lambda chk: {v.code for v in chk.violations}
    # Over the ad-specific cap ($55) though under the scope cap ($70).
    assert "over_cap" in codes(validate_plan(
        "case_01", [{"ad_variant_id": "ad_12", "scope": {"scope_id": "scope_110"},
                     "allocation_usd": 70}], ds=ds))
    # Over budget.
    assert "over_budget" in codes(validate_plan(
        "case_01", [{"ad_variant_id": "ad_13", "scope": {"scope_id": "scope_29"},
                     "allocation_usd": 110},
                    {"ad_variant_id": "ad_12", "scope": {"scope_id": "scope_110"},
                     "allocation_usd": 55},
                    {"ad_variant_id": "ad_13", "scope": {"scope_id": "scope_110"},
                     "allocation_usd": 55}], ds=ds))
    # A peer scope is never fundable.
    peer = ds.peer_scopes()[0]["scope_id"]
    assert "peer_scope" in codes(validate_plan(
        "case_01", [{"ad_variant_id": "ad_12", "scope": {"scope_id": peer},
                     "allocation_usd": 10}], ds=ds))
    # An empty plan is valid: the whole budget stays unallocated.
    empty = validate_plan("case_01", [], ds=ds)
    assert empty.ok and empty.unallocated_budget_usd == empty.budget_usd


def test_projection_helper():
    # floor(quoted / historical spend * historical outcomes)
    assert project_outcomes(60.0, 72.0, 12) == 10
    assert project_outcomes(125.0, 58.0, 19) == 40
    assert project_outcomes(100.0, 0.0, 5) is None


def test_unit_value_provenance_and_warning(ds):
    # case_01's success_event has no outcome_value_usd column at all; that's
    # fine for its objective (cost_per_outcome), so no warning fires.
    row = get_metrics("case_01", "ad_12", "scope_110", ds=ds)["deliveries"][0]
    assert row["unit_value_source"] == "none"

    # case_12 is net_value with outcome_value_usd=26 populated -> brief_column.
    m = get_metrics("case_12", "ad_51", "scope_46", ds=ds)
    assert m["deliveries"][0]["unit_value_source"] == "brief_column"
    assert m["warning"] is None

    # An explicit override wins over the column and is labelled as such.
    m = get_metrics("case_12", "ad_51", "scope_46", ds=ds, unit_value_usd=99.0)
    assert m["deliveries"][0]["unit_value_source"] == "override"
    assert m["deliveries"][0]["net_value_usd"] == round(19 * 99.0 - 58.0, 2)


def test_validator_rejects_unfunded_net_value_without_a_price(ds):
    """The mechanical backstop for the override-decision failure mode: a
    net_value case with neither a brief column nor a unit_values override
    must be rejected, not silently scored with net_value_usd = null."""
    # case_36 is one of the 16 prose-priced net_value cases (no column):
    # "$22 per qualifying unit for ad_09 and $25 for ad_11" lives only in the
    # question text, so an allocation with no override must be rejected.
    scope_id = ds.scopes("case_36", eligible_only=True)[0]["scope_id"]
    bad = validate_plan(
        "case_36",
        [{"ad_variant_id": "ad_09", "scope": {"scope_id": scope_id},
          "allocation_usd": 1}],
        ds=ds,
    )
    assert "missing_unit_value_for_net_value" in {v.code for v in bad.violations}

    # The matching override, read from the question, clears it.
    fixed = validate_plan(
        "case_36",
        [{"ad_variant_id": "ad_09", "scope": {"scope_id": scope_id},
          "allocation_usd": 1}],
        ds=ds, unit_values={"ad_09": 22.0},
    )
    assert "missing_unit_value_for_net_value" not in {v.code for v in fixed.violations}


def test_validator_rejects_funding_a_failing_or_unconfirmed_secondary(ds):
    codes = lambda chk: {v.code for v in chk.violations}
    # ad_13/scope_110 (Boston video) confirmed-fails the 10% uninstall limit.
    failing = validate_plan(
        "case_01", [{"ad_variant_id": "ad_13", "scope": {"scope_id": "scope_110"},
                     "allocation_usd": 10}], ds=ds)
    assert "secondary_limit_fails" in codes(failing)
    # ad_12/scope_29 (Seattle text) has a pending secondary report at this as_of.
    pending = validate_plan(
        "case_01", [{"ad_variant_id": "ad_12", "scope": {"scope_id": "scope_29"},
                     "allocation_usd": 10}], ds=ds)
    assert "secondary_limit_unconfirmed" in codes(pending)
    # The worked, confirmed-passing allocations are untouched by either rule.
    ok = validate_plan(
        "case_01", [{"ad_variant_id": "ad_12", "scope": {"scope_id": "scope_110"},
                     "allocation_usd": 55}], ds=ds)
    assert ok.ok, [v.__dict__ for v in ok.violations]


# ---------------------- the scope cap is a market total ----------------------
# This went wrong in the submitted run and the evaluator shared the mistake,
# so it is pinned here against the published answers rather than against my
# reading of them.

def test_scope_cap_is_shared_by_every_ad_funded_in_that_market():
    """case_16 of the worked samples funds two ads in one scope, summing to
    exactly that scope's cap -- which only makes sense if the cap is the
    market's total. Per-ad ceilings live in ad_limits.sqlite instead."""
    import csv as _csv
    import json as _json

    from agent.config import DATASET_DIR
    from agent.data import Dataset

    ds = Dataset()
    with (DATASET_DIR / "sample_output.csv").open(encoding="utf-8",
                                                  newline="") as fh:
        row = {r["case_id"]: r for r in _csv.DictReader(fh)}["case_16"]
    allocs = _json.loads(row["allocations_json"])
    in_93 = [a for a in allocs if a["scope"]["scope_id"] == "scope_93"]
    assert len(in_93) == 2, "case_16 should fund two ads in scope_93"
    total = sum(float(a["allocation_usd"]) for a in in_93)
    cap = ds.scope("scope_93")["max_spend_usd"]
    assert total == cap == 75.0, (
        f"two ads sum to {total} against a {cap} cap; if the cap were per ad "
        "there would be no reason for the sum to land on it")


def test_no_published_answer_exceeds_a_scope_cap():
    import collections
    import csv as _csv
    import json as _json

    from agent.config import DATASET_DIR
    from agent.data import Dataset

    ds = Dataset()
    with (DATASET_DIR / "sample_output.csv").open(encoding="utf-8",
                                                  newline="") as fh:
        rows = list(_csv.DictReader(fh))
    offenders = []
    for r in rows:
        per = collections.defaultdict(float)
        for a in _json.loads(r["allocations_json"]):
            per[a["scope"]["scope_id"]] += float(a["allocation_usd"])
        for scope_id, spent in per.items():
            scope = ds.scope(scope_id) or {}
            cap = scope.get("max_spend_usd")
            if cap is not None and spent > cap + 0.01:
                offenders.append((r["case_id"], scope_id, spent, cap))
    assert not offenders, f"published answers exceed a scope cap: {offenders}"


def test_validator_rejects_two_ads_each_taking_the_whole_scope_cap():
    from agent.validator import validate_plan

    check = validate_plan("case_37", [
        {"ad_variant_id": "ad_98", "scope": {"scope_id": "scope_655"},
         "allocation_usd": 65},
        {"ad_variant_id": "ad_97", "scope": {"scope_id": "scope_655"},
         "allocation_usd": 65},
    ])
    assert not check.ok
    assert "over_scope_cap" in {v.code for v in check.violations}


def test_validator_allows_two_ads_sharing_the_scope_cap():
    from agent.validator import validate_plan

    check = validate_plan("case_37", [
        {"ad_variant_id": "ad_98", "scope": {"scope_id": "scope_655"},
         "allocation_usd": 40},
        {"ad_variant_id": "ad_97", "scope": {"scope_id": "scope_655"},
         "allocation_usd": 25},
    ])
    assert "over_scope_cap" not in {v.code for v in check.violations}


def test_evaluator_also_catches_an_over_scope_plan():
    """The evaluator had this wrong the same way the agent did, so it passed
    29 over-cap plans. It must fail them on its own."""
    import json as _json

    from evaluation.checks import EvalData, evaluate_case
    import csv as _csv
    from agent.config import DATASET_DIR

    with (DATASET_DIR / "marketing_requests.csv").open(encoding="utf-8",
                                                       newline="") as fh:
        req = {r["case_id"]: r for r in _csv.DictReader(fh)}["case_37"]
    row = {
        "case_id": "case_37",
        "allocations_json": _json.dumps([
            {"ad_variant_id": "ad_98", "scope": {"scope_id": "scope_655"},
             "allocation_usd": 65},
            {"ad_variant_id": "ad_97", "scope": {"scope_id": "scope_655"},
             "allocation_usd": 65}]),
        "unallocated_budget_usd": str(float(req["budget_usd"]) - 130),
        "decision_metrics_json": "[]", "creative_recommendations_json": "[]",
        "comparisons_json": "[]", "evidence_refs_json": "[]",
        "rationale": "x",
    }
    verdict = evaluate_case("case_37", row, req, EvalData())
    assert "over_scope_cap" in {f.code for f in verdict.findings
                                if f.severity == "fail"}
