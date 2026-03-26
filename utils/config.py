"""Central configuration from environment variables."""

from __future__ import annotations

import os
from dataclasses import dataclass
from functools import lru_cache


@dataclass(frozen=True)
class Settings:
    """Application / test environment settings."""

    base_url: str
    request_timeout_s: float = 30.0

    @classmethod
    def from_env(cls) -> Settings:
        base = os.environ.get("API_BASE_URL", "https://httpbin.org").rstrip("/")
        timeout_raw = os.environ.get("API_TIMEOUT_S", "30")
        try:
            timeout = float(timeout_raw)
        except ValueError:
            timeout = 30.0
        return cls(base_url=base, request_timeout_s=timeout)


@lru_cache
def get_settings() -> Settings:
    """Cached settings instance for the test session."""
    return Settings.from_env()
