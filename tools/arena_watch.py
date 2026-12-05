"""Watch page with a speed bar for the practice arena: https://<server>:10020/watch/

The bar sets the running game's tick interval through the admin API. The admin secret stays on
this server (tools/arena.py reads data/arena/admin.env); the phone only sees the buttons.
Served on 127.0.0.1:4702 behind `tailscale serve` (tailnet only), so only our own devices reach it.
Unit: spice-watch.
"""
import json, sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import urlopen

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools import arena  # noqa: E402

STEPS = (1000, 500, 250, 100)
PAGE = """<!doctype html><html><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Arena</title><style>
html,body{margin:0;height:100%;background:#0d1117;color:#e6edf3;font:14px system-ui,sans-serif}
body{display:flex;flex-direction:column}
#bar{display:flex;gap:6px;align-items:center;padding:6px 8px;flex-wrap:wrap}
button{background:#21262d;color:#e6edf3;border:1px solid #30363d;border-radius:6px;padding:8px 12px;font:inherit}
button.on{background:#1f6feb;border-color:#1f6feb}
#s{opacity:.8;margin-left:4px}
iframe{flex:1;border:0;width:100%}
</style></head><body>
<div id="bar">STEPS<span id="s"></span></div>
<iframe src="player/index.html"></iframe>
<script>
const s=document.getElementById('s');
function mark(ms){document.querySelectorAll('#bar button').forEach(b=>b.classList.toggle('on',+b.dataset.ms===ms))}
async function load(){try{const r=await (await fetch('state')).json();mark(r.ms);s.textContent=r.text}catch(e){s.textContent='arena unreachable'}}
document.querySelectorAll('#bar button').forEach(b=>b.onclick=async()=>{
  s.textContent='…';const r=await (await fetch('speed?ms='+b.dataset.ms,{method:'POST'})).json();mark(r.ms);s.textContent=r.text});
load();setInterval(load,5000);
</script></body></html>"""
PAGE = PAGE.replace("STEPS", "".join(f'<button data-ms="{ms}">{1000 / ms:g}×</button>' for ms in STEPS))


def state():
    st = arena.call("GET", "/admin/status")
    gid = st.get("gameId")
    if gid is None:
        return {"ms": None, "text": "no game running"}
    g = arena.call("GET", f"/admin/game/{gid}/status")
    ms = g.get("tickIntervalMs")
    return {"ms": ms, "text": f"{g.get('gameName')} · {st.get('phase')} · tick {st.get('tick')} · {ms} ms/tick"}


def set_speed(ms):
    st = arena.call("GET", "/admin/status")
    gid = st.get("gameId")
    if gid is None:
        return {"ms": None, "text": "no game running"}
    r = arena.call("POST", f"/admin/game/{gid}/tick-interval", {"tickIntervalMs": ms})
    return {"ms": r["tickIntervalMs"], "text": f"{st.get('gameStatus')} · {r['tickIntervalMs']} ms/tick"}


class Handler(BaseHTTPRequestHandler):
    def route(self):
        path = self.path.split("?")[0]
        return path[len("/watch"):] if path.startswith("/watch") else path

    def send(self, code, body, ctype="application/json"):
        data = body if isinstance(body, bytes) else body.encode() if isinstance(body, str) else json.dumps(body).encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def player(self, p):
        """The kit's watch page and its static files, re-served so it can sit under the bar: the arena sends
        X-Frame-Options: DENY, which only matters for framing; everything else passes through."""
        try:
            with urlopen(arena.URL + p, timeout=15) as r:
                body, ctype = r.read(), r.headers.get("Content-Type", "application/octet-stream")
        except HTTPError as e:
            return self.send(e.code, {"text": "not found"})
        self.send(200, body, ctype)

    def do_GET(self):
        p = self.route()
        if p not in ("", "/", "/state"):  # the watch page and its assets (map renderer, scripts)
            return self.player(self.path[len("/watch"):] if self.path.startswith("/watch") else self.path)
        try:
            if p in ("", "/"):
                return self.send(200, PAGE, "text/html; charset=utf-8")
            if p == "/state":
                return self.send(200, state())
        except SystemExit as e:
            return self.send(502, {"ms": None, "text": str(e)[:120]})
        self.send(404, {"text": "not found"})

    def do_POST(self):
        if self.route() != "/speed":
            return self.send(404, {"text": "not found"})
        try:
            ms = int(self.path.split("ms=", 1)[1].split("&")[0])
        except (IndexError, ValueError):
            return self.send(400, {"text": "bad speed"})
        if ms not in STEPS:
            return self.send(400, {"text": "bad speed"})
        try:
            self.send(200, set_speed(ms))
        except SystemExit as e:
            self.send(502, {"ms": None, "text": str(e)[:120]})

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    ThreadingHTTPServer(("127.0.0.1", 4702), Handler).serve_forever()
