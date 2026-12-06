"""Echipa 14 as it played practice games 13, 17 and 20 (1.10M-1.71M): opens 50 on every quiet lot, and about 0.2 s
before close, after the last snapshot, tops a small standing bid on a single-zone lot by 10-25%, up to 6% of its
cash. It bought both g17 outposts for 50 each. Sells like Echipa 13 (rival_p_echipa). See docs/RIVALS-PRACTICE.md,
"Field"."""
from .rival_p_echipa import Policy as Echipa13


class Policy(Echipa13):
    timers = (200,)

    def bid(self, rid, remaining, progress, owned, cash, high, cust, multi):
        if not high and self.once(rid, "open"):
            return 50
        if remaining != 200 or multi or not self.once(rid, 200) or not high:
            return None
        cap = .06 * cash
        return int(min(cap, high * self.rng.uniform(1.1, 1.25))) if high < cap else None
