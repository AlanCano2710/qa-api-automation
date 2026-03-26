# QA API automation

Python API test suite using **pytest** and **requests**, with a small client layer and environment-driven configuration.

## Layout

| Path | Purpose |
|------|---------|
| `api/` | HTTP clients (thin wrappers, one module per service or resource group) |
| `utils/` | Config, helpers, shared assertions |
| `tests/` | Test modules and `conftest.py` fixtures |
| `test_data/` | JSON request inputs and expected values for tests |

## Setup

1. Create and activate a virtual environment (recommended).

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Optional: copy `.env.example` to `.env` and load it in your shell, or set variables directly:

- `API_BASE_URL` — API root (default: `https://httpbin.org` for the sample tests)
- `API_TIMEOUT_S` — request timeout in seconds (default: `30`)

Note: `reqres.in` tests use public endpoints only and will be skipped if the upstream blocks requests in your network (e.g., Cloudflare `403`).

## Run tests

```bash
pytest
```

HTML report (requires `pytest-html`):

```bash
pytest --html=report.html --self-contained-html
```

Run only smoke tests:

```bash
pytest -m smoke
```

## Practices used

- **Session-scoped `requests.Session`** in fixtures for connection reuse
- **`BaseApiClient`** for base URL, timeouts, and consistent calls
- **Environment-based config** via `utils.config` (no secrets in code)
- **Markers** (`smoke`, `regression`) registered in `pytest.ini`
- **Strict markers** to avoid typos in `@pytest.mark.*`

## Next steps

- Add `api/your_service.py` with typed methods for real endpoints
- Point `API_BASE_URL` at your API (staging, mock server, etc.)
- Add auth fixtures (tokens from env or token endpoint) in `conftest.py`
