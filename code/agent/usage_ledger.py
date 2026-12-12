"""Append-only usage ledger. Every token count is read off the API response;
nothing here is hand-entered. usage_report.md is generated from this file."""
from __future__ import annotations

import json
import threading
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterator


@dataclass
class CallRecord:
    ts: str
    run_id: str
    case_id: str | None
    purpose: str               # interpret | tool_turn | vision | rationale
    model: str
    provider: str
    attempt: int
    status: int | None
    ok: bool
    latency_ms: int
    prompt_tokens: int | None
    completion_tokens: int | None
    total_tokens: int | None
    cached_tokens: int | None
    reasoning_tokens: int | None
    cost_usd: float | None      # OpenRouter's measured credit cost, not an estimate
    estimated_paid_cost_usd: float | None = None  # paid-tier estimate, even on :free
    generation_id: str | None
    error: str | None = None
    extra: dict[str, Any] = field(default_factory=dict)


class UsageLedger:
    """JSONL, one row per model call. Safe for concurrent writers in-process."""

    def __init__(self, path: Path, run_id: str):
        self.path = Path(path)
        self.run_id = run_id
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self._lock = threading.Lock()

    def record(self, **kwargs: Any) -> CallRecord:
        kwargs.setdefault("ts", datetime.now(timezone.utc).isoformat(timespec="milliseconds"))
        kwargs.setdefault("run_id", self.run_id)
        rec = CallRecord(**kwargs)
        line = json.dumps(asdict(rec), ensure_ascii=False, separators=(",", ":"))
        with self._lock:
            with self.path.open("a", encoding="utf-8", newline="\n") as fh:
                fh.write(line + "\n")
        return rec

    def read(self) -> Iterator[CallRecord]:
        if not self.path.exists():
            return iter(())
        def gen() -> Iterator[CallRecord]:
            with self.path.open(encoding="utf-8") as fh:
                for line in fh:
                    line = line.strip()
                    if line:
                        yield CallRecord(**json.loads(line))
        return gen()

    @staticmethod
    def usage_from_response(body: dict[str, Any]) -> dict[str, Any]:
        """Pull token counts and measured cost out of an OpenRouter response."""
        u = body.get("usage") or {}
        details = u.get("prompt_tokens_details") or {}
        comp_details = u.get("completion_tokens_details") or {}
        return {
            "prompt_tokens": u.get("prompt_tokens"),
            "completion_tokens": u.get("completion_tokens"),
            "total_tokens": u.get("total_tokens"),
            "cached_tokens": details.get("cached_tokens"),
            "reasoning_tokens": comp_details.get("reasoning_tokens"),
            "cost_usd": u.get("cost"),
            "generation_id": body.get("id"),
            "provider": body.get("provider") or "openrouter",
        }
