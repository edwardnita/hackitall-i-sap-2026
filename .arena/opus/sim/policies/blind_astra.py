from math import ceil, floor
from .common import rounded, willing
from .trading import Trader, price_options


class Policy(Trader):
    """Reserve working capital, price against incoming stock, and route up to two supply chunks.

    ticks sets the horizon, premium overrides offers, react enables the two-credit rating
    adjustment, tail enables terminal pricing and duration, and bid_scale scales ceilings.
    """
    shield_at_award = True
    style = "astra"
    timers = (150,)
    max_chunks = 2

    def raw_cap(self, s, rid):
        cash, a = self.cash, self.au
        owned = len(self.mine)
        value, q, _ = self.value(s)
        exposure = sum(v for k, v in self.accepted.items() if k != rid)
        reserve = min(.35 * cash, max(.12 * cash, self.base * (self.cost + 1) * q))
        cap = min(cash - reserve, (.45 if owned else .65) * value, (.35 if owned else .55) * cash)
        if not owned and self.left <= self.storeless + 1:
            cap = max(cap, .75 * cash)
        if not owned and self.left <= 2:
            cap = cash
        if value <= 0 and not owned:
            cap = max(cap, a["minBid"])
        cap = min(cash - exposure, cap)
        return cap

    def proposal(self, s, rid, high, cap, ask, remaining, opening):
        duration = self.au["roundDurationSeconds"] * 1000
        if rid not in self.probed and remaining > self.au["bidCooldownMs"] + 150 and duration > self.au["bidCooldownMs"] + 150:
            return max(ask, floor(.15 * cap))
        if remaining == 150:
            return cap if not self.mine and self.left <= 2 else min(cap, max(ask, ceil(1.05 * high)))

    def price(self, t, s, mem, parts, x, e, sold, v):
        r = self.R
        if not x or not sum(parts):
            return ceil(r)
        m = self.cost if self.tail and self.T - t == 1 else min(e, r)
        opts = price_options(self.style, parts, x, r, m)
        p = max(opts)[1]
        if (self.react and len(mem["recent"]) == 3
                and s["rating"] < mem["recent"][0] - .02 and self.T - t >= 15
                and x >= .95 * willing(parts, max(1, p - 2), r)):
            p = max(1, p - 2)
        return p

    def offer_extra(self, p, q):
        if self.premium is not None:
            return self.premium
        return min(3, int(p["pricePerUnit"] == self.cost) + self.misses[p["id"]])
