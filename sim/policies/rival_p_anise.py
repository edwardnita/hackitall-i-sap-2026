"""Anise House of practice game 7 (1.41M): exactly 75,422 about 0.34 s before close on two-zone lots while the
standing bid is lower, and 13,684 the same way for a second outpost on a lot of 140+ customers in the last few
lots. Sells like the escalators (rival_p_nutmeg). See docs/RIVALS-PRACTICE.md, "Field"."""
from .rival_p_nutmeg import Policy as Escalator


class Policy(Escalator):
    timers = (340,)

    def bid(self, rid, remaining, progress, owned, cash, high, cust, multi):
        if not self.at(rid, remaining, 340):
            return None
        if not owned:
            return 75422 if multi and high < 75422 else None
        return 13684 if progress >= .94 and cust >= 140 and high < 13684 else None
