"""python3 -m sim.test_ours [--jobs N] [--field example|mixed|both]. No server or output files."""
import argparse
from collections import ChainMap
from collections.abc import Generator
from concurrent.futures import ProcessPoolExecutor
from itertools import product
import inspect
import json
from pathlib import Path
from statistics import median
import sys
from time import perf_counter_ns, thread_time_ns
import unittest

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from sim.engine import Engine
from sim.mapgen import _renderer_data
from sim.maps import load_map
from sim.policies.ours import Ours
from sim.run_match import ExamplePolicy, policy_action, run_match, view


FAMILIES = ("kit", "high_overlap", "scarce_supply", "one_supplier")
MODES = ("SEQUENTIAL", "ZONE_PARALLEL")


def rivals():
    from sim import policies
    return getattr(policies, "REGISTRY", {})


def make_rival(name, ticks, seed):
    if name == "clone":
        return Ours({"playing_ticks": ticks})
    if name == "example":
        return ExamplePolicy()
    factory = rivals()[name]
    args = inspect.signature(factory).parameters
    return factory(**{k: v for k, v in (("ticks", ticks), ("seed", seed)) if k in args})


def play(case, clock=perf_counter_ns):
    family, teams, ticks, mode, field, seed, opponent_names = case
    if family == "kit":
        game_map = load_map()
    else:
        game_map = json.loads((Path(__file__).parent / "maps" / f"{family}-t{teams}-s1.json").read_text())
    # One half of the cases is blind to T and L, including both modes at each horizon.
    blind = (FAMILIES.index(family) + MODES.index(mode)) % 2 == 0
    bot = Ours({} if blind else {"playing_ticks": ticks})
    bots = [bot] + [make_rival(n, ticks, seed) for n in opponent_names]
    e = Engine(game_map, dict(playingTicks=ticks, auctionStrategy=mode, auctionRoundDurationSeconds=2),
               [f"House {i}" for i in range(teams)], seed)
    cursors = [[0, 0] for _ in bots]
    times = []
    auc_times = []
    misses = 0
    feedback = {}

    def actions(t):
        nonlocal misses, feedback
        snapshot = view(e, t, None, cursors)
        if not t and feedback:
            snapshot = ChainMap({"contractError": feedback}, snapshot)
            feedback = {}
        start = clock()
        requests = bots[t].on_tick(snapshot) or ()
        if not t and e.phase == "PLAYING":
            times.append(clock() - start)
        # The Go reference port consumes individual HTTP acknowledgements via its generator.
        stream = isinstance(requests, Generator)
        it = iter(requests)
        request = next(it, None)
        while request is not None:
            method, path, body = policy_action(request)
            status, error = e.action(t, method, path, body)
            if not t:
                if request.get("durationTicks") == bot.p["max_game_ticks"] + 1:
                    assert status == 400 and "duration must not exceed the limit" in error["error"], error
                    # Some adapters forward the actual player response; run_match silently consumes it.
                    if seed % 3:
                        feedback = error
                else:
                    assert status == 200, (case[:6], e.tick, request, status, error)
                    if method == "POST":
                        assert request["durationTicks"] >= 2
                if method == "DELETE":
                    misses += 1
            if stream:
                try:
                    request = it.send(status)
                except StopIteration:
                    break
            else:
                request = next(it, None)

    geometry = None
    if family != "kit":
        outline, shops, zones = _renderer_data(game_map)
        geometry = dict(outline=outline, stores=shops, zones=zones)
    for t in e.order:
        initial = view(e, t, None, cursors)
        initial["map"]["data"] = geometry
        bots[t].reset(initial)
    e.start_auction()
    rid = 1
    duration = e.cfg["auctionRoundDurationSeconds"] * 1000
    cooldown, poll = e.cfg["auctionBidCooldownMs"], e.cfg["auctionPollIntervalMs"]
    # Model normal public auction polls and the registered deadline timers of rival policies.
    offsets = set(range(0, duration, poll))
    for b in bots:
        offsets.update(duration-n for n in getattr(b, "timers", ()) if 0 < n <= duration)
    offsets.add(duration-bot.p["bid_guard_ms"])
    for batch in e.batches():
        start = e.now
        ids = list(range(rid, rid+len(batch)))
        rid += len(batch)
        for key, store in zip(ids, batch):
            e.open_round(key, store, start+duration)
        for offset in sorted(offsets):
            e.now = start+offset
            published = False
            if offset % poll == 0:
                update = [e.auction_event(i) for i in ids]
                published = offset == 0 or update != rounds
                rounds = update
            for t in e.order:
                if getattr(bots[t], "event_only", False) and not published:
                    continue
                for lot in rounds:
                    snapshot = view(e, t, lot, cursors, rounds)
                    # A scheduler's observation of the clock. All teams receive the same published high.
                    public = ChainMap({"nowMs": e.now}, snapshot)
                    before = clock()
                    bid = bots[t].on_auction(public)
                    if not t:
                        auc_times.append(clock() - before)
                    if bid is None:
                        continue
                    status, reply = e.action(t, "POST", "/auction/bid", dict(roundId=lot["roundId"], amount=bid))
                    if not t:
                        # Exact legal ceilings and a forced minimum can be round numbers.
                        assert status != 429, (case[:6], bid, reply)
                        assert status == 200 or reply.get("code") == "BID_TOO_LOW", reply
                    receipt = getattr(bots[t], "on_bid_result", None)
                    if receipt:
                        receipt(lot["roundId"], bid, status)
        e.now = start+duration
        e.close_batch()
        # All policies may shield a confirmed award before the first shopping tick.
        for t in e.order:
            actions(t)
    e.start_play()
    # Both possible openings: the tick-0 opportunity exists or the transition window is missed by all.
    if (seed // 2 + MODES.index(mode)) % 2 == 0:
        for t in e.order:
            actions(t)
    while e.phase == "PLAYING":
        e.step()
        for store in e.owned[0]:
            assert not e.sold[store] or e.price[store] > 0, (case[:6], e.tick, "free sale")
        for t in e.order:
            actions(t)
        for c in e.live_by_team[0].values():
            assert c.status != "QUEUED" or c.end-c.duration == e.tick, (case[:6], e.tick, c)
    rows = e.standings()
    ours = next(r for r in rows if r["teamId"] == 1)
    best = max(r["finalScore"] for r in rows if r["teamId"] != 1)
    return dict(case=case[:6], blind=blind, score=ours["finalScore"], best=best,
                stores=ours["ownedStores"], rank=ours["rank"], misses=misses,
                tick_us=sorted(times)[int(.95*(len(times)-1))]/1000,
                auction_us=sorted(auc_times)[int(.95*(len(auc_times)-1))]/1000)


def cases(fields):
    names = sorted(rivals()) + ["clone"]
    cursor = 0
    for i, (family, teams, ticks, mode) in enumerate(product(FAMILIES, (4, 8, 20), (50, 300, 1800), MODES)):
        for field in fields:
            opponents = ["example"] * (teams-1)
            if field == "mixed":
                opponents = [names[(cursor+j) % len(names)] for j in range(teams-1)]
                cursor += teams-1
            yield family, teams, ticks, mode, field, 401+i, opponents


class PolicyChecks(unittest.TestCase):
    def test_native_runner(self):
        for mode in MODES:
            r = run_match(load_map(), dict(playingTicks=50, auctionStrategy=mode, auctionRoundDurationSeconds=1),
                          [Ours({})] + [ExamplePolicy() for _ in range(3)], seed=3, trace=True)
            self.assertGreater(sum(r["trace"][1]["unitsSold"]), 0)
            row = r["standings"][0]
            self.assertEqual(row["teamId"], 1)
            self.assertGreater(row["ownedStores"], 0)

    def test_calibration(self):
        bot = Ours()
        bot.sample, bot.demand, bot.reservation, bot.mean_list = None, 1.5, 60., 20.
        bot._calibrate([100], 20, 160, [150])
        bot._calibrate([100], 60, 80, [150])
        self.assertAlmostEqual(bot.demand, 2.)
        self.assertAlmostEqual(bot.reservation, 100.)

    def test_hidden_price_and_dump(self):
        bot = Ours()
        bot.name, bot.minimum, bot.reservation = "Us", 20, 60.
        bot.peers, bot.ratings = {"Z": [1, 2]}, {1: 3., 2: 3.}
        bot.current_rating, bot.rating_sum = bot.ratings, {"Z": 6.}
        bot.owners, bot.names = {1: "Us", 2: "Them"}, {1: "S", 2: "A"}
        bot.members, bot.owner_count = {"S": ("Z",), "A": ("Z",)}, {"Us": 1, "Them": 1}
        bot.revenue_change, bot.last_tick = {"Them": 80}, 1
        bot.dump_until, bot.dump_anchor, bot.effective, bot.sales = {}, {}, {}, {}
        # 20 units at 30 and 80 at 1 give a traded mean of 6.8; both stores fully serve demand.
        avg = (20*30 + 80) / 100
        bot.previous = {1: (20, [27], [40], ["Z"], 3.)}
        rating = lambda price: 3.004 + .05 * (1 - price / avg)
        bot._observe([dict(storeId=1, usedShelfSpace=0, rating=rating(30))],
                     {2: {"rating": rating(1)}}, {1: 30}, 2)
        self.assertAlmostEqual(bot.zone_average["Z"], avg)
        self.assertAlmostEqual(bot.rival_price[2][1], 1)
        price, _, shield = bot._retail(1, [100], ["Z"], 100, 20, 300, 2, {})
        self.assertTrue(shield)
        self.assertGreaterEqual(price, bot.reservation)
        bot.zone_average["Z"] = bot.effective[1] = 30
        price, _, shield = bot._retail(1, [100], ["Z"], 100, 20, 300, 3, {})
        self.assertFalse(shield)
        self.assertGreater(price, 20)

    def test_renewal_bridge(self):
        for capacity in (45, 140):
            game_map = dict(stores=[dict(name="S", shelfCapacity=150)],
                            zones=[dict(name="Z", population=100, stores=["S"])],
                            suppliers=[dict(name="P", capacityPerTick=capacity, pricePerUnit=10)])
            e = Engine(game_map, {"playingTicks": 50}, ["Only"])
            cursor = [[0, 0]]
            bot = Ours({"playing_ticks": 50, "max_duration": 5})
            bot.reset(view(e, 0, None, cursor))
            e.start_auction()
            e.open_round(1, 0, 1000)
            lot = e.auction_event(1)
            bid = bot.on_auction(view(e, 0, lot, cursor, [lot]))
            e.action(0, "POST", "/auction/bid", dict(roundId=1, amount=bid))
            e.close_batch()
            e.start_play()
            while e.phase == "PLAYING":
                for action in bot.on_tick(view(e, 0, None, cursor)):
                    status, error = e.action(0, *policy_action(action))
                    self.assertEqual(status, 200, error)
                e.step()
                if e.tick >= 2:
                    self.assertGreater(e.sold[0], 0, (capacity, e.tick))
                    if capacity == 140:
                        self.assertGreater(e.delivered[0], 0, e.tick)

    def test_tail_and_first_delivery(self):
        # At T-2, D=3 and D=2 buy the same sale; D=3 leaves two refundable ticks.
        game_map = dict(stores=[dict(name="S", shelfCapacity=100)],
                        zones=[dict(name="Z", population=100, stores=["S"])],
                        suppliers=[dict(name="P", capacityPerTick=200, pricePerUnit=10)])
        e = Engine(game_map, dict(playingTicks=8, maxContractDurationFraction=.625), ["Only"])
        cursor = [[0, 0]]
        bot = Ours({"playing_ticks": 8, "max_duration": 5})
        bot.reset(view(e, 0, None, cursor))
        e.start_auction()
        e.open_round(1, 0, 1000)
        e.action(0, "POST", "/auction/bid", dict(roundId=1, amount=1))
        e.close_batch()
        e.start_play()
        for _ in range(6):
            e.step()
        for t in (6, 7):
            actions = bot.on_tick(view(e, 0, None, cursor))
            for a in actions:
                status, error = e.action(0, *policy_action(a))
                self.assertEqual(status, 200, error)
            if t == 6:
                lines = list(e.live.values())
                self.assertGreater(len(lines), 1)
                self.assertTrue(all(c.end == 9 for c in lines))
                self.assertGreaterEqual(e.price[0], e.reservation)
            else:
                self.assertLess(e.price[0], e.reservation)
            e.step()
        paid_per_tick = sum(c.qty*c.offer for c in lines)
        self.assertGreater(e.sold[0], 0)
        self.assertGreater(e.standings()[0]["contractRefundValue"], paid_per_tick)

    def test_guarantee_boundary(self):
        # Equal cash + one lot: the first accepted ceiling is literally unbeatable.
        game_map = dict(stores=[dict(name="S", shelfCapacity=4)],
                        zones=[dict(name="Z", population=8, stores=["S"])],
                        suppliers=[dict(name="P", capacityPerTick=8, pricePerUnit=1)])
        class Ceiling(ExamplePolicy):
            def on_auction(self, v):
                return v["me"]["balance"] if not v["auction"]["currentHighBid"] else None
        r = run_match(game_map, dict(playingTicks=1, auctionRoundDurationSeconds=1),
                      [Ours(), Ceiling()], pin_first=1)
        self.assertEqual(next(row for row in r["standings"] if row["teamId"] == 1)["classificationStatus"], "DNQ")

    def test_outbid_in_last_parallel_batch(self):
        board = dict(
            stores=[dict(name=name, shelfCapacity=100) for name in ("North", "South")],
            zones=[dict(name="Z", population=100, stores=["North", "South"])],
            suppliers=[dict(name="P", capacityPerTick=100, pricePerUnit=10)],
        )
        engine = Engine(board, {"auctionMaxStoresPerTeam": 1}, ["Us", "Rival"])
        cursor = [[0, 0], [0, 0]]
        bot = Ours()
        bot.reset(view(engine, 0, None, cursor))
        engine.start_auction()
        for rid in (1, 2):
            engine.open_round(rid, rid - 1, 3000)

        def bid():
            rounds = [engine.auction_event(rid) for rid in (1, 2)]
            for lot in rounds:
                amount = bot.on_auction(view(engine, 0, lot, cursor, rounds))
                if amount is not None:
                    request = {"roundId": lot["roundId"], "amount": amount}
                    self.assertEqual(engine.action(0, "POST", "/auction/bid", request)[0], 200)
                    return lot["roundId"]

        first = bid()
        self.assertIn(first, (1, 2))
        engine.now += 500
        self.assertEqual(engine.action(1, "POST", "/auction/bid", {"roundId": first, "amount": 50000})[0], 200)
        self.assertEqual(bid(), 3 - first)
        engine.close_batch()
        self.assertEqual(len(engine.owned[0]), 1)

    def test_public_duration_error(self):
        p = Ours()
        p.horizon, p.duration_limit = 50, None
        p._horizon({"contractError": {"error": "Contract duration must not exceed the limit of 30 ticks"}}, 1)
        self.assertEqual((p.horizon, p.limit), (300, 30))
        p._horizon({}, 300)
        self.assertGreater(p.horizon, 301)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", type=int, default=3)
    parser.add_argument("--field", choices=("example", "mixed", "both"), default="both")
    parser.add_argument("--verbose", action="store_true")
    parser.add_argument("--timing", action="store_true", help="Serial thread-CPU p95, 20 teams, 300 ticks")
    args = parser.parse_args()
    checks = unittest.TextTestRunner().run(unittest.defaultTestLoader.loadTestsFromTestCase(PolicyChecks))
    if not checks.wasSuccessful():
        raise SystemExit(1)
    fields = ("example", "mixed") if args.field == "both" else (args.field,)
    print("Registered rivals:", ", ".join(sorted(rivals())), flush=True)
    if args.timing:
        for case in cases(["example"]):
            if case[1:4] == (20, 300, "SEQUENTIAL"):
                record = play(case, thread_time_ns)
                print(case[0], "p95 CPU us (auction, tick)", round(record["auction_us"], 1),
                      round(record["tick_us"], 1), flush=True)
        return
    records = []
    with ProcessPoolExecutor(args.jobs) as executor:
        for record in executor.map(play, cases(fields)):
            records.append(record)
            if args.verbose or not record["stores"]:
                print(record, flush=True)
    for field, ticks in product(fields, (50, 300, 1800)):
        group = [r for r in records if r["case"][4] == field and r["case"][2] == ticks]
        print(field, ticks, "matches", len(group), "qualified", sum(r["stores"] > 0 for r in group),
              "wins", sum(r["rank"] == 1 for r in group), "median rank", median(r["rank"] for r in group),
              "score/best median", round(median(r["score"]/r["best"] for r in group), 3),
              "min", round(min(r["score"]/r["best"] for r in group), 3),
              "misses cancelled", sum(r["misses"] for r in group), flush=True)
    print("Slowest match p95 microseconds (auction, tick):",
          *(round(max(r[key] for r in records), 1) for key in ("auction_us", "tick_us")))
    print("Median per-match p95 microseconds (auction, tick):",
          *(round(median(r[key] for r in records), 1) for key in ("auction_us", "tick_us")))
    assert all(r["stores"] for r in records), "A tested auction ended in DNQ"
    baseline = [r for r in records if r["case"][4] == "example"]
    if baseline:
        assert all(r["score"] > r["best"] for r in baseline), "Lost to ExamplePolicy"


if __name__ == "__main__":
    main()
