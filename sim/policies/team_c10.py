"""Team c10: value-ranked late bidding, demand-model pricing, rolling supply contracts."""
import re

from .common import order, quote

DEMAND_PER_CUSTOMER = 1.5
ELASTICITY_K = 3.0
FRACTION = 0.1


class Policy:
    timers = (4000, 3000, 2000, 1300, 800, 350)
    shield_at_award = True
    tick_zero = True

    # tunables
    reserve = 10000          # cash kept back from the auction for the first stock
    first_cap = 46000        # most we pay for the first outpost (top quality)
    undercut = 3             # credits below the profit-maximising price, for rating
    buffer = 0.06            # extra supply above predicted demand

    def __init__(self, ticks=None):
        self.announced = ticks is not None
        self.T = int(ticks) if ticks else 500
        self.dur_cap = max(1, min(self.T, int(self.T * FRACTION)))

    # ------------------------------------------------------------------ setup
    def reset(self, v):
        self.name = v["me"]["teamName"]
        self.start_balance = v["auctionSettings"].get("startingBalance") or 100000
        self.min_bid = max(1, v["auctionSettings"].get("minBid") or 1)
        self.max_bid = v["auctionSettings"].get("maxBid") or 1000000
        self.cooldown = v["auctionSettings"].get("bidCooldownMs") or 500
        self.max_stores = v["auctionSettings"].get("maxStoresPerTeam") or 2
        self.suppliers = {p["id"]: p for p in v["suppliers"]}
        prices = [p["pricePerUnit"] for p in v["suppliers"]] or [20]
        self.c_min = min(prices)
        self.R = ELASTICITY_K * sum(prices) / len(prices)
        self.zone_pop = {z["name"]: z["population"] for z in v["zones"]}
        self.zone_id_name = {z["id"]: z["name"] for z in v["zones"]}
        self.store_by_name = {s["name"]: s for s in v["storeDetails"]}
        self.store_zones = {}       # store name -> list of zone names
        data = (v.get("map") or {}).get("data")
        if data:
            for s in data.get("stores") or ():
                self.store_zones[s["name"]] = list(s.get("zones") or ())
        self.zone_count = {}
        for zs in self.store_zones.values():
            for z in zs:
                self.zone_count[z] = self.zone_count.get(z, 0) + 1
        nz = max(1, len(self.zone_pop))
        self.default_n = max(1.0, 1.25 * len(v["stores"]) / nz)
        self.last_bid_ms = -10 ** 12
        self.seen_lots = set()
        self.my_bids = {}
        # trading state
        self.known = {}             # contract id -> dict(store, q, start, end)
        self.prev_inv = {}
        self.pred = {}              # store id -> (price, predicted willing) for the next tick
        self.alpha = {}
        self.price_set = {}
        self.queued_age = {}
        self.premium = 0
        self.probe_done = self.announced

    # -------------------------------------------------------------- valuation
    def value(self, name, zone_names=None):
        zs = self.store_zones.get(name) or list(zone_names or ())
        total = 0.0
        for z in zs:
            n = self.zone_count.get(z) or self.default_n
            total += self.zone_pop.get(z, 0) / n
        return total

    # ---------------------------------------------------------------- auction
    def _owned(self, v):
        return sum(1 for s in v["stores"] if s["owner"] == self.name)

    def on_auction(self, v):
        a = v["auction"]
        if not a or a["currentLeader"] == self.name:
            return None
        now = v["nowMs"]
        left = a["endsAtEpochMs"] - now
        if left > 4200 or left <= 0:
            return None
        if now - self.last_bid_ms < self.cooldown:
            return None
        won = self._owned(v)
        need = self.max_stores - won
        if need <= 0:
            return None
        balance = v["me"]["balance"]
        spendable = balance - self.reserve
        if spendable <= self.min_bid:
            return None
        name = a["storeName"]
        self.seen_lots.add(name)
        val = self.value(name, a.get("zoneNames"))
        remaining = [self.value(s["name"]) for s in v["stores"]
                     if s["owner"] is None and (s["name"] not in self.seen_lots or s["name"] == name)]
        remaining.sort(reverse=True)
        L = max(1, len(remaining))
        better = sum(1 for x in remaining if x > val + 1e-9)
        top = remaining[0] if remaining and remaining[0] > 0 else max(val, 1.0)
        quality = val / top
        # how picky we can afford to be: lots left per outpost still needed
        slack = L / (need * 2.5)
        good = better < max(1.0, L / 8.0) or slack < 1.5
        mult = 0.55 + 0.45 * quality
        if good:
            mult = max(mult, 1.0)
        # patience: teams that fill up early leave later lots cheaper
        timing = max(0.45, min(1.0, 1.6 / slack))
        if good:
            timing = max(timing, 0.65)
        mult *= timing
        if slack < 1.0:
            mult = 1.0
        if need >= 2:
            cap = min(self.first_cap * self.start_balance / 100000.0 * mult, spendable * 0.6)
        else:
            cap = spendable * (0.3 + 0.7 * mult)
        cap = int(min(cap, self.max_bid, balance))
        high = a["currentHighBid"] or 0
        if cap <= high:
            return None
        inc = max(50, int(high * 0.06))
        if high == 0:
            bid = max(self.min_bid, min(cap, 500))
        else:
            bid = high + inc
        if left <= 450:
            bid = max(bid, int(cap * 0.8))
        elif left <= 900:
            bid = max(bid, min(int(high * 1.25), int(cap * 0.6)))
        bid = int(min(cap, max(bid, high + 1, self.min_bid)))
        self.last_bid_ms = now
        return bid

    def on_bid_result(self, rid, amount, status):
        pass

    def on_award(self, v):
        acts = []
        for s in v["stores"]:
            if s["owner"] == self.name and s["id"] not in self.price_set:
                p = int(self.R) + 1      # no willing demand until stock arrives
                self.price_set[s["id"]] = p
                acts.append(quote(s["id"], p))
        return acts

    # ---------------------------------------------------------------- trading
    def max_premium(self, p):
        # never pay more than a third of the listed-price margin for priority
        return max(0, int(((self.R + self.c_min) / 2.0 - p["pricePerUnit"]) / 3.0))

    def on_response(self, action, status, body):
        if action.get("type") == "contract" and status == 400 and body:
            m = re.search(r"limit of (\d+)", str(body))
            if m:
                cap = int(m.group(1))
                self.dur_cap = max(1, cap)
                if not self.announced:
                    self.T = int(round(cap / FRACTION))

    def _zone_view(self, v):
        """zone name -> (population, [(store id, rating, owned_by_anyone)])"""
        out = {}
        zst = v.get("zone-stats")
        if zst:
            for z in zst["zones"]:
                out[z["zoneName"]] = (z["population"],
                                      [(s["storeId"], s["rating"], s["ownerTeam"] is not None) for s in z["stores"]])
            return out
        ratings = {s["name"]: (s["id"], s["rating"], s["owner"] is not None) for s in v["stores"]}
        for sname, zs in self.store_zones.items():
            if sname in ratings:
                for z in zs:
                    out.setdefault(z, (self.zone_pop.get(z, 0), []))[1].append(ratings[sname])
        return out

    def _max_demand(self, zview, sid, rating):
        """list of (zone, max demand, competitors) for one of my stores"""
        res = []
        for zname, (pop, stores) in zview.items():
            ids = [x[0] for x in stores]
            if sid not in ids:
                continue
            total = sum(r for (_i, r, own) in stores if own)
            if total <= 0:
                continue
            cust = int(pop * rating / total + 0.5)
            comp = sum(1 for (i, _r, own) in stores if own and i != sid)
            res.append((zname, int(cust * DEMAND_PER_CUSTOMER + 0.5), comp))
        return res

    def _willing(self, md, p, alpha):
        f = max(0.0, 1.0 - p / self.R)
        return alpha * sum(int(m * f + 0.5) for (_z, m, _c) in md)

    def on_tick(self, v):
        if v["phase"] != "PLAYING":
            return
        t = v["tick"]
        balance = v["me"]["balance"]
        stores = v["market"]["stores"]
        if not stores:
            return
        acts = []
        if not self.probe_done and t == 0:
            self.probe_done = True
            cheapest = min(self.suppliers.values(), key=lambda p: p["pricePerUnit"])
            acts.append(order(stores[0]["storeId"], cheapest["id"], 1, 100000, cheapest["pricePerUnit"]))
        # contract book
        live = [c for c in v["contracts"]["contracts"] if c["status"] in ("QUEUED", "ACTIVE")]
        for c in live:
            self.known[c["contractId"]] = dict(store=c["storeId"], q=c["quantityPerTick"], start=c["startTick"],
                                               end=c["endTick"], sup=c["supplierId"], status=c["status"])
        live_ids = {c["contractId"] for c in live}
        for cid in list(self.known):
            if cid not in live_ids and self.known[cid]["end"] < t:
                del self.known[cid]
        for c in live:
            cid = c["contractId"]
            if c["status"] == "QUEUED":
                seen = self.queued_age.setdefault(cid, t)
                if t - seen >= 2:
                    acts.append(dict(type="cancel", contractId=cid))
                    self.known.pop(cid, None)
                    self.queued_age.pop(cid, None)
                    self.premium += 1
            else:
                self.queued_age.pop(cid, None)
        if self.premium > 0 and not any(c["status"] == "QUEUED" for c in live):
            self.premium -= 1
        pending = len(stores)
        zview = self._zone_view(v)
        sup = {p["id"]: p for p in v["suppliers"]}
        ticks_left = self.T - t
        for s in stores:
            sid = s["storeId"]
            inv = s["usedShelfSpace"]
            shelf = s["shelfCapacity"]
            rating = s["rating"]
            alpha = self.alpha.get(sid, 1.0)
            # deliveries that arrived at tick t, to estimate sales
            delivered = 0
            for c in self.known.values():
                if c["store"] == sid and c["start"] is not None and c["start"] + 1 <= t <= c["end"]:
                    delivered += c["q"]
            prev = self.prev_inv.get(sid)
            if prev is not None and t >= 1:
                arrived = min(delivered, shelf - prev)
                sold = prev + arrived - inv
                pr = self.pred.get(sid)
                if pr and inv > 0 and pr[1] >= 8:
                    ratio = max(0.3, min(2.0, sold / pr[1]))
                    self.alpha[sid] = alpha = 0.8 * alpha + 0.2 * ratio * alpha
            self.prev_inv[sid] = inv
            md = self._max_demand(zview, sid, rating)
            competitors = any(c for (_z, _m, c) in md)
            # stock that will be on the shelf at the next shopping step
            nxt = t + 1
            incoming = sum(c["q"] for c in self.known.values()
                           if c["store"] == sid and c["start"] is not None and c["start"] + 1 <= nxt <= c["end"])
            stock = min(shelf, inv + incoming)
            # cheapest replacement cost right now
            avail = [p for p in sup.values() if p["capacityPerTick"] - p["usedCapacity"] > 0]
            c_rep = min((p["pricePerUnit"] for p in avail), default=self.c_min)
            leftover_value = self.c_min if ticks_left <= 2 else c_rep
            # price: maximise revenue now plus value of the units we keep
            best_p, best_obj = int(self.R) + 1, leftover_value * stock
            lo = max(1, int(self.c_min * 0.8))
            for p in range(lo, int(self.R) + 1):
                w = self._willing(md, p, alpha)
                sold = min(w, stock)
                obj = p * sold + leftover_value * (stock - sold)
                if obj > best_obj + 1e-9:
                    best_p, best_obj = p, obj
            p_mono = int((self.R + c_rep) / 2.0 + 0.5)
            price = best_p
            if stock > 0 and competitors and price <= p_mono + 1 and ticks_left > 15:
                price = max(lo, price - self.undercut)
            if stock == 0:
                price = int(self.R) + 1
            if self.price_set.get(sid) != price:
                acts.append(quote(sid, price))
                self.price_set[sid] = price
            self.pred[sid] = (price, self._willing(md, price, alpha) if stock > 0 else 0)
            # supply: cover tick t+2 at the predicted demand of the target price
            target_p = max(lo, p_mono - (self.undercut if competitors else 0))
            rate = self._willing(md, target_p, alpha)
            rate = rate * (1 + self.buffer) + 2
            first = t + 2
            if first > self.T:
                continue
            covered = 0
            for c in self.known.values():
                if c["store"] != sid:
                    continue
                st = c["start"] if c["start"] is not None else t + 1
                if st + 1 <= first <= c["end"]:
                    covered += c["q"]
            surplus = max(0, inv - rate * 1.5) / 4.0
            need = int(rate - covered - surplus)
            need = min(need, shelf - inv)
            if need < max(3, int(rate * 0.05)):
                continue
            # supplier: cheapest that still has clear room (rivals queue there too)
            free = lambda x: x["capacityPerTick"] - x["usedCapacity"]
            cands = [x for x in sup.values() if free(x) >= need * 2] or \
                    [x for x in sup.values() if free(x) >= need]
            if cands:
                p = min(cands, key=lambda x: x["pricePerUnit"] + (0 if free(x) >= need * 4 else 0.5))
                tight = free(p) < need * 4
            else:
                p = max(sup.values(), key=free)
                need = max(1, min(need, free(p))) if free(p) > 0 else min(need, p["capacityPerTick"])
                tight = True
            offer = p["pricePerUnit"] + (min(self.premium, self.max_premium(p)) if tight else 0)
            dur = min(self.dur_cap, self.T - t)
            budget = balance * 0.9 / max(1, pending)
            pending -= 1
            min_dur = min(5, dur)
            if need * offer * dur > budget:
                dur = max(min_dur, int(budget // max(1, need * offer)))
            if need * offer * dur > budget:
                need = int(budget // max(1, offer * dur))
            if dur < 2 or need < 3:
                continue
            acts.append(order(sid, p["id"], need, dur, offer))
            balance -= need * offer * dur
        return acts
