from collections import defaultdict
from math import ceil, floor
from .common import rounded, willing
from .trading import Trader, price_options, large_price_candidates


def split_sales(willing_by_zone, stock):
    total = sum(willing_by_zone)
    if stock >= total:
        return willing_by_zone
    sold = [w * stock // total for w in willing_by_zone]
    order = sorted(range(len(sold)), key=lambda i: -(willing_by_zone[i] * stock % total))
    for i in order[:stock - sum(sold)]:
        sold[i] += 1
    return sold


class Policy(Trader):
    """Forecast occupancy, protect opening cash, and price against fulfillment and inventory.

    ticks sets the horizon, bid_scale scales ceilings, premium overrides supplier premiums,
    and tail enables terminal stock and contract valuation.
    """
    shield_at_award = True
    style = "sol"
    timers = (180,)
    max_chunks = 4

    def raw_cap(self, s, rid):
        cash, a = self.cash, self.au
        owned = len(self.mine)
        value, q, _ = self.value(s)
        exposure = sum(v for k, v in self.accepted.items() if k != rid)
        c0 = a["startingBalance"]
        reserve = min(.75 * c0, max(.18 * c0, self.base * (self.p35 + 1) * q)) if self.T >= 3 and self.limit >= 2 else 0
        cap = min(.18 * c0, .30 * value) if owned else max(a["minBid"], min(.34 * c0, (.28 + .22 * self.h) * value))
        if not owned and self.h >= .7:
            cap = min(.46 * c0, max(cap, (.08 + .26 * self.h**2) * c0))
        if self.final_batch and not owned:
            cap = .60 * c0
        cap = min(cash - exposure - reserve, cap)
        return cap

    def proposal(self, s, rid, high, cap, ask, remaining, opening):
        duration = self.au["roundDurationSeconds"] * 1000
        late = max(180, round(.1 * duration))
        early_window = duration > 1000 and remaining > late + self.au["bidCooldownMs"]
        if rid not in self.probed and early_window and ask <= .2 * cap and self.value(s)[0] >= self.cutoff:
            return ask
        if remaining <= late and self.final_bids[rid] < 2 and (self.value(s)[0] >= self.cutoff or not high):
            return min(cap, max(ask, high + ceil(.03 * cap)))

    def price(self, t, s, mem, parts, x, e, sold, v):
        r = self.R
        if not x or not sum(parts):
            return ceil(r)
        base = rounded((r + self.cost) / 2)
        m = self.cost if self.tail and self.T - t == 1 else min(e, r)
        opts = price_options(self.style, parts, x, r, m)
        weight = min(8, self.T - t - 1) * max(0, (r - e) * .5 * willing(parts, base, r)) / max(.5, s["rating"])
        if v.get("storeDetails") and mem.get("visible", False):
            return self.visible_price(v, s, mem, parts, x, r, m, weight)
        def score(option):
            margin, p, w, sales = option
            diff = sales / w - self.target if w else 0
            return margin + weight * diff * (self.reward if diff >= 0 else self.penalty), p
        return max(opts, key=score)[1]

    def offer_extra(self, p, q):
        if self.premium is not None:
            return self.premium
        spare = p["capacityPerTick"] - p["usedCapacity"]
        base = 1 if spare - q >= .25 * p["capacityPerTick"] and p.get("queuedQuantity", 0) < spare else 2
        return min(4, base + self.misses[p["id"]])

    def economics(self, s, parts):
        b, d, r = sum(parts), self.base, self.R
        if not b or r <= 0 or d < 2:
            return 0, 0
        e = (self.p35 + 1) * d / (d - 1)
        q = min(self.shelf[s], int(.85 * self.capacity / max(1, min(len(self.ids), 1.3 * self.M))))
        center = max((r + e) / 2, r * (1 - q / b))
        choices = range(max(1, floor(center) - 3), max(1, ceil(center) + 3) + 1)
        margin, q = max(((p - e) * min(q, willing(parts, p, r)), min(q, willing(parts, p, r))) for p in choices)
        return max(0, margin) * (max(0, self.T - 2)) * (1 - 1 / (d + 1)), q

    def visible_price(self, v, s, mem, parts, x, r, m, weight):
        # With public shelves, project rivals from their last quoted prices and on-hand stock.
        details = {d["id"]: d for d in v["storeDetails"]}
        zones = v.get("zone-stats", {}).get("zones", ())
        demand_by_rival = defaultdict(list)
        for index, zone in enumerate(zones):
            total = sum(row["rating"] for row in zone["stores"] if row["ownerTeam"])
            if not total:
                continue
            for row in zone["stores"]:
                sid = row["storeId"]
                if not row["ownerTeam"] or sid == s["storeId"]:
                    continue
                price = next((p["price"] for p in details[sid].get("pricing", ())), 0)
                customers = rounded(zone["population"] * row["rating"] / total)
                pool = (rounded(self.demand * customers),)
                demand_by_rival[sid].append((index, willing(pool, price, r), price))

        units = [0] * len(zones)
        revenue = [0] * len(zones)
        for sid, demands in demand_by_rival.items():
            stock = sum(row["quantity"] for row in details[sid].get("inventory", ()))
            sales = split_sales([w for _, w, _ in demands], stock)
            for (index, _, price), sold in zip(demands, sales):
                units[index] += sold
                revenue[index] += price * sold

        forecasts = [(units[i], revenue[i]) for i in mem.get("indices", ())]
        best = -float("inf"), 1
        prices = range(1, ceil(r) + 1) if r <= 512 else large_price_candidates(parts, x, r, m)
        for p in prices:
            ws = [willing((b,), p, r) for b in parts]
            w = sum(ws)
            sold = min(x, w)
            diff = sold / w - self.target if w else 0
            delta = diff * (self.reward if diff >= 0 else self.penalty)
            if sold:
                shares = split_sales(ws, x)
                for n, (units, revenue) in zip(shares, forecasts):
                    if n and units and revenue + n * p:
                        delta += n / sold * (1 - p * (units + n) / (revenue + n * p)) * self.scale
            best = max(best, ((p - m) * sold + weight * delta, p))
        return best[1]
