"""Usage report tests. The report is a submission deliverable, so the figures
it prints have to survive a torn line, a failed call and a free-tier run."""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from agent.usage_report import (  # noqa: E402
    load_ledger, render_markdown, summarise, write_report,
)


def _rec(**kw):
    base = {"run_id": "r1", "case_id": "case_01", "purpose": "tool_turn",
            "model": "m:free", "attempt": 1, "status": 200, "ok": True,
            "prompt_tokens": 100, "completion_tokens": 10, "reasoning_tokens": 4,
            "cached_tokens": 0, "cost_usd": 0, "estimated_paid_cost_usd": 0.001}
    base.update(kw)
    return base


def _write(path: Path, recs: list[dict]) -> None:
    path.write_text("\n".join(json.dumps(r) for r in recs) + "\n",
                    encoding="utf-8")


def test_totals_count_every_attempt(tmp_path):
    p = tmp_path / "l.jsonl"
    _write(p, [_rec(), _rec(attempt=2, ok=False, status=429,
                            completion_tokens=0, estimated_paid_cost_usd=0),
               _rec(case_id="case_02")])
    s = summarise(load_ledger(p))
    assert s["calls"] == 3
    assert s["calls_failed"] == 1
    assert s["retries"] == 1
    assert s["cases"] == 2
    # A failed attempt still consumed prompt tokens; it must not vanish.
    assert s["prompt_tokens"] == 300


def test_torn_final_line_does_not_lose_the_report(tmp_path):
    p = tmp_path / "l.jsonl"
    p.write_text(json.dumps(_rec()) + "\n" + '{"run_id": "r1", "prompt',
                 encoding="utf-8")
    s = summarise(load_ledger(p))
    assert s["calls"] == 1


def test_free_run_reports_both_charged_and_paid_equivalent(tmp_path):
    p = tmp_path / "l.jsonl"
    _write(p, [_rec(), _rec()])
    s = summarise(load_ledger(p))
    assert s["measured_cost_usd"] == 0
    assert s["paid_equivalent_usd"] == 0.002
    md = render_markdown(s)
    assert "$0.0000" in md
    assert ":free" in md, "the report must say why the charge is zero"


def test_projection_uses_mean_and_p90(tmp_path):
    p = tmp_path / "l.jsonl"
    recs = [_rec(case_id=f"case_{i:02d}", estimated_paid_cost_usd=0.01)
            for i in range(9)]
    recs.append(_rec(case_id="case_99", estimated_paid_cost_usd=0.10))
    _write(p, recs)
    s = summarise(load_ledger(p))
    md = render_markdown(s, project_to=100)
    assert "Projected to 100 cases" in md
    # mean of nine 0.01s and one 0.10 is 0.019 -> $1.90
    assert "$1.90" in md
    assert "p90" in md


def test_empty_ledger_is_stated_not_crashed(tmp_path):
    s = summarise(load_ledger(tmp_path / "missing.jsonl"))
    assert s["calls"] == 0
    assert "No model calls" in render_markdown(s)


def test_write_report_creates_file_with_lf_endings(tmp_path):
    p = tmp_path / "l.jsonl"
    _write(p, [_rec()])
    out = tmp_path / "sub" / "usage_report.md"
    write_report(p, out, title="Run X", project_to=10)
    raw = out.read_bytes()
    assert b"\r\n" not in raw, "submission files are LF"
    assert b"Run X" in raw


def test_failed_statuses_are_broken_out(tmp_path):
    p = tmp_path / "l.jsonl"
    _write(p, [_rec(ok=False, status=429), _rec(ok=False, status=500),
               _rec(ok=False, status=429)])
    s = summarise(load_ledger(p))
    assert s["failures"] == {"429": 2, "500": 1}
    assert "Failed calls" in render_markdown(s)
