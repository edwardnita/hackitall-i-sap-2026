#!/usr/bin/env python3
"""A helper machine that takes its work from the team's server, cycle by cycle.

    ./join.sh --field        (Windows: join.bat --field)        options: --gentle, --workers N, --hours H

Before every cycle it fetches the latest code and reads sim/field/queue.json. The first job listed there is run
as `python -m <module> <args> --workers N --machine NAME --data-dir <data_dir>`, and that folder is then
published on the branch <branch><name>. With no job listed the computer idles and looks again two minutes
later; after the queue's end time it finishes. So the server can start, change or stop the work of every helper
through git; nobody has to touch the helper again.

A job can only be a module of this repo's `sim` package. No AI, no game server, no keys. Safe to close and
start again: jobs carry on where they stopped.
"""
import argparse
from datetime import datetime
import json
import os
import re
import shutil
import tempfile
import subprocess
import sys
import time

import pc_atlas
from pc_atlas import ROOT, say

QUEUE = ROOT / "sim/field/queue.json"
IDLE_S = 120
BROKEN_S = 60
FINISHED = 3  # exit code of one cycle: the queue has ended
MODULE = re.compile(r"sim(\.[a-z_][a-z0-9_]*)+")
FOLDER = re.compile(r"data/[a-z0-9][a-z0-9_-]*")
BRANCH = re.compile(r"[a-z0-9]{1,16}/")


def queue():
    try:
        doc = json.loads(QUEUE.read_text(encoding="utf-8"))
        return doc if isinstance(doc, dict) else {}
    except Exception:
        return {}


def ended(doc):
    try:
        return datetime.now().astimezone() >= datetime.fromisoformat(doc["end"])
    except Exception:
        return False


def job(doc):
    """The first well-formed job, or None."""
    for item in doc.get("jobs") or []:
        if not isinstance(item, dict):
            continue
        module, folder = str(item.get("module", "")), str(item.get("data_dir", "data/field-pc"))
        branch, extra = str(item.get("branch", "field/")), item.get("args", [])
        if MODULE.fullmatch(module) and FOLDER.fullmatch(folder) and BRANCH.fullmatch(branch) and isinstance(extra, list):
            return module, [str(a) for a in extra], folder, branch
    return None


def atlas_complete(folder):
    try:
        status = json.loads((folder / "status.json").read_text())
        return status.get("role") == "leader" and status.get("stage") == "E" and status.get("complete") is True
    except (OSError, ValueError):
        return False


def atlas_first(args, config, end):
    leader = config["leader"]
    leading = args.machine == leader or args.machine.rsplit("-", 1)[-1] == leader.rsplit("-", 1)[-1]
    branch_machine = leader if leading else args.machine
    incoming = ROOT / "data/atlas-in"
    data = ROOT / ("data/atlas-transfer-pc" if leading else "data/atlas-pc")
    if leading and not data.exists():
        # Copy the last published checkpoint once. Leave the tracked copy clean for git pull.
        with tempfile.TemporaryDirectory(dir=data.parent) as tmp:
            snapshot = shutil.copytree(ROOT / "data/atlas", os.path.join(tmp, "checkpoint"))
            os.rename(snapshot, data)
    if not leading and atlas_complete(incoming / leader):
        return True

    sync = [sys.executable, str(ROOT / "tools/atlas_sync.py"), "once",
            "--data-dir", str(data), "--machine", branch_machine]
    if leading and atlas_complete(data):
        # The other laptop must be able to see the final checkpoint before the leader moves on.
        return subprocess.call(sync, cwd=ROOT) == 0

    data.mkdir(parents=True, exist_ok=True)
    identity = args.machine
    hours = 0.1
    extra = ["--helper"]
    if leading:
        # Atlas requires the immutable identity of the original plan author on resume.
        identity = json.loads((data / "plan/stage-1.json").read_text())["leader"]
        hours = config["total_hours"]
        extra = []
    cmd = [sys.executable, "-m", "sim.atlas", "run", "--hours", str(hours),
           "--workers", str(args.workers), "--machine", identity, "--data-dir", str(data), *extra]
    say("Resuming Atlas 1 as the planner." if leading else "Helping with Atlas 1.")
    if leading and subprocess.call([*sync, "--no-publish"], cwd=ROOT):
        say("Waiting for the other laptop’s saved Atlas results.")
        time.sleep(BROKEN_S)
        return False
    with pc_atlas.sync_companion(str(data), branch_machine, [], args.flags):
        remaining = datetime.fromisoformat(end).timestamp() - time.time()
        if remaining > 0:
            try:
                code = subprocess.call(cmd, cwd=ROOT, timeout=remaining, creationflags=args.flags)
                if code:
                    say(f"Atlas 1 exited with code {code}. Retrying in a minute.")
                    time.sleep(BROKEN_S)
            except subprocess.TimeoutExpired:
                say("Overnight cutoff reached.")
    return False


def cycle(args):
    """One round: run the current job for as long as it wants (jobs come in short chunks), then publish."""
    doc = queue()
    if ended(doc):
        return FINISHED
    if doc.get("atlas_first") and not atlas_first(args, doc["atlas_first"], doc["end"]):
        return 0
    todo = job(doc)
    if todo is None:
        say("Nothing to compute right now. Looking again in two minutes; leave this window open.")
        time.sleep(IDLE_S)
        return 0
    module, extra, folder, branch = todo
    (ROOT / folder).mkdir(parents=True, exist_ok=True)
    cmd = [sys.executable, "-m", module, *extra, "--workers", str(args.workers), "--machine", args.machine,
           "--data-dir", folder]  # fmt: skip
    say(f"Running {module} ({' '.join(extra)}). Close the window to stop.")
    t0 = time.time()
    try:
        code = subprocess.call(cmd, cwd=ROOT, creationflags=args.flags)
    except KeyboardInterrupt:
        code = None  # stopped by hand: still send what is there
    sync = [sys.executable, str(ROOT / "tools/atlas_sync.py"), "once", "--data-dir", folder, "--machine", args.machine,
            "--branch-prefix", branch, "--no-fetch"]  # fmt: skip
    sent = subprocess.run(sync, cwd=ROOT, env=dict(os.environ, PYTHONIOENCODING="utf-8"), stdout=subprocess.PIPE,
                          stderr=subprocess.STDOUT, encoding="utf-8", errors="replace", creationflags=args.flags)
    if sent.returncode:
        say("Could not send the results this time. They are saved here and leave with the next try.")
    if code is None:
        return 0
    if code != 0:
        say(f"The job stopped with code {code}. Waiting a minute for a fix from the server.")
        time.sleep(BROKEN_S)
    elif time.time() - t0 < 20:
        time.sleep(IDLE_S)  # nothing left to do in this job: do not spin
    return 0


def main():
    cores = os.cpu_count() or 2
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--hours", type=float, default=12.0, help="stop after this many hours at the latest (default 12)")
    ap.add_argument("--workers", type=int, help="processes (default: all cores but one; --gentle: half)")
    ap.add_argument("--gentle", action="store_true", help="half the cores at the lowest priority")
    ap.add_argument("--machine", help="name of this machine's branch (default: host name plus a short id)")
    ap.add_argument("--one-cycle", action="store_true", help=argparse.SUPPRESS)
    ap.add_argument("--flags", type=int, default=0, help=argparse.SUPPRESS)
    args = ap.parse_args()
    if args.one_cycle:
        return cycle(args)

    if args.workers is None:
        args.workers = max(1, cores // 2) if args.gentle else max(1, cores - 1)
    if args.gentle:
        if os.name == "nt":
            args.flags = pc_atlas.GENTLE_FLAGS
        else:
            try:
                os.nice(19)
            except OSError:
                pass
    args.machine = args.machine or pc_atlas.machine_default()
    say(f"Spice Rush helper, machine {args.machine}: {cores} cores here, using {args.workers}"
        + (" at low priority." if args.gentle else ".") + " The server decides what it computes.")
    awake = pc_atlas.keep_awake()
    until = time.time() + args.hours * 3600.0
    # Everything a cycle does lives in the child, so a fix pushed by the server takes effect on the next cycle.
    child = [sys.executable, str(ROOT / "tools/pc_queue.py"), "--one-cycle", "--workers", str(args.workers),
             "--machine", args.machine, "--flags", str(args.flags)]  # fmt: skip
    try:
        while time.time() < until:
            pc_atlas.pull()
            running = subprocess.Popen(child, cwd=ROOT)
            try:
                code = running.wait()
            except KeyboardInterrupt:
                say("Stopping: sending the last results.")
                try:
                    running.wait(timeout=180)
                except (subprocess.TimeoutExpired, KeyboardInterrupt):
                    running.kill()
                say("Stopped. Start it again to carry on.")
                return 1
            if code == FINISHED:
                say("FINISHED: the server has no more work for tonight. Thank you! You can close this window.")
                return 0
            if code != 0:
                time.sleep(BROKEN_S)
        say("Done: the hours are used up.")
        return 0
    finally:
        if awake is not None:
            if awake.stdin:
                awake.stdin.close()
            awake.terminate()


if __name__ == "__main__":
    sys.exit(main())
