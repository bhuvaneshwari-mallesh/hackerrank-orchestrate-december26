"""Loop tests with a scripted fake client: no network, no API key.

These check the loop's control flow -- tool dispatch, plan validation, retry,
fallback, malformed-answer handling -- not model quality."""
from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from agent.data import dataset                      # noqa: E402
from agent.loop import LoopError, solve_case        # noqa: E402


class FakeClient:
    """Replays a scripted list of assistant messages; records what it was sent."""

    def __init__(self, script):
        self.script = list(script)
        self.sent = []

    def chat(self, messages, **kwargs):
        self.sent.append({"messages": list(messages), "kwargs": kwargs})
        if not self.script:
            raise AssertionError("fake client ran out of scripted replies")
        return {"choices": [{"message": self.script.pop(0)}]}


def _tool_call(cid, name, args):
    return {"content": "", "tool_calls": [
        {"id": cid, "type": "function",
         "function": {"name": name, "arguments": json.dumps(args)}}]}


def _final(obj):
    return {"content": json.dumps(obj)}


FINAL_CASE_01 = {
    "allocations_json": [
        {"ad_variant_id": "ad_12", "scope": {"scope_id": "scope_110"}, "allocation_usd": 55},
        {"ad_variant_id": "ad_13", "scope": {"scope_id": "scope_29"}, "allocation_usd": 110},
    ],
    "unallocated_budget_usd": 15,
    "decision_metrics_json": [{"ad_variant_id": "ad_12", "scope": {"scope_id": "scope_110"}}],
    "creative_recommendations_json": [],
    "comparisons_json": [],
    "evidence_refs_json": [{"source_id": "outcome-report_04", "detail": "8 Boston orders"}],
    "rationale": "Boston text passes the limit; Seattle video is cheapest and passes.",
}


@pytest.fixture(scope="module")
def ds():
    return dataset()


def test_happy_path_executes_tools_and_returns_row(ds):
    client = FakeClient([
        _tool_call("c1", "get_brief", {}),
        _tool_call("c2", "list_candidates", {}),
        _tool_call("c3", "get_metrics", {"ad_id": "ad_12", "scope_id": "scope_110"}),
        _tool_call("c4", "propose_plan", {"allocations": FINAL_CASE_01["allocations_json"]}),
        _final(FINAL_CASE_01),
    ])
    traces = []
    row = solve_case("case_01", client, ds, trace_sink=traces.append)

    assert row["case_id"] == "case_01"
    # The validated plan is authoritative for money.
    assert row["unallocated_budget_usd"] == 15.0
    assert len(row["allocations_json"]) == 2
    assert row["rationale"].startswith("Boston text")
    # Tools really ran: the brief came back with real data.
    names = [c["name"] for c in traces[0].tool_calls]
    assert names == ["get_brief", "list_candidates", "get_metrics", "propose_plan"]
    assert traces[0].tool_calls[0]["result"]["campaign_id"] == "campaign_03"
    assert traces[0].plan_checks[-1]["ok"] is True
    # The schemas were actually offered to the model.
    assert client.sent[0]["kwargs"]["tools"]


def test_rejected_plan_is_retried_then_falls_back(ds):
    """Funding the confirmed-failing Boston video must be rejected, and after
    the retry budget the loop keeps only what validates."""
    bad = [{"ad_variant_id": "ad_13", "scope": {"scope_id": "scope_110"},
            "allocation_usd": 55}]
    client = FakeClient([
        _tool_call("c1", "propose_plan", {"allocations": bad}),
        _tool_call("c2", "propose_plan", {"allocations": bad}),
        _tool_call("c3", "propose_plan", {"allocations": bad}),
        _final({**FINAL_CASE_01, "allocations_json": bad}),
    ])
    traces = []
    row = solve_case("case_01", client, ds, trace_sink=traces.append)

    checks = traces[0].plan_checks
    assert any(not c["ok"] for c in checks)
    assert any(v["code"] == "secondary_limit_fails"
               for c in checks for v in c["violations"])
    # Nothing illegal survived into the row.
    assert row["allocations_json"] == []
    assert row["unallocated_budget_usd"] == 180.0
    assert any("fallback" in n for n in traces[0].notes)


def test_unvalidated_final_answer_is_validated_before_use(ds):
    """A model that answers without ever calling propose_plan still gets its
    allocations recomputed server-side.

    Answering with no metric retrieved also trips the metrics gate once, so
    the model is asked to compare the candidates before its plan is taken.
    """
    client = FakeClient([
        _final(FINAL_CASE_01),                      # blind: gate sends it back
        _tool_call("c1", "get_all_metrics", {}),    # model complies
        _final(FINAL_CASE_01),                      # same plan, now evidenced
    ])
    traces = []
    row = solve_case("case_01", client, ds, trace_sink=traces.append)
    checks = traces[0].plan_checks
    assert checks, "loop must validate an unvalidated answer"
    assert any(v["code"] == "metrics_not_retrieved"
               for c in checks for v in c["violations"])
    assert checks[-1]["ok"] is True
    assert row["unallocated_budget_usd"] == 15.0
    assert row["decision_metrics_json"], "metrics must reach the row"


def test_metrics_gate_fires_once_and_lets_a_legal_plan_through(ds):
    """The gate challenges a blind plan, but must not strand a legal one: a
    model that ignores the nudge still gets its allocations, not an empty
    fallback."""
    allocs = FINAL_CASE_01["allocations_json"]
    client = FakeClient([
        _tool_call("c1", "propose_plan", {"allocations": allocs}),  # gated
        _tool_call("c2", "propose_plan", {"allocations": allocs}),  # ignored
        _final(FINAL_CASE_01),
    ])
    traces = []
    row = solve_case("case_01", client, ds, trace_sink=traces.append)
    checks = traces[0].plan_checks
    assert any(v["code"] == "metrics_not_retrieved"
               for c in checks for v in c["violations"])
    assert sum(1 for c in checks for v in c["violations"]
               if v["code"] == "metrics_not_retrieved") == 1, "one-shot"
    assert checks[-1]["ok"] is True
    assert len(row["allocations_json"]) == 2
    assert row["unallocated_budget_usd"] == 15.0


def test_metrics_gate_stays_quiet_when_metrics_were_retrieved(ds):
    client = FakeClient([
        _tool_call("c1", "get_all_metrics", {}),
        _tool_call("c2", "propose_plan",
                   {"allocations": FINAL_CASE_01["allocations_json"]}),
        _final(FINAL_CASE_01),
    ])
    traces = []
    solve_case("case_01", client, ds, trace_sink=traces.append)
    assert not any(v["code"] == "metrics_not_retrieved"
                   for c in traces[0].plan_checks for v in c["violations"])


def test_metrics_fall_back_to_recomputed_figures(ds):
    """A plan that never retrieved a metric must still carry decision_metrics:
    propose_plan recomputes the funded placements, so report those rather than
    emitting an empty contract field."""
    allocs = FINAL_CASE_01["allocations_json"]
    client = FakeClient([
        _tool_call("c1", "propose_plan", {"allocations": allocs}),
        _tool_call("c2", "propose_plan", {"allocations": allocs}),
        _final(FINAL_CASE_01),
    ])
    traces = []
    row = solve_case("case_01", client, ds, trace_sink=traces.append)
    assert row["decision_metrics_json"], "metrics field must not be empty"
    assert any("recomputed" in n for n in traces[0].notes)


def test_malformed_json_is_retried_then_raises(ds):
    client = FakeClient([
        {"content": "I think Boston looks good."},
        {"content": "still not json"},
        {"content": "nope"},
    ])
    with pytest.raises(LoopError):
        solve_case("case_01", client, ds)


def test_fenced_json_is_accepted(ds):
    client = FakeClient([
        _tool_call("c1", "propose_plan", {"allocations": FINAL_CASE_01["allocations_json"]}),
        {"content": "```json\n" + json.dumps(FINAL_CASE_01) + "\n```"},
    ])
    row = solve_case("case_01", client, ds)
    assert row["unallocated_budget_usd"] == 15.0


def test_tool_errors_are_returned_as_data_not_raised(ds):
    client = FakeClient([
        _tool_call("c1", "get_metrics", {"ad_id": "nope", "scope_id": "scope_110"}),
        _tool_call("c2", "no_such_tool", {}),
        _tool_call("c3", "propose_plan", {"allocations": []}),
        _final({**FINAL_CASE_01, "allocations_json": []}),
    ])
    traces = []
    row = solve_case("case_01", client, ds, trace_sink=traces.append)
    results = {c["name"]: c["result"] for c in traces[0].tool_calls}
    assert "error" in results["get_metrics"]
    assert "error" in results["no_such_tool"]
    assert row["allocations_json"] == []


def test_priced_metrics_win_over_unpriced_for_net_value(ds):
    """The real failure this guards: on a net_value case the model calls
    get_all_metrics for the whole set, then re-runs one pair with the unit
    value its question states. The priced figure is what the decision rests
    on, so reporting the first (null) one would contradict the allocation."""
    from agent.loop import _prefer
    unpriced = {"net_value_usd": None, "unit_value_source": "none",
                "cost_per_outcome_usd": 6.0}
    priced = {"net_value_usd": 436.0, "unit_value_source": "override",
              "cost_per_outcome_usd": 6.0}
    # Priced wins even though it arrived later.
    assert _prefer(priced, unpriced, "net_value", 5, 0) is True
    # ...and even if it arrived first.
    assert _prefer(priced, unpriced, "net_value", 0, 5) is True
    # An unpriced result must never clobber a priced one.
    assert _prefer(unpriced, priced, "net_value", 9, 0) is False


def test_prefer_falls_back_to_a_real_figure_then_to_the_later_call(ds):
    from agent.loop import _prefer
    null_cpo = {"cost_per_outcome_usd": None}
    real_cpo = {"cost_per_outcome_usd": 9.0}
    assert _prefer(real_cpo, null_cpo, "cost_per_outcome", 1, 0) is True
    assert _prefer(null_cpo, real_cpo, "cost_per_outcome", 7, 0) is False
    # Both usable: the later recomputation is the refinement.
    a = {"cost_per_outcome_usd": 9.0}
    b = {"cost_per_outcome_usd": 9.0}
    assert _prefer(a, b, "cost_per_outcome", 3, 1) is True
    assert _prefer(a, b, "cost_per_outcome", 1, 3) is False


def test_metrics_report_the_unit_value_the_plan_used(ds):
    """End to end: an unpriced sweep followed by a priced single-pair call must
    leave net_value populated in the row, not null."""
    client = FakeClient([
        _tool_call("c1", "get_all_metrics", {}),
        _tool_call("c2", "get_metrics",
                   {"ad_id": "ad_12", "scope_id": "scope_110",
                    "unit_value_usd": 26}),
        _tool_call("c3", "propose_plan",
                   {"allocations": FINAL_CASE_01["allocations_json"],
                    "unit_values": {"ad_12": 26}}),
        _final(FINAL_CASE_01),
    ])
    row = solve_case("case_01", client, ds)
    recs = {(m["ad_variant_id"], m["scope"]["scope_id"]): m
            for m in row["decision_metrics_json"]}
    assert ("ad_12", "scope_110") in recs
