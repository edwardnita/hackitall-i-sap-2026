"""Bounded REST requests and a single authenticated SSE connection."""
import asyncio
from collections import deque
from dataclasses import dataclass
from email.utils import parsedate_to_datetime
import http.client
import json
import math
import socket
from statistics import median
import threading
import time
from urllib.parse import urlsplit
from uuid import uuid4


def epoch_ms():
    return time.time_ns() / 1_000_000


class Clock:
    def __init__(self):
        self.offsets = deque(maxlen=32)
        self.rtts = deque(maxlen=24)
        self.prior_rtt = 0

    def observe(self, sent, received, rtt, headers, body):
        self.rtts.append(rtt)
        midpoint = (sent + received) / 2
        try:
            if isinstance(body, dict) and type(body.get("serverTimeMs")) is int:
                offset = body["serverTimeMs"] - midpoint
                self.offsets.append((offset, offset))
            elif "date" in headers:
                lower = parsedate_to_datetime(headers["date"]).timestamp() * 1000 - midpoint
                self.offsets.append((lower, lower + 999))
        except (ValueError, TypeError, OverflowError):
            pass

    @property
    def rtt(self):
        return median(self.rtts) if self.rtts else self.prior_rtt

    @property
    def offset(self):
        if not self.offsets:
            return 0
        lower = sorted(a for a, _ in self.offsets)
        upper = sorted(b for _, b in self.offsets)
        # Date has one-second resolution. Overlapping intervals narrow as samples
        # straddle second boundaries. Trim a few outliers from asymmetric trips.
        trim = len(lower) // 10
        a, b = lower[-1 - trim], upper[trim]
        if a <= b:
            return min(max(0, a), b) if b - a > 300 else (a + b) / 2
        return median((a + b) / 2 for a, b in self.offsets)

    def now(self):
        return epoch_ms() + self.offset


@dataclass
class Reply:
    status: int | None
    body: object = None
    headers: dict | None = None

    def retry_ms(self, fallback):
        if isinstance(self.body, dict) and type(self.body.get("retryAfterMs")) is int:
            return max(0, self.body["retryAfterMs"])
        try:
            delay = float((self.headers or {})["retry-after"]) * 1000
            return max(0, delay) if math.isfinite(delay) else fallback
        except (KeyError, ValueError):
            return fallback


class AuthRejected(Exception):
    pass


class Client:
    def __init__(self, config, trace):
        self.config = config
        self.trace = trace
        self.target = urlsplit(config.url)
        self.headers = {"X-Api-Key": config.key}
        self.clock = Clock()
        self.local = threading.local()
        self.auth_failed = threading.Event()
        self.stop_stream = threading.Event()
        self.reconnect_stream = threading.Event()
        self.read_slots = asyncio.Semaphore(12)

    def connection(self, timeout):
        cls = http.client.HTTPSConnection if self.target.scheme == "https" else http.client.HTTPConnection
        conn = cls(self.target.hostname, self.target.port, timeout=timeout)
        conn.connect()
        conn.sock.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
        return conn

    def auth(self, status, path, headers):
        if status in (401, 403) or headers.get("x-limit-budget") == "failed_authentication":
            self.auth_failed.set()
            self.trace.error("AUTH STOP", f"HTTP {status} {path}")

    def check_auth(self):
        if self.auth_failed.is_set():
            raise AuthRejected("team authentication or authorization failed")

    def exchange(self, method, path, body):
        request_id = uuid4().hex
        start, wall = time.monotonic(), epoch_ms()
        self.trace.log("request", id=request_id, method=method, path=path, body=body)
        conn = getattr(self.local, "conn", None)
        try:
            if conn is None:
                conn = self.local.conn = self.connection(self.config.timeout)
            headers = dict(self.headers)
            payload = None
            if body is not None:
                headers["Content-Type"] = "application/json"
                payload = json.dumps(body).encode()
            conn.request(method, path, body=payload, headers=headers)
            response = conn.getresponse()
            headers = {k.lower(): v for k, v in response.getheaders()}
            self.auth(response.status, path, headers)
            # Bound a response that trickles bytes without triggering the socket timeout.
            chunks = bytearray()
            while chunk := response.read1(65536):
                chunks.extend(chunk)
                if len(chunks) > 16 * 1024 * 1024 or time.monotonic() - start > self.config.timeout:
                    raise TimeoutError("response exceeded its size or time budget")
            raw = bytes(chunks)
            try:
                parsed = json.loads(raw) if raw else None
            except (ValueError, UnicodeError):
                parsed = raw.decode(errors="replace")
            received = epoch_ms()
            rtt = (time.monotonic() - start) * 1000
            self.trace.log("response", id=request_id, method=method, path=path, status=response.status,
                           body=parsed, headers=headers, rttMs=round(rtt, 2))
            return Reply(response.status, parsed, headers), (wall, received, rtt)
        except (OSError, http.client.HTTPException, ValueError) as exc:
            if conn is not None:
                conn.close()
            self.local.conn = None
            self.trace.log("response", id=request_id, method=method, path=path, status=None, error=str(exc))
            self.trace.error(path, exc)
            return Reply(None), None

    async def request(self, method, path, body=None, *, retry=False):
        if not path.startswith("/") or path.startswith("//") or "\r" in path or "\n" in path:
            raise ValueError("invalid policy action path")
        for attempt in range(2 if retry and method == "GET" else 1):
            self.check_auth()
            try:
                await asyncio.wait_for(self.read_slots.acquire(), .15)
                exchange = asyncio.get_running_loop().run_in_executor(None, self.exchange, method, path, body)
                exchange.add_done_callback(lambda _: self.read_slots.release())
                response, timing = await asyncio.wait_for(asyncio.shield(exchange), self.config.timeout + .15)
                if timing and method == "GET":
                    self.clock.observe(*timing, response.headers, response.body)
            except TimeoutError:
                self.trace.error(path, "HTTP deadline exceeded")
                response = Reply(None)
            self.check_auth()
            if response.status not in (None, 502, 503, 504) or attempt:
                break
        return response

    def start_stream(self, queue):
        loop = asyncio.get_running_loop()

        def publish(event, data):
            def deliver():
                if queue.full():
                    while not queue.empty():
                        queue.get_nowait()
                    self.reconnect_stream.set()
                    queue.put_nowait(("_overflow", None, epoch_ms()))
                queue.put_nowait((event, data, epoch_ms()))
            if not self.stop_stream.is_set():
                try:
                    loop.call_soon_threadsafe(deliver)
                except RuntimeError:
                    pass

        threading.Thread(target=self.stream, args=(publish,), daemon=True, name="spice-sse").start()

    def stream(self, publish):
        delay = 1
        while not self.stop_stream.is_set() and not self.auth_failed.is_set():
            conn = None
            request_id = uuid4().hex
            self.trace.log("request", id=request_id, method="GET", path="/stream")
            try:
                conn = self.connection(self.config.timeout)
                conn.request("GET", "/stream", headers=self.headers)
                response = conn.getresponse()
                headers = {k.lower(): v for k, v in response.getheaders()}
                self.auth(response.status, "/stream", headers)
                if response.status == 200:
                    self.trace.log("response", id=request_id, method="GET", path="/stream",
                                   status=200, headers=headers)
                    if conn.sock is not None:
                        conn.sock.settimeout(20)
                    self.reconnect_stream.clear()
                    publish("_connect", None)
                    self.read_stream(response, publish)
                    delay = 1
                else:
                    raw = response.read(65536).decode(errors="replace")
                    self.trace.log("response", id=request_id, method="GET", path="/stream",
                                   status=response.status, headers=headers, body=raw)
                    delay = max(60 if response.status == 500 else 1,
                                Reply(response.status, headers=headers).retry_ms(0) / 1000)
            except (OSError, http.client.HTTPException, ValueError) as exc:
                self.trace.log("response", id=request_id, method="GET", path="/stream", status=None, error=str(exc))
                self.trace.error("/stream", exc)
                delay = min(max(delay, 1) * 2, 20)
            finally:
                if conn is not None:
                    conn.close()
                publish("_disconnect", None)
            self.stop_stream.wait(delay)

    def read_stream(self, response, publish):
        event, lines = None, []
        while not self.stop_stream.is_set() and not self.reconnect_stream.is_set():
            raw = response.readline(4 * 1024 * 1024 + 1)
            if not raw:
                return
            if len(raw) > 4 * 1024 * 1024:
                raise ValueError("oversized SSE line")
            line = raw.decode().rstrip("\r\n")
            if not line:
                if event and lines:
                    try:
                        data = json.loads("\n".join(lines))
                    except ValueError as exc:
                        self.trace.error(event, exc)
                    else:
                        self.trace.log("stream", event=event, body=data)
                        publish(event, data)
                event, lines = None, []
            elif line.startswith("event:"):
                event = line[6:].lstrip(" ")
            elif line.startswith("data:"):
                lines.append(line[5:].lstrip(" "))
