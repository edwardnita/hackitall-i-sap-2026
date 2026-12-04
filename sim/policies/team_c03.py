"""Team c03 (iterator). Snipe outposts late, size supply to willing demand, tune the price on rating."""
import math

from .common import order, quote

RESERVE_SHARE = 0.4      # cash kept back for supply contracts
SNIPE_MS = (1800, 1000, 400)


class Policy:
    timers = SNIPE_MS

    def __init__(self, ticks=500):
        self.ticks = max(10, int(ticks))
        self.max_dur = max(1, self.ticks // 10)

    def reset(self, v):
        self.me = v["me"]["teamName"]
        settings = v["auctionSettings"]
        self.start = settings["startingBalance"]
        self.min_bid, self.max_bid = settings["minBid"], settings["maxBid"]
        self.reserve = int(RESERVE_SHARE * self.start)
        prices = [p["pricePerUnit"] for p in v["suppliers"]] or [20]
        self.avg = sum(prices) / len(prices)
        self.cheap = min(prices)
        self.ref = 3 * self.avg              # reservation price, default demandElasticityK = 3
        self.pop = {z["name"]: z["population"] for z in v["zones"]}
        self.zone_count = {}
        data = (v.get("map") or {}).get("data") or {}
        for st in data.get("stores", []):
            for z in st.get("zones", []):
                self.zone_count[z] = self.zone_count.get(z, 0) + 1
        self.price = {}
        self.hist = {}

    # auction

    def _lot_value(self, v, a):
        demand = 0.0
        for z in a.get("zoneNames") or []:
            n = self.zone_count.get(z) or 3
            demand += self.pop.get(z, 0) * 1.5 / n * 0.6
        units = min(demand, a.get("shelfCapacity") or 0)
        return units * 0.4 * self.avg * 0.7 * self.ticks

    def on_auction(self, v):
        a = v.get("auction")
        if not a or a["currentLeader"] == self.me:
            return None
        if a["endsAtEpochMs"] - v["nowMs"] > 2100:      # bid late, pay only one step above the leader
            return None
        owned = sum(1 for s in v["stores"] if s["owner"] == self.me)
        if owned >= 2:
            return None
        cap = min(0.5 * self._lot_value(v, a), v["me"]["balance"] - self.reserve, self.max_bid)
        bid = max(self.min_bid, a["currentHighBid"] + 1)
        if bid > cap:
            return None
        return int(bid)

    # trading

    def _set_price(self, sid, rating, tick, acts):
        if sid not in self.price:
            self.price[sid] = max(self.cheap + 1, round(1.0 * self.cheap))
            self.hist[sid] = (tick, rating)
            acts.append(quote(sid, self.price[sid]))
            return self.price[sid]
        p = self.price[sid]
        t0, r0 = self.hist[sid]
        if tick - t0 >= 10:
            step = max(1, p // 20)
            if rating > r0 + 1e-3:
                p += step
            elif rating < r0 - 1e-3:
                p -= step
            p = min(max(p, self.cheap + 1), round(0.5 * self.ref))
            if p != self.price[sid]:
                self.price[sid] = p
                acts.append(quote(sid, p))
            self.hist[sid] = (tick, rating)
        return self.price[sid]

    def _willing(self, served, price):
        if price >= self.ref:
            return 0.0
        total = 0.0
        for pop, rating, owned in served:
            if owned <= 0:
                continue
            maxd = round(pop * rating / owned * 1.5)
            total += maxd * (1 - price / self.ref)
        return total

    def on_tick(self, v):
        if v["phase"] != "PLAYING" or not v.get("tick"):
            return None
        tick = v["tick"]
        remaining = self.ticks - tick
        mine = (v.get("market") or {}).get("stores") or []
        if not mine or remaining < 2:
            return None
        zones = (v.get("zone-stats") or {}).get("zones", [])
        owned_total = {}
        for z in zones:
            owned_total[z["zoneName"]] = sum(s["rating"] for s in z["stores"] if s["ownerTeam"] is not None)
        served = {}
        for z in zones:
            for s in z["stores"]:
                if s["ownerTeam"] is None:
                    continue
                served.setdefault(s["storeId"], []).append(
                    (z["population"], s["rating"], owned_total[z["zoneName"]]))

        suppliers = v["suppliers"]
        free = {p["id"]: p["capacityPerTick"] - p["usedCapacity"] for p in suppliers}
        by_price = sorted(suppliers, key=lambda p: (p["pricePerUnit"], p["id"]))
        live = [c for c in v["contracts"]["contracts"] if c["status"] in ("QUEUED", "ACTIVE")]
        balance = v["me"]["balance"]
        duration = min(self.max_dur, remaining)
        acts = []

        for st in mine:
            sid = st["storeId"]
            price = self._set_price(sid, st["rating"], tick, acts)
            want = min(st["shelfCapacity"], max(1, math.ceil(self._willing(served.get(sid, []), price) * 1.05)))
            covered = 0
            for c in live:
                if c["storeId"] != sid:
                    continue
                end = c.get("endTick")
                if end is None or end - tick > 1:
                    covered += c["quantityPerTick"]
            need = want - covered
            for p in by_price:
                if need < 1 or duration < 1:
                    break
                offer = p["pricePerUnit"]
                if offer >= price:
                    break
                pid = p["id"]
                q = min(need, free[pid], balance // (offer * duration))
                if q < 1:
                    continue
                acts.append(order(sid, pid, int(q), int(duration), int(offer)))
                free[pid] -= q
                balance -= q * offer * duration
                need -= q
        return acts

    def on_response(self, action, status, body):
        if action.get("type") == "contract" and status == 400 and "duration" in str(body).lower():
            self.max_dur = max(1, self.max_dur // 2)
