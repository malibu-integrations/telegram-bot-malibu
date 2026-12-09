from __future__ import annotations

import os

MALIBU_API_BASE = "https://api.malibu.tech/v1"
MALIBU_DEFAULT_MODEL = "deepseek/deepseek-v4.1-flash"
MALIBU_TEE_MODEL = "deepseek/deepseek-v4.1-flash-uncensored-tee"
MALIBU_KEYS_URL = "https://malibu.tech/console/keys/?ref=ghtelegram"


def malibu_client_config(
    *,
    api_key: str | None = None,
    model: str = MALIBU_DEFAULT_MODEL,
    base_url: str | None = None,
) -> dict[str, str]:
    key = (api_key if api_key is not None else os.getenv("MALIBU_API_KEY", "")).strip()
    if not key:
        raise ValueError(f"MALIBU_API_KEY is required. Create one at {MALIBU_KEYS_URL}")
    return {
        "api_key": key,
        "base_url": (base_url or os.getenv("MALIBU_API_BASE") or MALIBU_API_BASE).rstrip("/"),
        "model": model,
    }
