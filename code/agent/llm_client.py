"""OpenRouter client. Pinned slugs, token-bucket throttle, backoff on 429/5xx,
and every call written to the UsageLedger."""
from __future__ import annotations

import random
import threading
import time
from typing import Any

import requests

from .config import FREE_TIER_RPM, PAID_RPM, OPENROUTER_BASE_URL, Settings, estimate_cost_usd
from .usage_ledger import UsageLedger


class RateLimitExhausted(RuntimeError):
    """Raised when backoff is exhausted; the runner checkpoints and stops."""


class TokenBucket:
    def __init__(self, rate_per_min: int):
        self.capacity = max(1, rate_per_min)
        self.tokens = float(self.capacity)
        self.refill_per_sec = self.capacity / 60.0
        self.updated = time.monotonic()
        self._lock = threading.Lock()

    def take(self) -> None:
        while True:
            with self._lock:
                now = time.monotonic()
                self.tokens = min(
                    self.capacity, self.tokens + (now - self.updated) * self.refill_per_sec
                )
                self.updated = now
                if self.tokens >= 1.0:
                    self.tokens -= 1.0
                    return
                wait = (1.0 - self.tokens) / self.refill_per_sec
            time.sleep(min(wait, 5.0))


class OpenRouterClient:
    def __init__(
        self,
        settings: Settings,
        ledger: UsageLedger,
        rpm: int | None = None,
        max_attempts: int = 5,
        timeout: int = 180,
        workers: int = 1,
    ):
        self.settings = settings
        self.ledger = ledger
        # prod has no :free daily cap, so it can run at the wider paid-tier rate.
        rpm = rpm or (PAID_RPM if settings.profile == "prod" else FREE_TIER_RPM)
        self.bucket = TokenBucket(rpm)
        self.max_attempts = max_attempts
        self.timeout = timeout
        self.workers = max(1, workers)
        # requests.Session is not documented as thread-safe, so each worker
        # thread gets its own, with a connection pool wide enough that eight
        # concurrent calls do not evict each other's keep-alive connections.
        self._local = threading.local()

    @property
    def session(self) -> requests.Session:
        """One Session per thread, created on first use by that thread."""
        sess = getattr(self._local, "session", None)
        if sess is None:
            sess = requests.Session()
            pool = max(10, self.workers * 2)
            adapter = requests.adapters.HTTPAdapter(
                pool_connections=pool, pool_maxsize=pool, max_retries=0)
            sess.mount("https://", adapter)
            sess.mount("http://", adapter)
            self._local.session = sess
        return sess

    def chat(
        self,
        messages: list[dict[str, Any]],
        *,
        purpose: str,
        case_id: str | None = None,
        model: str | None = None,
        tools: list[dict[str, Any]] | None = None,
        tool_choice: str | None = None,
        response_format: dict[str, Any] | None = None,
        temperature: float = 0.0,
        max_tokens: int | None = None,
        reasoning: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        model = model or self.settings.text_model
        payload: dict[str, Any] = {
            "model": model,
            "messages": messages,
            "temperature": temperature,
            # Makes OpenRouter return measured credit cost alongside token counts.
            "usage": {"include": True},
        }
        if reasoning:
            # This model reasons before answering and the reasoning is charged
            # against max_tokens, so it will spend the whole ceiling thinking
            # and return nothing. Capping the reasoning leaves room for the
            # answer and is far cheaper than raising the ceiling.
            payload["reasoning"] = reasoning
        if tools:
            payload["tools"] = tools
            payload["tool_choice"] = tool_choice or "auto"
        if response_format:
            payload["response_format"] = response_format
        if max_tokens:
            payload["max_tokens"] = max_tokens

        last_error = None
        attempts_made = 0
        for attempt in range(1, self.max_attempts + 1):
            attempts_made = attempt
            self.bucket.take()
            started = time.monotonic()
            status: int | None = None
            try:
                resp = self.session.post(
                    f"{OPENROUTER_BASE_URL}/chat/completions",
                    headers=self.settings.auth_headers(),
                    json=payload,
                    timeout=self.timeout,
                )
                status = resp.status_code
                latency_ms = int((time.monotonic() - started) * 1000)
                if status == 200:
                    body = resp.json()
                    # A provider that silently swapped the model invalidates the
                    # usage report, so surface it rather than accept it.
                    served = body.get("model")
                    if served and served.split("@")[0] != model:
                        self.ledger.record(
                            case_id=case_id, purpose=purpose, model=model,
                            provider="openrouter", attempt=attempt, status=status,
                            ok=False, latency_ms=latency_ms, prompt_tokens=None,
                            completion_tokens=None, total_tokens=None, cached_tokens=None,
                            reasoning_tokens=None, cost_usd=None, generation_id=body.get("id"),
                            error=f"model mismatch: asked {model}, served {served}",
                        )
                        raise RateLimitExhausted(
                            f"OpenRouter served {served} instead of pinned {model}"
                        )
                    usage = UsageLedger.usage_from_response(body)
                    # On "dev" (:free) this gives the paid-tier cost the same
                    # call would have incurred, so usage_report.md can state a
                    # real figure instead of leaving every dev row at $0.
                    est = estimate_cost_usd(
                        model, usage.get("prompt_tokens") or 0,
                        usage.get("completion_tokens") or 0,
                        usage.get("cached_tokens") or 0,
                    )
                    self.ledger.record(
                        case_id=case_id, purpose=purpose, model=model,
                        attempt=attempt, status=status, ok=True,
                        latency_ms=latency_ms, error=None,
                        estimated_paid_cost_usd=est, **usage,
                    )
                    return body
                body_text = resp.text[:300]
                last_error = f"HTTP {status}: {body_text}"
                # 402 in_flight_budget_exhausted is not "out of credit": the
                # provider reserves budget per concurrent request and refuses
                # one that would overcommit the remaining balance, telling the
                # caller to retry once in-flight requests settle. Treating it
                # as fatal loses a case that would have succeeded moments
                # later; a genuine out-of-credit 402 still fails, just after
                # the backoff.
                in_flight = ("in_flight" in body_text
                             or "in-flight" in body_text
                             or "in flight" in body_text)
                retryable = (status == 429 or status >= 500
                             or (status == 402 and in_flight))
                # The provider says how long to wait when it throttles; obeying
                # it beats guessing, and keeps concurrent workers from hammering
                # a limit that has already been hit.
                retry_after = _retry_after_seconds(resp.headers)
            except requests.RequestException as exc:
                latency_ms = int((time.monotonic() - started) * 1000)
                last_error = f"{type(exc).__name__}: {exc}"
                retryable = True
                retry_after = None

            self.ledger.record(
                case_id=case_id, purpose=purpose, model=model, provider="openrouter",
                attempt=attempt, status=status, ok=False, latency_ms=latency_ms,
                prompt_tokens=None, completion_tokens=None, total_tokens=None,
                cached_tokens=None, reasoning_tokens=None, cost_usd=None,
                generation_id=None, error=last_error,
            )
            if not retryable or attempt == self.max_attempts:
                break
            # Full jitter, not a fixed delay plus a little noise: with several
            # workers retrying at once, a narrow jitter band lets them
            # re-converge on the same moment and throttle each other again.
            # Each worker sleeps in its own thread, so this is per-worker.
            backoff = min(60.0, random.uniform(0, 2 ** attempt))
            if retry_after is not None:
                backoff = max(backoff, min(120.0, retry_after))
            time.sleep(backoff)

        raise RateLimitExhausted(
            f"{purpose} failed after {attempts_made} attempt(s): {last_error}")


def _retry_after_seconds(headers: Any) -> float | None:
    """Seconds to wait from a Retry-After or X-RateLimit-Reset header.

    Retry-After may be a delay in seconds or an HTTP date; reset headers may be
    epoch seconds or milliseconds. Anything unparseable returns None so the
    caller falls back to its own backoff.
    """
    if not headers:
        return None
    raw = headers.get("Retry-After") or headers.get("retry-after")
    if raw:
        try:
            return max(0.0, float(str(raw).strip()))
        except ValueError:
            try:
                from email.utils import parsedate_to_datetime
                when = parsedate_to_datetime(str(raw))
                if when is not None:
                    from datetime import datetime, timezone
                    now = datetime.now(timezone.utc)
                    if when.tzinfo is None:
                        when = when.replace(tzinfo=timezone.utc)
                    return max(0.0, (when - now).total_seconds())
            except (TypeError, ValueError):
                return None
    reset = (headers.get("X-RateLimit-Reset")
             or headers.get("x-ratelimit-reset"))
    if reset:
        try:
            val = float(str(reset).strip())
        except ValueError:
            return None
        # Heuristic: a value that large can only be epoch milliseconds.
        if val > 1e11:
            val /= 1000.0
        if val > 1e9:
            import time as _t
            return max(0.0, val - _t.time())
        return max(0.0, val)
    return None
