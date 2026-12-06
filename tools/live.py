#!/usr/bin/env python3
"""Play the contest from one computer, with a second one ready to take over. No Tailscale, no open ports.

    ./live.sh primary    on the computer that plays (the MacBook on Ethernet); start it first
    ./live.sh standby    on the fallback laptop; it plays only if the primary goes silent
    ./live.sh remote     a primary you cannot reach (a MacBook left at home): it waits for the URL and key, which
                         ./live.sh standby sends it through GitHub, encrypted for that computer only
    ./live.sh pause      stop the primary's bot from anywhere (./live.sh reset lets it play again)
    ./live.sh restart    the remote primary restarts with the latest code from GitHub
    ./live.sh status     what the primary last said, its heartbeat, any takeover
    ./live.sh install    (Mac) run ./live.sh remote as a login agent: restarts on crash and after a reboot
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
import base64
import getpass
import json
import os
from pathlib import Path
import re
import shutil
import signal
import socket
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request

ROOT = Path(__file__).resolve().parent.parent
ENV = ROOT / ".env"
PREFIX = os.environ.get("LIVE_PREFIX", "live")  # tests use another prefix
PRIMARY, TAKEOVER, CONFIG, PUBKEY, STATUS, RESTART = (f"refs/heads/{PREFIX}/{name}" for name in
                                                       ("primary", "takeover", "config", "pubkey", "status", "restart"))
KEY = ROOT / ".live-key.pem"  # the remote primary's private key; never leaves that computer (gitignored)
RECONFIGURE, RESTARTING = "reconfigure", 75  # 75: live.sh (or launchd) starts it again with the latest code
RETRY = 30  # a remote primary retries settings that did not work (server not up yet) every 30 s
BEAT, FENCE, STALE, GRACE, POLL = 10, 45, 60, 15, 5
HOST = re.sub(r"[^a-z0-9-]+", "-", socket.gethostname().lower()).strip("-")[:30] or "computer"
GIT_ENV = os.environ | {"GIT_TERMINAL_PROMPT": "0"}
GIT_ENV.setdefault("GIT_SSH_COMMAND", "ssh -o ConnectTimeout=5 -o BatchMode=yes -o ServerAliveInterval=5 "
                                      "-o ServerAliveCountMax=2")
BOT_CONFIG = os.environ.get("LIVE_BOT_CONFIG", "config/bot.toml")  # a rehearsal can play another bot (e.g. decoy)
COMMAND = os.environ.get("LIVE_COMMAND", "").split() or [sys.executable, "-m", "bot.supervisor",
                                                         "--config", BOT_CONFIG]
RUN_ENV = dict(os.environ)  # the bot's environment; remote mode adds GAME_URL and TEAM_API_KEY (they beat .env)
NET_ERRORS = (subprocess.CalledProcessError, subprocess.TimeoutExpired, OSError)


def say(text):
    print(time.strftime("%H:%M:%S"), text, flush=True)


def git(*args, data=None, timeout=15):
    return subprocess.run(["git", *args], cwd=ROOT, env=GIT_ENV, input=data, capture_output=True, text=True,
                          timeout=timeout, check=True).stdout.strip()


def remote():
    """{ref: sha} of the two coordination branches; raises when GitHub cannot be reached."""
    out = git("ls-remote", "origin", PRIMARY, TAKEOVER, CONFIG, PUBKEY, STATUS, RESTART)
    return {line.split()[1]: line.split()[0] for line in out.splitlines() if line.strip()}


def message(ref, part="%s"):
    local = "refs/remotes/origin/" + ref.removeprefix("refs/heads/")
    git("fetch", "-q", "origin", f"+{ref}:{local}")
    return git("log", "-1", f"--format={part}", local)


def report(text):
    """Say it here and leave it on live/status, so the other computer (and anyone with the repo) can read it."""
    say(text)
    try:
        mark(STATUS, f"{HOST} {time.strftime('%H:%M:%S')} {text}")
    except NET_ERRORS:
        pass


def openssl(*args, data=None):
    return subprocess.run(["openssl", *args], input=data, capture_output=True, timeout=30, check=True).stdout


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


def latency(url, tries=10):
    """Round trips to the game server from here: (median ms, worst ms), or None when it does not answer."""
    times = []
    for _ in range(tries):
        start = time.monotonic()
        if server_reachable(url.rstrip("/") + "/game/state"):
            times.append((time.monotonic() - start) * 1000)
        time.sleep(.2)
    if not times:
        return None
    times.sort()
    return round(times[len(times) // 2]), round(times[-1])


def check():
    """Configuration plus two read requests with the key (bot.main --check); plays nothing."""
    if os.environ.get("LIVE_COMMAND"):
        return True
    status = subprocess.call([sys.executable, "-m", "bot.main", "--check", "--config", BOT_CONFIG], cwd=ROOT,
                             env=RUN_ENV)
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
            self.proc, self.stopped = subprocess.Popen(COMMAND, cwd=ROOT, env=RUN_ENV), False

    def stop(self):
        if self.running():
            self.stopped = True
            self.proc.terminate()
            try:
                self.proc.wait(10)
            except subprocess.TimeoutExpired:
                self.proc.kill()
                self.proc.wait()


def awake():
    if sys.platform == "darwin" and shutil.which("caffeinate"):
        subprocess.Popen(["caffeinate", "-dimsu", "-w", str(os.getpid())])  # no sleep while this runs


def primary(url, settings_from=None):
    run = f"{HOST}-{int(time.time())}"
    bot, last_push, waiting = Bot(), None, False
    say(f"Primary on {HOST}. Heartbeat to {PRIMARY} every {BEAT} s. Ctrl+C hands over to the standby.")
    try:
        while True:
            try:
                refs = remote()
                if settings_from and settings_from.restart_asked(refs):
                    bot.stop()
                    return RESTARTING
                if settings_from and settings_from.poll(refs):
                    bot.stop()
                    return RECONFIGURE
                if TAKEOVER in refs:
                    if bot.running():
                        report("The standby has taken over (or a pause): bot stopped until ./live.sh reset.")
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
                    report(f"The bot finished (status {status}). The standby has been told to stand down.")
                    return status
                mark(PRIMARY, f"alive {run} {int(time.time())}")
                last_push = time.monotonic()
                if not bot.running():
                    report("Starting the bot.")
                    bot.start()
            except (subprocess.CalledProcessError, subprocess.TimeoutExpired, OSError):
                silent = time.monotonic() - last_push if last_push else None
                if bot.running() and silent and silent > FENCE:
                    report(f"No heartbeat for {silent:.0f} s: stopping the bot so the standby can take over safely.")
                    bot.stop()
                elif silent is None or int(silent) % 30 < BEAT:
                    say("Cannot reach GitHub; retrying.")
            time.sleep(BEAT)
    except KeyboardInterrupt:
        report("Stopping the bot and handing over to the standby.")
        bot.stop()
        try:
            mark(PRIMARY, f"handover {run}")
        except (subprocess.CalledProcessError, subprocess.TimeoutExpired, OSError):
            say("Could not tell GitHub; the standby takes over after 60 s of silence instead.")
        return 130


class Settings:
    """The URL and key a standby sent this computer through live/config, encrypted with its public key."""

    def __init__(self):
        self.sha, self.values, self.restart = None, None, False

    def restart_asked(self, refs):
        """True once ./live.sh restart has been run after this process started."""
        if self.restart is False:
            self.restart = refs.get(RESTART)  # the request that may have started this process
        return refs.get(RESTART) != self.restart

    def poll(self, refs):
        """True when live/config holds settings different from the ones in use (they are then in self.values)."""
        sha = refs.get(CONFIG)
        if not sha or sha == self.sha:
            return False
        text = message(CONFIG, "%b")  # network errors propagate; the same sha is read again next time
        self.sha = sha
        try:
            raw = openssl("pkeyutl", "-decrypt", "-inkey", str(KEY), "-pkeyopt", "rsa_padding_mode:oaep",
                          data=base64.b64decode("".join(text.split())))
            values = json.loads(raw)
            url, key = values["url"], values["key"]
            if not (re.fullmatch(r"https?://[^\s/]+", url) and re.fullmatch(r"[A-Za-z0-9_-]{1,64}", key)):
                raise ValueError
        except (subprocess.CalledProcessError, ValueError, KeyError, TypeError):
            report("Settings arrived but could not be read here (sent for another key?): start ./live.sh standby again.")
            return False
        if values == self.values:
            return False
        self.values = values
        return True


def keypair():
    if not shutil.which("openssl"):
        sys.exit("openssl is missing on this computer.")
    if not KEY.is_file():
        old = os.umask(0o077)
        try:
            openssl("genpkey", "-algorithm", "RSA", "-pkeyopt", "rsa_keygen_bits:2048", "-out", str(KEY))
        finally:
            os.umask(old)
    return openssl("pkey", "-in", str(KEY), "-pubout").decode()


LOGS_REQUEST = f"refs/heads/{PREFIX}/logs-request"  # after the contest: a public key asking for this computer's logs
LOGS_PART = 45 << 20  # GitHub refuses files over 100 MB


def send_logs():
    """Send the contest-day game logs, encrypted for the key on live/logs-request, to live/logs-<host>. Never raises."""
    try:
        if not shutil.which("openssl") or not git("ls-remote", "origin", LOGS_REQUEST):
            return
        request = git("ls-remote", "origin", LOGS_REQUEST).split()[0]
        done = ROOT / "logs" / ".logs-sent"
        if done.is_file() and done.read_text().strip() == request:
            return
        files = sorted(f for f in (ROOT / "logs").glob("live-20261206T*.jsonl") if f.name[14:18] >= "0900")
        if (ROOT / "logs" / "live.log").is_file():
            files.append(ROOT / "logs" / "live.log")
        if not files:
            return
        say(f"Sending {len(files)} log files, encrypted, to {PREFIX}/logs-{HOST}.")
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            subprocess.run(["tar", "-czf", str(tmp / "logs.tgz"), "-C", str(ROOT / "logs"), *(f.name for f in files)],
                           check=True, timeout=600)
            secret = os.urandom(48)
            (tmp / "pub.pem").write_text(message(LOGS_REQUEST, "%b") + "\n")
            wrapped = openssl("pkeyutl", "-encrypt", "-pubin", "-inkey", str(tmp / "pub.pem"),
                              "-pkeyopt", "rsa_padding_mode:oaep", data=secret)
            (tmp / "key.enc").write_bytes(wrapped)
            openssl("enc", "-aes-256-cbc", "-K", secret[:32].hex(), "-iv", secret[32:].hex(),
                    "-in", str(tmp / "logs.tgz"), "-out", str(tmp / "logs.enc"))
            data = (tmp / "logs.enc").read_bytes()
            entries = ["100644 blob %s\tkey.enc" % git("hash-object", "-w", str(tmp / "key.enc"))]
            for i in range(0, len(data), LOGS_PART):
                part = tmp / f"logs.enc.{i // LOGS_PART:03d}"
                part.write_bytes(data[i:i + LOGS_PART])
                entries.append("100644 blob %s\t%s" % (git("hash-object", "-w", str(part)), part.name))
            tree = git("mktree", data="\n".join(entries) + "\n")
            commit = git("-c", "user.name=live", "-c", "user.email=live@localhost", "commit-tree", tree,
                         "-m", f"logs from {HOST} for {request} ({len(files)} files, {len(data)} bytes)")
            git("push", "-q", "-f", "origin", f"{commit}:refs/heads/{PREFIX}/logs-{HOST}", timeout=900)
        done.write_text(request)
        report(f"Logs sent to {PREFIX}/logs-{HOST} ({len(files)} files, {len(data) >> 20} MB encrypted).")
    except Exception as exc:  # the logs are a courtesy; never stop the primary for them
        say(f"Could not send the logs ({type(exc).__name__}).")


def remote_primary():
    """Primary that gets the URL and key from ./live.sh standby (through GitHub), checks them and plays.

    Settings that do not work yet (server not up, check failing) are tried again every 30 s until new ones
    arrive; while the standby plays, the primary waits as usual. ./live.sh restart makes it exit with 75 so
    live.sh (or the Mac's launch agent) starts it again with the latest code."""
    pub, settings_in, published, fresh, retry_at, last = keypair(), Settings(), False, False, None, ""
    awake()
    send_logs()
    say(f"Remote primary on {HOST}: waiting for the URL and key from ./live.sh standby.")

    def tell(text):
        nonlocal last
        if text != last:
            last = text
            report(text)

    while True:
        if not fresh:
            try:
                if not published:
                    mark(PUBKEY, f"pubkey {HOST}\n\n{pub}")
                    published = True
                refs = remote()
                if settings_in.restart_asked(refs):
                    report("Restart asked: starting again with the latest code.")
                    return RESTARTING
                if settings_in.poll(refs):
                    retry_at = None
                elif retry_at and time.monotonic() >= retry_at:
                    retry_at = None
                else:
                    if settings_in.values is None:
                        tell("Waiting for the game URL and key from ./live.sh standby.")
                    time.sleep(POLL)
                    continue
            except NET_ERRORS:
                say("Cannot reach GitHub; retrying.")
                time.sleep(BEAT)
                continue
        fresh = False
        url = settings_in.values["url"]
        RUN_ENV.update(GAME_URL=url, TEAM_API_KEY=settings_in.values["key"])
        try:
            git("pull", "-q", "--ff-only", timeout=60)  # the latest bot, as the standby got when it started
        except NET_ERRORS:
            say("Could not update the code; carrying on with this copy.")
        ping = latency(url)
        if ping is None:
            tell(f"Got the settings, but {url} does not answer from here: trying again every {RETRY} s "
                 "(the standby plays meanwhile if it can).")
            retry_at = time.monotonic() + RETRY
            continue
        if not check():
            tell(f"Got the settings, but the check with them failed: trying again every {RETRY} s "
                 "(the standby plays meanwhile if it can).")
            retry_at = time.monotonic() + RETRY
            continue
        tell(f"Settings for {url} checked (ping {ping[0]} ms, worst {ping[1]} ms): playing.")
        status = primary(url, settings_in)
        if status == RESTARTING:
            report("Restart asked: starting again with the latest code.")
            return status
        if status != RECONFIGURE:
            return status
        tell("New settings arrived: restarting the bot with them.")
        fresh = True


def send_settings(url, refs):
    """Send this computer's URL and key to a remote primary, encrypted for it (only it can read them)."""
    if PUBKEY not in refs or not shutil.which("openssl"):
        return
    values = {k.strip(): v.strip().strip("\"'") for k, _, v in
              (line.partition("=") for line in ENV.read_text(encoding="utf-8-sig").splitlines()) if _}
    key = values.get("TEAM_API_KEY") or values.get("TEAM_TOKEN", "")
    with tempfile.TemporaryDirectory() as tmp:
        pem = Path(tmp) / "pub.pem"
        pem.write_text(message(PUBKEY, "%b") + "\n")
        secret = openssl("pkeyutl", "-encrypt", "-pubin", "-inkey", str(pem), "-pkeyopt", "rsa_padding_mode:oaep",
                         data=json.dumps({"url": url, "key": key}).encode())
    mark(CONFIG, f"settings from {HOST} {int(time.time())}\n\n{base64.b64encode(secret).decode()}")
    say(f"Sent the URL and key to {message(PUBKEY).removeprefix('pubkey ')}, encrypted for it.")


def standby(url):
    try:
        refs = remote()
    except (subprocess.CalledProcessError, subprocess.TimeoutExpired, OSError) as exc:
        sys.exit(f"Cannot reach GitHub from this computer ({type(exc).__name__}); the standby needs it.")
    if TAKEOVER in refs:
        sys.exit("A takeover is already recorded (another standby playing, a pause, or a leftover). "
                 "If nothing else is playing, run ./live.sh reset, then start again.")
    try:
        send_settings(url, refs)
    except NET_ERRORS:
        say("Could not send the settings to the remote primary.")
    ping = latency(url, 5)
    say(f"Ping from here to the game server: {ping[0]} ms, worst {ping[1]} ms." if ping else
        "The game server does not answer from here right now.")
    say(f"Standby on {HOST}: plays only if the primary is silent for {STALE} s. Ctrl+C to stop.")
    seen, since, blind, handover, alive = None, time.monotonic(), False, False, False
    news, said = refs.get(STATUS), ""
    try:
        while True:
            try:
                refs = remote()
                if refs.get(STATUS) != news:
                    news = refs.get(STATUS)
                    text = message(STATUS) if news else ""
                    if text and text != said:
                        said = text
                        say("Primary says: " + text)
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
    except KeyboardInterrupt:
        say("Standby stopped (it was not playing).")
        return 130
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
    signal.signal(signal.SIGTERM, signal.SIG_IGN)  # a second TERM (launchd, uv forwarding it) must not cut the handover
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
    if mode == "restart":
        mark(RESTART, f"restart {HOST} {int(time.time())}")
        return say("Asked the remote primary to restart with the latest code (within 10 s; its bot pauses ~30 s).")
    if mode == "status":
        refs = remote()
        for ref, label in ((STATUS, "Primary says"), (PRIMARY, "Heartbeat"), (TAKEOVER, "Takeover")):
            text = message(ref) if ref in refs else "-"
            if text.startswith("alive"):
                text += f" (last beat {int(time.time()) - int(text.split()[-1])} s ago)"
            print(f"{label}: {text}")
        return 0
    if mode == "pause":
        mark(TAKEOVER, f"pause {HOST} {int(time.time())}")
        return say("Paused: the primary stops its bot within 10 s. ./live.sh reset lets it play again.")
    if mode == "remote":
        signal.signal(signal.SIGTERM, interrupt)
        return remote_primary()
    if mode not in ("primary", "standby"):
        sys.exit(__doc__)
    url = settings()
    if not server_reachable(url):
        say(f"Warning: {url} does not answer from this computer right now.")
    if not check():
        return 2
    signal.signal(signal.SIGTERM, interrupt)
    if mode == "primary":
        awake()
        return primary(url)
    return standby(url)


if __name__ == "__main__":
    sys.exit(main())
