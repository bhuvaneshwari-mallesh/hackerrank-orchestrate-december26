"""Runtime configuration. Model slugs are pinned explicitly; nothing defaults."""
from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

def _find_root() -> Path:
    """The directory holding dataset/, found rather than assumed.

    In this checkout that is the repository root, two levels above this file
    (code/agent/config.py). But code.zip is published with the contents of
    code/ at its root, because SUBMISSION.md asks for evaluation/evaluation.md
    rather than code/evaluation/evaluation.md -- so once extracted this file
    sits one level shallower and a fixed parents[2] would point above the
    extraction directory, where no dataset/ exists. Walking up to whichever
    ancestor actually holds dataset/ works in both layouts, and ORCHESTRATE_ROOT
    overrides it for a dataset kept somewhere else entirely.
    """
    env = os.environ.get("ORCHESTRATE_ROOT")
    if env:
        return Path(env).expanduser().resolve()
    here = Path(__file__).resolve()
    for base in (*here.parents, Path.cwd().resolve(), *Path.cwd().resolve().parents):
        if (base / "dataset").is_dir():
            return base
    # Nothing found: fall back to the checkout layout so the paths are still
    # reportable, and let the caller fail on a missing file with a real path.
    return here.parents[2] if len(here.parents) > 2 else here.parent


REPO_ROOT = _find_root()
DATASET_DIR = REPO_ROOT / "dataset"
RUNS_DIR = REPO_ROOT / "runs"

# Pinned 2026-12-12 against https://openrouter.ai/api/v1/models.
# "dev" ($0 pricing, free-tier RPD caps) is for sample-request development.
# "prod" is the identical model, paid, for the final 500-case run -- no :free
# daily cap. A run must say which profile it used so usage_report.md is true.
MODELS = {
    "dev": {
        "text": "nvidia/nemotron-3-ultra-550b-a55b:free",
        "vision": "nvidia/nemotron-3.5-super-vl:free",
    },
    "prod": {
        "text": "nvidia/nemotron-3-ultra-550b-a55b",
        "vision": "nvidia/nemotron-3.5-super-vl",
    },
}

# Pricing confirmed live 2026-12-12 against /models (USD per token).
# Per-token list rates, as published by GET /api/v1/models. cache_read is the
# discounted rate for a prompt token served from the provider's cache; on these
# models it is 5x and 7.5x cheaper than a fresh prompt token, and the agent
# resends a growing conversation on every tool turn, so most prompt tokens in a
# run are cache reads. Pricing cached tokens at the full prompt rate overstates
# a run's cost several-fold.
PAID_PRICING = {
    "nvidia/nemotron-3-ultra-550b-a55b": {
        "prompt": 0.0000003, "completion": 0.0000012, "cache_read": 0.00000006},
    "nvidia/nemotron-3.5-super-vl": {
        "prompt": 0.00000015, "completion": 0.00000047, "cache_read": 0.00000002},
}

# Documented OpenRouter free-tier throttles. Verify against live headers before
# a dev run; "prod" has no :free daily cap, so the runner widens the bucket.
FREE_TIER_RPM = 20
FREE_TIER_RPD = 1000
PAID_RPM = 60

OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"


@dataclass(frozen=True)
class Settings:
    api_key: str
    app_title: str
    app_url: str
    profile: str
    text_model: str
    vision_model: str

    def auth_headers(self) -> dict[str, str]:
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }
        if self.app_title:
            headers["X-Title"] = self.app_title
        if self.app_url:
            headers["HTTP-Referer"] = self.app_url
        return headers


def load_settings(require_key: bool = True, profile: str | None = None) -> Settings:
    """Read .env from the repo root. The key is never logged or echoed.

    profile: "dev" (default) uses the :free slugs for sample/dev runs; "prod"
    uses the paid slugs for the submitted full-dataset run. Falls back to the
    OPENROUTER_PROFILE env var, then "dev" -- never silently to "prod"."""
    load_dotenv(REPO_ROOT / ".env")
    key = (os.environ.get("OPENROUTER_API_KEY") or "").strip()
    if require_key and not key:
        raise RuntimeError(
            "OPENROUTER_API_KEY is empty. Fill it in .env at the repository root "
            "(copy .env.example). The deterministic tool layer and its tests run "
            "without a key; only live model calls need one."
        )
    profile = profile or (os.environ.get("OPENROUTER_PROFILE") or "dev").strip().lower()
    if profile not in MODELS:
        raise RuntimeError(f"unknown profile {profile!r}; expected 'dev' or 'prod'")
    slugs = MODELS[profile]
    return Settings(
        api_key=key,
        app_title=(os.environ.get("OPENROUTER_APP_TITLE") or "").strip(),
        app_url=(os.environ.get("OPENROUTER_APP_URL") or "").strip(),
        profile=profile,
        text_model=slugs["text"],
        vision_model=slugs["vision"],
    )


def estimate_cost_usd(model: str, prompt_tokens: int, completion_tokens: int,
                      cached_tokens: int = 0) -> float | None:
    """Estimated paid-tier cost for a call, even when it was actually free.

    cached_tokens is the portion of prompt_tokens the provider served from
    cache; it is billed at the cheaper cache_read rate, so it is charged here
    at that rate and only the remainder at the full prompt rate. Returns None
    for a model with no recorded paid pricing.
    """
    rates = PAID_PRICING.get(model.removesuffix(":free"))
    if not rates:
        return None
    cached = max(0, min(int(cached_tokens or 0), int(prompt_tokens or 0)))
    fresh = max(0, int(prompt_tokens or 0) - cached)
    return round(
        fresh * rates["prompt"]
        + cached * rates.get("cache_read", rates["prompt"])
        + (completion_tokens or 0) * rates["completion"],
        8)
