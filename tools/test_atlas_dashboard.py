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


def pool(folder):
    status(folder, "server", 1)
    status(folder, "desktop-7k2p", 2, workers=15, matches_per_second=34, matches=9120, units_done_here=31)
    status(folder, "mac-mini-q8rd", 4, workers=9, matches_per_second=22.4, matches=5210, units_done_here=19)
    status(folder, "laptop-3xvt", 11, workers=4, matches_per_second=6.1, matches=840, units_done_here=4)
    status(folder, "old-tower-h2n4", 42, workers=6, matches_per_second=9, matches=2650, units_done_here=8)


def screenshots():
    """The page with no status file, one machine, and five machines of which one has left."""
    scenes = {
        "none": (lambda folder: None, None, "Machines"),
        "one": (lambda folder: status(folder, "server", 2), "1 machine working", None),
        "five": (pool, "Left: old-tower-h2n4, not heard from for 42 minutes", None),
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
