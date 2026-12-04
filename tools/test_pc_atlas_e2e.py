"""End to end: tools/pc_atlas.py on a helper clone, against a stand-in atlas, in a temporary repo (Linux, about 1 minute).

    python3 -m unittest tools.test_pc_atlas_e2e

Not part of tools.test_atlas_sync (the go-ahead check runs that one): this test starts real processes and waits.
Checks: waiting for the go-ahead file, exit code 75 (pull newer code, restart at once, not a crash), a crash
(counted, retried), the sync companion publishing during the run and restarted after it is killed, the final
publish, hours counted across restarts, and --gentle (half the cores, lowest priority).
"""
import json
import os
from pathlib import Path
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import time
import unittest

ROOT = Path(__file__).resolve().parents[1]

STAND_IN = r'''"""Stand-in for sim.atlas: the flags of docs/briefs/atlas-build.md section 6, scripted behaviour."""
import argparse, json, os, sys, time
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument("command")
for flag in ("--hours", "--workers", "--data-dir", "--case-seed", "--machine", "--in-dir", "--start-method"):
    ap.add_argument(flag)
ap.add_argument("--helper", action="store_true")
args = ap.parse_args()
data = Path(args.data_dir)
data.mkdir(parents=True, exist_ok=True)
calls = Path("logs/stand-in-calls.jsonl")
calls.parent.mkdir(exist_ok=True)
n = 1 + (len(calls.read_text(encoding="utf-8").splitlines()) if calls.exists() else 0)
with calls.open("a", encoding="utf-8") as out:
    out.write(json.dumps({"n": n, "argv": sys.argv[1:], "nice": os.nice(0),
                          "version": Path("sim/atlas/VERSION").read_text(encoding="utf-8").strip()}) + "\n")
results = data / "results.jsonl"

def batch():
    with results.open("a", encoding="utf-8") as out:
        out.write(json.dumps({"run": n, "t": time.time()}) + "\n")
    status = data / "status.json"
    status.with_suffix(".tmp").write_text(json.dumps({"machine": args.machine, "role": "helper", "workers": int(args.workers),
        "stage": "A", "matches": n, "matches_per_second": 1.0, "units_done_here": n, "units_done_all": n,
        "units_total": 99, "updated": time.strftime("%Y-%m-%dT%H:%M:%S+00:00", time.gmtime()), "plan": "p"}),
        encoding="utf-8")
    os.replace(status.with_suffix(".tmp"), status)

batch()
if n == 1:
    while not Path("logs/go-75").exists():
        time.sleep(0.2)
    sys.exit(75)          # "newer code needed"
if n == 2:
    sys.exit(3)           # a crash
end = time.time() + float(args.hours) * 3600
while time.time() < end and not Path("logs/finish").exists():
    batch()
    time.sleep(0.5)
'''


def sh(cwd, *cmd, **kwargs):
    return subprocess.run(cmd, cwd=cwd, check=True, capture_output=True, timeout=60, **kwargs).stdout


def wait_for(predicate, seconds=60, what="condition"):
    until = time.monotonic() + seconds
    while time.monotonic() < until:
        if predicate():
            return
        time.sleep(0.2)
    raise AssertionError("timed out waiting for " + what)


def sync_loops(clone):
    """pids of atlas_sync.py loop processes running in this clone (Linux /proc)."""
    found = []
    for proc in Path("/proc").iterdir():
        if not proc.name.isdigit():
            continue
        try:
            cmd = (proc / "cmdline").read_bytes().split(b"\0")
            if b"loop" in cmd and any(c.endswith(b"atlas_sync.py") for c in cmd) and \
                    os.readlink(proc / "cwd") == str(clone):
                found.append(int(proc.name))
        except OSError:
            continue
    return found


@unittest.skipUnless(sys.platform.startswith("linux"), "uses /proc")
class HelperEndToEnd(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.env = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1", GIT_AUTHOR_NAME="Atlas",
                        GIT_COMMITTER_NAME="Atlas", GIT_AUTHOR_EMAIL="atlas", GIT_COMMITTER_EMAIL="atlas",
                        SPICE_KIT=str(self.root / "no-kit"), PC_ATLAS_PACE="1", PYTHONDONTWRITEBYTECODE="1")
        self.origin, self.server, self.helper = self.root / "origin.git", self.root / "server", self.root / "helper"
        self.git(self.root, "init", "-q", "--bare", "--initial-branch=main", str(self.origin))
        self.git(self.root, "clone", "-q", str(self.origin), str(self.server))
        (self.server / "tools").mkdir()
        for name in ("atlas_sync.py", "pc_atlas.py", "localkit.py"):
            shutil.copyfile(ROOT / "tools" / name, self.server / "tools" / name)
        (self.server / "sim/atlas").mkdir(parents=True)
        (self.server / "sim/__init__.py").write_text("", encoding="utf-8")
        (self.server / "sim/atlas/__init__.py").write_text("", encoding="utf-8")
        (self.server / "sim/atlas/__main__.py").write_text(STAND_IN, encoding="utf-8")
        (self.server / "sim/atlas/VERSION").write_text("1\n", encoding="utf-8")
        (self.server / ".gitignore").write_text("data/\nlogs/\n__pycache__/\n", encoding="utf-8")
        self.commit(self.server, "Fixture")
        self.git(self.root, "clone", "-q", str(self.origin), str(self.helper))

    def git(self, cwd, *args):
        return sh(cwd, "git", *args, env=self.env)

    def commit(self, clone, message):
        self.git(clone, "add", "-A")
        self.git(clone, "commit", "-q", "-m", message)
        self.git(clone, "push", "-q", "origin", "main")

    def calls(self):
        path = self.helper / "logs/stand-in-calls.jsonl"
        if not path.exists():
            return []
        return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]

    def start(self, *args):
        log = (self.root / "helper.log").open("a", encoding="utf-8")
        self.addCleanup(log.close)
        proc = subprocess.Popen([sys.executable, "tools/pc_atlas.py", *args], cwd=self.helper, env=self.env,
                                stdin=subprocess.DEVNULL, stdout=log, stderr=subprocess.STDOUT)
        self.addCleanup(lambda: proc.poll() is None and proc.kill())
        return proc

    def said(self):
        return (self.root / "helper.log").read_text(encoding="utf-8")

    def test_helper_run_from_go_ahead_to_final_publish(self):
        proc = self.start("--hours", "0.05", "--workers", "2")
        wait_for(lambda: "not published yet" in self.said(), what="the waiting message")
        time.sleep(2)
        self.assertEqual(self.calls(), [])

        # The server publishes a plan and the go-ahead.
        (self.server / "data/atlas").mkdir(parents=True)
        (self.server / "data/atlas/plan.json").write_text('{"stage": "A"}', encoding="utf-8")
        sh(self.server, sys.executable, "tools/atlas_sync.py", "once", "--data-dir", "data/atlas", "--machine",
           "server", env=self.env)
        (self.server / "pc-atlas.ready").write_text('{"extra_args": ["--helper"]}', encoding="utf-8")
        self.commit(self.server, "Go-ahead")
        wait_for(lambda: len(self.calls()) == 1, what="the first atlas run")

        # Exit code 75: newer code is pushed, the helper pulls it and restarts at once.
        (self.server / "sim/atlas/VERSION").write_text("2\n", encoding="utf-8")
        self.commit(self.server, "Newer atlas")
        (self.helper / "logs/go-75").touch()
        wait_for(lambda: len(self.calls()) == 3, what="the restarts")  # run 2 crashes, run 3 keeps going

        # The companion publishes while the atlas runs; killed, it is started again.
        name = self.calls()[0]["argv"][self.calls()[0]["argv"].index("--machine") + 1]
        ref = f"refs/heads/machine/{name}"
        wait_for(lambda: self.git(self.origin, "for-each-ref", ref), what="the first publish")
        first, = sync_loops(self.helper)
        os.kill(first, signal.SIGKILL)
        wait_for(lambda: "Restarting atlas sync" in self.said(), what="the restart message")
        wait_for(lambda: sync_loops(self.helper) not in ([], [first]), what="a new sync process")
        wait_for(lambda: (self.helper / "data/atlas-in/server/plan.json").exists(), what="the server's plan")

        (self.helper / "logs/finish").touch()
        self.assertEqual(proc.wait(timeout=120), 0, self.said())
        said = self.said()
        for line in ("Updating and restarting", "stopped with code 3 (time 1 of 12)", "Sending the last results",
                     "FINISHED"):
            self.assertIn(line, said)
        self.assertNotIn("Traceback", said)
        self.assertEqual(sync_loops(self.helper), [])

        calls = self.calls()
        self.assertEqual([c["version"] for c in calls], ["1", "2", "2"])
        self.assertRegex(name, r"^[a-z0-9-]+-[a-z0-9]{4}$")
        for c in calls:
            argv = c["argv"]
            self.assertIn("--helper", argv)
            self.assertEqual(argv[argv.index("--machine") + 1], name)
            self.assertEqual(argv[argv.index("--workers") + 1], "2")
        seeds = {c["argv"][c["argv"].index("--case-seed") + 1] for c in calls}
        self.assertEqual(len(seeds), 1)
        hours = [float(c["argv"][c["argv"].index("--hours") + 1]) for c in calls]
        self.assertEqual(hours, sorted(hours, reverse=True))
        # The final publish carries the last results and the finish note.
        data = self.helper / "data/atlas-pc"
        for file in ("results.jsonl", "status.json", "PC-DONE.txt", "pc-run.json"):
            self.assertEqual(self.git(self.origin, "show", f"{ref}:{file}"), (data / file).read_bytes(), file)
        spent = json.loads((data / "pc-run.json").read_text(encoding="utf-8"))["seconds"]
        self.assertGreater(spent, 0)

        # Started again: the hours already spent are counted; --gentle uses half the cores at low priority.
        proc = self.start("--hours", "0.05", "--gentle")
        self.assertEqual(proc.wait(timeout=120), 0, self.said())
        last = self.calls()[-1]
        self.assertEqual(len(self.calls()), 4)
        argv = last["argv"]
        self.assertAlmostEqual(float(argv[argv.index("--hours") + 1]), 0.05 - spent / 3600, delta=0.002)
        self.assertEqual(argv[argv.index("--workers") + 1], str(max(1, (os.cpu_count() or 2) // 2)))
        self.assertEqual(last["nice"], 19)
        self.assertEqual(argv[argv.index("--machine") + 1], name)  # the same name after a restart


if __name__ == "__main__":
    unittest.main()
