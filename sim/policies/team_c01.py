"""Team c01, one-shot strategy.

Bids for outposts up to a ceiling that scales with the outpost's share of local demand, signs drill
contracts with free capacity at the listed price, sells at 1.35 times the average listed price and
renews contracts only for the rest of the round.
"""
import math
from statistics import median

from .common import order, quote, rounded


class Policy:
    timers = (8000, 5000, 2500)

    def __init__(self, ticks=500):
        self.ticks = int(ticks) if isinstance(ticks, int) and ticks > 0 else 500
        self.max_dur = max(1, self.ticks // 10)

    def reset(self, v):
        me = v["me"]
        self.name = me["teamName"]
        s = v.get("auctionSettings") or {}
        self.start = s.get("startingBalance") or 100000
        self.min_bid = s.get("minBid") or 1
        self.max_bid = s.get("maxBid") or 1000000
        self.max_stores = s.get("maxStoresPerTeam") or 2
        self.suppliers = list(v["suppliers"])
        self.by_id = {p["id"]: p for p in self.suppliers}
        prices = [p["pricePerUnit"] for p in self.suppliers if p.get("pricePerUnit")]
        avg = sum(prices) / len(prices) if prices else 20
        self.sell = max(1, rounded(avg * 1.35))
        self.last_try = -10 ** 9
        self.qty = {}
        self._values(v)

    def _values(self, v):
        """Relative value of each outpost: shelf size times the population it serves (if the map says)."""
        self.shelf = {d["id"]: d.get("shelfCapacity") or 0 for d in v["storeDetails"]}
        data = (v.get("map") or {}).get("data")
        share = {}
        if data:
            pop = {z["name"]: z.get("population", 0) for z in data.get("zones", [])}
            members = {}
            for st in data.get("stores", []):
                for z in st.get("zones", []):
                    members.setdefault(z, set()).add(st["name"])
            for st in data.get("stores", []):
                share[st["name"]] = sum(pop.get(z, 0) / (len(members.get(z, ())) or 1)
                                        for z in st.get("zones", []))
        score = {st["name"]: (self.shelf.get(st["id"], 0) or 1) * (share.get(st["name"]) or 1.0)
                 for st in v["stores"]}
        mid = median(score.values()) if score else 0
        self.rel = {name: min(2.0, max(0.4, sc / mid)) if mid > 0 else 1.0 for name, sc in score.items()}

    def _owned(self, v):
        return sum(1 for st in v["stores"] if st.get("owner") == self.name)

    def on_auction(self, v):
        a = v.get("auction")
        if not a or a.get("currentLeader") == self.name:
            return None
        now = v["nowMs"]
        if now - self.last_try < 600:
            return None
        owned = self._owned(v)
        if owned >= self.max_stores:
            return None
        rel = self.rel.get(a.get("storeName"), 1.0)
        if owned and rel < 0.7:
            return None
        balance = v["me"]["balance"]
        reserve = self.start * (0.45 if owned == 0 else 0.55)
        ceiling = min(self.start * 0.12 * rel, balance - reserve, self.max_bid)
        bid = max(self.min_bid, int(a.get("currentHighBid") or 0) + 1)
        if bid > ceiling or bid > balance:
            return None
        self.last_try = now
        return int(bid)

    shield_at_award = True

    def on_award(self, v):
        return self._price_actions(v) or None

    def _price_actions(self, v):
        return [quote(st["id"], self.sell) for st in v["stores"]
                if st.get("owner") == self.name and not st.get("pricing")]

    def on_tick(self, v):
        if v.get("phase") != "PLAYING":
            return None
        tick = v["tick"]
        acts = self._price_actions(v)
        remaining = self.ticks - tick
        if remaining < 2:
            return acts or None
        market = (v.get("market") or {}).get("stores", [])
        stock = {m["storeId"]: sum(i.get("quantity", 0) for i in m.get("inventory", [])) for m in market}
        live = [c for c in (v.get("contracts") or {}).get("contracts", [])
                if c["status"] in ("QUEUED", "ACTIVE")]
        releasing = {}
        for c in live:
            if c["endTick"] <= tick + 1:
                releasing[c["supplierId"]] = releasing.get(c["supplierId"], 0) + c["quantityPerTick"]
        budget = 0.2 * v["me"]["balance"]
        dur = min(self.max_dur, remaining)
        for st in v["stores"]:
            sid = st["id"]
            if st.get("owner") != self.name:
                continue
            if any(c["storeId"] == sid and c["endTick"] > tick + 1 for c in live):
                continue
            shelf = self.shelf.get(sid, 0) or 1
            base = self.qty.get(sid) or max(2, shelf // 5)
            level = stock.get(sid, 0)
            if self.qty.get(sid) and level < 0.1 * shelf:
                base *= 1.2
            elif self.qty.get(sid) and level > 0.8 * shelf:
                base *= 0.8
            base = int(min(shelf, max(1, round(base))))
            self.qty[sid] = base
            choice = None
            for p in sorted(self.suppliers, key=lambda p: (p["pricePerUnit"], -p["capacityPerTick"])):
                offer = int(math.ceil(p["pricePerUnit"]))
                if offer >= self.sell * 0.9:
                    continue
                free = p["capacityPerTick"] - p["usedCapacity"] + releasing.get(p["id"], 0)
                qty = min(base, free, int(budget // (offer * dur)) if dur else 0)
                if qty >= 1:
                    choice = (p["id"], qty, offer)
                    break
            if choice is None:
                continue
            pid, qty, offer = choice
            budget -= qty * offer * dur
            acts.append(order(sid, pid, qty, dur, offer))
        return acts or None

    def on_response(self, action, status, body):
        if action.get("type") == "contract" and status == 400 and "duration" in str(body).lower():
            self.max_dur = max(1, self.max_dur // 2)
