"""Game API client. Endpoints are placeholders until we get the real API."""
import os
import time
import httpx


class GameClient:
    def __init__(self):
        self.http = httpx.Client(
            base_url=os.environ["GAME_URL"],
            headers={"Authorization": f"Bearer {os.environ['TEAM_TOKEN']}"},
            timeout=httpx.Timeout(5.0, connect=3.0),
            limits=httpx.Limits(max_keepalive_connections=10, keepalive_expiry=60),
        )

    def _call(self, method: str, path: str, **kw):
        delay = 0.2
        for attempt in range(6):  # survives short Wi-Fi drops (~6 s total)
            try:
                r = self.http.request(method, path, **kw)
                r.raise_for_status()
                return r.json()
            except (httpx.TransportError, httpx.HTTPStatusError) as e:
                if isinstance(e, httpx.HTTPStatusError) and e.response.status_code < 500:
                    raise
                print(f"[client] {method} {path} failed ({e!r}), retry {attempt + 1}")
                time.sleep(delay)
                delay = min(delay * 2, 2.0)
        raise RuntimeError(f"{method} {path} kept failing")

    # TODO: replace with the real endpoints and shapes.
    def state(self) -> dict:
        return self._call("GET", "/state")

    def order(self, side: str, qty: int, price: float) -> dict:
        return self._call("POST", "/orders", json={"side": side, "qty": qty, "price": price})
