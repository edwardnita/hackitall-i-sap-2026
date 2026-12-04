"""Team c09: value-based late bidding, demand-matched supply, rating-aware pricing."""
from .common import order, quote


class Policy:
    timers = (2600, 1600, 900, 350)
    tick_zero = True

    # tunables
    AUCTION_BUDGET = 62000      # total credits we accept to spend on outposts
    SNIPE_MS = 3000             # only bid in the last part of a lot
    VALUE_SHARE = 0.35          # share of expected round profit we pay at most
    SUPPLY_SLACK = 1.05         # order a bit more than expected willing demand
    LAYER = 12                  # normal contract length in ticks
    OPEN_SHARE = 0.3            # first bid as a share of our cap

    def __init__(self, ticks=500):
        self.T = max(10, int(ticks))

    # ------------------------------------------------------------------ setup
    def reset(self, v):
        self.name = v["me"]["teamName"]
        st = v.get("auctionSettings") or {}
        self.start_cash = st.get("startingBalance") or 100000
        self.max_stores = st.get("maxStoresPerTeam") or 2
        self.min_bid = st.get("minBid") or 1
        self.max_bid = st.get("maxBid") or 1000000
        sup = list(v["suppliers"])
        prices = [p["pricePerUnit"] for p in sup] or [20]
        self.avg_list = sum(prices) / len(prices)
        self.min_list = min(prices)
        self.R = 3.0 * self.avg_list
        self.total_supply = sum(p["capacityPerTick"] for p in sup) or 1
        self.maxdur = max(1, min(self.T, self.T // 10))
        self.pop = {z["name"]: z["population"] for z in v["zones"]}
        self.zone_id_pop = {z["id"]: z["population"] for z in v["zones"]}
        self.n_stores = len(v["stores"]) or 1
        # stores per zone from map data when available
        self.zone_count = {}
        data = (v.get("map") or {}).get("data")
        self._map_stores = None
        if data and data.get("stores"):
            self._map_stores = list(data["stores"])
            for s in data["stores"]:
                for zn in s.get("zones") or ():
                    self.zone_count[zn] = self.zone_count.get(zn, 0) + 1
            for z in data.get("zones") or ():
                self.pop.setdefault(z["name"], z["population"])
        self.seen = set()
        self.values = {}
        self.won = 0
        self.spent = 0
        self.lead_amount = {}
        self.last_bid_ms = -10 ** 9
        # trading state
        self.price = {}
        self.prev_rating = {}
        self.queued_since = {}
        self.cancelled = set()
        self.last_adjust = {}
        self.ceiling_probe = {}
        self._short = {}

    # --------------------------------------------------------------- auction
    def _customers(self, zone_names):
        c = 0.0
        default_n = max(1.0, self.n_stores * 1.4 / max(1, len(self.pop)))
        for zn in zone_names or ():
            pop = self.pop.get(zn, 0)
            n = self.zone_count.get(zn, default_n)
            c += pop / max(1.0, n)
        return c

    def _value(self, lot):
        cust = self._customers(lot.get("zoneNames"))
        price = 0.55 * self.R
        cost = self.min_list + 1
        willing = 1.5 * cust * (1 - price / self.R)
        supply_share = 2.0 * self.total_supply / max(1, self.n_stores)
        flow = min(willing, lot.get("shelfCapacity") or willing, supply_share)
        return max(0.0, flow * (price - cost) * self.T * 0.6)

    def on_auction(self, v):
        a = v["auction"]
        if not a:
            return None
        name = a["storeName"]
        self.seen.add(name)
        self.won = sum(1 for st in v["stores"] if st.get("owner") == self.name)
        self.spent = max(0, self.start_cash - v["me"]["balance"])
        if self.won >= self.max_stores:
            return None
        if a["currentLeader"] == self.name:
            return None
        left = a["endsAtEpochMs"] - v["nowMs"]
        if left > self.SNIPE_MS:
            return None
        if v["nowMs"] - self.last_bid_ms < 500:
            return None
        val = self.values.get(name)
        if val is None:
            val = self.values[name] = self._value(a)
        slots = self.max_stores - self.won
        budget_left = self.AUCTION_BUDGET - self.spent
        if budget_left <= 0:
            return None
        cap = min(val * self.VALUE_SHARE, budget_left - 4000 * (slots - 1), v["me"]["balance"] - 15000)
        lots_left = max(0, self.n_stores - len(self.seen))
        # be choosy while many lots remain: skip clearly weaker outposts
        if lots_left > 6 * slots:
            ref = self._ref_value()
            if ref and val < 0.6 * ref:
                cap = min(cap, val * 0.1)
        high = a["currentHighBid"] or 0
        # jump bid: open at a real share of the value, then raise in big steps
        bid = max(self.min_bid, high + 1, int(high * 1.4), int(cap * self.OPEN_SHARE))
        bid = min(bid, int(cap))
        if bid <= high:
            return None
        if bid > cap or bid > self.max_bid:
            return None
        self.last_bid_ms = v["nowMs"]
        return int(bid)

    def _ref_value(self):
        # typical value of an outpost on this map, from the map data when present
        if not hasattr(self, "_ref"):
            self._ref = None
            data = getattr(self, "_map_stores", None)
            if data:
                vals = sorted((self._value(dict(zoneNames=s.get("zones"), shelfCapacity=s.get("shelfCapacity")))
                               for s in data), reverse=True)
                self._ref = vals[min(len(vals) - 1, int(len(vals) * 0.3))]
        return self._ref

    def on_bid_result(self, rid, amount, status):
        pass

    # --------------------------------------------------------------- trading
    def on_tick(self, v):
        if v["phase"] != "PLAYING":
            return None
        t = v["tick"]
        me = v["me"]
        stores = v["market"]["stores"]
        if not stores:
            return None
        acts = []
        bal = me["balance"]
        suppliers = {p["id"]: p for p in v["suppliers"]}
        contracts = [c for c in v["contracts"]["contracts"] if c["status"] in ("QUEUED", "ACTIVE")]
        remaining = self.T - t

        # customers per my store from zone-stats
        zs = (v.get("zone-stats") or {}).get("zones") or []
        cust = {}
        multi = {}
        rival = {}
        for z in zs:
            owned = [s for s in z["stores"] if s.get("ownerTeam")]
            tot = sum(s["rating"] for s in owned)
            others = [s["rating"] for s in owned if s.get("ownerTeam") != self.name]
            for s in owned:
                if s.get("ownerTeam") == self.name and others:
                    w, acc = rival.get(s["storeId"], (0.0, 0.0))
                    rival[s["storeId"]] = (w + z["population"], acc + z["population"] * sum(others) / len(others))
                if s.get("ownerTeam") == self.name and tot > 0:
                    cust.setdefault(s["storeId"], []).append(z["population"] * s["rating"] / tot)
                    multi[s["storeId"]] = multi.get(s["storeId"], False) or len(owned) > 1

        free = {pid: p["capacityPerTick"] - p["usedCapacity"] for pid, p in suppliers.items()}
        cheapest = min(p["pricePerUnit"] for p in suppliers.values())
        supply_short = self._short
        for s in stores:
            sid = s["storeId"]
            rating = s["rating"]
            inv = sum(i["quantity"] for i in s.get("inventory") or ())
            shelf = s["shelfCapacity"]
            # ------------------------------------------------- price
            mine = [c for c in contracts if c["storeId"] == sid]
            live_q = sum(c["quantityPerTick"] for c in mine if c["status"] == "ACTIVE")
            unit_cost = (sum(c["quantityPerTick"] * c["offeredPrice"] for c in mine) /
                         max(1, sum(c["quantityPerTick"] for c in mine))) if mine else cheapest
            mono = int((self.R + unit_cost + 1) / 2)
            maxd = 1.5 * sum(cust.get(sid) or [0])
            p = self.price.get(sid)
            stocked_out = inv == 0 and self.price.get(sid) is not None and t > 3
            if p is None:
                p = int(0.5 * self.R) if multi.get(sid, True) else mono
            else:
                prev = self.prev_rating.get(sid, rating)
                d = rating - prev
                if remaining <= 2:
                    p = mono
                elif stocked_out and supply_short.get(sid):
                    p += 1
                elif sid in rival:
                    w, acc = rival[sid]
                    rel = rating - acc / w
                    if d < -0.015 and not stocked_out:
                        p -= 2
                    elif rel < -0.25 and d < 0 and not stocked_out:
                        p -= 1
                    elif (rel > 0.1 or d > 0.004) and t % 2 == 0:
                        p += 1
                elif d < -0.004 and not stocked_out:
                    p -= 2 if d < -0.015 else 1
                elif d > 0.006 or t % 3 == 0:
                    p += 1
            floor_p = int(unit_cost) + 2
            # when supply is the limit, price so that willing demand matches what arrives
            if maxd > 0 and supply_short.get(sid) and live_q > 0:
                p_supply = int(self.R * (1 - live_q / maxd)) if live_q < maxd else 0
                p = max(p, p_supply)
            p = max(floor_p, min(p, mono, int(self.R) - 1))
            if p != self.price.get(sid):
                acts.append(quote(sid, int(p)))
                self.price[sid] = p
            self.prev_rating[sid] = rating
            # ------------------------------------------------- supply
            c_list = cust.get(sid)
            if c_list is None:
                customers = None
            else:
                customers = sum(c_list)
            if customers is None:
                want = shelf * 0.3
            else:
                want = 1.5 * customers * max(0.0, 1 - p / self.R) * self.SUPPLY_SLACK
            want = min(want, shelf)
            want -= max(0, inv - 0.1 * want) * 0.5
            # cancel contracts stuck in the queue for long (refund 80% beats expiring unpaid)
            for c in mine:
                if c["status"] == "QUEUED":
                    first = self.queued_since.setdefault(c["contractId"], t)
                    if t - first >= 4 and c["contractId"] not in self.cancelled and c["endTick"] - t > 2:
                        acts.append(dict(type="cancel", contractId=c["contractId"]))
                        self.cancelled.add(c["contractId"])
            covered = sum(c["quantityPerTick"] for c in mine
                          if c["contractId"] not in self.cancelled and c["endTick"] >= t + 2)
            if any(c["status"] == "QUEUED" and c["contractId"] not in self.cancelled for c in mine):
                continue
            gap = int(want - covered)
            if remaining < 2 or gap < max(2, 0.08 * want):
                self._short[sid] = False
                continue
            dur = min(self.maxdur, self.LAYER, remaining)
            if remaining - dur < 3:
                dur = min(self.maxdur, remaining)
            if dur < 2:
                continue
            for pid in sorted(free, key=lambda k: (suppliers[k]["pricePerUnit"], -free[k])):
                if gap <= 0:
                    break
                f = free[pid]
                if f <= 0:
                    continue
                q = min(gap, f, suppliers[pid]["capacityPerTick"])
                if q < max(2, 0.05 * want):
                    continue
                offer = suppliers[pid]["pricePerUnit"] + (2 if f < 3 * q else 0)
                if offer + 2 > self.price.get(sid, 0):
                    continue
                cost = q * offer * dur
                if cost > bal - 500:
                    q = int((bal - 500) / (offer * dur))
                    if q < 1:
                        break
                    cost = q * offer * dur
                acts.append(order(sid, pid, int(q), int(dur), int(offer)))
                bal -= cost
                free[pid] -= q
                gap -= q
            if gap > max(2, 0.3 * want) and covered < 0.5 * want and bal > 3000:
                # every supplier is full: queue one contract with a higher offer
                pid = max(suppliers, key=lambda k: suppliers[k]["capacityPerTick"] - 3 * suppliers[k]["pricePerUnit"])
                sp = suppliers[pid]
                offer = sp["pricePerUnit"] + 3
                q = int(min(gap, sp["capacityPerTick"] * 0.25, (bal - 1000) / (offer * dur)))
                if q >= 2 and offer + 2 <= self.price.get(sid, 0) + 6:
                    acts.append(order(sid, pid, q, int(dur), int(offer)))
                    bal -= q * offer * dur
            self._short[sid] = gap > max(2, 0.1 * want)
        return acts
