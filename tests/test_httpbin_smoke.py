"""Example smoke tests against httpbin (default ``API_BASE_URL``).

Replace with your service-specific tests under ``tests/`` and optional
clients in ``api/``.
"""

import pytest

from utils import load_json


@pytest.mark.smoke
def test_get_returns_200(api_client):
    # Payloads and assertions live in `test_data/` to keep tests readable.
    data = load_json("httpbin_get.json")

    r = api_client.get("/get", params={"q": "pytest"})
    assert r.status_code == data["expected"]["status_code"]
    body = r.json()
    assert body.get("args", {}).get("q") == data["expected"]["args_q"]


@pytest.mark.smoke
def test_post_json_roundtrip(api_client):
    data = load_json("httpbin_post.json")
    payload = data["payload"]
    r = api_client.post("/post", json=payload)
    assert r.status_code == data["expected"]["status_code"]
    assert r.json().get("json") == payload
