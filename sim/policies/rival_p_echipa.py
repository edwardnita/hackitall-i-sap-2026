"""Replica of Echipa 13 as it played practice game 17 (2.28M, 4th); Echipa 14 is rival_p_echipa14. In games 13
and 20 (0.83M, 0.59M) the default filler parallel_fallback fits better, and in games 7 and 12 both teams ran other
code (flat 0.65 R) and are left to fillers. See docs/RIVALS-PRACTICE.md, "Field".

Auction: opens 50 on every quiet lot (and keeps any it gets for 50). On two-zone lots it answers every rival bid
with 1.26 x the standing bid until 4 s before close, up to 72% of its cash; 0.46 s before close it tops a lower
standing bid by 26%, up to 84% of its cash. From 75% of the lots it climbs single-zone lots of 130+ customers 1.4-2.3 x
until 4 s before close, up to 20% of its cash.

Selling: 0.50 R, down to 0.45 R from tick 50 to 250, then up to 0.63 R by tick 400. Contracts of 50 ticks.
"""
from .p_common_field import POLL, FieldBot


class Policy(FieldBot):
    timers = POLL + (460,)
    knots = ((0, .50), (.1, .45), (.5, .46), (.6, .56), (.7, .59), (.8, .63))
    big_cap, snipe_cap, small_cap, small_from = .72, .84, .20, .75

    def bid(self, rid, remaining, progress, owned, cash, high, cust, multi):
        if not high and self.once(rid, "open"):
            return 50
        if remaining == 460:
            if not owned and multi and high < self.snipe_cap * cash and self.once(rid, 460):
                return int(min(self.snipe_cap * cash, high * 1.26))
            return None
        if multi and not owned:
            return self.ladder(rid, remaining, high, self.big_cap * cash, (1.26, 1.26), stop=4000)
        if progress >= self.small_from and cust >= 130:
            return self.ladder(rid, remaining, high, self.small_cap * cash, (1.4, 2.3), stop=4000)
        return None
