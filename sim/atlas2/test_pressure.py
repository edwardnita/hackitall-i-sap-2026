import time
import unittest

from sim.mapgen import _renderer_data, sunday_map
from sim.policies import REGISTRY
from sim.tournament import play

from sim.atlas2.pressure import PressureBot, selfcheck

REGISTRY["atlas2_pressure"] = PressureBot
CFG = dict(playingTicks=500, auctionStrategy="SEQUENTIAL", maxContractDurationFraction=0.1,
           auctionRoundDurationSeconds=4, auctionMaxStoresPerTeam=2, startingBalance=100000)
GM = sunday_map(7, "default_like")
_o, _s, _z = _renderer_data(GM)
MAP = (GM, dict(outline=_o, stores=_s, zones=_z))

LOW = dict(a_want=1, a_cap=0.05, d_share=0, o_level=1)
EXTREME = dict(a_want=2, a_cap=0.4, a_style="open_high", d_share=3, d_premium=0.3,
               o_level=-0.5, o_move="undercut")


def run(params, seed=3, cfg=CFG, field_params=None):
    field = [(1, "ours", {})]
    for i in range(2, 21):
        q = dict(params)
        q["seed"] = i
        if field_params:
            q.update(field_params(i))
        field.append((i, "atlas2_pressure", {"params": q}))
    return play(field, None, cfg, seed, "seeded", map_data=MAP)


def ours(rows):
    return next(r for r in rows if r["policy"] == "ours")


class PressureTest(unittest.TestCase):
    def test_selfcheck(self):
        self.assertTrue(selfcheck())

    def test_direction(self):
        low, high = ours(run(LOW)), ours(run(EXTREME))
        self.assertLess(high["net_worth"], low["net_worth"])
        self.assertTrue(high["auction_spend"] > low["auction_spend"]
                        or high["outposts_won"] < low["outposts_won"])

    def test_every_option_runs(self):
        options = dict(
            o_move=("fixed", "slide", "undercut", "follow", "saw", "shock", "dump_end"),
            a_style=("open_high", "raise", "late"),
            a_lots=("early", "best", "late", "hot", "random"),
            d_which=("cheap", "spread", "busy"),
            d_when=("tick0", "stagger", "free"),
            o_stock=("full", "sparse"),
        )
        base = dict(a_want=2, a_cap=0.2, d_share=0.01, d_cancel=True)
        for key, values in options.items():
            for value in values:
                rows = run(base | {key: value}, cfg=CFG | dict(playingTicks=120))
                self.assertEqual(len(rows), 20, (key, value))

    def test_deterministic(self):
        mixed = lambda i: dict(o_move=("fixed", "saw", "shock", "slide")[i % 4], a_lots=("early", "random")[i % 2])
        a = run(LOW | dict(d_share=0.01), field_params=mixed)
        b = run(LOW | dict(d_share=0.01), field_params=mixed)
        self.assertEqual(a, b)

    def test_speed(self):
        mixed = lambda i: dict(o_move=("fixed", "saw", "undercut", "slide")[i % 4], d_share=(0, 0.01, 0.2)[i % 3],
                               a_want=2, a_cap=0.3)
        t = time.time()
        rows = play([(i, "atlas2_pressure", {"params": mixed(i)}) for i in range(1, 21)],
                    None, CFG, 5, "seeded", map_data=MAP)
        self.assertEqual(len(rows), 20)
        print("all-PressureBot match seconds: %.2f" % (time.time() - t))


if __name__ == "__main__":
    unittest.main()
