"""Local test rig helpers. Reads the kit's demo admin secret and team keys at run time
(env vars first, then the organisers' kit files), so nothing secret lives in this repo."""
import http.client, json, os, re, socket, threading, time

KIT = os.environ.get("SPICE_KIT", "/home/eduard/Desktop/ai_server/SpiceRush")


def admin_secret():
    if os.environ.get("SPICE_ADMIN_SECRET"):
        return os.environ["SPICE_ADMIN_SECRET"]
    text = open(os.path.join(KIT, "game-server/src/main/resources/application-local.yml")).read()
    return re.search(r"secret:\s*\$\{ADMIN_SECRET:([^}]+)\}", text).group(1)


def team_keys():
    """{team name: api key} for the seeded local demo teams, in README order."""
    text = open(os.path.join(KIT, "README.md")).read()
    return dict(re.findall(r"^\|\s*(Team \w+)\s*\|\s*`([^`]+)`\s*\|", text, re.M))


class Conn:
    """One keep-alive connection per thread, no Nagle delay. call() returns (status, body, ms, headers)."""

    def __init__(self, host, port):
        self.host, self.port, self.local = host, port, threading.local()

    def _conn(self):
        c = getattr(self.local, "c", None)
        if c is None:
            c = http.client.HTTPConnection(self.host, self.port, timeout=10)
            c.connect()
            c.sock.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
            self.local.c = c
        return c

    def call(self, method, path, headers, body=None):
        data = json.dumps(body).encode() if body is not None else None
        h = dict(headers)
        if data is not None:
            h["Content-Type"] = "application/json"
        t0 = time.perf_counter()
        for attempt in (0, 1):
            try:
                c = self._conn()
                c.request(method, path, body=data, headers=h)
                r = c.getresponse()
                raw = r.read()
                break
            except (http.client.HTTPException, OSError):
                self.local.c = None
                if attempt:
                    raise
        ms = (time.perf_counter() - t0) * 1000
        try:
            parsed = json.loads(raw) if raw else None
        except ValueError:
            parsed = raw.decode(errors="replace")
        return r.status, parsed, ms, dict(r.getheaders())


def sse(host, port, key, on_event):
    """Blocking SSE reader: on_event(name, data, epoch_seconds_received)."""
    c = http.client.HTTPConnection(host, port, timeout=120)
    c.request("GET", "/stream", headers={"X-Api-Key": key, "Accept": "text/event-stream"})
    r = c.getresponse()
    ev = None
    while True:
        line = r.readline()
        if not line:
            return
        now = time.time()
        line = line.decode().rstrip("\r\n")
        if line.startswith("event:"):
            ev = line[6:].strip()
        elif line.startswith("data:") and ev:
            try:
                d = json.loads(line[5:].strip())
            except ValueError:
                d = line[5:]
            on_event(ev, d, now)
