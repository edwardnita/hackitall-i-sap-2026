"""Moto1 as it played practice game 7 (1.30M); its game-15 code (rival_moto1) bid differently.
See docs/RIVALS-PRACTICE.md, "Field".

Auction: about 2.5 s before close, once per lot, it tops the standing bid by 800 on two-zone lots and single-zone
lots of 140+ expected customers, up to 51% of its cash (38% on a single-zone lot); for the second outpost 0.23 s
before close, up to 35% of what is left. Most of its 2.5 s bids are overtaken by the late snipers.

Selling: 0.65 R at first, 0.60 R from tick 50, 0.66 R at the end: above the field, so its rating stays lower.
Contracts of 50 ticks.
"""
from .p_common_field import FieldBot


class Policy(FieldBot):
    timers = (2500, 230)
    knots = ((0, .65), (.1, .60), (.6, .60), (.7, .62), (.9, .66))

    def bid(self, rid, remaining, progress, owned, cash, high, cust, multi):
        if remaining not in self.timers or not self.once(rid, remaining) or not (multi or cust >= 140):
            return None
        if remaining == 2500 and not owned:
            cap = (.51 if multi else .38) * cash
        elif remaining == 230 and owned:
            cap = .35 * cash
        else:
            return None
        return high + 800 if high + 800 <= cap else None
