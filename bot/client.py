"""Bounded REST requests and a single authenticated SSE connection."""
import asyncio
from collections import deque
from concurrent.futures import ThreadPoolExecutor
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
        try:
            if isinstance(body, dict) and type(body.get("serverTimeMs")) is int:
                stamp, precision = body["serverTimeMs"], 1
            elif "date" in headers and not headers.get("age"):
                stamp, precision = parsedate_to_datetime(headers["date"]).timestamp() * 1000, 1000
            else:
                return
        except (ValueError, TypeError, OverflowError):
            return
        # The server timestamp was generated between send and receipt. Account
        # for the entire uncertainty, including asymmetric network latency.
        lower, upper = stamp - received, stamp + precision - sent
        if self.offsets:
            a, b = self.bounds
            if upper < a or b < lower:
                self.offsets.clear()  # A wall-clock jump invalidated the previous bounds.
        self.offsets.append((lower, upper))

    @property
    def rtt(self):
        return median(self.rtts) if self.rtts else self.prior_rtt

    @property
    def bounds(self):
        if not self.offsets:
            return -math.inf, math.inf
        return max(a for a, _ in self.offsets), min(b for _, b in self.offsets)

    @property
    def offset(self):
        return self.bounds[1] if self.offsets else 0

    def now(self):
        return epoch_ms() + self.offset


@dataclass
class Reply:
    status: int | None
    body: object = None
    headers: dict | None = None
    sent: bool = False  # True once bytes may have reached the server.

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


class AuthGate:
    """Share one credential retry budget across REST workers and the stream."""
    def __init__(self, trace):
        self.trace = trace
        self.lock = threading.Lock()
        self.generation = 0
        self.failures = 0
        self.retry_at = 0
        self.probing = False

    def begin(self, optional=False):
        with self.lock:
            if self.failures:
                if optional or self.failures >= 5 or self.probing or time.monotonic() < self.retry_at:
                    return None
                self.probing = True
            return self.generation

    def complete(self, generation, path, status, headers):
        with self.lock:
            if generation != self.generation:
                return  # Ignore replies from the batch already in flight.
            if status == 401 or headers.get("x-limit-budget") == "failed_authentication":
                self.generation += 1
                self.failures += 1
                self.retry_at = time.monotonic() + 20
                self.trace.error("authentication", f"HTTP {status} {path}, consecutive failures {self.failures}/5")
            elif status is not None:
                self.failures = 0
            elif self.probing:
                self.retry_at = time.monotonic() + 20
            self.probing = False

    def delay(self):
        with self.lock:
            if self.failures >= 5:
                raise AuthRejected("five consecutive team authentication failures")
            if self.failures:
                return max(.1 if self.probing else 0, self.retry_at - time.monotonic())
            return 0


class Client:
    write_parallelism = 6

    def __init__(self, config, trace):
        self.config = config
        self.trace = trace
        self.target = urlsplit(config.url)
        self.headers = {"X-Api-Key": config.key}
        self.clock = Clock()
        self.local = threading.local()
        self.auth = AuthGate(trace)
        self.stop_stream = threading.Event()
        self.reconnect_stream = threading.Event()
        self.stream_thread = None
        self.stream_socket = None
        self.read_slots = asyncio.Semaphore(12)
        self.write_pool = ThreadPoolExecutor(self.write_parallelism, thread_name_prefix="spice-write")
        self.write_slots = asyncio.Semaphore(self.write_parallelism)
        self.bid_pool = ThreadPoolExecutor(1, thread_name_prefix="spice-bid")
        self.bid_slot = asyncio.Semaphore(1)

    def close(self):
        self.stop_stream.set()
        if (sock := self.stream_socket) is not None:
            try:
                sock.shutdown(socket.SHUT_RDWR)
            except OSError:
                pass
        if self.stream_thread is not None:
            self.stream_thread.join(self.config.timeout + .2)
        self.write_pool.shutdown(cancel_futures=True)
        self.bid_pool.shutdown(cancel_futures=True)

    def connection(self, timeout):
        cls = http.client.HTTPSConnection if self.target.scheme == "https" else http.client.HTTPConnection
        conn = cls(self.target.hostname, self.target.port, timeout=timeout)
        try:
            conn.connect()
            conn.sock.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
        except OSError:
            conn.close()
            raise
        return conn

    def check_auth(self):
        return self.auth.delay()

    def exchange(self, method, path, body, deadline=None):
        optional = path == "/admin/supplier-links"
        generation = self.auth.begin(optional)
        if generation is None:
            return Reply(None), None
        status, response_headers = None, {}
        possibly_sent = False
        bid = method == "POST" and path == "/auction/bid"
        try:
            for attempt in range(2 if bid else 1):
                if deadline is not None and time.monotonic() >= deadline:
                    break
                request_id = uuid4().hex
                start, wall = time.monotonic(), epoch_ms()
                conn = getattr(self.local, "conn", None)
                reused = conn is not None and conn.sock is not None
                sent = False
                try:
                    if not reused:
                        conn = self.local.conn = self.connection(self.config.timeout)
                    headers = dict(self.headers)
                    payload = None
                    if body is not None:
                        headers["Content-Type"] = "application/json"
                        payload = json.dumps(body).encode()
                    if deadline is not None and time.monotonic() >= deadline:
                        break
                    self.trace.log("request", id=request_id, method=method, path=path, body=body)
                    sent = True
                    conn.request(method, path, body=payload, headers=headers)
                    response = conn.getresponse()
                    received = epoch_ms()
                    status = response.status
                    response_headers = {k.lower(): v for k, v in response.getheaders()}
                    # Bound a response that trickles bytes below the socket timeout.
                    chunks = bytearray()
                    while chunk := response.read1(65536):
                        chunks.extend(chunk)
                        if len(chunks) > 16 * 1024 * 1024 or time.monotonic() - start > self.config.timeout:
                            raise TimeoutError("response exceeded its size or time budget")
                    try:
                        parsed = json.loads(chunks) if chunks else None
                    except ValueError:
                        parsed = chunks.decode(errors="replace")
                    rtt = (time.monotonic() - start) * 1000
                    self.trace.log("response", id=request_id, method=method, path=path, status=status,
                                   body=parsed, headers=response_headers, rttMs=round(rtt, 2))
                    # A rejection of the resend cannot settle the first attempt.
                    if possibly_sent and status != 200:
                        return Reply(None, parsed, response_headers, sent=True), None
                    return Reply(status, parsed, response_headers, sent=True), (wall, received, rtt)
                except (OSError, http.client.HTTPException, ValueError) as exc:
                    if conn is not None:
                        conn.close()
                    self.local.conn = None
                    possibly_sent |= sent
                    self.trace.log("response", id=request_id, method=method, path=path, status=None,
                                   sent=sent, error=str(exc))
                    self.trace.error(path, exc)
                    if (not bid or attempt or not reused or status is not None
                            or not isinstance(exc, (http.client.RemoteDisconnected, ConnectionResetError,
                                                    ConnectionAbortedError, BrokenPipeError))):
                        break
            # The status is authoritative even when reading the response body failed.
            return Reply(status, headers=response_headers, sent=possibly_sent), None
        finally:
            if not optional:
                self.auth.complete(generation, path, status, response_headers)

    async def request(self, method, path, body=None, *, retry=False, deadline=None, bid_lane=False):
        if not path.startswith("/") or path.startswith("//") or "\r" in path or "\n" in path:
            raise ValueError("invalid policy action path")
        read = method == "GET"
        if bid_lane or (method == "POST" and path == "/auction/bid"):
            slots, pool = self.bid_slot, self.bid_pool
        elif read:
            slots, pool = self.read_slots, None
        else:
            slots, pool = self.write_slots, self.write_pool
        for attempt in range(2 if retry and read else 1):
            if self.check_auth():
                return Reply(None)
            wait = .15 if deadline is None else min(.15, deadline - time.monotonic())
            if wait <= 0:
                return Reply(None)
            try:
                await asyncio.wait_for(slots.acquire(), wait)
            except TimeoutError:
                self.trace.error(path, "HTTP worker unavailable")
                return Reply(None)
            exchange = asyncio.get_running_loop().run_in_executor(pool, self.exchange, method, path, body, deadline)
            exchange.add_done_callback(lambda _: slots.release())
            try:
                # A mutation needs the worker's actual send disposition. The
                # socket timeout and response size/time bounds limit its wait.
                if read:
                    response, timing = await asyncio.wait_for(asyncio.shield(exchange), self.config.timeout + .15)
                else:
                    response, timing = await asyncio.shield(exchange)
                if timing and read and response.status == 200 and path != "/admin/supplier-links":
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

        self.stream_thread = threading.Thread(target=self.stream, args=(publish,), daemon=True, name="spice-sse")
        self.stream_thread.start()

    def stream(self, publish):
        failures = 0
        attempts = deque()
        while not self.stop_stream.is_set():
            try:
                pause = self.check_auth()
            except AuthRejected:
                return  # The bot's main loop handles the terminal status.
            if pause:
                self.stop_stream.wait(pause)
                continue
            now = time.monotonic()
            while attempts and now - attempts[0] >= 60:
                attempts.popleft()
            if len(attempts) >= 12:
                self.stop_stream.wait(max(0, 60 - (now - attempts[0])))
                continue
            generation = self.auth.begin()
            if generation is None:
                continue
            attempts.append(now)
            conn = None
            status, headers = None, {}
            delay = 0
            request_id = uuid4().hex
            self.trace.log("request", id=request_id, method="GET", path="/stream")
            try:
                conn = self.connection(self.config.timeout)
                self.stream_socket = conn.sock
                if self.stop_stream.is_set():
                    return
                conn.request("GET", "/stream", headers=self.headers)
                response = conn.getresponse()
                status = response.status
                headers = {k.lower(): v for k, v in response.getheaders()}
                self.auth.complete(generation, "/stream", status, headers)
                if response.status == 200:
                    self.trace.log("response", id=request_id, method="GET", path="/stream",
                                   status=200, headers=headers)
                    # HTTPConnection can detach its socket when the response
                    # advertises Connection: close, even while SSE still owns it.
                    self.stream_socket.settimeout(20)
                    self.reconnect_stream.clear()
                    publish("_connect", None)
                    connected_at = time.monotonic()
                    self.read_stream(response, publish)
                    failures = 0 if time.monotonic() - connected_at >= 1 else failures + 1
                else:
                    raw = response.read(65536).decode(errors="replace")
                    self.trace.log("response", id=request_id, method="GET", path="/stream",
                                   status=response.status, headers=headers, body=raw)
                    failures += 1
                    if response.status == 500:
                        delay = 2.5
                    elif response.status == 429:
                        delay = Reply(429, headers=headers).retry_ms(5000) / 1000
            except (OSError, http.client.HTTPException, ValueError) as exc:
                self.trace.log("response", id=request_id, method="GET", path="/stream", status=None, error=str(exc))
                self.trace.error("/stream", exc)
                failures += 1
            finally:
                if status is None:
                    self.auth.complete(generation, "/stream", None, {})
                if conn is not None:
                    conn.close()
                self.stream_socket = None
                publish("_disconnect", None)
            if failures >= 2:
                delay = max(delay, min(2, (failures - 1) * .5))
            if delay and not self.stop_stream.is_set():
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
