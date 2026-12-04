"""Start a disposable local referee and compare deterministic scripts to the replica."""
from __future__ import annotations

import argparse
from contextlib import contextmanager, ExitStack
from io import BytesIO
import json
import os
from pathlib import Path
from queue import Queue
import random
import re
import signal
import socket
import subprocess
import tempfile
import threading
import time
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
from zipfile import ZipFile

# Support both module and direct script invocation.
if __package__ in (None, ""):
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    __package__ = "sim"

from .engine import Engine, SKU
from .maps import KIT
from .replay import Checks, read
from .run_match import competition_standings

URL = "http://127.0.0.1:18090"
MAP = dict(name="Replica verification",
           stores=[dict(name=n, shelfCapacity=c) for n, c in zip(("West Stall", "Crossroads", "East Stall", "East Depot"), (8, 11, 14, 17))],
           zones=[dict(name="West Quarter", population=9, stores=["West Stall", "Crossroads"]),
                  dict(name="East Quarter", population=13, stores=["Crossroads", "East Stall", "East Depot"])],
           suppliers=[dict(**SKU, name="First Drill", capacityPerTick=12, pricePerUnit=3),
                      dict(**SKU, name="Second Drill", capacityPerTick=24, pricePerUnit=5)])


def request(method, path, headers=None, body=None):
    headers = dict(headers or {})
    if body is not None and not isinstance(body, bytes):
        body = json.dumps(body).encode()
        headers["Content-Type"] = "application/json"
    req = Request(URL + path, data=body, method=method, headers=headers)
    try:
        response = urlopen(req, timeout=8)
    except HTTPError as exc:
        response = exc
    with response:
        payload = response.read()
        return response.status, json.loads(payload) if payload else None


def ok(method, path, headers, body=None):
    status, data = request(method, path, headers, body)
    if status >= 300:
        # Never include credentials, headers, or team creation response bodies.
        raise RuntimeError(f"{method} {path} returned {status}")
    return data


@contextmanager
def referee(admin):
    for port in (18090, 18091):
        with socket.socket() as test:
            test.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            test.bind(("127.0.0.1", port))
    java = Path.home() / ".local/opt/jdk25/bin/java"
    jar = KIT / "game-server/target/retail-sim-0.0.1-SNAPSHOT.jar"
    args = [java, "-Xmx512m", "-jar", jar, "--spring.profiles.active=local",
            "--server.port=18090", "--management.server.port=18091", "--server.address=127.0.0.1"]
    # Temp H2 state is erased after the exact child process has exited.
    with tempfile.TemporaryDirectory(prefix="spice-referee-") as directory:
        process = subprocess.Popen(args, cwd=directory, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        try:
            until = time.monotonic() + 90
            while time.monotonic() < until:
                if process.poll() is not None:
                    raise RuntimeError(f"Referee exited during startup ({process.returncode})")
                try:
                    if request("GET", "/admin/teams", admin)[0] == 200:
                        break
                except (URLError, OSError):
                    pass
                time.sleep(.2)
            else:
                raise TimeoutError("Referee startup")
            yield
        finally:
            process.terminate()
            try:
                process.wait(timeout=8)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait()


class Stream:
    def __init__(self, headers):
        self.queue = Queue()
        self.response = urlopen(Request(URL + "/stream", headers=headers), timeout=12)
        self.thread = threading.Thread(target=self._read, daemon=True)
        self.thread.start()

    def _read(self):
        try:
            event, data = "", ""
            for raw in self.response:
                line = raw.decode().strip()
                if line.startswith("event:"):
                    event = line[6:].strip()
                elif line.startswith("data:"):
                    data = line[5:].strip()
                elif not line and data:
                    if event != "heartbeat":
                        self.queue.put((event, json.loads(data)))
                    data = ""
        except (ValueError, OSError, AttributeError):
            pass

    def close(self):
        # Interrupt readline immediately, including when a finished game is idle.
        if self.response.fp is not None:
            try:
                self.response.fp.raw._sock.shutdown(socket.SHUT_RDWR)
            except OSError:
                pass
        self.thread.join(timeout=3)
        self.response.close()

    def next(self, expected=None):
        event, data = self.queue.get(timeout=12)
        if expected and event != expected:
            raise RuntimeError(f"Expected {expected} stream event, received {event}")
        return event, data


def upload(admin):
    data = BytesIO()
    with ZipFile(data, "w") as archive:
        archive.writestr("map.yaml", json.dumps({"name": MAP["name"]}))
        for group in ("zones", "stores", "suppliers"):
            archive.writestr(group + ".yaml", json.dumps({group: MAP[group]}))
    boundary = "spice-differential-map"
    body = (f'--{boundary}\r\nContent-Disposition: form-data; name="file"; filename="diff.zip"\r\n'
            'Content-Type: application/zip\r\n\r\n').encode() + data.getvalue() + f"\r\n--{boundary}--\r\n".encode()
    return ok("POST", "/admin/map/upload", admin | {"Content-Type": "multipart/form-data; boundary=" + boundary}, body)["mapId"]


def match(admin, map_id, seed, parallel, creds, stack, next_id, previous_matches):
    rng = random.Random(seed)
    names = [c["name"] for c in creds]
    players = [{"X-Api-Key": c["apiKey"]} for c in creds]
    cfg = dict(competitionLabel="Replica", name=f"Replica {seed}", mapId=map_id, participatingTeamIds=[c["id"] for c in creds],
               playingTicks=12, tickIntervalMs=(500 if seed % 4 == 2 else 1000 if parallel else 900), startingBalance=4500,
               auctionRoundDurationSeconds=2, auctionPollIntervalMs=100, auctionBidCooldownMs=60,
               auctionStrategy="ZONE_PARALLEL" if parallel else "SEQUENTIAL", auctionMaxStoresPerTeam=1,
               maxContractDurationFraction=1., contractCancelPenaltyPercent=(0, 31, 100, 19)[seed % 4],
               minRating=2.9, initialRating=3., maxRating=3.1, demandElasticityK=4.5 if parallel else 3.,
               stockoutPenaltyScale=.7, fulfillmentRewardScale=.8, ratingDeltaScale=.13, demandPerCustomer=1.5,
               publicStoreVisibility=parallel, exposeQueuedDemand=parallel, playerSupplierAssociationsVisibility=parallel,
               playerStoreRevenueVisibility=parallel, playerStoreRevenueSummaryVisibility=parallel)
    ok("POST", "/admin/reset", admin)
    gid = ok("POST", "/admin/game/init", admin, cfg)["gameId"]
    base = f"/admin/game/{gid}"
    ok("POST", base + "/publish", admin)
    for player in players:
        ok("GET", "/teams/me", player)
    streams = []
    for player in players:
        stream = Stream(player)
        stack.callback(stream.close)
        streams.append(stream)
        for ev in ("tick", "market", "contracts"):
            stream.next(ev)
    ok("POST", base + "/start-auction", admin)
    state = ok("GET", "/game/state", players[0])
    suppliers = ok("GET", "/suppliers", players[0])
    game_map = dict(MAP)
    for key, rows in (("stores", state["stores"]), ("zones", state["zones"]), ("suppliers", suppliers)):
        ids = {r["name"]: r["id"] for r in rows}
        game_map[key] = [r | {"id": ids[r["name"]]} for r in MAP[key]]
    e = Engine(game_map, cfg, names, seed)
    e.next_contract = next_id
    e.start_auction()
    check = Checks()
    coverage = set()
    seen = [[0, 0] for _ in names]
    check.equal("initial state", state, e.state(0))

    def action(t, method, path, body=None):
        at = time.time_ns() // 1000000
        actual = request(method, path, players[t], body)
        expected = e.action(t, method, path, body, at)
        tag = f"tick {e.tick} {names[t]} {method} {path}"
        check.equal(tag + " HTTP", actual[0], expected[0])
        check.equal(tag + " response", actual[1], expected[1])
        return expected[0]

    # Take only the nondeterministic sequential store permutation, round IDs and
    # deadlines from OPEN frames. Independently check parallel batch membership.
    batches = e.batches()
    store_ids = [s["id"] for s in e.stores]
    unauctioned = set(range(len(e.stores)))
    for batch in batches:
        ids = []
        open_events = []
        for _ in batch:
            _, d = streams[0].next("auction")
            if d["status"] != "OPEN":
                raise RuntimeError("Missing OPEN")
            s = e.by_name[d["storeName"]]
            rid = d["roundId"]
            unauctioned.remove(s)
            ids.append((rid, s))
            e.open_round(rid, s, d["endsAtEpochMs"])
            predicted = e.auction_event(rid)
            check.equal(f"open {rid}", d, predicted)
            open_events.append(predicted)
        if parallel:
            check.equal("batch membership", sorted(batch), sorted(s for _, s in ids))
        # All observers should get the same OPEN frames.
        for stream in streams[1:]:
            for expected in open_events:
                check.equal("auction open", stream.next("auction")[1], expected)
        allowed = {rid: [e.auction_event(rid)] for rid, s in ids}
        for rid, s in ids:
            if s == 3:
                # A higher competing bid in the same batch can force a fallback.
                if parallel:
                    action(3, "POST", "/auction/bid", {"roundId": rid, "amount": 15})
                    allowed[rid].append(e.auction_event(rid))
                    time.sleep(.075)
                    action(2, "POST", "/auction/bid", {"roundId": rid, "amount": 80})
                    allowed[rid].append(e.auction_event(rid))
                continue
            action(s, "POST", "/auction/bid", dict(roundId=rid, amount=150 + rng.randrange(40)))
            allowed[rid].append(e.auction_event(rid))
            time.sleep(.075)
            action(s, "POST", "/auction/bid", dict(roundId=rid, amount=400))
        closed = e.close_batch()
        if any(event["winOutcome"] == "FALLBACK" for event in closed):
            coverage.add("parallel fallback")
        for stream in streams:
            for event in closed:
                while True:
                    _, d = stream.next("auction")
                    if d["status"] == "CLOSED":
                        check.equal("auction close", d, event)
                        break
                    if d not in allowed[d["roundId"]]:
                        check.errors.append(f"Unexpected intermediate auction frame {d}")
    check.equal("remaining auction stores", len(unauctioned), 0)
    e.start_play()
    supplier_ids = [p["id"] for p in e.suppliers]

    def sign(t, p, q, offer, duration):
        return action(t, "POST", "/contracts", dict(storeId=store_ids[t], supplierId=supplier_ids[p],
                      quantityPerTick=q, offeredPrice=offer, durationTicks=duration))

    def price(t, amount):
        return action(t, "PUT", f"/stores/{store_ids[t]}/pricing", SKU | {"price": amount})

    def cancel(t, cid):
        if action(t, "DELETE", f"/contracts/{cid}") == 200:
            data = streams[t].next("contracts")[1]
            check.equal("cancel SSE", data, e.contract_event(t, *seen[t]))
            previous_live[t] = data["contracts"]
            seen[t] = [len(e.expired[t]), len(e.cancelled[t])]

    previous_stock = {}
    previous_live = {}
    for tick in range(1, cfg["playingTicks"] + 1):
        e.step()
        for t, stream in enumerate(streams):
            for ev, expected in (("tick", dict(tick=tick, phase=e.phase, leaderboard=e.leaderboard())),
                                 ("zone-stats", e.zone_stats()), ("market", e.market(t)),
                                 ("contracts", e.contract_event(t, *seen[t]))):
                data = stream.next(ev)[1]
                check.equal(f"{tick} team {t} {ev}", data, expected)
                if ev == "market":
                    for store in data["stores"]:
                        sid = store["storeId"]
                        old = previous_stock.get(sid, 0)
                        qty = sum(c["quantityPerTick"] for c in previous_live.get(t, [])
                                  if c["storeId"] == sid and c["status"] == "ACTIVE")
                        delivered = min(store["shelfCapacity"] - old, qty)
                        actual_sold = old + delivered - store["usedShelfSpace"]
                        check.equal(f"{tick} store {sid} units sold", actual_sold, e.sold[e.si[sid]])
                        previous_stock[sid] = store["usedShelfSpace"]
                elif ev == "contracts":
                    previous_live[t] = data["contracts"]
            seen[t] = [len(e.expired[t]), len(e.cancelled[t])]
        for t, player in enumerate(players):
            check.equal(f"{tick} map", ok("GET", "/game/map", player), {"mapId": map_id, "data": None})
            links = request("GET", "/admin/supplier-links", player)
            visible = e.view_cfg["playerSupplierAssociationsVisibility"]
            check.equal(f"{tick} supplier links", links[0], 200 if visible else 403)
            if visible:
                check.equal(f"{tick} supplier links", links[1], e.supplier_links())
            for path in ("/game/state", "/leaderboard", "/suppliers", "/teams/me", *(f"/stores/{sid}" for sid in store_ids)):
                check.equal(f"{tick} team {t} GET {path}", ok("GET", path, player), read(e, t, path))
        if min(e.rating) == cfg["minRating"]:
            coverage.add("rating floor")
        if max(e.rating) == cfg["maxRating"]:
            coverage.add("rating ceiling")
        if any(e.sold[s] and e.price[s] == 0 for s in e.trading):
            coverage.add("free sales")
        if e.sold[1]:
            coverage.add("two-zone sales")
        if tick == 1:
            sign(0, 0, 10, 3, 5)
            sign(1, 0, 10, 5, 6)
            sign(2, 0, 2, 3, 5)
            sign(0, 1, 20, 5, 8)
            sign(1, 1, 1, 5, 1)
            price(0, 1000000)
            price(1, 0)
            price(2, 2)
            action(1, "PUT", f"/stores/{store_ids[0]}/pricing", SKU | {"price": 1})
            action(1, "PUT", "/stores/999999/pricing", SKU | {"price": 1})
            action(1, "PUT", f"/stores/{store_ids[1]}/pricing", SKU | {"price": 1.5})
            action(1, "POST", "/contracts", {})
            action(1, "DELETE", "/contracts/0")
            action(1, "DELETE", "/contracts/999999")
            action(1, "POST", "/auction/bid", {"roundId": 1, "amount": 1})
            sign(1, 0, 1, 1000000, 5)
            sign(1, 0, 13, 1, 13)
            action(1, "PUT", f"/stores/{store_ids[1]}/pricing", SKU | {"price": 0, "productCategory": "OTHER"})
            action(1, "PUT", f"/stores/{store_ids[1]}/pricing", SKU | {"price": 2, "productCategory": "OTHER"})
        elif tick == 2:
            if e.contracts[next_id].status == "QUEUED" and e.contracts[next_id + 1].status == "ACTIVE":
                coverage.add("offer priority")
            cancel(0, next_id)
            cancel(0, next_id)
            cancel(1, next_id + 2)
            if e.contracts[next_id + 4].status == "EXPIRED":
                coverage.add("duration one")
        elif tick == 3:
            if e.delivered[0] == 8 and e.stock[0] == 8:
                coverage.add("shelf overflow")
            price(0, 1)
            price(1, 4)
            cancel(2, next_id + 2)
            # Leave a request in the queue until its submission deadline.
            sign(2, 0, 12, 3, 2)
        elif 4 <= tick <= 11:
            # Mix boundary values with valid sales and finite-life contracts.
            t = rng.randrange(3)
            price(t, rng.choice([1, 3, 4, 5, 1000000, 1000001]))
            sign(rng.randrange(3), rng.randrange(2), rng.choice([1, 2, 4, 25]), rng.choice([2, 5, 7]), rng.choice([1, 3, 7, 13]))
        if tick < cfg["playingTicks"]:
            # Detect tick crossings even if both actions would happen to succeed.
            observed = ok("GET", "/game/state", players[0])["tick"]
            if observed != tick:
                raise RuntimeError(f"HTTP script crossed tick {tick}; increase tickIntervalMs")
    saved = ok("GET", base + "/results", admin)
    check.equal("results available", saved["resultsAvailable"], True)
    for key, expected in e.results().items():
        check.equal("results." + key, saved[key], expected)
    if any(r["classificationStatus"] == "DNQ" for r in e.leaderboard()):
        coverage.add("DNQ")
    rows = e.standings()
    for r in rows:
        r["classificationStatus"] = None if r["ownedStores"] else "DNQ"
    previous_matches.append({"standings": rows})
    classified = ok("GET", "/admin/competitions/Replica/classification", admin)
    check.equal("competition standings", classified["standings"], competition_standings(previous_matches))
    for err in check.errors:
        print(err)
    print(f"{cfg['auctionStrategy']} seed {seed}: {e.tick} ticks, {check.count} fields, {len(check.errors)} mismatches; {', '.join(sorted(coverage))}", flush=True)
    return e.next_contract, len(check.errors), coverage


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=81024)
    parser.add_argument("--matches", type=int, default=2, help="alternating sequential/parallel, at least two")
    args = parser.parse_args()
    if args.matches < 2:
        parser.error("--matches must be at least two")
    secret = os.environ.get("ADMIN_SECRET") or re.search(r"X-Admin-Secret:\s*([\w-]+)", (KIT / "README.md").read_text())[1]
    admin = {"X-Admin-Secret": secret}
    signal.signal(signal.SIGTERM, lambda *_: (_ for _ in ()).throw(KeyboardInterrupt()))
    failures, next_id, exercised = 0, 1, set()
    with referee(admin):
        map_id = upload(admin)
        creds = [ok("POST", "/admin/teams", admin, {"name": f"Replica {n}"}) for n in ("Amber", "Blue", "Coral", "Dune")]
        previous_matches = []
        for i in range(args.matches):
            with ExitStack() as stack:
                next_id, count, coverage = match(admin, map_id, args.seed + i, bool(i % 2), creds, stack, next_id, previous_matches)
                failures += count
                exercised.update(coverage)
    required = {"parallel fallback", "rating floor", "rating ceiling", "DNQ", "free sales", "two-zone sales", "shelf overflow", "offer priority", "duration one"}
    if missing := required - exercised:
        print("Missing coverage:", sorted(missing))
    raise SystemExit(bool(failures or missing))


if __name__ == "__main__":
    main()
