"""Verify the fixtures and optionally round-trip uploads through the kit server."""

import argparse
from collections import Counter
from io import BytesIO
import json
import math
import os
from pathlib import Path
import re
import socket
import subprocess
from tempfile import TemporaryDirectory
import time
from urllib.error import HTTPError, URLError
from urllib.request import build_opener, ProxyHandler, Request
from uuid import uuid4

from mapgen import (
    DEMAND_PER_CUSTOMER, FAMILIES, KIT_DIR, MAPS_DIR, SEEDS, TEAM_COUNTS,
    generate, load_kit_default, statistics, to_zip,
)


def _read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def _matches(actual, expected, label):
    if actual != expected:
        raise AssertionError(f"{label} differs from the expected map")


def check_fixtures():
    kit = load_kit_default()
    kit_stats = statistics(kit)
    _matches(kit_stats, {
        "stores": 24, "zones": 8, "total_population": 2680, "total_supplier_capacity": 5027,
        "capacity_demand_ratio": 1.129968, "cheapest_supplier_price": 18,
    }, "kit statistics")
    shelves = {}
    for zone in kit["zones"]:
        demand = zone["population"] * DEMAND_PER_CUSTOMER
        share = demand / len(zone["stores"])
        shelf = 10 * math.ceil((share + 0.45 * (demand - share)) / 10)
        for name in zone["stores"]:
            shelves[name] = max(shelf, shelves.get(name, 0))
    _matches(shelves, {s["name"]: s["shelfCapacity"] for s in kit["stores"]}, "kit shelf inference")
    mean_capacity = kit_stats["total_supplier_capacity"] / len(kit["suppliers"])
    for supplier in kit["suppliers"]:
        price = math.floor(22 * supplier["capacityPerTick"] / mean_capacity + 0.5)
        _matches(price, supplier["pricePerUnit"], "kit price inference")

    for seed in SEEDS:
        generated = generate(seed, 8)
        actual = statistics(generated)
        expected = kit_stats.copy()
        assert abs(actual.pop("cheapest_supplier_price") - expected.pop("cheapest_supplier_price")) <= 2
        _matches(actual, expected, "eight-team default-like statistics")

    path = MAPS_DIR / "index.json"
    entries = _read_json(path)
    expected_cases = {(f, t, s) for f in FAMILIES for t in TEAM_COUNTS for s in SEEDS}
    _matches(Counter((e["family"], e["teams"], e["seed"]) for e in entries),
             Counter(expected_cases), "index coverage")
    _matches({e["file"] for e in entries}, {p.name for p in MAPS_DIR.glob("*.json") if p != path},
             "indexed files")
    global_names = set()
    for entry in entries:
        family, teams, seed = (entry[key] for key in ("family", "teams", "seed"))
        map_data = _read_json(MAPS_DIR / entry["file"])
        _matches(map_data, generate(seed, teams, family=family), entry["file"])
        stats = statistics(map_data)
        _matches({k: entry[k] for k in stats}, stats, f'{entry["file"]} index statistics')

        stores = map_data["stores"]
        zones = map_data["zones"]
        suppliers = map_data["suppliers"]
        for rows in (stores, zones, suppliers):
            names = {row["name"] for row in rows}
            assert len(names) == len(rows) and not names & global_names
            assert all(0 < len(name) <= 100 for name in names)
            global_names.update(names)
        degrees = Counter(name for zone in zones for name in zone["stores"])
        _matches(set(degrees), {store["name"] for store in stores}, "zone references")
        for zone in zones:
            assert zone["population"] > 0
            assert len(zone["stores"]) == len(set(zone["stores"])) >= 2
        assert set(degrees.values()) <= {1, 2}
        assert all(store["shelfCapacity"] > 0 for store in stores)
        assert all(s["capacityPerTick"] > 0 and s["pricePerUnit"] > 0 for s in suppliers)
        assert stats["total_population"] == teams * 335

        baseline = generate(seed, teams)
        prices = [s["pricePerUnit"] for s in suppliers]
        shelves = [s["shelfCapacity"] for s in stores]
        baseline_shelves = [s["shelfCapacity"] for s in baseline["stores"]]
        fraction_shared = sum(degree == 2 for degree in degrees.values()) / len(stores)
        family_checks = {
            "default_like": len(stores) == 3 * teams and abs(fraction_shared - 0.21) <= 0.5 / len(stores),
            "scarce_supply": stats["capacity_demand_ratio"] < 0.4,
            "abundant_supply": stats["capacity_demand_ratio"] > 2.4,
            "few_big_zones": len(zones) < len(baseline["zones"]),
            "many_small_zones": len(zones) > len(baseline["zones"]),
            "high_overlap": fraction_shared > 0.75,
            "no_overlap": fraction_shared == 0,
            "cheap_vs_expensive_suppliers": max(prices) / min(prices) > 1.8,
            "tiny_shelves": all(a < b / 3 for a, b in zip(shelves, baseline_shelves)),
            "huge_shelves": all(a > b * 3 for a, b in zip(shelves, baseline_shelves)),
            "few_outposts": len(stores) < teams,
            "one_supplier": len(suppliers) == 1,
        }
        assert family_checks[family], entry["file"]

    print(f"Verified {len(entries)} fixtures, their index, and kit default totals.", flush=True)


LOCAL = "http://127.0.0.1:18100"
HEALTH = "http://127.0.0.1:18101/health"
OPENER = build_opener(ProxyHandler({}))


def _request(path, headers, payload=None, upload=None):
    headers = dict(headers)
    body = None
    if payload is not None:
        headers["Content-Type"] = "application/json"
        body = json.dumps(payload).encode()
    if upload is not None:
        boundary = uuid4().hex
        headers["Content-Type"] = f"multipart/form-data; boundary={boundary}"
        body = (f'--{boundary}\r\nContent-Disposition: form-data; name="file"; filename="map.zip"\r\n'
                f"Content-Type: application/zip\r\n\r\n").encode() + upload + f"\r\n--{boundary}--\r\n".encode()
    try:
        with OPENER.open(Request(LOCAL + path, data=body, headers=headers), timeout=15) as response:
            result = response.read()
            return json.loads(result) if result else None
    except HTTPError as error:
        raise RuntimeError(f"{path} returned HTTP {error.code}") from None


def _check_player_map(map_data, map_id, team_headers, teams):
    state = _request("/game/state", team_headers)
    renderer = _request("/game/map", team_headers)
    suppliers = _request("/suppliers", team_headers)
    _matches((state["phase"], state["gameName"], state["mapId"], renderer["mapId"]),
             ("LOBBY", map_data["name"], map_id, map_id), "published game")
    _matches(len(state["lobbyTeams"]), teams, "published roster size")
    shelf_sizes = {store["name"]: store["shelfCapacity"] for store in map_data["stores"]}
    zone_populations = {zone["name"]: zone["population"] for zone in map_data["zones"]}
    _matches(Counter(s["name"] for s in state["stores"]), Counter(shelf_sizes.keys()), "state stores")
    _matches({z["name"]: z["population"] for z in state["zones"]}, zone_populations, "state zones")
    data = renderer["data"]
    _matches(data["outline"]["name"], map_data["name"], "renderer outline")
    _matches({z["name"]: z["population"] for z in data["zones"]}, zone_populations, "renderer zones")
    _matches({s["name"]: s["shelfCapacity"] for s in data["stores"]}, shelf_sizes, "renderer shelves")
    _matches({s["name"]: set(s["zones"]) for s in data["stores"]},
             {name: {z["name"] for z in map_data["zones"] if name in z["stores"]}
              for name in shelf_sizes}, "renderer memberships")
    supplier_rows = [{k: s[k] for k in ("name", "pricePerUnit", "capacityPerTick")} for s in suppliers]
    _matches(sorted(supplier_rows, key=lambda s: s["name"]),
             sorted(map_data["suppliers"], key=lambda s: s["name"]), "live suppliers")
    for store in state["stores"]:
        details = _request(f'/stores/{store["id"]}', team_headers)
        _matches(details["shelfCapacity"], shelf_sizes[store["name"]], "persisted shelf capacity")


def _round_trip():
    readme = (KIT_DIR / "README.md").read_text(encoding="utf-8")
    admin = {"X-Admin-Secret": os.getenv("ADMIN_SECRET") or re.search(
        r'X-Admin-Secret:\s*([A-Za-z0-9_-]+)(?=["\x27])', readme)[1]}
    player = {"X-Api-Key": os.getenv("TEAM_API_KEY") or re.search(
        r"--api-key ([A-Za-z0-9_-]+)", readme)[1]}
    player_name = _request("/teams/me", player)["teamName"]
    roster = [t for t in _request("/admin/teams", admin) if not t["spectator"]]
    missing = max(TEAM_COUNTS) - len(roster)
    if missing > 0:
        _request("/admin/teams/named-bulk", admin,
                 {"names": [f"Mapgen Test House {i + 1}" for i in range(missing)]})
        roster = [t for t in _request("/admin/teams", admin) if not t["spectator"]]
    roster.sort(key=lambda t: (t["name"] != player_name, t["id"]))

    for family in FAMILIES:
        for teams in (min(TEAM_COUNTS), max(TEAM_COUNTS)):
            map_data = generate(1, teams, family=family)
            _matches(map_data, _read_json(MAPS_DIR / f'{map_data["name"]}.json'), "uploaded fixture")
            archive = BytesIO()
            to_zip(map_data, archive)
            created = _request("/admin/map/upload", admin, upload=archive.getvalue())
            _matches(created["name"], map_data["name"], "uploaded name")
            map_id = created["mapId"]
            game = _request("/admin/game/init", admin, {
                "name": map_data["name"], "mapId": map_id, "tickIntervalMs": 2000, "playingTicks": 50,
                "auctionRoundDurationSeconds": 10, "startingBalance": 100000,
                "demandPerCustomer": DEMAND_PER_CUSTOMER,
                "participatingTeamIds": [t["id"] for t in roster[:teams]],
            })
            game_id = game["gameId"]
            _request(f"/admin/game/{game_id}/publish", admin, {})
            try:
                _check_player_map(map_data, map_id, player, teams)
            finally:
                _request(f"/admin/game/{game_id}/cancel", admin, {})
            print(f'{map_data["name"]} verified (map {map_id}, game {game_id})', flush=True)


def check_server():
    for port in (18100, 18101):
        with socket.socket() as sock:
            if sock.connect_ex(("127.0.0.1", port)) == 0:
                raise RuntimeError(f"Required port {port} is already in use")
    command = [
        str(Path.home() / ".local/opt/jdk25/bin/java"), "-Xmx512m", "-jar",
        str(KIT_DIR / "game-server/target/retail-sim-0.0.1-SNAPSHOT.jar"),
        "--spring.profiles.active=local", "--server.port=18100",
        "--management.server.port=18101", "--server.address=127.0.0.1",
    ]
    with TemporaryDirectory(prefix="mapgen-server-", dir="/tmp") as workdir:
        server = subprocess.Popen(command, cwd=workdir, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        try:
            deadline = time.monotonic() + 60
            while time.monotonic() < deadline:
                if server.poll() is not None:
                    raise RuntimeError(f"Kit server exited with status {server.returncode}")
                try:
                    with OPENER.open(HEALTH, timeout=1) as response:
                        if json.load(response)["status"] == "UP":
                            break
                except (URLError, TimeoutError, ConnectionError):
                    pass
                time.sleep(0.25)
            else:
                raise RuntimeError("Kit server did not become healthy within 60 seconds")
            _round_trip()
        finally:
            server.terminate()
            try:
                server.wait(timeout=10)
            except subprocess.TimeoutExpired:
                server.kill()
                server.wait()
            print(f"Stopped test server PID {server.pid}.", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true", help="also start the kit server and verify each family")
    args = parser.parse_args()
    check_fixtures()
    if args.live:
        check_server()
