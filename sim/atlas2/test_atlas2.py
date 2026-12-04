"""python3 -m unittest sim.atlas2.test_atlas2  (about two minutes on 2 workers)."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time
import unittest

ROOT = Path(__file__).resolve().parents[2]
os.environ.setdefault("SPICE_NO_KIT", "1")

from .cases import make_case  # noqa: E402
from .genome import edge_genes, genome_id, v2_genes  # noqa: E402
from .search import read_rows, unit_id  # noqa: E402


def run_cli(*args, env=None):
    return subprocess.Popen([sys.executable, "-m", "sim.atlas2", *args], cwd=ROOT,
                            env=(os.environ | {"SPICE_NO_KIT": "1"} | (env or {})),
                            stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True)


def lines(folder):
    return sum(len(p.read_text(encoding="utf-8").splitlines()) for p in (Path(folder) / "rows").glob("*.jsonl"))


class Atlas2(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="atlas2-test-"))

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_same_seed_same_matches(self):
        a = [make_case(5, "race", i) for i in range(20)]
        b = [make_case(5, "race", i) for i in range(20)]
        self.assertEqual(json.dumps(a), json.dumps(b))
        self.assertNotEqual(a[0]["id"], make_case(6, "race", 0)["id"])
        from .match import play_unit
        case = next(c for c in a if c["slice"] == "sunday")
        unit = dict(id=unit_id("race", genome_id(v2_genes()), case), kind="race", case=case,
                    strategy={"genes": v2_genes()})
        first, _ = play_unit(unit)
        second, _ = play_unit(unit)
        self.assertEqual(first, second)
        self.assertIn("nw", first)

    def test_spawn_run_resumes_after_kill(self):
        """A spawn run without the kit, killed mid-batch, resumes: no unit twice, the budget reached."""
        data = self.tmp / "run"
        args = ["run", "--matches", "14", "--workers", "2", "--data-dir", str(data), "--case-seed", "3",
                "--machine", "t", "--quiet"]
        proc = run_cli(*args)
        deadline = time.time() + 240
        while time.time() < deadline and (not (data / "rows").is_dir() or lines(data) < 4):
            time.sleep(.5)
        proc.kill()
        proc.wait()
        before = lines(data)
        self.assertGreaterEqual(before, 4)
        proc = run_cli(*args)
        _, err = proc.communicate(timeout=400)
        self.assertEqual(proc.returncode, 0, err[-2000:])
        rows = read_rows(data / "rows")
        ids = [r["u"] for r in rows]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertGreaterEqual(len(rows), 14)
        status = json.loads((data / "status.json").read_text(encoding="utf-8"))
        for key in ("machine", "workers", "matches", "matches_per_second", "updated", "phase", "coverage"):
            self.assertIn(key, status)
        full = read_rows(self.tmp / "run-full" / "rows")
        self.assertGreaterEqual(len(full), len(rows) - before)

    def test_report_pools_two_folders(self):
        from .report import report
        genomes = [v2_genes(), edge_genes()]
        folders = []
        for m, offset in (("a", 0), ("b", 100)):
            folder = self.tmp / m
            (folder / "rows").mkdir(parents=True)
            (folder / "plan").mkdir()
            (folder / "plan" / "gen-000.json").write_text(json.dumps(dict(population=genomes)), encoding="utf-8")
            rows = []
            for i in range(30):
                case = f"c{offset + i:010x}"
                for j, genes in enumerate(genomes):
                    ratio = 1.0 + .1 * j + .01 * (i % 3)
                    rows.append(dict(u=f"u{m}{i}{j}", k="final", s=genome_id(genes), c=case,
                                     f=["mixed", "blind", "hostile"][i % 3], kn=int(i % 4 != 3), nw=1000000 * ratio,
                                     br=1000000, rk=2 - j, o=2, sp=20000, r=ratio, cu=300., sh=400., cash=80000,
                                     p=[5000, 2000, .9, .7, 2, .5, .3, 0], sr=1., m=m))
                for cap in range(0, 100001, 5000):
                    rows.append(dict(u=f"l{m}{i}{cap}", k="lab", s="x", c=case, f="mixed", kn=1, o=2 if cap > 10000 else 1,
                                     sp=min(cap, 30000), cash=100000 - min(cap, 30000), cu=300. if cap > 10000 else 150.,
                                     sh=400., p=[12000, 3000], lab=["cap1", cap], m=m))
            (folder / "rows" / f"{m}-0000.jsonl").write_text("\n".join(json.dumps(r) for r in rows) + "\n",
                                                            encoding="utf-8")
            folders.append(folder)
        out, champ = self.tmp / "tables.md", self.tmp / "champion.json"
        report(folders, out, champ)
        text = out.read_text(encoding="utf-8")
        self.assertIn("\na | 60\n", text)
        self.assertIn("\nb | 60\n", text)
        self.assertIn("## Coverage", text)
        self.assertIn("cap1", text)
        doc = json.loads(champ.read_text(encoding="utf-8"))
        self.assertEqual(doc["strategy_id"], genome_id(edge_genes()))
        self.assertEqual(doc["genes"]["ladder"], 1)

    def test_ours_atlas2_plays_from_champion_file(self):
        path = self.tmp / "champion.json"
        path.write_text(json.dumps(dict(policy="atlas2_gene", genes=edge_genes(), rules=[], fixed=None,
                                        strategy_id=genome_id(edge_genes()))), encoding="utf-8")
        old = os.environ.get("SPICE_ATLAS2_CHAMPION")
        os.environ["SPICE_ATLAS2_CHAMPION"] = str(path)
        try:
            from ..policies import REGISTRY
            bot = REGISTRY["ours_atlas2"]()
            self.assertEqual(bot.champion, genome_id(edge_genes()))
            self.assertEqual(bot.g["ladder"], 1)
            from .match import play_unit
            case = next(c for c in (make_case(9, "t", i) for i in range(20)) if c["slice"] == "sunday")
            row, _ = play_unit(dict(id="x", kind="race", case=case, strategy={"fixed": "ours_atlas2"}))
            self.assertEqual(row["s"], "f:ours_atlas2")
            self.assertGreater(row["nw"], 0)
        finally:
            if old is None:
                os.environ.pop("SPICE_ATLAS2_CHAMPION", None)
            else:
                os.environ["SPICE_ATLAS2_CHAMPION"] = old


if __name__ == "__main__":
    unittest.main()
