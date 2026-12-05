"""python3 -m unittest sim.test_latency"""
import json
from pathlib import Path
import unittest

from . import latency, tournament
from .mapgen import _renderer_data
from .policies import REGISTRY
from .policies.common import Model

ROOT = Path(__file__).resolve().parents[1]
POOL = ["team_petru5-steroizi", "team_petru5", "team_vlad7", "team_laur_god", "reference", "reference",
        "team_x1", "team_laur_primu_v2", "blind_opus", "deadline_sniper"]


def match(seed, model=None, pool=POOL, seconds=10):
    data = json.loads((ROOT / "sim/field/trial_maps/game15.json").read_text(encoding="utf-8"))
    settings = dict(data["settings"], auctionStrategy="SEQUENTIAL", playingTicks=30, auctionRoundDurationSeconds=seconds)
    geometry = tournament.freeze(dict(zip(("outline", "stores", "zones"), _renderer_data(data))))
    field = [(i, policy, {}) for i, policy in enumerate(pool, 1)]
    return latency.play(field, None, settings, seed, "seeded", announced=True, map_data=(data, geometry), latency=model)


class Fixed(Model):
    """Bids a fixed amount on every lot, `lead` ms before the close."""
    lead, amount = 300, 1000

    def __init__(self, **_):
        self.timers = (self.lead,)
        self.results = []

    def reset(self, view):
        self.name = view["me"]["teamName"]

    def on_auction(self, view):
        a = view["auction"]
        if a["endsAtEpochMs"] - view["nowMs"] == self.lead and a["currentLeader"] != self.name:
            return self.amount

    def on_bid_result(self, round_id, amount, status):
        self.results.append(status)

    def on_tick(self, view):
        return None


class Early(Fixed):
    lead, amount = 300, 1000


class Late(Fixed):
    lead, amount = 100, 2000


class LatencyTests(unittest.TestCase):
    def test_zero_delay_is_the_original_auction(self):
        for seed in (3, 11):
            plain = match(seed)
            delayed = match(seed, latency.Latency(latency.ZERO, seed=5))
            self.assertEqual(plain, delayed)

    def test_default_path_is_restored(self):
        original = tournament.auction
        match(3, latency.Latency(latency.VENUE, seed=1))
        self.assertIs(tournament.auction, original)

    def test_a_bid_that_lands_after_the_close_is_lost(self):
        REGISTRY["test_early"], REGISTRY["test_late"] = Early, Late
        try:
            # 150 ms on the way in: the 100 ms bid lands 50 ms after the close, the 300 ms bid 150 ms before it.
            model = latency.Latency(latency.Profile(outbound=150), seed=1)
            match(1, model, ["test_early", "test_late"])
        finally:
            del REGISTRY["test_early"], REGISTRY["test_late"]
        late = [b for b in model.bids if b["amount"] == 2000]
        self.assertTrue(late and all(b["status"] == 409 and b["landed"] == -50 for b in late))
        self.assertTrue(all(lot["price"] == 1000 for lot in model.lots if lot["winner"]))
        self.assertGreater(sum(s["late"] for s in model.stats.values()), 0)

    def test_a_bid_is_seen_only_after_the_next_publish_and_the_inbound_delay(self):
        REGISTRY["test_early"], REGISTRY["test_late"] = Early, Late
        try:
            # The 300 ms bid lands 280 ms before the close and is published 250 ms before it. With 200 ms inbound
            # the other seat's timer 100 ms before the close still shows no bid; with 40 ms it shows the 1000.
            for inbound, expected in ((200, 0), (40, 1000)):
                model = latency.Latency(latency.Profile(inbound=inbound, outbound=20), seed=1)
                match(1, model, ["test_early", "test_late"])
                first = next(b for b in model.bids if b["amount"] == 2000)
                self.assertEqual(first["seen_high"], expected)
        finally:
            del REGISTRY["test_early"], REGISTRY["test_late"]

    def test_same_seed_same_delays(self):
        runs = []   # seats without wall-clock state: several team bots time their own answers with monotonic()
        REGISTRY["test_early"], REGISTRY["test_late"] = Early, Late
        self.addCleanup(lambda: [REGISTRY.pop(k, None) for k in ("test_early", "test_late")])
        for _ in range(2):
            model = latency.Latency(latency.VENUE_SPIKY, seed=9)
            match(4, model, ["test_early", "test_late", "reference", "reference", "test_late", "test_early"])
            runs.append([(b["round"], b["seat"], b["amount"], b["landed"], b["status"]) for b in model.bids])
        self.assertEqual(runs[0], runs[1])
        self.assertTrue(runs[0])
        self.assertTrue(any(status == 409 for *_, status in runs[0]))


if __name__ == "__main__":
    unittest.main()
