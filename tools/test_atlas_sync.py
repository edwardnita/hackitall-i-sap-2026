"""Integration checks with a disposable bare origin and two dirty main worktrees."""
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager, redirect_stdout
import io
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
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
        self.once(self.pc)
        self.assertFalse(mirror.exists())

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

    def test_pc_upgrades_and_final_snapshot(self):
        ready = self.pc / "pc-atlas.ready"
        ready.write_text('{"extra_args":["--helper"]}', encoding="utf-8")
        calls = []
        def atlas(cmd, cwd):
            calls.append(cmd)
            (self.data(self.pc) / "results").write_bytes(b"finished")
            return 75 if len(calls) == 1 else 0
        with (patch.object(pc_atlas, "ROOT", self.pc), patch.object(pc_atlas, "READY", ready),
              patch.object(pc_atlas, "keep_awake"), patch.object(pc_atlas, "pull") as pull,
              patch.object(sys, "argv", ["pc_atlas", "--hours", "1", "--workers", "2"]),
              patch.object(subprocess, "call", side_effect=atlas), redirect_stdout(io.StringIO())):
            self.assertEqual(pc_atlas.main(), 0)
        self.assertEqual(pull.call_count, 2)
        self.assertEqual(len(calls), 2)
        self.assertIn("--helper", calls[-1])
        self.assertEqual(calls[-1][calls[-1].index("--machine") + 1], "pc")
        self.once(self.server, "--no-publish")
        self.assertEqual(contents(self.data(self.pc)), contents(self.server / "data/atlas-in/pc"))
        self.assertTrue((self.data(self.pc) / "PC-DONE.txt").exists())


if __name__ == "__main__":
    unittest.main()
