from math import ceil
from .common import order, rounded
from .trading import Trader, price_options


class Policy(Trader):
    """Bid at three deadlines and chain D-max orders.

    ticks sets the horizon, premium overrides the drill premium, bid_scale scales ceilings,
    trade_duration limits operating commitments, and tail enables the salvage rule.
    """
    shield_at_award = True
    style = "opus"
    timers = (1300, 750, 150)

    def reset(self, v):
        super().reset(v)
        self.probed_duration = False

    def on_tick(self, v):
        if (not self.probed_duration and v["phase"] == "PLAYING" and v["tick"] >= self.start_tick
                and v["market"]["stores"] and self.drills):
            self.probed_duration = True
            return self.opening(v)
        return super().on_tick(v)

    def opening(self, v):
        # Exceeds even the largest legal game horizon. The public 400 includes the cap.
        store = v["market"]["stores"][0]
        drill = self.drills[0]
        yield order(store["storeId"], drill["id"], 1, 100001, drill["pricePerUnit"])
        for action in super().on_tick(v):
            yield action

    def economics(self, s, parts):
        customers = sum(parts) / max(.001, self.demand)
        profit = self.demand * max(0, self.R - 1.15 * self.cost)**2 / (4 * self.R) if self.R else 0
        return profit * customers * max(0, self.T - 2), 0

    def raw_cap(self, s, rid):
        cash, a = self.cash, self.au
        owned = len(self.mine)
        value, _, _ = self.value(s)
        if owned >= 2 or not self.R:
            return 0
        reserve = 3000 + .6 * 24 * self.limit * sum(sum(self.pool(n)) / max(self.demand, .001) for n in self.mine)
        cap = (.35 if owned else .55) * value
        if not owned and (self.left <= self.storeless - 1 or self.left <= 4):
            cap = cash
        cap = min(cap, cash - reserve)
        return cap

    def proposal(self, s, rid, high, cap, ask, remaining, opening):
        if remaining not in (1300, 750, 150):
            return
        return cap if remaining == 150 else min(cap, max(ask, high + max(50, ceil(.03 * high))))

    def price(self, t, s, mem, parts, x, e, sold, v):
        r = self.R
        if not x or not sum(parts):
            return ceil(r)
        if not self.tail or self.T - t > 3:
            p = mem["price"]
            if not p or p >= r:
                p = rounded((r + e) / 2)
            elif mem["wanted"] > sold and not s["usedShelfSpace"]:
                p += 1
            elif s["usedShelfSpace"] > 2 * sold:
                p -= 1
            return rounded(max(min(e + 8, r - 8), min(r - 8, p)))
        return max(price_options(self.style, parts, x, r, self.cost))[1]

    def offer_extra(self, p, q):
        if self.premium is not None:
            return self.premium
        return int(any(d["id"] == p["id"] for d in self.drills[:2]))
