"""Pytest fixtures shared across API tests."""

from __future__ import annotations

import pytest
import requests

from api import BaseApiClient
from utils.config import get_settings


@pytest.fixture(scope="session")
def settings():
    return get_settings()


@pytest.fixture(scope="session")
def api_session() -> requests.Session:
    """One HTTP session per test session (connection pooling)."""
    with requests.Session() as s:
        yield s


@pytest.fixture
def api_client(settings, api_session: requests.Session) -> BaseApiClient:
    """API client bound to configured base URL and shared session."""
    return BaseApiClient(
        settings.base_url,
        session=api_session,
        timeout=settings.request_timeout_s,
    )
