#!/usr/bin/env python3
"""Run our bots in the organisers' trial game, one key each.

    ./trial.sh   (Mac/Linux; fetches Python 3.12)   or   python3 tools/trial.py with Python 3.11+

The first time, paste the organisers' message with the keys ("Team A 1  <key>" lines) and press Enter on an
empty line. The keys are kept in trial-keys.txt (never committed) so a restart needs no paste; when they stop
working (or with ./trial.sh newkeys) it asks for the new ones. Each bot gets a
neutral lobby name, connects before the auction and stays connected between games; a bot that crashes is
restarted by bot.supervisor. Every frame is recorded under logs/trial/<bot> and pushed every two minutes to the
branch trial/<computer> (./trial.sh send pushes them now). Ctrl+C stops all of them.

    ./trial.sh one     runs a single bot on one key (Vlad 1 by default: strong, none of the live bot's strategy), the key
                       kept in trial-decoy-key.txt; ./trial.sh one newkey asks for a new one. TRIAL_BOT picks another
                       config/trial/<bot>.toml (e.g. decoy, the deliberately modest one); TRIAL_NAME sets the lobby name.
"""
import json
import os
from pathlib import Path
import re
import socket
import subprocess
import sys
import tarfile
import tempfile
import threading
import time
import urllib.error
import urllib.request

ROOT = Path(__file__).resolve().parent.parent
KEYS = ROOT / "trial-keys.txt"
URL = os.environ.get("TRIAL_URL", "http://10.200.21.56:8080").rstrip("/")
# Organisers' key number -> our bot (config/trial/<bot>.toml) and its lobby name.
BOTS = {1: ("petru", "ph0en1x 1"), 2: ("benchmark", "benchmark_ph0en1x"), 3: ("laur_gamble", "ph0en1x 3"),
        4: ("laur_catan3", "ph0en1x 4"), 5: ("vlad", "ph0en1x 5"), 6: ("vlad7", "ph0en1x 6")}
# Game 1 (Team A keys) also ran Laur Primu and Laur, 10th and 11th; from the Team B keys on, five bots on keys 1-5.
DECOY_NAME = os.environ.get("TRIAL_NAME", "ph0en1x")
# One key file per lobby name, so several single bots can run side by side on one computer.
DECOY_KEY = ROOT / ("trial-decoy-key.txt" if "TRIAL_NAME" not in os.environ
                    else "trial-key-" + re.sub(r"[^A-Za-z0-9]+", "-", DECOY_NAME).strip("-") + ".txt")
SINGLE_BOT = os.environ.get("TRIAL_BOT", "vlad")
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


def decoy_key():
    if not DECOY_KEY.is_file():
        found = None
        while not found:
            found = re.search(r"[A-Za-z0-9_-]{8,64}", input(f"Paste the API key for '{DECOY_NAME}' and press Enter: "))
        DECOY_KEY.write_text(found.group() + "\n", encoding="utf-8")
        try:
            DECOY_KEY.chmod(0o600)
        except OSError:
            pass
    return DECOY_KEY.read_text(encoding="utf-8").strip()


def call(method, path, key=None, body=None):
    headers = {"Content-Type": "application/json"} | ({"X-Api-Key": key} if key else {})
    data = json.dumps(body).encode() if body is not None else None
    request = urllib.request.Request(URL + path, data=data, headers=headers, method=method)
    with urllib.request.urlopen(request, timeout=5) as response:
        return response.status, response.read().decode(errors="replace")


def git(*args, data=None):
    return subprocess.run(["git", *args], cwd=ROOT, input=data, capture_output=True, text=True, check=True).stdout.strip()


def send(quiet=False):
    """Publish logs/trial as one archive on the branch trial/<computer>, without touching the checkout."""
    folder = ROOT / "logs/trial"
    if not folder.is_dir():
        return quiet or print("No logs yet.")
    host = re.sub(r"[^a-z0-9-]+", "-", socket.gethostname().lower()).strip("-")[:30] or "laptop"
    with tempfile.TemporaryDirectory() as tmp:
        archive = Path(tmp) / "trial-logs.tar.gz"
        with tarfile.open(archive, "w:gz") as tar:
            tar.add(folder, arcname="trial")
        size = archive.stat().st_size // 1024
        try:
            blob = git("hash-object", "-w", str(archive))
            tree = git("mktree", data=f"100644 blob {blob}\ttrial-logs.tar.gz\n")
            commit = git("-c", "user.name=trial", "-c", "user.email=trial@localhost", "commit-tree", tree,
                         "-m", f"Trial logs from {host}")
            git("push", "-q", "-f", "origin", f"{commit}:refs/heads/trial/{host}")
        except (OSError, subprocess.CalledProcessError) as exc:
            print(f"Sending the logs did not work: {getattr(exc, 'stderr', '') or exc}".strip())
            return False
    if not quiet:
        print(f"Logs sent ({size} KB) to trial/{host}.")
    return True


def keep_sending():
    while True:
        time.sleep(120)
        send(quiet=True)


def relay(label, stream):
    for line in stream:
        print(f"[{label}] {line}", end="", flush=True)


def main():
    if sys.version_info < (3, 11):
        sys.exit("This needs Python 3.11 or newer. Run ./trial.sh instead (it fetches Python 3.12).")
    if sys.argv[1:] == ["send"]:
        return send()
    try:
        status, body = call("GET", "/health")
        print(f"Server {URL}: {status} {body.strip()[:80]}")
    except urllib.error.HTTPError as exc:
        print(f"Server {URL}: health answered {exc.code}; starting anyway.")
    except OSError as exc:
        sys.exit(f"Cannot reach {URL} ({exc}). Join the venue Wi-Fi first.")
    decoy = sys.argv[1:2] in (["one"], ["decoy"])
    if sys.argv[1:] == ["newkeys"]:
        KEYS.unlink(missing_ok=True)
    if decoy and sys.argv[2:] == ["newkey"]:
        DECOY_KEY.unlink(missing_ok=True)
    bots = {1: ("decoy" if sys.argv[1] == "decoy" else SINGLE_BOT, DECOY_NAME)} if decoy else BOTS
    load, saved = (lambda: {1: decoy_key()}, DECOY_KEY) if decoy else (keys, KEYS)
    found = load()
    probe = next(iter(found.values()), None)
    try:
        if probe:
            call("GET", "/teams/me", probe)
    except urllib.error.HTTPError as exc:
        if exc.code in (401, 403):
            print("The saved key no longer works." if decoy else "The saved keys no longer work.")
            saved.unlink(missing_ok=True)
            found = load()
    except OSError:
        pass
    found = {n: k for n, k in found.items() if n in bots}
    missing = sorted(set(bots) - set(found))
    if missing:
        print(f"No key for bot number(s) {missing}; running the others.")
    children = []
    for number, (bot, name) in sorted(bots.items()):
        key = found.get(number)
        if not key:
            continue
        try:
            call("PUT", "/teams/me", key, {"displayName": name})
            print(f"Key {number}: {bot} as '{name}'")
        except OSError as exc:  # names lock once the auction starts; the bot still plays
            print(f"Key {number}: {bot} (name not set: {getattr(exc, 'code', exc)})")
        env = os.environ | {"GAME_URL": URL, "TEAM_API_KEY": key, "PYTHONUNBUFFERED": "1"}
        child = subprocess.Popen([sys.executable, "-m", "bot.supervisor", "--config", f"config/trial/{bot}.toml"],
                                 cwd=ROOT, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                                 errors="replace")
        threading.Thread(target=relay, args=(bot, child.stdout), daemon=True).start()
        children.append(child)
    print(f"{len(children)} bots running. Logs: logs/trial/, sent every 2 minutes. Ctrl+C stops them all.")
    threading.Thread(target=keep_sending, daemon=True).start()
    try:
        for child in children:
            child.wait()
    except KeyboardInterrupt:
        for child in children:
            child.terminate()
        for child in children:
            child.wait()
    send()


if __name__ == "__main__":
    main()
