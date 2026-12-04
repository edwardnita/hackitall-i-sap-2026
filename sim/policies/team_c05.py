from .common import order, quote


class Policy:
    shield_at_award = True

    def __init__(self, ticks=500):
        self.ticks = ticks

    def reset(self, v):
        self.name = v["me"]["teamName"]
        self.mine = 0
        self.price = {}
        self.last_price_tick = {}

    def _avg_cost(self, v):
        s = v["suppliers"]
        return sum(p["pricePerUnit"] for p in s) / len(s) if s else 20

    def on_auction(self, v):
        a = v["auction"]
        if a["currentLeader"] == self.name:
            return None
        bal = v["me"]["balance"]
        start = v["auctionSettings"]["startingBalance"]
        pops = {z["name"]: z["population"] for z in v["zones"]}
        zn = a.get("zoneNames") or []
        pop = sum(pops.get(n, 0) for n in zn)
        avgpop = sum(pops.values()) / max(1, len(pops))
        # worth more for big zones, a bit less than a fifth of the start cash
        frac = .12 + .12 * min(2.0, pop / max(1.0, avgpop * max(1, len(zn)) or 1))
        cap = min(bal * .4, start * frac)
        bid = a["currentHighBid"] + max(1, int(a["currentHighBid"] * .03))
        if bid > cap:
            return None
        return int(bid)

    def on_bid_result(self, rid, amount, status):
        pass

    def _quote_for(self, v):
        return max(2, int(self._avg_cost(v) * 1.4))

    def on_award(self, v):
        acts = []
        for s in v["stores"]:
            if s["owner"] == self.name and s["id"] not in self.price:
                p = self._quote_for(v)
                self.price[s["id"]] = p
                acts.append(quote(s["id"], p))
        return acts

    def _demand(self, v, sid, price, avg):
        res = 3 * avg
        frac = max(0.0, 1 - price / res)
        zs = v.get("zone-stats")
        if not zs:
            return None
        tot = 0.0
        for z in zs["zones"]:
            st = z["stores"]
            mine = [x for x in st if x["storeId"] == sid]
            if not mine:
                continue
            owned = [x for x in st if x["ownerTeam"]]
            rs = sum(x["rating"] for x in owned) or 1
            tot += z["population"] * mine[0]["rating"] / rs * 1.5 * frac
        return tot

    def on_tick(self, v):
        if v["phase"] != "PLAYING":
            return
        t = v["tick"]
        stores = v["market"]["stores"]
        if not stores:
            return
        avg = self._avg_cost(v)
        dur = max(2, self.ticks // 10)
        left = self.ticks - t
        live = [c for c in v["contracts"]["contracts"] if c["status"] in ("QUEUED", "ACTIVE")]
        sup = sorted(v["suppliers"], key=lambda p: p["pricePerUnit"])
        bal = v["me"]["balance"]
        used = {p["id"]: p["usedCapacity"] for p in sup}
        for s in stores:
            sid = s["storeId"]
            if sid not in self.price:
                p = self._quote_for(v)
                self.price[sid] = p
                yield quote(sid, p)
            # adapt the price a little to shelf fill
            inv = sum(i["quantity"] for i in s["inventory"])
            cap = s["shelfCapacity"]
            if t - self.last_price_tick.get(sid, -9) >= 8 and t > 6:
                p = self.price[sid]
                if inv > cap * .8:
                    p = max(int(avg * 1.05), int(p * .93))
                elif inv < cap * .1 and t > 12:
                    p = min(int(avg * 2.2), int(p * 1.05) + 1)
                self.last_price_tick[sid] = t
                if p != self.price[sid]:
                    self.price[sid] = p
                    yield quote(sid, p)
            if left <= 3:
                continue
            mine = [c for c in live if c["storeId"] == sid]
            # contracts that have not yet ended before the next two ticks
            running = sum(c["quantityPerTick"] for c in mine if c["endTick"] > t + 1)
            dem = self._demand(v, sid, self.price[sid], avg)
            if dem is None:
                dem = cap / 4.0
            want = min(cap * .8, dem * 1.1)
            need = int(want - running)
            if inv > cap * .5:
                continue
            if need < 1:
                continue
            for p in sup:
                free = p["capacityPerTick"] - used[p["id"]]
                if free < 1:
                    continue
                q = min(need, free)
                d = min(dur, max(1, left - 2))
                cost = q * p["pricePerUnit"] * d
                if cost > bal * .5:
                    q = int(bal * .5 / (p["pricePerUnit"] * d))
                if q < 1:
                    break
                status = yield order(sid, p["id"], q, d, p["pricePerUnit"])
                if status == 200:
                    used[p["id"]] += q
                    bal -= q * p["pricePerUnit"] * d
                    need -= q
                if need < 1:
                    break
