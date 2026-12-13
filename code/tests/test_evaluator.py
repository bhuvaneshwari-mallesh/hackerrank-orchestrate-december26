"""Evaluator tests.

Two things have to hold, and the second is the one that matters:

  1. The official worked plans must pass. A check that fails HackerRank's own
     answers is a broken check, not a finding.
  2. Deliberately corrupted rows must fail, on the right axis. An evaluator
     that passes everything certifies nothing.

So most of these take a known-good sample row, break one thing, and assert the
specific code fires.
"""
from __future__ import annotations

import copy
import csv
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from agent.config import DATASET_DIR                            # noqa: E402
from evaluation.checks import AXES, EvalData, evaluate_case      # noqa: E402
from evaluation.judge import (build_judge_message,               # noqa: E402
                              parse_judgement)


@pytest.fixture(scope="module")
def data():
    return EvalData()


@pytest.fixture(scope="module")
def samples():
    with (DATASET_DIR / "sample_output.csv").open(encoding="utf-8",
                                                  newline="") as fh:
        rows = {r["case_id"]: r for r in csv.DictReader(fh)}
    with (DATASET_DIR / "sample_marketing_requests.csv").open(
            encoding="utf-8", newline="") as fh:
        reqs = {r["case_id"]: r for r in csv.DictReader(fh)}
    return rows, reqs


def _codes(verdict, severity=None):
    return {f.code for f in verdict.findings
            if severity is None or f.severity == severity}


# ------------------------- 1. the official answers pass ---------------------

def test_official_worked_plans_never_fail(data, samples):
    rows, reqs = samples
    failures = {}
    for cid, row in rows.items():
        if cid not in reqs:
            continue
        v = evaluate_case(cid, row, reqs[cid], data)
        if v.verdict == "fail":
            failures[cid] = [f"{f.code}: {f.message}" for f in v.findings
                             if f.severity == "fail"]
    assert not failures, f"checks reject the published answers: {failures}"


def test_official_answers_are_clean_on_evidence_and_reasoning(data, samples):
    rows, reqs = samples
    for cid, row in rows.items():
        if cid not in reqs:
            continue
        v = evaluate_case(cid, row, reqs[cid], data)
        for axis in ("evidence", "reasoning"):
            assert v.axis_verdict(axis) == "pass", (
                f"{cid} {axis}: {[f.code for f in v.findings if f.axis == axis]}")


# ------------------------- 2. corrupted rows are caught ---------------------

@pytest.fixture
def good(samples):
    rows, reqs = samples
    cid = "case_01"
    return cid, copy.deepcopy(dict(rows[cid])), reqs[cid]


def _set(row, col, val):
    row[col] = json.dumps(val)


def test_catches_an_inflated_allocation(data, good):
    cid, row, req = good
    allocs = json.loads(row["allocations_json"])
    allocs[0]["allocation_usd"] = 99999
    _set(row, "allocations_json", allocs)
    v = evaluate_case(cid, row, req, data)
    assert v.verdict == "fail"
    assert {"over_cap", "over_budget"} & _codes(v, "fail")
    assert v.axis_verdict("decision") == "fail"


def test_catches_funding_a_scope_from_another_case(data, good):
    cid, row, req = good
    allocs = json.loads(row["allocations_json"])
    allocs[0]["scope"] = {"scope_id": "scope_999999"}
    _set(row, "allocations_json", allocs)
    v = evaluate_case(cid, row, req, data)
    assert "ineligible_scope_funded" in _codes(v, "fail")
    assert v.axis_verdict("decision") == "fail"


def test_catches_a_budget_that_does_not_reconcile(data, good):
    cid, row, req = good
    row["unallocated_budget_usd"] = "0"
    v = evaluate_case(cid, row, req, data)
    assert "budget_does_not_reconcile" in _codes(v, "fail")


def test_catches_a_fabricated_secondary_rate(data, good):
    cid, row, req = good
    metrics = json.loads(row["decision_metrics_json"])
    metrics[0]["secondary"]["value"] = 0.1
    metrics[0]["secondary"]["meets_limit"] = True
    _set(row, "decision_metrics_json", metrics)
    v = evaluate_case(cid, row, req, data)
    fails = _codes(v, "fail")
    assert "secondary_mismatch" in fails or "meets_limit_mismatch" in fails
    assert v.axis_verdict("reasoning") == "fail"


def test_catches_a_wrong_primary_metric(data, good):
    cid, row, req = good
    metrics = json.loads(row["decision_metrics_json"])
    metrics[0]["primary"]["value"] = 0.01
    _set(row, "decision_metrics_json", metrics)
    v = evaluate_case(cid, row, req, data)
    assert "primary_mismatch" in _codes(v, "fail")


def test_catches_a_misstated_spend(data, good):
    cid, row, req = good
    metrics = json.loads(row["decision_metrics_json"])
    metrics[0]["spend_usd"] = 1.0
    _set(row, "decision_metrics_json", metrics)
    v = evaluate_case(cid, row, req, data)
    assert "spend_mismatch" in _codes(v, "fail")


def test_catches_metrics_for_a_pair_outside_the_case(data, good):
    cid, row, req = good
    metrics = json.loads(row["decision_metrics_json"])
    extra = copy.deepcopy(metrics[0])
    extra["ad_variant_id"] = "ad_99999"
    metrics.append(extra)
    _set(row, "decision_metrics_json", metrics)
    v = evaluate_case(cid, row, req, data)
    assert "evidence_outside_case" in _codes(v, "fail")
    assert v.axis_verdict("evidence") == "fail"


def test_catches_an_empty_metrics_field(data, good):
    cid, row, req = good
    _set(row, "decision_metrics_json", [])
    v = evaluate_case(cid, row, req, data)
    assert "no_metrics_reported" in _codes(v, "fail")


def test_catches_a_comparison_claimed_as_observed_that_does_not_exist(data, good):
    cid, row, req = good
    _set(row, "comparisons_json",
         [{"status": "completed", "comparison_id": "ab-test_99999"}])
    v = evaluate_case(cid, row, req, data)
    assert "comparison_not_available" in _codes(v, "fail")


def test_a_proposed_test_is_not_treated_as_missing_evidence(data, good):
    """The published answers use status 'proposed' for future tests."""
    cid, row, req = good
    _set(row, "comparisons_json",
         [{"status": "proposed", "comparison_id": None,
           "arms": ["A: current", "B: new line"],
           "decision_rule": "switch if cost per outcome falls"}])
    v = evaluate_case(cid, row, req, data)
    assert "comparison_not_available" not in _codes(v)
    assert "comparison_without_data" not in _codes(v)


def test_flags_a_proposed_test_with_no_design(data, good):
    cid, row, req = good
    _set(row, "comparisons_json", [{"status": "proposed"}])
    v = evaluate_case(cid, row, req, data)
    assert "proposed_test_underspecified" in _codes(v, "warn")


def test_catches_a_fabricated_citation(data, good):
    cid, row, req = good
    _set(row, "evidence_refs_json",
         [{"source_id": "outcome-report_000000", "detail": "invented"}])
    v = evaluate_case(cid, row, req, data)
    assert "citation_not_resolvable" in _codes(v, "warn")


def test_funding_against_a_failed_limit_is_a_decision_fail(data, samples):
    """case_01's ad_13/scope_110 has a confirmed 12% uninstall rate against a
    10% limit; the published answer leaves it unfunded. Funding it must fail."""
    rows, reqs = samples
    row = copy.deepcopy(dict(rows["case_01"]))
    allocs = json.loads(row["allocations_json"])
    allocs.append({"ad_variant_id": "ad_13", "scope": {"scope_id": "scope_110"},
                   "allocation_usd": 10})
    _set(row, "allocations_json", allocs)
    row["unallocated_budget_usd"] = "5.0"
    v = evaluate_case("case_01", row, reqs["case_01"], data)
    assert "funded_against_failed_limit" in _codes(v, "fail")


def test_funding_on_pending_evidence_is_a_decision_fail(data, samples):
    """ad_12/scope_29's uninstall report settles after case_01's cutoff."""
    rows, reqs = samples
    row = copy.deepcopy(dict(rows["case_01"]))
    allocs = json.loads(row["allocations_json"])
    allocs.append({"ad_variant_id": "ad_12", "scope": {"scope_id": "scope_29"},
                   "allocation_usd": 10})
    _set(row, "allocations_json", allocs)
    row["unallocated_budget_usd"] = "5.0"
    v = evaluate_case("case_01", row, reqs["case_01"], data)
    assert "funded_on_unconfirmed_limit" in _codes(v, "fail")


# ------------------------------ trace checks --------------------------------

def test_trace_without_a_metric_call_fails_evidence(data, good):
    cid, row, req = good
    trace = {"tool_calls": [{"name": "get_brief", "result": {}},
                            {"name": "propose_plan", "result": {}}]}
    v = evaluate_case(cid, row, req, data, trace=trace)
    assert "metrics_never_retrieved" in _codes(v, "fail")


def test_trace_missing_the_brief_warns(data, good):
    cid, row, req = good
    trace = {"tool_calls": [{"name": "get_all_metrics", "result": {}}]}
    v = evaluate_case(cid, row, req, data, trace=trace)
    assert "brief_not_retrieved" in _codes(v, "warn")


def test_a_healthy_trace_adds_nothing(data, good):
    cid, row, req = good
    trace = {"tool_calls": [{"name": "get_brief", "result": {}},
                            {"name": "get_all_metrics", "result": {}},
                            {"name": "propose_plan", "result": {}}]}
    v = evaluate_case(cid, row, req, data, trace=trace)
    assert not {"metrics_never_retrieved", "brief_not_retrieved"} & _codes(v)


# ------------------------------- the judge ----------------------------------

def test_judge_payload_carries_recomputed_figures_not_the_agents(data, good):
    cid, row, req = good
    v = evaluate_case(cid, row, req, data)
    truth = {("ad_12", "scope_110"): {
        "spend": 72.0, "count": 8, "outcome_status": "confirmed",
        "outcome_report": "r", "rate": 4.0, "secondary_status": "confirmed",
        "secondary_report": "s", "meets_limit": True, "eligible": True,
        "scope_cap": 70.0, "delivery_id": "d"}}
    msg = build_judge_message(cid, req, row, truth, v.findings)
    assert "candidates_recomputed_from_source" in msg
    assert "objective_label is a label" in msg
    payload = json.loads(msg[msg.find("{"):])
    assert payload["candidates_recomputed_from_source"][0]["meets_limit"] is True
    assert payload["question"] == req["question"]


@pytest.mark.parametrize("raw", [
    '{"evidence":{"verdict":"pass","why":"a"},"reasoning":{"verdict":"warn",'
    '"why":"b"},"decision":{"verdict":"fail","why":"c"},"summary":"s"}',
    '```json\n{"evidence":{"verdict":"pass","why":"a"},"reasoning":'
    '{"verdict":"warn","why":"b"},"decision":{"verdict":"fail","why":"c"},'
    '"summary":"s"}\n```',
    'Here is my audit: {"evidence":{"verdict":"pass","why":"a"},"reasoning":'
    '{"verdict":"warn","why":"b"},"decision":{"verdict":"fail","why":"c"},'
    '"summary":"s"} done',
])
def test_judge_parsing_accepts_the_shapes_models_actually_emit(raw):
    got = parse_judgement(raw)
    assert got["evidence"]["verdict"] == "pass"
    assert got["reasoning"]["verdict"] == "warn"
    assert got["decision"]["verdict"] == "fail"


def test_judge_parsing_accepts_a_bare_verdict_string():
    got = parse_judgement('{"evidence":"pass","reasoning":"pass",'
                          '"decision":"pass","summary":"s"}')
    assert got["decision"]["verdict"] == "pass"


@pytest.mark.parametrize("raw", [
    "", "not json at all",
    '{"evidence":{"verdict":"excellent"},"reasoning":{"verdict":"pass"},'
    '"decision":{"verdict":"pass"}}',          # invalid verdict word
    '{"evidence":{"verdict":"pass"}}',          # missing axes
])
def test_judge_parsing_rejects_junk(raw):
    assert parse_judgement(raw) is None


def test_unreachable_judge_does_not_become_a_pass():
    """A judge that cannot be reached must leave the case marked unjudged."""
    from evaluation.judge import judge_case

    class Broken:
        def chat(self, *a, **k):
            raise RuntimeError("no network")

    out = judge_case("case_01", {}, {}, {}, [], Broken())
    assert "unavailable" in out
    # No axis verdict at all, so nothing can be read as a pass.
    assert not {"evidence", "reasoning", "decision"} & set(out)


def test_axis_and_overall_verdicts_take_the_worst(data, good):
    cid, row, req = good
    v = evaluate_case(cid, row, req, data)
    v.add("reasoning", "warn", "x", "m")
    assert v.axis_verdict("reasoning") == "warn"
    assert v.verdict == "warn"
    v.add("decision", "fail", "y", "m")
    assert v.verdict == "fail"
    assert set(AXES) == {"evidence", "reasoning", "decision"}


# ------------- the judge needs a way to reject a deterministic finding -------
# Without it, pass/warn/fail left "fail" as the only slot for disagreement, so
# a judgement that AGREED with the agent was recorded as the agent failing.
# Two real cases were reported as failures while the judge's own text said the
# agent was correct.

def test_judge_may_reject_a_deterministic_finding():
    from evaluation.judge import VALID, parse_judgement

    assert "finding_rejected" in VALID
    parsed = parse_judgement(
        '{"evidence": {"verdict": "pass", "why": "cited"},'
        ' "reasoning": {"verdict": "finding_rejected",'
        '  "why": "the possibly_misranked finding is wrong: the cheaper ad has'
        ' a $0 allocatable cap"},'
        ' "decision": {"verdict": "pass", "why": "within caps"},'
        ' "summary": "agent correct, finding wrong"}')
    assert parsed is not None
    assert parsed["reasoning"]["verdict"] == "finding_rejected"


def test_rejected_finding_clears_a_warn_but_never_a_deterministic_fail():
    import evaluation.main as m

    class Det:
        def __init__(self, verdict):
            self.verdict = verdict

        def axis_verdict(self, axis):
            return self.verdict

    judge = {axis: {"verdict": "pass", "why": ""} for axis in m.AXES}
    judge["reasoning"] = {"verdict": "finding_rejected", "why": "check wrong"}

    # An advisory warning is what the judge is entitled to overrule.
    assert m._axis({"det": Det("warn"), "judge": judge}, "reasoning") == "pass"
    # A recomputed failure is not: those come from the records themselves.
    assert m._axis({"det": Det("fail"), "judge": judge}, "reasoning") == "fail"
    assert m._combined({"det": Det("fail"), "judge": judge}) == "fail"


def test_rejected_finding_is_never_a_way_to_record_an_agent_fault():
    """The vocabulary must keep the two apart: a fault is fail or warn."""
    from evaluation.judge import AGENT_SOUND, VALID

    assert AGENT_SOUND == {"pass", "finding_rejected"}
    assert "fail" in VALID and "fail" not in AGENT_SOUND
    assert "warn" in VALID and "warn" not in AGENT_SOUND


def test_report_lines_with_the_new_verdict_round_trip_through_seeding():
    """--seed-from re-reads a finished report; its regex must accept the
    underscore in the new verdict or the judgement would be silently lost."""
    from evaluation.main import _AXIS_LINE

    m = _AXIS_LINE.match(
        "- _reasoning_ (finding_rejected): the finding is wrong")
    assert m is not None
    assert m.group(2) == "finding_rejected"
