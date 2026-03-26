"""Example smoke tests against httpbin (default ``API_BASE_URL``).

Replace with your service-specific tests under ``tests/`` and optional
clients in ``api/``.
"""

import pytest


@pytest.mark.smoke
def test_get_returns_200(api_client):
    r = api_client.get("/get", params={"q": "pytest"})
    assert r.status_code == 200
    body = r.json()
    assert body.get("args", {}).get("q") == "pytest"


@pytest.mark.smoke
def test_post_json_roundtrip(api_client):
    payload = {"name": "automation", "role": "qa"}
    r = api_client.post("/post", json=payload)
    assert r.status_code == 200
    assert r.json().get("json") == payload
