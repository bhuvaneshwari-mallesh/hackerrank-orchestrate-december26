"""UsageLedger round-trip. Exists because a dataclass field-order bug in
CallRecord once went unnoticed: nothing imported this module."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from agent.config import estimate_cost_usd          # noqa: E402
from agent.usage_ledger import UsageLedger          # noqa: E402


def _row(**over):
    base = dict(
        case_id="case_01", purpose="tool_turn",
        model="nvidia/nemotron-3-ultra-550b-a55b", provider="openrouter",
        attempt=1, status=200, ok=True, latency_ms=1234,
        prompt_tokens=2500, completion_tokens=500, total_tokens=3000,
        cached_tokens=0, reasoning_tokens=None, cost_usd=0.00135,
        generation_id="gen_abc",
    )
    base.update(over)
    return base


def test_record_and_read_round_trip(tmp_path):
    ledger = UsageLedger(tmp_path / "usage.jsonl", run_id="test-run")
    ledger.record(**_row())
    ledger.record(**_row(case_id="case_02", ok=False, status=429,
                         prompt_tokens=None, completion_tokens=None,
                         total_tokens=None, cached_tokens=None, cost_usd=None,
                         generation_id=None, error="HTTP 429"))
    rows = list(ledger.read())
    assert len(rows) == 2
    assert rows[0].run_id == "test-run" and rows[0].total_tokens == 3000
    assert rows[1].ok is False and rows[1].error == "HTTP 429"


def test_estimated_cost_is_optional_and_recorded(tmp_path):
    ledger = UsageLedger(tmp_path / "usage.jsonl", run_id="r")
    est = estimate_cost_usd("nvidia/nemotron-3-ultra-550b-a55b:free", 2500, 500)
    ledger.record(**_row(estimated_paid_cost_usd=est))
    row = next(iter(ledger.read()))
    # :free is priced at its paid twin's rate so dev runs report a real figure.
    assert row.estimated_paid_cost_usd == est == 0.00135


def test_usage_from_response_reads_openrouter_shape():
    body = {
        "id": "gen_x",
        "provider": "nvidia",
        "usage": {
            "prompt_tokens": 10, "completion_tokens": 4, "total_tokens": 14,
            "cost": 0.000012,
            "prompt_tokens_details": {"cached_tokens": 6},
            "completion_tokens_details": {"reasoning_tokens": 2},
        },
    }
    u = UsageLedger.usage_from_response(body)
    assert u["prompt_tokens"] == 10 and u["cached_tokens"] == 6
    assert u["reasoning_tokens"] == 2 and u["cost_usd"] == 0.000012
    assert u["generation_id"] == "gen_x" and u["provider"] == "nvidia"
