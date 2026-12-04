#!/usr/bin/env python3
"""A helper machine for the strategy atlas: any Windows, macOS or Linux computer with a clone of this repo.

Start it at any time (join.bat / pc-atlas.bat on Windows, ./join.sh on macOS and Linux; see docs/JOIN.md).
It waits by itself until the server has published the atlas (the file pc-atlas.ready at the top of the repo),
then plays matches into data/atlas-pc/ until the hours are used up. No AI, no game server, no keys, nothing
installed besides Python. Safe to close and start again: it carries on where it stopped.

    python tools/pc_atlas.py [--hours 10] [--workers N | --gentle] [--machine NAME] [--case-seed S] [--second]

While it runs, a companion (tools/atlas_sync.py) publishes data/atlas-pc/ on the branch machine/<name>
and copies the other machines' branches into data/atlas-in/. Nothing else leaves the computer.

--second runs the second, independent atlas instead (python -m sim.atlas2): it waits for pc-atlas2.ready, plays
into data/atlas2-pc/ and publishes only that folder, on the branch atlas2/<name>. Its hours are counted apart.
"""
import argparse
from contextlib import contextmanager
import hashlib
import json
import os
import re
import shutil
import socket
import subprocess
import sys
import threading
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
READY = ROOT / "pc-atlas.ready"
READY2 = ROOT / "pc-atlas2.ready"  # the go-ahead of the second atlas (--second)
PACE = float(os.environ.get("PC_ATLAS_PACE", 0) or 0)  # tests only: seconds between rounds instead of minutes
WAIT_S = PACE or 180
RETRY_S = PACE or 60
SYNC_EVERY = PACE or 120
MAX_CRASHES = 12
DENIED = "ask the owner to add your GitHub account"
# Windows: children of a --gentle run get "below normal" priority (their own children inherit it).
GENTLE_FLAGS = 0x00004000 if os.name == "nt" else 0  # BELOW_NORMAL_PRIORITY_CLASS


def say(text):
    print(time.strftime("%H:%M:%S"), text, flush=True)


def keep_awake():
    """No sleep while this runs (the screen may still turn off). Undone when the program ends.

    Windows: SetThreadExecutionState. macOS: caffeinate, which ends with this process. Linux: systemd-inhibit
    when it exists and is allowed without a password. Returns a child process to stop at the end, or None."""
    if sys.platform == "darwin":
        if not shutil.which("caffeinate"):
            say("Sleep is not blocked (caffeinate is missing): set this Mac not to sleep tonight.")
            return None
        try:
            child = subprocess.Popen(["caffeinate", "-i", "-s", "-w", str(os.getpid())], stdin=subprocess.DEVNULL)
            say("Sleep is blocked while this runs. On a MacBook keep the lid open: a closed lid still sleeps.")
            return child
        except OSError:
            say("Sleep is not blocked: set this Mac not to sleep tonight.")
            return None
    if os.name != "nt":
        return inhibit_linux()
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
    return None


def inhibit_linux():
    """Hold a systemd sleep inhibitor for as long as this process lives (its stdin closes when we end)."""
    tool = shutil.which("systemd-inhibit")
    if tool:
        try:
            child = subprocess.Popen(
                [tool, "--what=sleep:idle", "--who=Spice Rush atlas", "--why=playing matches for the team",
                 "--mode=block", "cat"],
                stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            time.sleep(1.5)  # refused (no permission, no logind) means it has already ended
            if child.poll() is None:
                return child
        except OSError:
            pass
    say("Sleep is not blocked on this computer: set it not to sleep while this runs.")
    return None


def machine_default():
    """The name tools/atlas_sync.py gives this clone: host name plus an id kept in .git/."""
    try:
        r = subprocess.run([sys.executable, str(ROOT / "tools/atlas_sync.py"), "name"], cwd=ROOT,
                           capture_output=True, encoding="utf-8", errors="replace", timeout=60)
        name = r.stdout.strip()
        if r.returncode == 0 and re.fullmatch(r"[a-z0-9-]{1,64}", name):
            return name
    except Exception:
        pass
    return re.sub(r"[^a-z0-9-]+", "-", socket.gethostname().lower()).strip("-")[:24].strip("-") or "helper"


def case_seed_for(machine):
    """Each machine its own set of extra cases: a seed from its name (the server keeps its own)."""
    return 2 + int(hashlib.sha256(machine.encode("utf-8")).hexdigest()[:8], 16) % 1_000_000


def head():
    try:
        return subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, encoding="utf-8",
                              errors="replace", timeout=30, stdin=subprocess.DEVNULL,
                              creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0)).stdout.strip()
    except Exception:
        return ""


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


def ready(second=False):
    """The server's go-ahead, with any extra arguments it wants the run to have."""
    path = READY2 if second else READY
    if not path.exists():
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return {}


@contextmanager
def sync_companion(data_dir, machine, extra_args, flags=0, second=False):
    # Use the same transport settings when the ready file overrides a default.
    parser = argparse.ArgumentParser(add_help=False, allow_abbrev=False)
    parser.add_argument("--machine", default=machine)
    parser.add_argument("--in-dir", default="data/atlas-in")
    parser.add_argument("--data-dir", default=data_dir)
    opts, _ = parser.parse_known_args(extra_args)
    base = [sys.executable, str(ROOT / "tools/atlas_sync.py")]
    options = ["--data-dir", opts.data_dir, "--machine", opts.machine, "--in-dir", opts.in_dir]
    if second:  # publish only, on atlas2/<name>; never the machine/* branches, never a mirror of the others
        options = ["--data-dir", opts.data_dir, "--machine", opts.machine, "--branch-prefix", "atlas2/", "--no-fetch"]
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    stopping = threading.Event()
    lock = threading.Lock()
    child = None
    warned = False

    def report(line):
        nonlocal warned
        if not warned and DENIED in line:
            say("This computer may not publish its results to the team's GitHub repo.")
            say("Tell the owner: \"please add my GitHub account to the repo\". It keeps computing and follows")
            say("the team's plans meanwhile; its results stay here and leave with the next try (every 30 minutes).")
            warned = True

    def supervise():
        nonlocal child
        while not stopping.is_set():
            try:
                with lock:
                    if stopping.is_set():
                        return
                    child = subprocess.Popen([*base, "loop", *options, "--every", str(SYNC_EVERY), "--stop-on-eof"],
                                             cwd=ROOT, env=env, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                             encoding="utf-8", errors="replace", creationflags=flags)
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
            say("Sending the last results.")
            final = subprocess.run([*base, "once", *options], cwd=ROOT, env=env, stdout=subprocess.PIPE,
                                   encoding="utf-8", errors="replace", creationflags=flags)
            report(final.stdout)
            if final.returncode:
                say("Final sync was incomplete. The local results are saved. See logs/sync.status.")
        except OSError:
            say("Could not start the final sync. The local results are saved.")


def main():
    if "--field" in sys.argv[1:]:  # work handed out by the server, cycle by cycle (tools/pc_queue.py)
        import pc_queue

        sys.argv = [sys.argv[0], *[a for a in sys.argv[1:] if a not in ("--field", "--second")]]
        return pc_queue.main()
    cores = os.cpu_count() or 2
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--hours", type=float, default=10.0, help="hours of computing in total (default 10)")
    ap.add_argument("--workers", type=int, help="processes (default: all cores but one; --gentle: half)")
    ap.add_argument("--gentle", action="store_true",
                    help="half the cores at the lowest priority, for a computer that stays in use")
    ap.add_argument("--machine", help="name of this machine's branch (default: host name plus a short id)")
    ap.add_argument("--case-seed", type=int, help="which set of extra cases (default: one of its own, from the name)")
    ap.add_argument("--second", action="store_true", help="run the second atlas (sim.atlas2) instead of the first")
    ap.add_argument("--data-dir", help="default: data/atlas-pc (--second: data/atlas2-pc)")
    ap.add_argument("--no-pull", action="store_true", help="do not fetch the latest code")
    args = ap.parse_args()
    if args.workers is None:
        args.workers = max(1, cores // 2) if args.gentle else max(1, cores - 1)
    if args.workers < 1:
        ap.error("--workers must be at least 1")
    if args.data_dir is None:
        args.data_dir = "data/atlas2-pc" if args.second else "data/atlas-pc"
    args.flags = 0
    if args.gentle:
        if os.name == "nt":
            args.flags = GENTLE_FLAGS
        else:
            try:
                os.nice(19)  # lowest priority, inherited by every process started from here
            except OSError:
                pass
    if not args.machine:
        args.machine = machine_default()
    if args.case_seed is None:
        args.case_seed = case_seed_for(args.machine)

    awake = keep_awake()
    try:
        return helper(args, cores)
    finally:
        if awake is not None:
            if awake.stdin:
                awake.stdin.close()
            awake.terminate()


def helper(args, cores):
    data = ROOT / args.data_dir
    say(f"Spice Rush atlas{' (second)' if args.second else ''}, machine {args.machine}: {cores} cores here, using {args.workers}"
        + (" at low priority." if args.gentle else "."))

    told = False
    while True:
        if not args.no_pull:
            pull()
        go = ready(args.second)
        if go is not None:
            break
        if not told:
            say("The atlas is not published yet (the server is still building it). Waiting; leave this window open.")
            told = True
        time.sleep(WAIT_S)

    data.mkdir(parents=True, exist_ok=True)
    with sync_companion(args.data_dir, args.machine, go.get("extra_args", []), args.flags, args.second):
        code = run_atlas(args, data)
    if code == 0:  # only now: the last results have been sent
        say(f"FINISHED: {args.data_dir} is complete. Thank you! You can close this window.")
    return code


def atlas_command(args, hours_left, extra_args):
    return [
        sys.executable, "-m", "sim.atlas2" if args.second else "sim.atlas", "run",
        "--hours", f"{hours_left:.3f}",
        "--workers", str(args.workers),
        "--data-dir", args.data_dir,
        "--case-seed", str(args.case_seed),
        "--machine", args.machine,
        *[str(a) for a in extra_args],
    ]  # fmt: skip


def run_atlas(args, data):
    state_file = data / ("pc-run2.json" if args.second else "pc-run.json")
    try:
        state = json.loads(state_file.read_text(encoding="utf-8"))
    except Exception:
        state = {}
    spent = float(state.get("seconds", 0.0)) if state.get("case_seed") == args.case_seed else 0.0
    budget = args.hours * 3600.0
    crashes = 0
    while budget - spent > 60:
        go = ready(args.second) or {}
        cmd = atlas_command(args, (budget - spent) / 3600.0, go.get("extra_args", []))
        progress = f"{args.data_dir}/status.json" if args.second else "logs/atlas.status"
        say(f"Running: {(budget - spent) / 3600.0:.1f} h left. Progress: {progress}. Close the window to stop.")
        t0 = time.time()
        try:
            code = subprocess.call(cmd, cwd=ROOT, creationflags=args.flags)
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
            before = head()
            if not pull() or head() == before:
                say(f"No newer code on GitHub yet. Trying again in {WAIT_S / 60:.0f} minutes.")
                time.sleep(WAIT_S)
            continue
        crashes += 1
        say(f"The run stopped with code {code} (time {crashes} of {MAX_CRASHES}).")
        if crashes >= MAX_CRASHES:
            say("Giving up. Send the owner a photo of the lines above.")
            return 1
        time.sleep(RETRY_S)
        if not args.no_pull:
            pull()  # a fix from the server arrives this way

    (data / "PC-DONE.txt").write_text(
        f"finished {time.strftime('%Y-%m-%d %H:%M:%S')}, {spent / 3600.0:.1f} h on {args.workers} workers, case seed {args.case_seed}\n",
        encoding="utf-8",
    )
    say(f"Done: {spent / 3600.0:.1f} h computed.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        say("Stopped. Start it again to carry on.")
        sys.exit(1)
