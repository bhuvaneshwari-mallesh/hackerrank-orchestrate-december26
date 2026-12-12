"""Runtime configuration. Model slugs are pinned explicitly; nothing defaults."""
from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

REPO_ROOT = Path(__file__).resolve().parents[2]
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
PAID_PRICING = {
    "nvidia/nemotron-3-ultra-550b-a55b": {"prompt": 0.0000003, "completion": 0.0000012},
    "nvidia/nemotron-3.5-super-vl": {"prompt": 0.00000015, "completion": 0.00000047},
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


def estimate_cost_usd(model: str, prompt_tokens: int, completion_tokens: int) -> float | None:
    """Estimated paid-tier cost for a call, even when it was actually free.
    Returns None for a model with no recorded paid pricing (e.g. the free-only
    fallback)."""
    rates = PAID_PRICING.get(model.removesuffix(":free"))
    if not rates:
        return None
    return round(prompt_tokens * rates["prompt"] + completion_tokens * rates["completion"], 8)
