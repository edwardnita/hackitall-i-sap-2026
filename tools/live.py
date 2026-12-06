#!/usr/bin/env python3
"""Play the contest from one computer, with a second one ready to take over. No Tailscale, no open ports.

    ./live.sh primary    on the computer that plays (the MacBook on Ethernet); start it first
    ./live.sh standby    on the fallback laptop; it plays only if the primary goes silent
    ./live.sh reset      hand back to the primary after a takeover (run it once the standby is stopped)

The first run asks for the server URL and the team key and keeps them in .env (never committed, mode 600).
The two computers coordinate through two branches on GitHub, which both can already push to:
- live/primary: the primary pushes a heartbeat every 10 s while it is in charge.
- live/takeover: the standby pushes it when it takes over; the primary then keeps its bot stopped until the
  branch is deleted (Ctrl+C on the standby, or ./live.sh reset).
The timings keep the two from ever playing at once: the primary stops its own bot after 45 s without a
successful heartbeat push, and the standby starts only after 60 s without a new heartbeat plus 15 s of grace,
and only while it can reach GitHub and the game server itself. A takeover leaves at most about 80 s
without a bot. Ctrl+C on the primary hands over at once (the standby starts after the 15 s grace). To stop
everything, stop the standby first, then the primary. Bot output and logs are those of ./run.sh.
"""
import getpass
import os
from pathlib import Path
import re
import shutil
import signal
import socket
import subprocess
import sys
import time
import urllib.error
import urllib.request

ROOT = Path(__file__).resolve().parent.parent
ENV = ROOT / ".env"
PREFIX = os.environ.get("LIVE_PREFIX", "live")  # tests use another prefix
PRIMARY, TAKEOVER = f"refs/heads/{PREFIX}/primary", f"refs/heads/{PREFIX}/takeover"
BEAT, FENCE, STALE, GRACE, POLL = 10, 45, 60, 15, 5
HOST = re.sub(r"[^a-z0-9-]+", "-", socket.gethostname().lower()).strip("-")[:30] or "computer"
GIT_ENV = os.environ | {"GIT_TERMINAL_PROMPT": "0"}
GIT_ENV.setdefault("GIT_SSH_COMMAND", "ssh -o ConnectTimeout=5 -o BatchMode=yes -o ServerAliveInterval=5 "
                                      "-o ServerAliveCountMax=2")
COMMAND = os.environ.get("LIVE_COMMAND", "").split() or [sys.executable, "-m", "bot.supervisor",
                                                         "--config", "config/bot.toml"]


def say(text):
    print(time.strftime("%H:%M:%S"), text, flush=True)


def git(*args, data=None, timeout=15):
    return subprocess.run(["git", *args], cwd=ROOT, env=GIT_ENV, input=data, capture_output=True, text=True,
                          timeout=timeout, check=True).stdout.strip()


def remote():
    """{ref: sha} of the two coordination branches; raises when GitHub cannot be reached."""
    out = git("ls-remote", "origin", PRIMARY, TAKEOVER)
    return {line.split()[1]: line.split()[0] for line in out.splitlines() if line.strip()}


def message(ref):
    local = "refs/remotes/origin/" + ref.removeprefix("refs/heads/")
    git("fetch", "-q", "origin", f"+{ref}:{local}")
    return git("log", "-1", "--format=%s", local)


def mark(ref, text):
    tree = git("mktree", data="")
    commit = git("-c", "user.name=live", "-c", "user.email=live@localhost", "commit-tree", tree, "-m", text)
    git("push", "-q", "-f", "origin", f"{commit}:{ref}")


def unmark(ref):
    git("push", "-q", "origin", f":{ref}")


def settings():
    """Make sure .env holds GAME_URL and TEAM_API_KEY; ask for whatever is missing. Never prints the key."""
    lines = ENV.read_text(encoding="utf-8-sig").splitlines() if ENV.is_file() else []
    values = dict(line.split("=", 1) for line in lines if "=" in line and not line.lstrip().startswith("#"))
    values = {k.strip(): v.strip().strip("\"'") for k, v in values.items()}
    changed = False
    if not values.get("GAME_URL"):
        values["GAME_URL"] = input("Game server URL (e.g. https://host:port): ").strip().rstrip("/")
        changed = True
    if not (values.get("TEAM_API_KEY") or values.get("TEAM_TOKEN")):
        values["TEAM_API_KEY"] = getpass.getpass("Team API key (hidden): ").strip()
        changed = True
    if changed:
        keep = [line for line in lines if line.split("=", 1)[0].strip() not in ("GAME_URL", "TEAM_API_KEY")]
        ENV.write_text("\n".join(keep + [f"GAME_URL={values['GAME_URL']}",
                                         f"TEAM_API_KEY={values.get('TEAM_API_KEY', '')}"]) + "\n", encoding="utf-8")
        try:
            ENV.chmod(0o600)
        except OSError:
            pass
        say("Saved the server URL and key in .env (not committed). Delete that file to enter new ones.")
    return values["GAME_URL"]


def server_reachable(url):
    try:
        urllib.request.urlopen(url, timeout=5).close()
    except urllib.error.HTTPError:
        return True  # any HTTP answer means the server is there
    except (OSError, ValueError):
        return False
    return True


def check():
    """Configuration plus two read requests with the key (bot.main --check); plays nothing."""
    if os.environ.get("LIVE_COMMAND"):
        return True
    status = subprocess.call([sys.executable, "-m", "bot.main", "--check"], cwd=ROOT)
    if status:
        say("The check failed (see above): fix the URL or key (delete .env to enter them again).")
    return status == 0


class Bot:
    def __init__(self):
        self.proc, self.stopped = None, False

    def running(self):
        return self.proc is not None and self.proc.poll() is None

    def exited(self):
        """Exit status when the bot ended by itself (not stopped by us), else None."""
        if self.proc is None or self.stopped or self.proc.poll() is None:
            return None
        return self.proc.returncode

    def start(self):
        if not self.running():
            self.proc, self.stopped = subprocess.Popen(COMMAND, cwd=ROOT), False

    def stop(self):
        if self.running():
            self.stopped = True
            self.proc.terminate()
            try:
                self.proc.wait(10)
            except subprocess.TimeoutExpired:
                self.proc.kill()
                self.proc.wait()


def primary(url):
    run = f"{HOST}-{int(time.time())}"
    if sys.platform == "darwin" and shutil.which("caffeinate"):
        subprocess.Popen(["caffeinate", "-dimsu", "-w", str(os.getpid())])  # no sleep while this runs
    bot, last_push, waiting = Bot(), None, False
    say(f"Primary on {HOST}. Heartbeat to {PRIMARY} every {BEAT} s. Ctrl+C hands over to the standby.")
    try:
        while True:
            try:
                refs = remote()
                if TAKEOVER in refs:
                    if bot.running():
                        say("The standby has taken over: stopping this bot. It stays stopped until ./live.sh reset.")
                        bot.stop()
                    elif not waiting:
                        say("The standby is playing: waiting here until ./live.sh reset hands back.")
                    waiting = True
                    time.sleep(POLL)
                    continue
                waiting = False
                status = bot.exited()
                if status is not None:
                    mark(PRIMARY, f"done {run} {status}")
                    say(f"The bot finished (status {status}). The standby has been told to stand down.")
                    return status
                mark(PRIMARY, f"alive {run} {int(time.time())}")
                last_push = time.monotonic()
                if not bot.running():
                    say("Starting the bot.")
                    bot.start()
            except (subprocess.CalledProcessError, subprocess.TimeoutExpired, OSError):
                silent = time.monotonic() - last_push if last_push else None
                if bot.running() and silent and silent > FENCE:
                    say(f"No heartbeat for {silent:.0f} s: stopping the bot so the standby can take over safely.")
                    bot.stop()
                elif silent is None or int(silent) % 30 < BEAT:
                    say("Cannot reach GitHub; retrying.")
            time.sleep(BEAT)
    except KeyboardInterrupt:
        say("Stopping the bot and handing over to the standby.")
        bot.stop()
        try:
            mark(PRIMARY, f"handover {run}")
        except (subprocess.CalledProcessError, subprocess.TimeoutExpired, OSError):
            say("Could not tell GitHub; the standby takes over after 60 s of silence instead.")
        return 130


def standby(url):
    try:
        refs = remote()
    except (subprocess.CalledProcessError, subprocess.TimeoutExpired, OSError) as exc:
        sys.exit(f"Cannot reach GitHub from this computer ({type(exc).__name__}); the standby needs it.")
    if TAKEOVER in refs:
        sys.exit("A takeover is already recorded (another standby playing, or a leftover). "
                 "If nothing else is playing, run ./live.sh reset, then start again.")
    say(f"Standby on {HOST}: plays only if the primary is silent for {STALE} s. Ctrl+C to stop.")
    seen, since, blind, handover, alive = None, time.monotonic(), False, False, False
    while True:
        try:
            refs = remote()
            if blind:
                say("GitHub reachable again.")
                blind, since = False, time.monotonic()  # measure the silence afresh
            sha = refs.get(PRIMARY)
            if sha != seen:
                seen, since = sha, time.monotonic()
                text = message(PRIMARY) if sha else ""
                if text.startswith("done"):
                    say("The primary finished. Nothing to do.")
                    return 0
                handover = text.startswith("handover")
                if text.startswith("alive") and not alive:
                    alive = True
                    say("Primary alive.")
            if (handover or time.monotonic() - since > STALE):
                if not server_reachable(url):
                    say("The primary is silent, but this computer cannot reach the game server either; waiting.")
                    time.sleep(POLL)
                    continue
                break
        except (subprocess.CalledProcessError, subprocess.TimeoutExpired, OSError):
            if not blind:
                say("Cannot reach GitHub from here: not taking over while blind.")
            blind = True
        time.sleep(POLL)
    reason = "handed over" if handover else f"silent for {time.monotonic() - since:.0f} s"
    mark(TAKEOVER, f"takeover {HOST} {int(time.time())}")
    say(f"Primary {reason}: takeover recorded, starting the bot in {GRACE} s.")
    time.sleep(GRACE)
    bot = Bot()
    bot.start()
    say("Standby bot playing. Ctrl+C stops it and hands back to the primary.")
    try:
        while bot.running():
            time.sleep(1)
        say(f"The bot finished (status {bot.proc.returncode}).")
        return bot.proc.returncode
    except KeyboardInterrupt:
        say("Stopping the standby bot.")
        bot.stop()
        return 130
    finally:
        try:
            unmark(TAKEOVER)
            say("Takeover cleared: the primary may play again.")
        except (subprocess.CalledProcessError, subprocess.TimeoutExpired, OSError):
            say("Could not clear the takeover on GitHub: run ./live.sh reset once online.")


def interrupt(*_):
    raise KeyboardInterrupt


def main():
    if sys.version_info < (3, 11):
        sys.exit("This needs Python 3.11 or newer. Run ./live.sh instead (it fetches Python 3.12).")
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    if mode == "reset":
        try:
            unmark(TAKEOVER)
        except subprocess.CalledProcessError:
            pass  # nothing to clear
        return say("Takeover cleared: the primary resumes within 10 s.")
    if mode not in ("primary", "standby"):
        sys.exit(__doc__)
    url = settings()
    if not server_reachable(url):
        say(f"Warning: {url} does not answer from this computer right now.")
    if not check():
        return 2
    signal.signal(signal.SIGTERM, interrupt)
    return primary(url) if mode == "primary" else standby(url)


if __name__ == "__main__":
    sys.exit(main())
