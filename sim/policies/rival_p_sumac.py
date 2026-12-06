"""Replica of the "one quote" house bot of the 6 Dec practice field: Sumac House (g7 1.71M) and Bot 8 (g13 0.96M);
with a higher valuation also αZ (g20 winner, 1.78M; rival_p_alphaz). See docs/RIVALS-PRACTICE.md, "Field".

Auction: one bid per lot of 145+ expected customers, 0.99, 1.49 or 1.99 s before close, worth 220-262 per customer
and at most 66% of its cash, placed only over a lower standing bid; on the eleventh lot a fixed 6,775. The second
outpost: 180-190 per customer, at most 70% of what is left.

Selling: 0.53 R falling to 0.48 R by tick 50, then rising to 0.65 R by tick 450. Contracts of 40 ticks, each
cancelled one tick before its end.
"""
from .p_common_field import FieldBot


class Policy(FieldBot):
    timers = (1990, 1490, 990)
    knots = ((0, .53), (.1, .48), (.3, .50), (.5, .55), (.7, .62), (.9, .65))
    cancel_before_end = True
    dmax = 40
    first_value, first_cap = (220, 262), .66
    second_value, second_cap = (180, 190), .70
    min_cust, odd_lot = 145, (10, 6775)

    def bid(self, rid, remaining, progress, owned, cash, high, cust, multi):
        if remaining not in self.timers:
            return None
        if self.when.setdefault(rid, self.rng.choice(self.timers)) != remaining or not self.once(rid, "one"):
            return None
        lot = self.seen.index(rid)
        if self.odd_lot and lot == self.odd_lot[0] and not owned:
            amount = self.odd_lot[1]
        elif cust < self.min_cust:
            return self.small(owned, progress, high)
        else:
            value, cap = (self.first_value, self.first_cap) if not owned else (self.second_value, self.second_cap)
            amount = min(cap * cash, cust * self.rng.uniform(*value))
        return int(amount) if amount > high else None

    def reset(self, v):
        super().reset(v)
        self.when = {}

    def small(self, owned, progress, high):
        return None
