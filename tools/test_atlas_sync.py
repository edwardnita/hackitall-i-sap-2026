"""Integration checks with a disposable bare origin and two dirty main worktrees."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from contextlib import redirect_stdout
import io
import json
import os
from pathlib import Path
import re
import shutil
import socket
import subprocess
import sys
import tempfile
from threading import Event
import time
import unittest
from unittest.mock import patch

from tools import atlas_sync, pc_atlas


def run(cmd, cwd, **kwargs):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, timeout=30, **kwargs)


def git(cwd, *args):
    return run(["git", *args], cwd, check=True).stdout


def contents(folder):
    return {p.relative_to(folder).as_posix(): p.read_bytes() for p in folder.rglob("*") if p.is_file()}


def wait_for(predicate, seconds=15):
    until = time.monotonic() + seconds
    while time.monotonic() < until:
        if predicate():
            return
        time.sleep(0.05)
    raise AssertionError("timed out waiting for fixture")


class Exchange(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        env = patch.dict(os.environ, {
            "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1",
            "GIT_AUTHOR_NAME": "Atlas", "GIT_COMMITTER_NAME": "Atlas",
            "GIT_AUTHOR_EMAIL": "atlas", "GIT_COMMITTER_EMAIL": "atlas",
            "SPICE_KIT": str(self.root / "no-kit"),
        })
        env.start()
        self.addCleanup(env.stop)
        self.origin = self.root / "origin.git"
        self.server = self.root / "server"
        self.pc = self.root / "pc"
        git(self.root, "init", "--bare", "--initial-branch=main", str(self.origin))
        git(self.root, "clone", str(self.origin), str(self.server))
        (self.server / "tools").mkdir()
        for name in ("atlas_sync.py", "localkit.py"):
            shutil.copyfile(Path(__file__).with_name(name), self.server / "tools" / name)
        (self.server / ".gitignore").write_text("data/\nlogs/\n__pycache__/\n", encoding="utf-8")
        (self.server / "notes").write_bytes(b"main\n")
        git(self.server, "add", ".")
        git(self.server, "commit", "-m", "Fixture")
        git(self.server, "push", "origin", "main")
        git(self.root, "clone", str(self.origin), str(self.pc))
        for clone in (self.server, self.pc):
            (clone / "notes").write_bytes(b"staged\n")
            git(clone, "add", "notes")
            (clone / "notes").write_bytes(b"unstaged\n")
            (clone / "outside").write_bytes(b"outside the atlas")
            (clone / ".git/FETCH_HEAD").write_bytes(b"belongs to main\n")
            self.data(clone).mkdir(parents=True)
        self.ref = "refs/heads/machine/server"

    def data(self, clone):
        return clone / "data" / ("atlas" if clone == self.server else "atlas-pc")

    def cmd(self, clone, command, *args, machine=None):
        return [sys.executable, "tools/atlas_sync.py", command, "--machine", machine or clone.name,
                "--data-dir", self.data(clone).relative_to(clone).as_posix(), *args]

    def once(self, clone, *args, machine=None):
        proc = run(self.cmd(clone, "once", *args, machine=machine), clone, encoding="utf-8")
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        return proc.stdout

    def main_state(self, clone):
        return (git(clone, "status", "--porcelain"), git(clone, "symbolic-ref", "HEAD"),
                git(clone, "rev-parse", "HEAD"), (clone / ".git/index").read_bytes(),
                (clone / ".git/FETCH_HEAD").read_bytes(), (clone / "notes").read_bytes())

    def test_round_trip_objects_rotations_and_index_isolation(self):
        server, pc = self.data(self.server), self.data(self.pc)
        (server / "plan").mkdir()
        (server / "plan/stage-1.json").write_bytes(b'{"stage":1}\r\n')
        rows = server / "rows.jsonl"
        rows.write_bytes(b'{"unit":1}\n{"unit":')
        (pc / "binary result").write_bytes(bytes(range(256)))
        git(self.pc, "config", "core.autocrlf", "true")
        before = [self.main_state(c) for c in (self.server, self.pc)]
        (self.server / ".git/index.lock").touch()
        self.once(self.server)
        (self.server / ".git/index.lock").unlink()
        self.once(self.pc)
        self.once(self.server)
        pc_copy = self.pc / "data/atlas-in/server"
        server_copy = self.server / "data/atlas-in/pc"
        self.assertEqual(contents(server), contents(pc_copy))
        self.assertEqual(contents(pc), contents(server_copy))
        branches = git(self.origin, "for-each-ref", "--format=%(refname)", "refs/heads").splitlines()
        self.assertEqual(set(branches), {b"refs/heads/main", self.ref.encode(), b"refs/heads/machine/pc"})
        unchanged = pc_copy / "plan/stage-1.json"
        os.utime(unchanged, (1000, 1000))
        first = git(self.origin, "rev-parse", self.ref).strip()
        def objects():
            return set(git(self.origin, "cat-file", "--batch-all-objects",
                           "--batch-check=%(objectname) %(objecttype)").splitlines())
        before_objects = objects()
        with rows.open("ab") as out:
            out.write(b'2}\n')
        self.once(self.server, "--no-fetch")
        self.assertEqual(git(self.origin, "rev-parse", self.ref + "^").strip(), first)
        self.assertCountEqual([v.split()[1] for v in objects() - before_objects], [b"blob", b"tree", b"commit"])
        self.once(self.pc, "--no-publish")
        self.assertEqual(unchanged.stat().st_mtime, 1000)
        self.assertEqual(contents(server), contents(pc_copy))
        count = objects()
        self.assertIn("unchanged", self.once(self.server))
        self.assertEqual(objects(), count)
        rows.rename(server / "results-01.jsonl")
        rows.write_bytes(b'{"unit":3}\n')
        (server / "plan/stage-1.json").unlink()
        self.once(self.server)
        self.once(self.pc)
        self.assertEqual(contents(server), contents(pc_copy))
        self.assertEqual(before, [self.main_state(c) for c in (self.server, self.pc)])

    def test_exclusions_scan_the_bytes_and_names(self):
        data = self.data(self.server)
        (data / "results").write_bytes(b"first result")
        self.once(self.server)
        with (data / "too-big").open("wb") as stream:
            stream.truncate(atlas_sync.LIMIT + 1)
        (data / ".git").mkdir()
        (data / ".git/config").write_bytes(b"local only")
        if os.name != "nt":
            (data / "link").symlink_to(self.server / "outside")
            (data / "dirlink").symlink_to(self.server / "tools", target_is_directory=True)
        # Exercise save.sh's pattern without a token or real credential in the fixture.
        (data / "marked").write_bytes(b"BEGIN " + b"PRIVATE KEY")
        with patch.dict(os.environ, SPICE_ADMIN_SECRET="fixture-value-only"):
            (data / "results").write_bytes(b"binary\x00fixture-value-only\xff")
            (data / "ok").write_bytes(b"safe")
            line = self.once(self.server)
        self.assertIn("left out 1 (over 45 MB)", line)
        self.assertIn("left out 2 (credential check)", line)
        self.assertNotIn("fixture-value-only", line)
        self.assertEqual(git(self.origin, "ls-tree", "-r", "--name-only", self.ref), b"ok\n")

    def test_loop_recovers_and_status_is_bounded(self):
        data = self.data(self.server)
        (data / "progress").write_bytes(b"new")
        offline = self.root / "offline.git"
        self.origin.rename(offline)
        log = self.server / "logs/sync.status"
        log.parent.mkdir()
        log.write_text("previous round\n" * 199, encoding="utf-8")
        cmd = self.cmd(self.server, "loop", "--every", "0.1", "--stop-on-eof")
        with subprocess.Popen(cmd, cwd=self.server, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL) as loop:
            try:
                wait_for(lambda: "failed" in log.read_text(encoding="utf-8"))
                self.assertIsNone(loop.poll())
                offline.rename(self.origin)
                wait_for(lambda: "published server" in log.read_text(encoding="utf-8"))
            finally:
                loop.stdin.close()
                loop.wait(timeout=20)
        self.assertEqual(loop.returncode, 0)
        self.assertLess(len(log.read_text(encoding="utf-8").splitlines()), 200)
        self.assertEqual(git(self.origin, "show", self.ref + ":progress"), b"new")

    def test_remote_rewrite_removal_and_file_directory_changes(self):
        data = self.data(self.server)
        path = data / "swap"
        path.write_bytes(b"old")
        self.once(self.server)
        first = git(self.origin, "rev-parse", self.ref).decode().strip()
        self.once(self.pc)
        path.unlink()
        path.mkdir()
        (path / "nested").write_bytes(b"new")
        self.once(self.server)
        self.once(self.pc)
        mirror = self.pc / "data/atlas-in/server"
        self.assertEqual(contents(mirror), contents(data))
        git(self.origin, "update-ref", self.ref, first)
        self.once(self.pc)
        self.assertEqual(contents(mirror), {"swap": b"old"})
        self.once(self.server)
        self.assertEqual(git(self.origin, "rev-parse", self.ref + "^").decode().strip(), first)
        git(self.origin, "update-ref", "-d", self.ref)
        kept = contents(mirror)
        self.assertIn("1 gone from origin (last copy kept)", self.once(self.pc))
        self.assertEqual(contents(mirror), kept)
        manifests = list((self.pc / ".git/atlas-sync").glob("*/server.json"))
        self.assertTrue(json.loads(manifests[0].read_text(encoding="utf-8"))["gone"])
        self.once(self.server)  # the branch comes back: the mark goes, the copy follows again
        self.once(self.pc)
        self.assertNotIn("gone", json.loads(manifests[0].read_text(encoding="utf-8")))
        self.assertEqual(contents(mirror), contents(data))

    def test_competing_publishers_preserve_ancestry(self):
        (self.data(self.server) / "rows").write_bytes(b"base")
        self.once(self.server)
        base = git(self.origin, "rev-parse", self.ref).strip()
        for c in (self.pc, self.server):
            (self.data(c) / "rows").write_bytes(c.name.encode())
        def publish(c):
            return run(self.cmd(c, "once", "--no-fetch", machine="server"), c, encoding="utf-8")
        with ThreadPoolExecutor(max_workers=2) as pool:
            outcomes = list(pool.map(publish, [self.pc, self.server]))
        accepted = [p for p in outcomes if p.returncode == 0]
        self.assertTrue(accepted)
        history = git(self.origin, "rev-list", self.ref).splitlines()
        self.assertEqual(len(history), 1 + len(accepted))
        self.assertEqual(history[-1], base)
        self.assertIn(git(self.origin, "show", self.ref + ":rows"), [b"pc", b"server"])
        self.once(self.server)
        git(self.origin, "fsck", "--strict")

    def test_two_publishers_in_one_clone_log_both_rounds(self):
        (self.data(self.pc) / "rows").write_bytes(b"result")
        before = self.main_state(self.pc)
        with ThreadPoolExecutor(max_workers=2) as pool:
            outcomes = list(pool.map(lambda _: self.once(self.pc), range(2)))
        self.assertEqual(sum("unchanged" in line for line in outcomes), 1)
        log = (self.pc / "logs/sync.status").read_text(encoding="utf-8").splitlines()
        self.assertCountEqual(log, [line.strip() for line in outcomes])
        self.assertEqual(git(self.origin, "rev-list", "--count", "refs/heads/machine/pc"), b"1\n")
        self.assertEqual(before, self.main_state(self.pc))

    def test_append_and_main_update_during_snapshot(self):
        path = self.data(self.server) / "rows"
        path.write_bytes(b'{"unit":1}\n{"unit":')
        pc_change = self.pc / "updated-code"
        pc_change.touch()
        git(self.pc, "add", pc_change.name)
        git(self.pc, "commit", "-m", "New code", "--only", pc_change.name)
        git(self.pc, "push", "origin", "main")
        captured, resume = Event(), Event()
        real_git = atlas_sync.git

        def paused_git(*args, **kwargs):
            if args[0] == "hash-object":
                captured.set()
                if not resume.wait(10):
                    raise AssertionError("snapshot was not resumed")
            return real_git(*args, **kwargs)

        with (patch.object(atlas_sync, "ROOT", self.server), patch.object(atlas_sync, "git", paused_git),
              patch.object(sys, "argv", self.cmd(self.server, "once")[1:]), redirect_stdout(io.StringIO()),
              ThreadPoolExecutor(max_workers=1) as pool):
            future = pool.submit(atlas_sync.main)
            try:
                self.assertTrue(captured.wait(10))
                git(self.server, "pull", "--ff-only")
                (self.server / "updated-code").write_bytes(b"edited")
                git(self.server, "commit", "-m", "Edit code", "--only", "updated-code")
                with path.open("ab") as out:
                    out.write(b'2}\n')
            finally:
                resume.set()
            self.assertEqual(future.result(timeout=10), 0)
        self.assertEqual(git(self.server, "diff", "--cached", "--name-only"), b"notes\n")
        self.assertEqual(git(self.server, "show", "HEAD:updated-code"), b"edited")
        self.assertEqual(git(self.origin, "show", self.ref + ":rows"), b'{"unit":1}\n{"unit":')
        self.once(self.server)
        self.assertEqual(git(self.origin, "show", self.ref + ":rows"), path.read_bytes())

    def test_readers_see_complete_blobs_and_interrupted_copy_recovers(self):
        path = self.data(self.server) / "rows"
        path.write_bytes(b"first complete blob")
        self.once(self.server)
        self.once(self.pc)
        mirror = self.pc / "data/atlas-in/server/rows"
        old = mirror.read_bytes()
        path.write_bytes(b"next complete blob")
        self.once(self.server)
        paused, resume = Event(), Event()
        real_git = atlas_sync.git

        def failed_copy(*args, **kwargs):
            if args[0] == "cat-file" and "output" in kwargs:
                kwargs["output"].write(b"partial")
                kwargs["output"].flush()
                paused.set()
                if not resume.wait(10):
                    raise AssertionError("copy was not resumed")
                raise atlas_sync.SyncError("interrupted copy")
            return real_git(*args, **kwargs)

        with (patch.object(atlas_sync, "ROOT", self.pc), patch.object(atlas_sync, "git", failed_copy),
              patch.object(sys, "argv", self.cmd(self.pc, "once", "--no-publish")[1:]),
              redirect_stdout(io.StringIO()), ThreadPoolExecutor(max_workers=1) as pool):
            future = pool.submit(atlas_sync.main)
            try:
                self.assertTrue(paused.wait(10))
                self.assertEqual(mirror.read_bytes(), old)
            finally:
                resume.set()
            self.assertEqual(future.result(timeout=10), 1)
        self.assertEqual(contents(mirror.parent), {"rows": old})
        self.once(self.pc, "--no-publish")
        self.assertEqual(contents(mirror.parent), {"rows": path.read_bytes()})

    def test_ready_probe_before_first_batch(self):
        self.data(self.server).rmdir()
        self.once(self.server)
        self.once(self.pc)
        self.assertTrue((self.pc / "data/atlas-in/server").is_dir())
        self.data(self.server).mkdir()
        path = self.data(self.server) / "results"
        path.write_bytes(b"first batch")
        self.once(self.server)
        self.data(self.server).rename(self.server / "moved-data")
        proc = run(self.cmd(self.server, "once"), self.server)
        self.assertNotEqual(proc.returncode, 0)
        self.assertEqual(git(self.origin, "show", self.ref + ":results"), b"first batch")

    def test_pc_supervises_child_and_reports_denial_once(self):
        # A controlled companion exits on the first attempt, then honours
        # EOF. Exercise the real supervisor, including its final subprocess.
        script = self.pc / "tools/atlas_sync.py"
        script.write_text(
            "from pathlib import Path\nimport sys\n"
            "log = Path('sync-calls')\nfirst = not log.exists()\n"
            "with log.open('a', encoding='utf-8') as f: f.write(sys.argv[1] + '\\n')\n"
            f"print({atlas_sync.DENIED!r}, flush=True)\n"
            "if first: sys.exit(1)\n"
            "if sys.argv[1] == 'loop': sys.stdin.buffer.read()\n", encoding="utf-8")
        output = io.StringIO()
        with patch.object(pc_atlas, "ROOT", self.pc), redirect_stdout(output):
            with pc_atlas.sync_companion("data/atlas-pc", "pc", []):
                log = self.pc / "sync-calls"
                wait_for(lambda: log.exists() and log.read_bytes().count(b"loop") == 2)
        self.assertEqual(log.read_text(encoding="utf-8").splitlines(), ["loop", "loop", "once"])
        self.assertEqual(output.getvalue().count("please add my GitHub account to the repo"), 1)

    def test_pc_upgrades_and_final_snapshot(self):
        ready = self.pc / "pc-atlas.ready"
        ready.write_text('{"extra_args":["--helper"]}', encoding="utf-8")
        calls = []
        def atlas(cmd, cwd, **kwargs):
            calls.append(cmd)
            (self.data(self.pc) / "results").write_bytes(b"finished")
            return 75 if len(calls) == 1 else 0
        with (patch.object(pc_atlas, "ROOT", self.pc), patch.object(pc_atlas, "READY", ready),
              patch.object(pc_atlas, "keep_awake", return_value=None), patch.object(pc_atlas, "pull") as pull,
              patch.object(pc_atlas, "head", side_effect=["old", "new"]),
              patch.object(sys, "argv", ["pc_atlas", "--hours", "1", "--workers", "2", "--machine", "pc"]),
              patch.object(subprocess, "call", side_effect=atlas), redirect_stdout(io.StringIO())):
            self.assertEqual(pc_atlas.main(), 0)
        self.assertEqual(pull.call_count, 2)
        self.assertEqual(len(calls), 2)
        self.assertIn("--helper", calls[-1])
        self.assertEqual(calls[-1][calls[-1].index("--machine") + 1], "pc")
        self.once(self.server, "--no-publish")
        self.assertEqual(contents(self.data(self.pc)), contents(self.server / "data/atlas-in/pc"))
        self.assertTrue((self.data(self.pc) / "PC-DONE.txt").exists())

    # ---- many machines (docs/briefs/atlas-pool.md) ----

    def clone(self, name):
        path = self.root / name
        git(self.root, "clone", "-q", str(self.origin), str(path))
        (path / "data/atlas-pc").mkdir(parents=True)
        return path

    def test_same_host_name_gets_different_machine_names(self):
        names = []
        for clone in (self.server, self.pc, self.server):
            proc = run([sys.executable, "tools/atlas_sync.py", "name"], clone, encoding="utf-8", check=True)
            names.append(proc.stdout.strip())
        host = atlas_sync.machine_name(socket.gethostname())[:24].strip("-")
        self.assertEqual(names[0], names[2])  # kept across runs
        self.assertNotEqual(names[0], names[1])
        for name in names:
            self.assertRegex(name, "^" + re.escape(host) + "-[a-z0-9]{4}$")
        self.assertNotIn(b"machine-id", git(self.server, "status", "--porcelain", "--ignored"))

    def test_four_machines_at_once_and_fifteen_branches_stay_fast(self):
        clones = [self.server, self.pc, self.clone("mac"), self.clone("linux")]
        for c in clones:
            (self.data(c) / "rows.jsonl").write_bytes(f'{{"from":"{c.name}"}}\n'.encode())
            (self.data(c) / "status.json").write_bytes(b'{"matches": 1}')
        for _ in range(2):
            with ThreadPoolExecutor(max_workers=4) as pool:
                list(pool.map(lambda c: run(self.cmd(c, "once"), c), clones))
        for c in clones:
            self.once(c)
        for c in clones:
            for other in clones:
                if other is not c:
                    self.assertEqual(contents(self.data(other)), contents(c / "data/atlas-in" / other.name))
        # Fifteen more machines; then a round in which nothing changed stays quick.
        blob = run(["git", "hash-object", "-w", "--stdin"], self.server, input=b"x", check=True).stdout.strip()
        tree = run(["git", "mktree"], self.server, input=b"100644 blob " + blob + b"\tstatus.json\n",
                   check=True).stdout.strip()
        commit = git(self.server, "commit-tree", tree.decode(), "-m", "peer").decode().strip()
        git(self.server, "push", "-q", "origin", *[f"{commit}:refs/heads/machine/peer-{i}" for i in range(15)])
        self.once(self.pc)
        self.assertEqual(len(list((self.pc / "data/atlas-in").iterdir())), 18)
        started = time.monotonic()
        line = self.once(self.pc)
        self.assertIn("fetched 18 peers (0 changed files", line)
        self.assertLess(time.monotonic() - started, 8)

    def test_hostile_branch_is_mirrored_without_unsafe_entries(self):
        def obj(kind, raw):
            return run(["git", "hash-object", "--literally", "-t", kind, "-w", "--stdin"], self.server,
                       input=raw, check=True).stdout.strip().decode()
        def tree(entries):
            return obj("tree", b"".join(mode + b" " + name + b"\0" + bytes.fromhex(oid)
                                        for mode, name, oid in sorted(entries, key=lambda e: e[1])))
        fine, escape = obj("blob", b"fine"), obj("blob", b"escape")
        big = obj("blob", bytes(50_000_000))
        inner = tree([(b"100644", b"x", escape)])
        top = tree([
            (b"100644", b"Ok.json", fine), (b"100644", b"ok.json", fine),  # same name on Windows and macOS
            (b"100755", b"run.sh", fine),                                  # executable bit is dropped
            (b"120000", b"link", obj("blob", b"../../../outside")),        # symlink
            (b"40000", b"..", inner),                                      # ../x
            (b"100644", b"/abs", escape),                                  # absolute path
            (b"100644", b"C:\\evil", escape),                              # drive letter
            (b"100644", b"CON.json", escape),                              # reserved on Windows
            (b"40000", b".git", tree([(b"100644", b"config", escape)])),
            (b"100644", b"big.bin", big),                                  # 50 MB
            (b"160000", b"sub", git(self.server, "rev-parse", "HEAD").decode().strip()),
        ])
        commit = git(self.server, "commit-tree", top, "-m", "hostile").decode().strip()
        git(self.server, "push", "-q", "origin", f"{commit}:refs/heads/machine/evil")

        def outside():
            return {p: p.read_bytes() for p in self.root.rglob("*") if p.is_file() and ".git" not in p.parts
                    and "atlas-in" not in p.parts and "logs" not in p.parts}
        before = outside()
        line = self.once(self.pc, "--no-publish")
        mirror = self.pc / "data/atlas-in/evil"
        self.assertEqual(contents(mirror), {"Ok.json": b"fine", "run.sh": b"fine"})
        self.assertFalse(os.access(mirror / "run.sh", os.X_OK))
        self.assertFalse(any(p.is_symlink() for p in mirror.rglob("*")))
        self.assertEqual(before, outside())
        for note in ("left out 2 (links or submodules from evil)", "left out 1 (over 45 MB from evil)",
                     "left out 5 (unsafe or non-portable names from evil)",
                     "left out 1 (names that collide on Windows or macOS from evil)"):
            self.assertIn(note, line)
        self.assertIn("fetched 1 peers (0 changed files", self.once(self.pc, "--no-publish"))

    def test_without_push_rights_keeps_fetching(self):
        hook = self.origin / "hooks/pre-receive"
        hook.write_text("#!/bin/sh\nwhile read old new ref; do\n  case \"$ref\" in\n"
                        "    refs/heads/machine/guest) echo 'ERROR: Permission to team/repo.git denied to guest.' >&2;"
                        " exit 1 ;;\n  esac\ndone\nexit 0\n", encoding="utf-8")
        hook.chmod(0o755)
        guest = self.clone("guest")
        (self.data(self.server) / "plan.json").write_bytes(b'{"stage":1}')
        self.once(self.server)
        (self.data(guest) / "rows").write_bytes(b"guest rows")
        proc = run(self.cmd(guest, "once"), guest, encoding="utf-8")
        self.assertEqual(proc.returncode, 1)
        self.assertIn(atlas_sync.DENIED, proc.stdout)
        self.assertNotIn("team/repo", proc.stdout)
        self.assertEqual(contents(guest / "data/atlas-in/server"), {"plan.json": b'{"stage":1}'})
        self.assertNotIn(b"machine/guest", git(self.origin, "for-each-ref"))
        # In the loop the refused push is not retried every round, and fetching goes on.
        args = argparse.Namespace(no_publish=False, no_fetch=False, machine="guest", data_dir=Path("data/atlas-pc"),
                                  in_dir=Path("data/atlas-in"))
        with patch.object(atlas_sync, "ROOT", guest):
            first, second = [], []
            self.assertFalse(atlas_sync.attempt(args, first))
            (self.data(self.server) / "plan.json").write_bytes(b'{"stage":2}')
            self.once(self.server)
            self.assertFalse(atlas_sync.attempt(args, second))
        self.assertIn(atlas_sync.DENIED, first[0])
        self.assertIn("not tried", second[0])
        self.assertEqual(contents(guest / "data/atlas-in/server"), {"plan.json": b'{"stage":2}'})


if __name__ == "__main__":
    unittest.main()
