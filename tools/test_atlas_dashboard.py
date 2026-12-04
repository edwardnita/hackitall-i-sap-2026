"""Check the real dashboard generator with isolated status files.

python3 -m unittest tools.test_atlas_dashboard
python3 -m tools.test_atlas_dashboard --screenshots
"""
from datetime import datetime, timedelta, timezone
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
import shutil
import struct
import subprocess
import sys
import tempfile
from threading import Thread
import unittest

ROOT = Path(__file__).resolve().parents[1]


def fixture(folder):
    (folder / "logs").mkdir()
    (folder / "tools").mkdir()
    shutil.copyfile(ROOT / "tools/dashboard.py", folder / "tools/dashboard.py")
    shutil.copyfile(ROOT / "index.html", folder / "index.html")


def status(folder, name, minutes, **changes):
    server = name == "server"
    path = folder / ("data/atlas" if server else "data/atlas-in/" + name) / "status.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    record = dict(machine=name, role="leader" if server else "helper", stage="B", plan="stage-2",
                  workers=8 if server else 14, matches=4216 if server else 6912,
                  matches_per_second=18.5 if server else 31, units_done_here=38 if server else 62,
                  units_done_all=100, units_total=200,
                  updated=(datetime.now(timezone.utc) - timedelta(minutes=minutes)).isoformat())
    path.write_text(json.dumps({**record, **changes}), encoding="utf-8")
    return path


def generate(folder):
    subprocess.run([sys.executable, "tools/dashboard.py"], cwd=folder, check=True, timeout=30,
                   env={**os.environ, "CODEX_HOME": str(folder / "fixture-home")})
    return json.loads((folder / "logs/dashboard.json").read_text(encoding="utf-8"))


class Dashboard(unittest.TestCase):
    def test_missing_current_stale_and_partial_status(self):
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp)
            fixture(folder)
            self.assertEqual(generate(folder)["machines"], [])
            status(folder, "server", 2)
            leader, = generate(folder)["machines"]
            self.assertEqual((leader["alive"], leader["share_percent"]), (True, 38))
            helper = status(folder, "pc", 15)
            (folder / "logs/sync.status").write_text("first\nlatest\n", encoding="utf-8")
            both = generate(folder)
            pc = both["machines"][1]
            self.assertEqual((pc["alive"], pc["share_percent"], pc["matches_per_second"]), (False, 62, 31))
            self.assertEqual(both["sync_status"], "latest")
            status(folder, "pc", 2, plan="stage-1")
            self.assertIsNone(generate(folder)["machines"][1]["share_percent"])
            helper.write_bytes(b'{"machine":')
            self.assertEqual([m["machine"] for m in generate(folder)["machines"]], ["server"])
            helper.write_bytes(b'{"padding": "' + b"x" * 70_000 + b'"}')  # bounded read: ignored, no failure
            self.assertEqual([m["machine"] for m in generate(folder)["machines"]], ["server"])

    def test_pool_of_five_with_one_gone(self):
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp)
            fixture(folder)
            pool(folder)
            data = generate(folder)
            self.assertEqual([m["machine"] for m in data["machines"]],
                             ["server", "desktop-7k2p", "mac-mini-q8rd", "laptop-3xvt", "old-tower-h2n4"])
            self.assertEqual([m["alive"] for m in data["machines"]], [True, True, True, True, False])
            self.assertEqual(data["pool"], {"machines": 4, "workers": 8 + 15 + 9 + 4,
                                            "matches_per_second": 18.5 + 34 + 22.4 + 6.1, "times_server": 4.4})


    def test_both_atlases(self):
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp)
            fixture(folder)
            both_atlases(folder)
            (folder / "logs/night").mkdir()
            (folder / "logs/night/lab-3-defender.ok").write_text("skipped\n", encoding="utf-8")
            data = generate(folder)
            first, second = data["atlases"]
            self.assertEqual((first["state"], first["working"], second["state"], second["working"]),
                             ("playing matches", 4, "playing matches", 3))
            self.assertEqual([m["machine"] for m in second["machines"]], ["server", "gaming-pc-5wq1", "macbook-9zt4"])
            self.assertEqual((second["go_ahead"], second["collected"]["peers"]), ("19:25", 2))
            self.assertIn({"label": "Auction price steps", "done": 202, "total": 202}, second["coverage"])
            self.assertIn({"label": "Map types", "done": 9, "total": 13}, first["coverage"])
            self.assertEqual(data["everyone"]["machines"], 6)  # the server plays for both and counts once
            self.assertNotIn("lab-3-defender", [step["id"] for step in data["plan"]])
            self.assertTrue(data["on_hold"].startswith("On hold: 1 "))
            (folder / "logs/night/atlas-build.started").write_text("", encoding="utf-8")
            self.assertEqual(generate(folder)["atlases"][0]["machines"], [])  # the builder's trial runs are not the pool


def pool(folder):
    status(folder, "server", 1)
    status(folder, "desktop-7k2p", 2, workers=15, matches_per_second=34, matches=9120, units_done_here=31)
    status(folder, "mac-mini-q8rd", 4, workers=9, matches_per_second=22.4, matches=5210, units_done_here=19)
    status(folder, "laptop-3xvt", 11, workers=4, matches_per_second=6.1, matches=840, units_done_here=4)
    status(folder, "old-tower-h2n4", 42, workers=6, matches_per_second=9, matches=2650, units_done_here=8)


def status2(folder, name, minutes, **changes):
    server = name == "server"
    path = folder / ("data/atlas2" if server else "data/atlas2-in/" + name) / "status.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    record = dict(machine="m-0000", workers=2 if server else 12, matches=2092 if server else 15840, errors=0,
                  auction_only=1311, matches_per_second=0.7 if server else 9.4, phase="race gen 7 block 2/6",
                  coverage="2092 matches, fields 6/6, known 73%, cells 41/64, met 34/64, ranges 218/273, "
                           "cap1 101/101, cap2 101/101, families 12/12",
                  updated=(datetime.now(timezone.utc) - timedelta(minutes=minutes)).isoformat())
    path.write_text(json.dumps({**record, **changes}), encoding="utf-8")


def both_atlases(folder):
    pool(folder)
    (folder / "logs/atlas.status").write_text(
        "run leader B 104/128 planned units ≥1; 9/13 map families, 2/2 settings; pressure 40/64 requested, "
        "31/64 measured; 0 refinements | 21000 matches | 81/s | 2026-12-04T21:40:00+00:00\n", encoding="utf-8")
    (folder / "logs/atlas2-mirror.log").write_text(
        "2026-12-04T21:40:00+00:00 fetched 2 peers (4 changed files, 90211 bytes, 0 removed)\n", encoding="utf-8")
    (folder / "pc-atlas2.ready").write_text('{"ready": "2026-12-04T19:25+0200", "extra_args": []}', encoding="utf-8")
    status2(folder, "server", 1)
    status2(folder, "gaming-pc-5wq1", 2)
    status2(folder, "macbook-9zt4", 3, workers=8, matches=6120, matches_per_second=5.2, errors=3, phase="auction lab 5")


def screenshots():
    """The page with no status file, one machine, and five machines of which one has left."""
    scenes = {
        "none": (lambda folder: None, "No computer is playing atlas matches right now.", None),
        "one": (lambda folder: status(folder, "server", 2), "1 machine working", None),
        "five": (pool, "Left: old-tower-h2n4, not heard from for 42 minutes", None),
        "both": (both_atlases, "6 machines working", None),
    }
    dest = ROOT / "logs/sync-shots"
    dest.mkdir(parents=True, exist_ok=True)
    for scene, (make, expect, absent) in scenes.items():
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp)
            fixture(folder)
            make(folder)
            (folder / "logs/sync.status").write_text(
                "2026-12-04T21:40:00+00:00 published server 1a2b3c4d5e (3 changed files, 48120 bytes, 0 removed)"
                " | fetched 4 peers (6 changed files, 120408 bytes, 0 removed)\n", encoding="utf-8")
            generate(folder)
            handler = partial(SimpleHTTPRequestHandler, directory=folder)
            with ThreadingHTTPServer(("127.0.0.1", 18131), handler) as server:
                thread = Thread(target=server.serve_forever)
                thread.start()
                try:
                    for width, height in ((390, 844), (1280, 800)):
                        image = dest / f"machines-{scene}-{width}x{height}.png"
                        cmd = ["/usr/bin/google-chrome", "--headless=new", "--disable-background-networking",
                               "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                               "--virtual-time-budget=2000", f"--user-data-dir={folder / 'chrome'}",
                               f"--window-size={width},{height}"]
                        url = "http://127.0.0.1:18131/index.html"
                        dom = subprocess.run([*cmd, "--dump-dom", url], check=True, timeout=60,
                                             stdout=subprocess.PIPE, encoding="utf-8").stdout
                        section = dom[dom.index('id="machine-section"'):dom.index("What is running")]
                        if expect and (expect not in section or "hidden" in section[:40]):
                            raise ValueError(f"{scene}: the machine rows did not render")
                        if absent and "hidden" not in section[:40]:
                            raise ValueError(f"{scene}: the section should be hidden")
                        subprocess.run([*cmd, f"--screenshot={image}", url], check=True, timeout=60,
                                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                        with image.open("rb") as png:
                            dimensions = struct.unpack(">II", png.read(24)[16:24])
                        if dimensions != (width, height):
                            raise ValueError(f"unexpected screenshot size {dimensions}")
                        print(image.relative_to(ROOT))
                finally:
                    server.shutdown()
                    thread.join()


if __name__ == "__main__":
    if sys.argv[1:] == ["--screenshots"]:
        screenshots()
    else:
        unittest.main()
