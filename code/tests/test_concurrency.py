"""Concurrency tests.

These exist because usage_report.md and the evidence trail are generated from
the ledger: a single interleaved line would corrupt the accounting silently.
Each test puts real threads under contention rather than asserting that a lock
is present.
"""
from __future__ import annotations

import json
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from agent.data import Dataset                                  # noqa: E402
from agent.llm_client import TokenBucket, _retry_after_seconds   # noqa: E402
from agent.runner import RunPaths, execute                       # noqa: E402
from agent.usage_ledger import UsageLedger                       # noqa: E402

WORKERS = 8


def _record(ledger: UsageLedger, case_id: str, i: int) -> None:
    ledger.record(
        case_id=case_id, purpose="tool_turn", model="m", provider="p",
        attempt=1, status=200, ok=True, latency_ms=i,
        prompt_tokens=i, completion_tokens=i, total_tokens=2 * i,
        cached_tokens=0, reasoning_tokens=0, cost_usd=0.0,
        generation_id=f"gen-{case_id}-{i}", estimated_paid_cost_usd=0.001,
    )


def test_ledger_lines_are_never_interleaved(tmp_path):
    """Every line must be independently parseable and the count exact."""
    ledger = UsageLedger(tmp_path / "l.jsonl", "run")
    per_thread = 120

    def work(t: int) -> None:
        for i in range(per_thread):
            _record(ledger, f"case_{t:02d}", i)

    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        list(pool.map(work, range(WORKERS)))

    raw = (tmp_path / "l.jsonl").read_text(encoding="utf-8")
    lines = [ln for ln in raw.split("\n") if ln]
    assert len(lines) == WORKERS * per_thread
    seen = set()
    for ln in lines:
        rec = json.loads(ln)          # raises if a line was torn
        seen.add(rec["generation_id"])
    assert len(seen) == WORKERS * per_thread, "a record was lost or duplicated"


def test_ledger_survives_embedded_newlines_in_an_error(tmp_path):
    """A provider error body containing newlines must not split a row: this is
    the realistic way a JSONL log gets corrupted."""
    ledger = UsageLedger(tmp_path / "l.jsonl", "run")
    nasty = 'HTTP 500: {"error":\n"line one\nline two"}\r\nmore'

    def work(t: int) -> None:
        for i in range(40):
            ledger.record(
                case_id=f"case_{t}", purpose="tool_turn", model="m",
                provider="p", attempt=1, status=500, ok=False, latency_ms=1,
                prompt_tokens=None, completion_tokens=None, total_tokens=None,
                cached_tokens=None, reasoning_tokens=None, cost_usd=None,
                generation_id=None, error=nasty,
            )

    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        list(pool.map(work, range(WORKERS)))

    lines = [ln for ln in (tmp_path / "l.jsonl").read_text(
        encoding="utf-8").split("\n") if ln]
    assert len(lines) == WORKERS * 40
    for ln in lines:
        assert json.loads(ln)["error"] == nasty


def test_ledger_read_round_trips_a_concurrent_write(tmp_path):
    ledger = UsageLedger(tmp_path / "l.jsonl", "run")
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        list(pool.map(lambda t: _record(ledger, f"case_{t}", t), range(WORKERS)))
    assert len(list(ledger.read())) == WORKERS


def test_token_bucket_caps_the_aggregate_rate_not_the_per_worker_rate():
    """The point of sharing one bucket: eight workers together must not exceed
    the configured requests per minute."""
    rpm = 60                      # one token per second, burst of 60
    bucket = TokenBucket(rpm)
    bucket.tokens = 4.0           # start nearly empty to make refill the limit
    taken: list[float] = []
    lock = threading.Lock()
    start = time.monotonic()

    def work(_):
        for _ in range(2):
            bucket.take()
            with lock:
                taken.append(time.monotonic() - start)

    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        list(pool.map(work, range(WORKERS)))

    assert len(taken) == WORKERS * 2
    elapsed = max(taken)
    # 16 takes from 4 tokens needs ~12 refills at 1/s. Allow slack for CI.
    assert elapsed >= 8.0, f"bucket let a burst through in {elapsed:.1f}s"


def test_token_bucket_hands_out_each_token_once():
    """No double-spend under contention: tokens are decremented under the lock."""
    bucket = TokenBucket(600)      # 10/s refill
    bucket.tokens = 40.0
    bucket.refill_per_sec = 0.0    # freeze refill: exactly 40 takes may succeed
    done = []

    def work(_):
        for _ in range(5):
            bucket.take()
            done.append(1)

    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        list(pool.map(work, range(WORKERS)))   # 8*5 = 40 takes exactly
    assert len(done) == 40
    assert bucket.tokens < 1.0


def test_dataset_is_usable_from_several_threads():
    """sqlite3 connections are thread-bound; a shared Dataset must still work
    from a worker pool, which is how the concurrent runner uses it."""
    ds = Dataset()
    ds.request("case_01")          # touch the shared, immutable parts first

    errors: list[BaseException] = []
    results: list[int] = []

    def work(_):
        try:
            sc = ds.scopes("case_01")
            dels = ds.deliveries([s["scope_id"] for s in sc], as_of="2026-06-05")
            results.append(len(dels))
        except BaseException as exc:   # noqa: BLE001 - surfaced below
            errors.append(exc)

    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        list(pool.map(work, range(WORKERS * 2)))

    assert not errors, f"dataset failed across threads: {errors[:1]}"
    assert len(set(results)) == 1, "threads disagreed about the same query"


def test_execute_runs_cases_concurrently_and_saves_all(tmp_path):
    paths = RunPaths(tmp_path / "run")
    ids = [f"case_{i:02d}" for i in range(16)]
    seen_threads: set[str] = set()
    lock = threading.Lock()

    def solve(cid: str) -> dict:
        with lock:
            seen_threads.add(threading.current_thread().name)
        time.sleep(0.05)
        return {"case_id": cid, "rationale": "ok"}

    stats = execute(ids, paths, solve, workers=WORKERS)
    assert stats == {"solved": 16, "skipped": 0, "failed": 0}
    assert len(seen_threads) > 1, "did not actually run in parallel"
    for cid in ids:
        assert paths.case_file(cid).exists()


def test_execute_resumes_and_does_not_redo_saved_cases(tmp_path):
    paths = RunPaths(tmp_path / "run")
    ids = [f"case_{i:02d}" for i in range(8)]
    execute(ids[:4], paths, lambda c: {"case_id": c}, workers=4)

    solved: list[str] = []
    lock = threading.Lock()

    def solve(cid):
        with lock:
            solved.append(cid)
        return {"case_id": cid}

    stats = execute(ids, paths, solve, workers=4)
    assert stats["skipped"] == 4
    assert stats["solved"] == 4
    assert sorted(solved) == ids[4:], "a finished case was solved twice"


def test_execute_continue_on_error_keeps_going(tmp_path):
    paths = RunPaths(tmp_path / "run")
    ids = [f"case_{i:02d}" for i in range(12)]

    def solve(cid):
        if cid in ("case_03", "case_07"):
            raise RuntimeError("boom")
        return {"case_id": cid}

    stats = execute(ids, paths, solve, workers=WORKERS, on_error="continue")
    assert stats["failed"] == 2
    assert stats["solved"] == 10
    assert not paths.case_file("case_03").exists()


def test_execute_stop_on_error_reraises_and_keeps_finished_work(tmp_path):
    paths = RunPaths(tmp_path / "run")
    ids = [f"case_{i:02d}" for i in range(12)]

    def solve(cid):
        if cid == "case_05":
            raise RuntimeError("boom")
        time.sleep(0.02)
        return {"case_id": cid}

    with pytest.raises(RuntimeError, match="boom"):
        execute(ids, paths, solve, workers=4, on_error="stop")
    # Whatever finished before the failure must still be on disk, so a rerun
    # resumes instead of starting over.
    assert any(paths.case_file(c).exists() for c in ids)


def test_progress_callback_reports_each_case_once(tmp_path):
    paths = RunPaths(tmp_path / "run")
    ids = [f"case_{i:02d}" for i in range(10)]
    seen: list[str] = []
    lock = threading.Lock()

    def progress(stats, case_id, outcome):
        with lock:
            seen.append(case_id)

    execute(ids, paths, lambda c: {"case_id": c}, workers=5, progress=progress)
    assert sorted(seen) == ids


@pytest.mark.parametrize("headers,expected", [
    ({"Retry-After": "7"}, 7.0),
    ({"retry-after": "0"}, 0.0),
    ({"Retry-After": "not-a-number"}, None),
    ({"X-RateLimit-Reset": "12"}, 12.0),
    ({}, None),
])
def test_retry_after_parsing(headers, expected):
    got = _retry_after_seconds(headers)
    if expected is None:
        assert got is None
    else:
        assert got == pytest.approx(expected, abs=0.5)


def test_retry_after_accepts_epoch_milliseconds():
    import time as _t
    ms = (_t.time() + 30) * 1000
    got = _retry_after_seconds({"X-RateLimit-Reset": str(int(ms))})
    assert got == pytest.approx(30, abs=3)


class _FakeResp:
    def __init__(self, status, text="", headers=None):
        self.status_code = status
        self.text = text
        self.headers = headers or {}

    def json(self):
        return json.loads(self.text)


def _client(responses):
    """A client whose POSTs replay a scripted list, with no real session."""
    from agent.config import Settings
    from agent.llm_client import OpenRouterClient
    from agent.usage_ledger import UsageLedger
    import tempfile

    st = Settings(api_key="k", app_title="t", app_url="u", profile="prod",
                  text_model="m", vision_model="v")
    tmp = Path(tempfile.mkdtemp()) / "l.jsonl"
    c = OpenRouterClient(st, UsageLedger(tmp, "r"), max_attempts=4)
    c.bucket.refill_per_sec = 1e6          # don't throttle the test
    calls = {"n": 0}

    class Sess:
        def post(self, *a, **k):
            i = calls["n"]
            calls["n"] += 1
            return responses[min(i, len(responses) - 1)]

    c._local.session = Sess()
    import agent.llm_client as mod
    mod.time.sleep = lambda *_: None       # no real backoff in tests
    return c, calls


OK_BODY = json.dumps({"model": "m", "id": "gen-1",
                      "choices": [{"message": {"content": "hi"}}],
                      "usage": {"prompt_tokens": 1, "completion_tokens": 1}})

IN_FLIGHT_402 = json.dumps({"error": {
    "message": "This request would exceed your available credits given your "
               "current in-flight requests. Retry after in-flight requests "
               "settle, or add credits.",
    "code": 402, "metadata": {"reason": "in_flight_budget_exhausted"}}})


def test_in_flight_402_is_retried_and_can_succeed():
    """The full run lost 9 cases to this: the provider reserves budget per
    concurrent call and refuses one that would overcommit, saying to retry
    once in-flight requests settle. Treating it as fatal throws away a case
    that would have succeeded moments later."""
    c, calls = _client([_FakeResp(402, IN_FLIGHT_402), _FakeResp(200, OK_BODY)])
    body = c.chat([{"role": "user", "content": "x"}], purpose="tool_turn")
    assert body["id"] == "gen-1"
    assert calls["n"] == 2, "should have retried the 402 exactly once"


def test_a_genuine_out_of_credit_402_still_fails_without_retrying():
    from agent.llm_client import RateLimitExhausted
    hard = json.dumps({"error": {"message": "Insufficient credits.",
                                 "code": 402}})
    c, calls = _client([_FakeResp(402, hard)])
    with pytest.raises(RateLimitExhausted):
        c.chat([{"role": "user", "content": "x"}], purpose="tool_turn")
    assert calls["n"] == 1, "a hard 402 must not be retried"


def test_failure_message_reports_the_real_attempt_count():
    """It used to interpolate max_attempts, so a call that broke immediately
    still claimed five attempts -- misleading when diagnosing a run."""
    from agent.llm_client import RateLimitExhausted
    hard = json.dumps({"error": {"message": "Insufficient credits.",
                                 "code": 402}})
    c, _ = _client([_FakeResp(402, hard)])
    with pytest.raises(RateLimitExhausted, match=r"after 1 attempt\(s\)"):
        c.chat([{"role": "user", "content": "x"}], purpose="tool_turn")


def test_a_429_is_retried_up_to_the_limit_then_reports_that_count():
    from agent.llm_client import RateLimitExhausted
    c, calls = _client([_FakeResp(429, "slow down")])
    with pytest.raises(RateLimitExhausted, match=r"after 4 attempt\(s\)"):
        c.chat([{"role": "user", "content": "x"}], purpose="tool_turn")
    assert calls["n"] == 4


def test_every_attempt_including_failures_reaches_the_ledger():
    c, _ = _client([_FakeResp(402, IN_FLIGHT_402), _FakeResp(200, OK_BODY)])
    c.chat([{"role": "user", "content": "x"}], purpose="tool_turn")
    rows = list(c.ledger.read())
    assert [r.status for r in rows] == [402, 200]
    assert [r.ok for r in rows] == [False, True]
