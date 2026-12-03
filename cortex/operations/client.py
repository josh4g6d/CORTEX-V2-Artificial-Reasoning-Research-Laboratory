"""Headless requests to a running local CORTEX instance."""

from __future__ import annotations

import json
import time
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlencode
from urllib.request import Request, build_opener, ProxyHandler, HTTPRedirectHandler


class _NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


class LabClient:
    def __init__(self, port=8740, timeout=60):
        if not 1024 <= port <= 65535:
            raise ValueError("port must be between 1024 and 65535")
        self.base = f"http://127.0.0.1:{port}/api"
        self.transport = build_opener(ProxyHandler({}), _NoRedirect())
        self.timeout = timeout

    def request(self, path, body=None, query=None):
        if not path.startswith("/") or ".." in path or "?" in path:
            raise ValueError("invalid local API route")
        url = self.base + path
        if query:
            url += "?" + urlencode({k: v for k, v in query.items() if v is not None})
        headers = {"Accept": "application/json"}
        data = None
        if body is not None:
            headers["Content-Type"] = "application/json"
            data = json.dumps(body, allow_nan=False).encode()
        try:
            with self.transport.open(
                Request(url, data=data, headers=headers), timeout=self.timeout
            ) as res:
                return json.load(res)
        except HTTPError as e:
            reason = e.read(4096).decode("utf-8", errors="replace")
            raise ValueError(f"Local API returned {e.code}: {reason}") from e
        except URLError as e:
            raise ConnectionError(
                f"Start CORTEX on port {url.split('/')[2]} before using this command."
            ) from e

    def follow(self, run_id, progress=None):
        last = 0
        while True:
            record = self.request("/runs/" + quote(run_id, safe=""))
            for event in record["events"]:
                if event["seq"] > last:
                    last = event["seq"]
                    if progress:
                        progress(event)
            if record["status"].lower() in {
                "completed",
                "cancelled",
                "failed",
                "interrupted",
            }:
                return record
            time.sleep(0.25)
