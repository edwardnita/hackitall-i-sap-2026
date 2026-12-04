"""The second atlas on a helper: sim.atlas2, pc-atlas2.ready, data/atlas2-pc, published on atlas2/<name> only.

    python3 -m unittest tools.test_atlas_sync_second
"""
from contextlib import redirect_stdout
import io
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import patch

from tools import atlas_sync, pc_atlas
from tools import test_atlas_sync as base


class Second(unittest.TestCase):
    setUp = base.Exchange.setUp  # same disposable origin, server clone and helper clone
    data = base.Exchange.data
    once = base.Exchange.once
    cmd = base.Exchange.cmd

    def branches(self):
        out = base.git(self.origin, "for-each-ref", "--format=%(refname)", "refs/heads")
        return set(out.decode().split())

    def start(self, ready_path, calls, *extra):
        def atlas(cmd, cwd, **kwargs):
            calls.append(cmd)
            (self.pc / "data/atlas2-pc/results").write_bytes(b"second")
            return 0
        argv = ["pc_atlas", "--second", "--hours", "1", "--workers", "2", "--machine", "pc", *extra]
        with (patch.object(pc_atlas, "ROOT", self.pc), patch.object(pc_atlas, "READY2", ready_path),
              patch.object(pc_atlas, "keep_awake", return_value=None), patch.object(pc_atlas, "pull"),
              patch.object(sys, "argv", argv), patch.object(subprocess, "call", side_effect=atlas),
              redirect_stdout(io.StringIO())):
            return pc_atlas.main()

    def test_ready_file_is_the_second_one(self):
        (self.pc / "pc-atlas.ready").write_text("{}", encoding="utf-8")
        with patch.object(pc_atlas, "ROOT", self.pc), patch.object(pc_atlas, "READY", self.pc / "pc-atlas.ready"), \
                patch.object(pc_atlas, "READY2", self.pc / "pc-atlas2.ready"):
            self.assertIsNone(pc_atlas.ready(True))
            self.assertEqual(pc_atlas.ready(False), {})
            (self.pc / "pc-atlas2.ready").write_text('{"extra_args":["--x"]}', encoding="utf-8")
            self.assertEqual(pc_atlas.ready(True), {"extra_args": ["--x"]})

    def test_command_and_publish_only_on_atlas2_branch(self):
        ready = self.pc / "pc-atlas2.ready"
        ready.write_text("{}", encoding="utf-8")  # the first atlas's pc-atlas.ready does not exist here
        base.git(self.pc, "config", "user.name", "x")
        calls = []
        (self.pc / "data/atlas2-pc").mkdir(parents=True)
        self.assertEqual(self.start(ready, calls, "--case-seed", "7"), 0)
        cmd = calls[0]
        self.assertEqual(cmd[1:4], ["-m", "sim.atlas2", "run"])
        self.assertEqual(cmd[cmd.index("--data-dir") + 1], "data/atlas2-pc")
        self.assertEqual(cmd[cmd.index("--case-seed") + 1], "7")
        self.assertEqual(cmd[cmd.index("--workers") + 1], "2")
        self.assertEqual(cmd[cmd.index("--machine") + 1], "pc")
        self.assertTrue((self.pc / "data/atlas2-pc/pc-run2.json").exists())
        self.assertFalse((self.pc / "data/atlas2-pc/pc-run.json").exists())
        self.assertEqual(self.branches(), {"refs/heads/main", "refs/heads/atlas2/pc"})
        for untouched in ("data/atlas-pc", "data/atlas-in", "data/atlas2-in"):
            self.assertFalse((self.pc / untouched).exists() and any((self.pc / untouched).iterdir()), untouched)
        # the server mirrors atlas2/* into data/atlas2-in, next to its own first-atlas exchange
        self.once(self.server)  # publishes machine/server, mirrors machine/* only
        mirror = ["--no-publish", "--branch-prefix", "atlas2/", "--in-dir", "data/atlas2-in"]
        self.once(self.server, *mirror)
        self.once(self.server)  # a default round afterwards must not disturb the atlas2 mirror
        self.once(self.server, *mirror)
        self.assertEqual(base.contents(self.pc / "data/atlas2-pc").get("results"), b"second")
        self.assertEqual(base.contents(self.server / "data/atlas2-in/pc").get("results"), b"second")
        self.assertFalse((self.server / "data/atlas-in/pc").exists())
        self.assertNotIn("gone", (self.server / "logs/sync.status").read_text(encoding="utf-8").splitlines()[-1])

    def test_default_run_unchanged(self):
        args = type("A", (), {"second": False, "data_dir": "data/atlas-pc", "workers": 2, "case_seed": 5,
                              "machine": "m"})()
        cmd = pc_atlas.atlas_command(args, 1.0, [])
        self.assertEqual(cmd[1:4], ["-m", "sim.atlas", "run"])
        self.assertEqual(cmd[4:], ["--hours", "1.000", "--workers", "2", "--data-dir", "data/atlas-pc",
                                   "--case-seed", "5", "--machine", "m"])

    def test_prefix_is_checked(self):
        for bad in ("atlas2", "../x/", "machine//", ""):
            with self.assertRaises(Exception):
                atlas_sync.branch_prefix(bad)
        self.assertEqual(atlas_sync.branch_prefix("atlas2/"), "atlas2/")


if __name__ == "__main__":
    unittest.main()
