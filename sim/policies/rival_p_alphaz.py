"""αZ of practice game 20 (winner, 1.78M): the one-quote bot (rival_p_sumac) valuing two-zone lots at 285-315 per
customer (81,342 and 78,657 at about 1.96 s) and taking its second outpost on a quiet single-zone lot late for 785.
See docs/RIVALS-PRACTICE.md, "Field"."""
from .rival_p_sumac import Policy as OneQuote


class Policy(OneQuote):
    timers = (1960,)
    knots = ((0, .48), (.1, .477), (.4, .494), (.55, .528), (.7, .56), (.8, .613), (.9, .64))
    first_value, first_cap = (285, 315), .82
    min_cust, odd_lot = 240, None

    def bid(self, rid, remaining, progress, owned, cash, high, cust, multi):
        if remaining != 1960 or not self.once(rid, "one"):
            return None
        if not owned:
            return int(min(self.first_cap * cash, cust * self.rng.uniform(*self.first_value))) \
                if multi and cust >= self.min_cust and cust * 285 > high else None
        return 785 if progress >= .65 and high < 785 else None
