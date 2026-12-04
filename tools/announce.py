#!/usr/bin/env python3
"""Send the owner a phone notification from an unattended job, through F.L.I.K. on this server.

    python3 tools/announce.py "Atlas is ready. Start pc-atlas.bat on the Windows PC."

F.L.I.K. has no "send this text" call for scripts, but it notifies when a conversation finishes, with the
last reply as the text. So this asks F.L.I.K. to start, in under a minute, a one-line conversation in this
project (smallest Claude model, subscription) whose whole job is to say the text. Costs one tiny turn.

Reads F.L.I.K.'s address and the owner's login from F.L.I.K.'s own config at run time; nothing is stored here.
Exit code 0 when F.L.I.K. accepted it. Only works on the F.L.I.K. server.
"""
import json
import os
import sys
import time
import urllib.request

FLIK = os.environ.get("FLIK_DIR", "/home/eduard/Desktop/ai_server/flik")
API = os.environ.get("FLIK_API", "http://127.0.0.1:4545")
PROJECT = os.path.basename(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MODEL = os.environ.get("ANNOUNCE_MODEL", "claude-haiku-5-5")


def flik_env():
    out = {}
    with open(os.path.join(FLIK, "config", "env"), encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if "=" in line and not line.startswith("#"):
                k, v = line.split("=", 1)
                out[k.strip()] = v.strip().strip('"').strip("'")
    return out


def call(path, body=None):
    env = flik_env()
    host = env["TAILSCALE_HOST"]
    headers = {
        "Host": host,
        "Origin": f"https://{host}",
        "Tailscale-User-Login": env["ALLOWED_TS_USERS"].split(",")[0].strip(),
        "Content-Type": "application/json",
    }
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(API + path, data=data, headers=headers, method="POST" if data else "GET")
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read() or b"{}")


def main():
    text = " ".join(sys.argv[1:]).strip()
    if not text:
        print(__doc__)
        return 2
    text = text[:138]  # the notification shows the first 140 characters of the reply
    body = {
        "name": text[:60],
        "project": PROJECT,
        "prompt": "This is an automatic announcement for the owner. Do not use any tool, do not read anything, "
        "do not add anything. Reply with exactly this text and nothing else:\n\n" + text,
        "rule": {"kind": "once", "at": int((time.time() + 40) * 1000)},
        "target": "new",
        "providerProfile": "claude-subscription",
        "model": MODEL,
        "effort": "low",
    }
    try:
        saved = call("/api/schedules", body)
    except Exception as err:  # F.L.I.K. off, or the request refused
        detail = getattr(err, "read", lambda: b"")()
        print(f"announce failed: {err} {detail[:200]!r}")
        return 1
    print("announced:", saved.get("id") or saved.get("schedule", {}).get("id") or "ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())
