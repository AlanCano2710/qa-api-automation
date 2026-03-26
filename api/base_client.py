"""Thin wrapper around ``requests`` with a shared session and base URL."""

from __future__ import annotations

from typing import Any
from urllib.parse import urljoin

import requests
from requests import Response, Session


class BaseApiClient:
    """Reusable client: one Session per instance, consistent timeouts and URL joining."""

    def __init__(
        self,
        base_url: str,
        *,
        session: Session | None = None,
        timeout: float = 30.0,
        default_headers: dict[str, str] | None = None,
    ) -> None:
        self._base_url = base_url.rstrip("/") + "/"
        self._session = session or requests.Session()
        self._timeout = timeout
        if default_headers:
            self._session.headers.update(default_headers)

    @property
    def session(self) -> Session:
        return self._session

    def _url(self, path: str) -> str:
        return urljoin(self._base_url, path.lstrip("/"))

    def request(
        self,
        method: str,
        path: str,
        *,
        params: dict[str, Any] | None = None,
        json: Any = None,
        data: Any = None,
        headers: dict[str, str] | None = None,
        **kwargs: Any,
    ) -> Response:
        url = self._url(path)
        return self._session.request(
            method,
            url,
            params=params,
            json=json,
            data=data,
            headers=headers,
            timeout=kwargs.pop("timeout", self._timeout),
            **kwargs,
        )

    def get(self, path: str, **kwargs: Any) -> Response:
        return self.request("GET", path, **kwargs)

    def post(self, path: str, **kwargs: Any) -> Response:
        return self.request("POST", path, **kwargs)

    def put(self, path: str, **kwargs: Any) -> Response:
        return self.request("PUT", path, **kwargs)

    def patch(self, path: str, **kwargs: Any) -> Response:
        return self.request("PATCH", path, **kwargs)

    def delete(self, path: str, **kwargs: Any) -> Response:
        return self.request("DELETE", path, **kwargs)
