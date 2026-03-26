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


@pytest.fixture(scope="session")
def reqres_client(settings, api_session: requests.Session) -> BaseApiClient:
    """
    Client for https://reqres.in using public endpoints (no authentication headers).
    """
    return BaseApiClient(
        "https://reqres.in",
        session=api_session,
        timeout=settings.request_timeout_s,
    )


@pytest.fixture(scope="session")
def reqres_public_access(reqres_client: BaseApiClient) -> None:
    """
    ReqRes is a public demo API, but some networks may be blocked by upstream WAF/CDN.

    If we receive a 403 "Just a moment..." (Cloudflare), skip the ReqRes tests rather than failing.
    """

    resp = reqres_client.get("/api/users", params={"page": 1})
    if resp.status_code == 403:
        body = resp.text.lower() if resp.text else ""
        if "just a moment" in body or "cloudflare" in body or "access denied" in body:
            pytest.skip("ReqRes is blocked in this environment (403 from upstream). Tests are skipped without authentication.")
        pytest.skip(f"ReqRes returned 403 (public access unavailable): {resp.text[:200]!r}")
