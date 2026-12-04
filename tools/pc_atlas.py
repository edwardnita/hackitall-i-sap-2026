#!/usr/bin/env python3
"""A second machine for the strategy atlas: the owner's Windows PC, or any other computer with this repo.

Start it at any time (on Windows: double-click pc-atlas.bat). It waits by itself until the server has
published the atlas (the file pc-atlas.ready at the top of the repo), then computes cases the server does
not compute (another case seed) into data/atlas-pc/. No AI, no game server, no keys, nothing installed
besides Python. Safe to close and start again: it carries on where it stopped.

    python tools/pc_atlas.py [--hours 10] [--workers N] [--case-seed 2] [--data-dir data/atlas-pc]

While it runs, a companion exchanges results and plans with the server over Git.
"""
import argparse
from contextlib import contextmanager
import json
import os
import subprocess
import sys
import threading
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
READY = ROOT / "pc-atlas.ready"
WAIT_S = 180
MAX_CRASHES = 12


def say(text):
    print(time.strftime("%H:%M:%S"), text, flush=True)


def keep_awake():
    """Windows: no sleep while this runs (the screen may still turn off). Undone when the program ends."""
    if os.name != "nt":
        return
    try:
        import ctypes

        ctypes.windll.kernel32.SetThreadExecutionState(0x80000000 | 0x00000001)
    except Exception as err:  # not worth stopping for
        say(f"could not block sleep ({err}): set the PC not to sleep tonight")
    try:  # a laptop still sleeps when its lid is closed, unless the lid setting says "do nothing"
        import re

        out = subprocess.run(["powercfg", "/query", "SCHEME_CURRENT", "SUB_BUTTONS", "LIDACTION"],
                             capture_output=True, encoding="utf-8", errors="replace", timeout=20).stdout  # fmt: skip
        values = re.findall(r"0x[0-9a-fA-F]{8}", out)
        if len(values) >= 2 and int(values[-2], 16) != 0:  # second to last = setting while plugged in
            say("NOTE: closing the lid will put this PC to sleep and pause the run. Keep the lid open,")
            say("      or see docs/PC-ATLAS.md for the two commands that change it.")
    except Exception:
        pass


def pull():
    """Latest code from GitHub. Quiet when offline: the next round tries again."""
    try:
        env = dict(os.environ, GIT_TERMINAL_PROMPT="0", GCM_INTERACTIVE="Never", GIT_ASKPASS="", SSH_ASKPASS_REQUIRE="never")
        r = subprocess.run(["git", "-c", "credential.interactive=false", "-c", "core.askPass=", "pull", "--ff-only", "-q"],
                           cwd=ROOT, env=env, stdin=subprocess.DEVNULL, capture_output=True,
                           encoding="utf-8", errors="replace", timeout=120, start_new_session=os.name != "nt",
                           creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
        if r.returncode != 0:
            say("git pull did not work. Check the connection and Git sign-in.")
        return r.returncode == 0
    except Exception as err:
        say(f"git pull did not work: {err}")
        return False


def ready():
    """The server's go-ahead, with any extra arguments it wants the run to have."""
    if not READY.exists():
        return None
    try:
        return json.loads(READY.read_text(encoding="utf-8"))
    except Exception:
        return {}


@contextmanager
def sync_companion(data_dir, extra_args):
    # Use the same transport settings when the ready file overrides a default.
    parser = argparse.ArgumentParser(add_help=False, allow_abbrev=False)
    parser.add_argument("--machine", default="pc")
    parser.add_argument("--in-dir", default="data/atlas-in")
    parser.add_argument("--data-dir", default=data_dir)
    opts, _ = parser.parse_known_args(extra_args)
    base = [sys.executable, str(ROOT / "tools/atlas_sync.py")]
    flags = ["--data-dir", opts.data_dir, "--machine", opts.machine, "--in-dir", opts.in_dir]
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    stopping = threading.Event()
    lock = threading.Lock()
    child = None
    warned = False

    def report(line):
        nonlocal warned
        if not warned and "Git sign-in or write access is needed" in line:
            say("Git needs sign-in or write access; the results stay on this PC; the server will collect them later.")
            warned = True

    def supervise():
        nonlocal child
        while not stopping.is_set():
            try:
                with lock:
                    if stopping.is_set():
                        return
                    child = subprocess.Popen([*base, "loop", *flags, "--stop-on-eof"], cwd=ROOT, env=env,
                                             stdin=subprocess.PIPE, stdout=subprocess.PIPE, encoding="utf-8")
                with child:
                    for line in child.stdout:
                        report(line)
            except OSError:
                say("Could not start atlas sync. Retrying in five seconds.")
            if not stopping.wait(5):
                say("Restarting atlas sync.")

    worker = threading.Thread(target=supervise)
    worker.start()
    try:
        yield
    finally:
        with lock:
            stopping.set()
            if child is not None and not child.stdin.closed:
                child.stdin.close()  # wake the loop and let any in-flight push finish
        worker.join()
        try:
            final = subprocess.run([*base, "once", *flags], cwd=ROOT, env=env,
                                   stdout=subprocess.PIPE, encoding="utf-8")
            report(final.stdout)
            if final.returncode:
                say("Final sync was incomplete. The local results are saved. See logs/sync.status.")
        except OSError:
            say("Could not start the final sync. The local results are saved.")


def main():
    cores = os.cpu_count() or 2
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--hours", type=float, default=10.0, help="hours of computing in total (default 10)")
    ap.add_argument("--workers", type=int, default=max(1, cores - 1), help="processes (default: all cores but one)")
    ap.add_argument("--case-seed", type=int, default=2, help="which set of maps and game seeds (the server uses its own)")
    ap.add_argument("--data-dir", default="data/atlas-pc")
    ap.add_argument("--no-pull", action="store_true", help="do not fetch the latest code")
    args = ap.parse_args()

    keep_awake()
    data = ROOT / args.data_dir
    say(f"Spice Rush atlas, second machine: {cores} cores here, using {args.workers}.")

    told = False
    while True:
        if not args.no_pull:
            pull()
        go = ready()
        if go is not None:
            break
        if not told:
            say("The atlas is not published yet (the server is still building it). Waiting; leave this window open.")
            told = True
        time.sleep(WAIT_S)

    data.mkdir(parents=True, exist_ok=True)
    with sync_companion(args.data_dir, go.get("extra_args", [])):
        return run_atlas(args, data)


def run_atlas(args, data):
    state_file = data / "pc-run.json"
    try:
        state = json.loads(state_file.read_text(encoding="utf-8"))
    except Exception:
        state = {}
    spent = float(state.get("seconds", 0.0)) if state.get("case_seed") == args.case_seed else 0.0
    budget = args.hours * 3600.0
    crashes = 0
    while budget - spent > 60:
        go = ready() or {}
        cmd = [
            sys.executable, "-m", "sim.atlas", "run",
            "--hours", f"{(budget - spent) / 3600.0:.3f}",
            "--workers", str(args.workers),
            "--data-dir", args.data_dir,
            "--case-seed", str(args.case_seed),
            "--machine", "pc",
            *[str(a) for a in go.get("extra_args", [])],
        ]  # fmt: skip
        say(f"Running: {(budget - spent) / 3600.0:.1f} h left. Progress: logs/atlas.status. Close the window to stop.")
        t0 = time.time()
        try:
            code = subprocess.call(cmd, cwd=ROOT)
        except KeyboardInterrupt:
            code = -1
        took = time.time() - t0
        spent += took
        state = {"case_seed": args.case_seed, "seconds": round(spent), "workers": args.workers, "last_exit": code,
                 "updated": time.strftime("%Y-%m-%d %H:%M:%S")}  # fmt: skip
        state_file.write_text(json.dumps(state), encoding="utf-8")
        if code == -1:
            say("Stopped. Start it again to carry on.")
            return 1
        if code == 0:
            if took < 30 and budget - spent > 600:
                say("The run ended at once although time is left: it has computed everything it has for this seed.")
            break
        if code == 75:
            if args.no_pull:
                say("This plan needs newer atlas code. Restart with code updates enabled.")
                return 75
            say("This plan needs newer atlas code. Updating and restarting.")
            pull()
            continue
        crashes += 1
        say(f"The run stopped with code {code} (time {crashes} of {MAX_CRASHES}).")
        if crashes >= MAX_CRASHES:
            say("Giving up. Tell F.L.I.K. what the lines above say.")
            return 1
        time.sleep(60)
        if not args.no_pull:
            pull()  # a fix from the server arrives this way

    (data / "PC-DONE.txt").write_text(
        f"finished {time.strftime('%Y-%m-%d %H:%M:%S')}, {spent / 3600.0:.1f} h on {args.workers} workers, case seed {args.case_seed}\n",
        encoding="utf-8",
    )
    say(f"FINISHED: {spent / 3600.0:.1f} h computed into {args.data_dir}. Tell F.L.I.K.: \"the PC atlas is done\".")
    return 0


if __name__ == "__main__":
    sys.exit(main())
