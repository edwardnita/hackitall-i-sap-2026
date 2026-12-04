"""Team c06: value outposts by the population they serve, price at about half the reservation price,
keep each outpost supplied with overlapping contracts sized to the demand it can expect."""
from math import ceil

from .common import order, quote


class Policy:
    timers = (2800, 900)
    tick_zero = True
    shield_at_award = True

    def __init__(self, ticks=500):
        self.T = ticks
        self.dur_cap = max(1, ticks // 10)
        self.price_frac = .47
        self.bid_frac = (.08, .27)
        self.last_price = {}
        self.cooldown_until = 0
        self.bump = {}
        self.seen = set()

    # ---- helpers -------------------------------------------------------------------------
    def reset(self, v):
        self.name = v["me"]["teamName"]

    @staticmethod
    def _reservation(v):
        sup = v["suppliers"]
        if not sup:
            return 60
        return 3 * sum(s["pricePerUnit"] for s in sup) / len(sup)

    def _map_counts(self, v):
        """zone name -> number of outposts serving it, and outpost name -> served zone names."""
        data = (v.get("map") or {}).get("data")
        if not data:
            return None, None
        by_store, counts = {}, {}
        for s in data.get("stores", ()):
            zs = list(s.get("zones") or ())
            by_store[s["name"]] = zs
            for z in zs:
                counts[z] = counts.get(z, 0) + 1
        return counts, by_store

    def _share(self, v, zone_names, counts):
        pops = {z["name"]: z["population"] for z in v["zones"]}
        total = 0.
        for z in zone_names:
            total += pops.get(z, 0) / max(1, (counts or {}).get(z, 2))
        return total

    def _members(self, v):
        """zone id -> list of (store id, rating) for owned outposts."""
        zs = v.get("zone-stats")
        out = {}
        if zs and zs.get("zones"):
            for z in zs["zones"]:
                out[z["zoneId"]] = [(s["storeId"], s["rating"]) for s in z["stores"] if s.get("ownerTeam")]
            return out
        counts, by_store = self._map_counts(v)
        if not by_store:
            return out
        zid = {z["name"]: z["id"] for z in v["zones"]}
        for s in v["stores"]:
            if s["owner"] is None:
                continue
            for zn in by_store.get(s["name"], ()):
                if zn in zid:
                    out.setdefault(zid[zn], []).append((s["id"], s["rating"]))
        return out

    def _max_demand(self, v):
        """store id -> units per tick wanted at price 0 (all zones, my share by rating)."""
        pops = {z["id"]: z["population"] for z in v["zones"]}
        res = {}
        for zid, lst in self._members(v).items():
            tot = sum(r for _, r in lst) or 1
            for sid, r in lst:
                res[sid] = res.get(sid, 0) + 1.5 * pops.get(zid, 0) * r / tot
        return res

    # ---- auction -------------------------------------------------------------------------
    def on_auction(self, v):
        a = v["auction"]
        if a is None or a["currentLeader"] == self.name:
            return None
        remaining = a["endsAtEpochMs"] - v["nowMs"]
        if remaining > 3200 or v["nowMs"] < self.cooldown_until:
            return None
        bal = v["me"]["balance"]
        counts, by_store = self._map_counts(v)
        share = self._share(v, a["zoneNames"], counts)
        best = 0.
        if by_store:
            best = max((self._share(v, zs, counts) for zs in by_store.values()), default=0.)
        lo, span = self.bid_frac
        frac = lo + span * (min(1., share / best) if best > 0 else .6)
        owned = sum(1 for s in v["stores"] if s["owner"] == self.name)
        cap = int(bal * frac * (1.0 if owned == 0 else .8))
        high = a["currentHighBid"]
        late = remaining < 1500
        step = max(1, high // 20) if not late else max(1, high // 8)
        amt = min(cap, high + step)
        if amt <= high or amt < v["auctionSettings"]["minBid"]:
            return None
        if not late and high > cap * .6:
            return None
        self.cooldown_until = v["nowMs"] + 520
        return amt

    def on_award(self, v):
        res = self._reservation(v)
        acts = []
        for s in v["stores"]:
            if s["owner"] == self.name and s["id"] not in self.last_price:
                p = max(1, round(res * self.price_frac))
                self.last_price[s["id"]] = p
                acts.append(quote(s["id"], p))
        return acts

    # ---- trading -------------------------------------------------------------------------
    def on_response(self, action, status, body):
        if action.get("type") == "contract" and status == 400:
            self.dur_cap = max(1, int(action["durationTicks"] * .7))

    def on_tick(self, v):
        if v["phase"] != "PLAYING":
            return None
        t = v["tick"]
        stores = v["market"]["stores"]
        if not stores:
            return None
        acts_cancel = []
        res = self._reservation(v)
        maxd = self._max_demand(v)
        live = [c for c in v["contracts"]["contracts"] if c["status"] in ("QUEUED", "ACTIVE")]
        byid = {s["id"]: s for s in v["suppliers"]}
        kept = []
        for c in live:
            age = t - (c["endTick"] - c["durationTicks"])
            if c["status"] == "QUEUED" and age >= 2 and (sp := byid.get(c["supplierId"])) and (sp["id"], c["contractId"]) not in self.seen:
                self.seen.add((sp["id"], c["contractId"]))
                cap = max(1, int(res * self.price_frac * .9) - sp["pricePerUnit"])
                self.bump[sp["id"]] = min(self.bump.get(sp["id"], 0) + 1, cap)
            kept.append(c)
        live = kept
        sup = sorted(v["suppliers"], key=lambda s: s["pricePerUnit"])
        free = {s["id"]: s["capacityPerTick"] - s["usedCapacity"] for s in sup}
        cash = v["me"]["balance"]
        left = self.T - t
        acts = acts_cancel
        crowded = any(b > 3 for b in self.bump.values())
        for st in stores:
            sid = st["storeId"]
            md = maxd.get(sid)
            if md is None:
                md = max(10, st["shelfCapacity"] / 6)
            inv = sum(i["quantity"] for i in st.get("inventory", ()))
            target = ceil(md * (1 - self.price_frac * res / res) * 1.05)
            target = min(target, max(1, st["shelfCapacity"] // 2))
            if inv > 3 * target:
                target = 0
            soon = sum(c["quantityPerTick"] for c in live if c["storeId"] == sid and c["endTick"] >= t + 3)
            deficit = target - soon
            supply_now = max(soon, 1)
            # price: half the reservation price, higher when supply cannot cover the demand
            p = max(round(res * self.price_frac), round(res * (1 - min(1, supply_now / max(md, 1)))))
            p = max(1, min(p, round(res * .9)))
            if self.last_price.get(sid) != p and (sid not in self.last_price or abs(self.last_price[sid] - p) >= 2):
                self.last_price[sid] = p
                acts.append(quote(sid, p))
            if deficit < max(2, target * .15) or left < 4:
                continue
            dur = min(self.dur_cap, left - 1)
            for s in sup:
                if deficit <= 0 or dur < 2:
                    break
                q = min(deficit, free[s["id"]], s["capacityPerTick"], max(5, ceil(target / 4)))
                if q < 1:
                    continue
                offer = s["pricePerUnit"] + self.bump.get(s["id"], 0)
                budget = cash * .6 if t > 1 else cash * .45
                d = dur
                while d > 5 and q * offer * d > budget:
                    d -= 1
                if q * offer * d > cash * .9:
                    q = int(cash * .9 // (offer * d))
                if q < 1:
                    break
                acts.append(order(sid, s["id"], q, d, offer))
                cash -= q * offer * d
                free[s["id"]] -= q
                deficit -= q
        return acts
