#!/usr/bin/env python3
"""Run our seven bots in the organisers' trial game, one key each.

    ./trial.sh   (Mac/Linux; fetches Python 3.12)   or   python3 tools/trial.py with Python 3.11+

The first time, paste the organisers' message with the keys ("Team A 1  <key>" lines) and press Enter on an
empty line. The keys are kept in trial-keys.txt (never committed) so a restart needs no paste. Each bot gets a
neutral lobby name, connects before the auction and stays connected between games; a bot that crashes is
restarted by bot.supervisor. Every frame is recorded under logs/trial/<bot>. Ctrl+C stops all of them.
"""
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import threading
import urllib.error
import urllib.request

ROOT = Path(__file__).resolve().parent.parent
KEYS = ROOT / "trial-keys.txt"
URL = os.environ.get("TRIAL_URL", "http://10.200.21.56:8080").rstrip("/")
# Organisers' key number -> our bot (config/trial/<bot>.toml) and its lobby name.
BOTS = {1: ("petru", "ph0en1x 1"), 2: ("benchmark", "benchmark_ph0en1x"), 3: ("laur_gamble", "ph0en1x 3"),
        4: ("laur_primu", "ph0en1x 4"), 5: ("laur_catan3", "ph0en1x 5"), 6: ("vlad", "ph0en1x 6"),
        7: ("laur", "ph0en1x 7")}
LINE = re.compile(r"Team\s+\S+\s+(\d+)\s+([A-Za-z0-9_-]{20,64})")


def keys():
    if not KEYS.is_file():
        print("Paste the organisers' message with the keys, then press Enter on an empty line:")
        text = []
        for line in sys.stdin:
            if not line.strip() and text:
                break
            text.append(line)
        found = {int(n): k for n, k in LINE.findall("".join(text))}
        if not found:
            sys.exit("No 'Team A <n>  <key>' lines found.")
        KEYS.write_text("".join(f"Team A {n}  {k}\n" for n, k in sorted(found.items())), encoding="utf-8")
        try:
            KEYS.chmod(0o600)
        except OSError:
            pass
    return {int(n): k for n, k in LINE.findall(KEYS.read_text(encoding="utf-8"))}


def call(method, path, key=None, body=None):
    headers = {"Content-Type": "application/json"} | ({"X-Api-Key": key} if key else {})
    data = json.dumps(body).encode() if body is not None else None
    request = urllib.request.Request(URL + path, data=data, headers=headers, method=method)
    with urllib.request.urlopen(request, timeout=5) as response:
        return response.status, response.read().decode(errors="replace")


def relay(label, stream):
    for line in stream:
        print(f"[{label}] {line}", end="", flush=True)


def main():
    if sys.version_info < (3, 11):
        sys.exit("This needs Python 3.11 or newer. Run ./trial.sh instead (it fetches Python 3.12).")
    try:
        status, body = call("GET", "/health")
        print(f"Server {URL}: {status} {body.strip()[:80]}")
    except urllib.error.HTTPError as exc:
        print(f"Server {URL}: health answered {exc.code}; starting anyway.")
    except OSError as exc:
        sys.exit(f"Cannot reach {URL} ({exc}). Join the venue Wi-Fi first.")
    found = keys()
    missing = sorted(set(BOTS) - set(found))
    if missing:
        print(f"No key for bot number(s) {missing}; running the others.")
    children = []
    for number, (bot, name) in sorted(BOTS.items()):
        key = found.get(number)
        if not key:
            continue
        try:
            call("PUT", "/teams/me", key, {"displayName": name})
            print(f"Team A {number}: {bot} as '{name}'")
        except OSError as exc:  # names lock once the auction starts; the bot still plays
            print(f"Team A {number}: {bot} (name not set: {getattr(exc, 'code', exc)})")
        env = os.environ | {"GAME_URL": URL, "TEAM_API_KEY": key, "PYTHONUNBUFFERED": "1"}
        child = subprocess.Popen([sys.executable, "-m", "bot.supervisor", "--config", f"config/trial/{bot}.toml"],
                                 cwd=ROOT, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                                 errors="replace")
        threading.Thread(target=relay, args=(bot, child.stdout), daemon=True).start()
        children.append(child)
    print(f"{len(children)} bots running. Logs: logs/trial/. Ctrl+C stops them all.")
    try:
        for child in children:
            child.wait()
    except KeyboardInterrupt:
        for child in children:
            child.terminate()
        for child in children:
            child.wait()


if __name__ == "__main__":
    main()
