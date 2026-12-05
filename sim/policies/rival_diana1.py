"""Replica of the "Diana 1" seat from practice game 15 (winner, 2.54M), rebuilt from the organisers' recording.

It is also the shared base (`Tracker`) for the other replicas of the same selling style: Diana 2, Wildcard 1,
Wildcard 2, Moto 1 and Moto 2 only change the auction rule and a few trading parameters.

What the recording shows for this style, and what the replica does:

Selling. The price is the one at which demand equals what is on the shelf, never below a floor. With nothing to
sell the price sits above the reservation price (205), so demand is zero and the rating is not punished. The floor
is about 30 for the first 30% of the game (rating climbs from 3.0 to about 4.1 on price and fill), then rises by
one about every 22 ticks, and jumps to 44, the one-store profit optimum (reservation + cheapest supply) / 2, once
the rating is at the cap. Sold equals demand on almost every tick.

Supply. Contracts add up to the demand at the floor price plus a shelf buffer of under half a tick of sales. Early,
with little cash left after the auction, they are short (3 to 8 ticks); once cash allows they run the full 50.
A new contract is signed when the running total falls short (a contract signed at tick t delivers from t+2, so the
replacement is signed one tick before the old one ends); the one closest to its end is cancelled on excess. A
contract that is still queued a tick after signing is cancelled, and the next offers carry a tip of 2 for a while.

Auction. Diana 1 waits for the last 40% of the lots and places one bid about 0.23 s before close on lots of at
least 160 expected customers: 182 per customer on two-zone lots, 228 on single-zone ones, at most 72% of its cash.

Supply detail: suppliers are read fresh each tick; a list-20 supplier is used only while 12% of its capacity stays
free after the order, else the list-23 one with most room (the recording shows half the volume on a list-23
supplier and almost no queued orders). Every running contract is cancelled one tick before it ends.

Guessed, not measured: the exact valuation formula and the buffer rule.
"""
import random
from math import ceil, floor

from .common import order, quote


def jround(x):
    return floor(x + .5)


class Tracker:
    tick_zero = True
    timers = ()
    want = 2                 # outposts to buy
    idle_price = 205         # price with an empty shelf
    low, top = 30, 44        # floor price while building rating, and the profit optimum
    ramp_start = .30         # share of the game at the floor
    ramp_ticks = 22          # ticks per +1 on a 500-tick game
    buffer = .40             # shelf buffer as a share of one tick of sales
    tip = 0                  # offer above the supplier's list price
    list_cap = None          # only suppliers up to this list price (None = any)
    dmin, dmax = 6, 50       # contract length range
    spend = .90              # share of cash one tick may commit
    cancels = False          # the recording shows no mid-contract cancels for this style, only end - 1
    rolling = False          # sign one overlapping short contract per tick (Moto 1) instead of topping up
    headroom = .12           # a cheap supplier is used only if this share of its capacity stays free after the order
    cancel_before_end = True # cancel each running contract one tick before it ends (80% refund of 2 ticks, 1 lost)

    def __init__(self, ticks=500, seed=None, **over):
        self.T = ticks
        self.seed = seed
        for k, v in over.items():
            if not hasattr(self, k):
                raise TypeError(f"unknown parameter {k}")
            setattr(self, k, v)

    # ---------------------------------------------------------------- set-up
    def reset(self, v):
        self.name = v["me"]["teamName"]
        self.rng = random.Random(f"{self.seed}/{self.name}/{type(self).__module__}")
        self.suppliers = sorted(v["suppliers"], key=lambda p: (p["pricePerUnit"], p["id"]))
        costs = [p["pricePerUnit"] for p in v["suppliers"]]
        self.R = 3.0 * sum(costs) / max(1, len(costs))
        self.cheapest = min(costs) if costs else 20
        self.pop = {z["name"]: z["population"] for z in v.get("zones", ())}
        self.zones_of, self.members = {}, {}
        data = (v.get("map") or {}).get("data") or {}
        for s in data.get("stores", ()):
            self.zones_of[s["name"]] = tuple(s.get("zones", ()))
            for z in s.get("zones", ()):
                self.members.setdefault(z, set()).add(s["name"])
        self.seen, self.plan, self.fired = [], {}, set()
        self.priced = {}
        self.avoid, self.hurry = {}, -1

    # --------------------------------------------------------------- auction
    def customers(self, a):
        zones = a.get("zoneNames") or self.zones_of.get(a["storeName"], ())
        return sum(self.pop.get(z, 600) / max(1, len(self.members.get(z, ())) or 4) for z in zones), len(zones) > 1

    def on_auction(self, v):
        a = v["auction"]
        rid = a["roundId"]
        if rid not in self.seen:
            self.seen.append(rid)
        if a["currentLeader"] == self.name:
            return None
        owned = sum(1 for s in v["stores"] if s.get("owner") == self.name)
        if owned >= self.want and not a.get("restricted"):
            return None
        remaining = a["endsAtEpochMs"] - v["nowMs"]
        lots = len(v["stores"]) or 1
        progress = self.seen.index(rid) / lots
        cash = v["me"]["balance"]
        high = a["currentHighBid"] or 0
        cust, multi = self.customers(a)
        amount = self.bid(rid, remaining, progress, owned, cash, high, cust, multi)
        if not amount:
            return None
        amount = int(min(amount, cash))
        return amount if amount > high and amount >= 1 else None

    def once(self, rid, stage):
        """True the first time a (lot, stage) pair is asked for."""
        if (rid, stage) in self.fired:
            return False
        self.fired.add((rid, stage))
        return True

    def bid(self, rid, remaining, progress, owned, cash, high, cust, multi):
        # Diana 1: one late bid on the larger late lots.
        if progress < .60 or remaining != self.timers[0] or not self.once(rid, 0):
            return None
        if cust < 160:
            return None
        # Recorded: 56,142 on a 308-customer two-zone lot (182 each), 37,696 on a 165 single (228 each),
        # then 44,469 = 72% of its cash. Lots where the standing bid was above this got no bid.
        return min(.72 * cash, (182 if multi else 228) * cust * self.rng.uniform(.98, 1.02))

    # --------------------------------------------------------------- trading
    def base_demand(self, v, store):
        """Units wanted at price zero, from the public rating shares (the organisers' demand formula)."""
        name, total = store["storeName"], 0
        stats = (v.get("zone-stats") or {}).get("zones")
        if stats:
            for z in stats:
                rows = [r for r in z["stores"] if r.get("ownerTeam")]
                mine = [r for r in rows if r["storeName"] == name]
                if mine:
                    ratings = sum(r["rating"] for r in rows)
                    customers = jround(z["population"] * mine[0]["rating"] / ratings) if ratings > 0 else z["population"] // len(rows)
                    total += jround(customers * 1.5)
            return total
        owners = {s["name"] for s in v.get("stores", ()) if s.get("owner")}
        for z in self.zones_of.get(name, ()):
            n = len(self.members.get(z, set()) & owners) or 4
            total += jround(jround(self.pop.get(z, 600) / n) * 1.5)
        return total or store["shelfCapacity"] // 2

    def floor_price(self, tick, rating):
        if rating >= 4.98:
            return self.top
        start = self.ramp_start * self.T
        if tick <= start:
            return self.low
        return min(self.top, self.low + int((tick - start) / (self.ramp_ticks * self.T / 500)))

    def wanted(self, base, p):
        return jround(base * max(0., 1 - p / self.R))

    def supplier_for(self, qty, used, tick):
        """Cheapest allowed supplier that can start qty next tick; failing that, the one with most room."""
        best, room = None, 0
        for p in self.suppliers:
            if self.list_cap is not None and p["pricePerUnit"] > self.list_cap:
                continue
            if self.avoid.get(p["id"], -1) >= tick:
                continue
            free = p["capacityPerTick"] - (p.get("usedCapacity") or 0) - used.get(p["id"], 0)
            if free - qty >= self.headroom * p["capacityPerTick"] and tick > self.hurry:
                return p, qty
            if free > room:
                best, room = p, free
        return best, min(room, qty)   # after a queued contract: the supplier with most room, not the cheapest

    def on_tick(self, v):
        if v["phase"] != "PLAYING":
            return
        tick = v["tick"]
        stores = v["market"]["stores"]
        if not stores or tick >= self.T:
            return
        # Fresh supplier load each tick (the reset-time copy has stale usedCapacity).
        self.suppliers = sorted(v["suppliers"], key=lambda p: (p["pricePerUnit"], p["id"]))
        live = [c for c in v["contracts"]["contracts"] if c["status"] in ("QUEUED", "ACTIVE")]
        if self.cancel_before_end:
            for c in [c for c in live if c["status"] == "ACTIVE" and c["endTick"] - tick == 1 and c["durationTicks"] >= 3]:
                if (yield dict(type="cancel", contractId=c["contractId"])) == 200:
                    live.remove(c)
        # A contract still waiting one tick after signing found its supplier full: take the money back
        # (minus the penalty), stay away from that supplier for a while and tip for a few ticks.
        refund = 0
        for c in [c for c in live if c["status"] == "QUEUED" and c.get("startTick") is None]:
            self.avoid[c["supplierId"]] = tick + 10
            self.hurry = tick + 5
            if (yield dict(type="cancel", contractId=c["contractId"])) == 200:
                live.remove(c)
                refund += c["quantityPerTick"] * c["offeredPrice"] * c["durationTicks"] * 4 // 5
        cash = v["me"]["balance"] + refund
        plans, shortfall = [], 0
        for store in stores:
            sid, stock = store["storeId"], store["usedShelfSpace"]
            base = self.base_demand(v, store)
            floor_p = self.floor_price(tick, store["rating"])
            target = self.wanted(base, floor_p)
            # A contract signed at tick t starts at t+1 and delivers from t+2 to its end tick.
            held = [c for c in live if c["storeId"] == sid]
            arriving = sum(c["quantityPerTick"] for c in held if c["status"] == "ACTIVE" and c["endTick"] > tick)
            mine = [c for c in held if c["endTick"] >= tick + 2]
            rate = sum(c["quantityPerTick"] for c in mine)
            goal = self.buffer * target
            desired = target + max(-.15 * target, min(.20 * target, (goal - stock) / 5))
            if tick + 2 > self.T:
                desired = 0
            need = int(desired - rate)
            if self.rolling:    # each tick's contract covers 1/(d-1) of demand; d-1 of them overlap
                need = ceil(desired / max(1, self.dmax - 1))
            if need <= max(2, .03 * desired):
                need = 0
            shortfall += need
            plans.append((store, base, floor_p, arriving, mine, rate, desired, need))
        # Supply: sign every shortfall for as many ticks as the cash covers; scale down when it covers too few.
        horizon = max(1, min(self.dmax, self.T - tick))
        shortest = min(self.dmin, horizon)
        list_price = self.suppliers[0]["pricePerUnit"] + self.tip if self.suppliers else 20
        length = min(horizon, int(cash * self.spend // (shortfall * list_price))) if shortfall else 0
        scale = 1.0
        if shortfall and length < shortest:
            length, scale = shortest, cash * self.spend / (shortfall * list_price * shortest)
        used = {}
        for store, base, floor_p, arriving, mine, rate, desired, need in plans:
            sid = store["storeId"]
            p, qty = self.supplier_for(int(need * scale), used, tick) if need else (None, 0)
            if p and qty >= 1:
                offer = p["pricePerUnit"] + self.tip + (2 if tick <= self.hurry else 0)
                d = max(1, min(length, int(cash // (qty * offer))))
                if cash >= qty * offer * d and (yield order(sid, p["id"], qty, d, offer)) == 200:
                    cash -= qty * offer * d
                    used[p["id"]] = used.get(p["id"], 0) + qty
            elif self.cancels and mine and rate - desired > max(6, .12 * desired):
                # Excess: drop the contract that is closest to its end (the cheapest to cancel).
                c = min(mine, key=lambda c: (c["endTick"] - tick) * c["quantityPerTick"] * c["offeredPrice"])
                if c["quantityPerTick"] <= rate - desired:
                    yield dict(type="cancel", contractId=c["contractId"])
            # Price: the clearing price for what will be on the shelf next tick, never below the floor.
            shelf_next = min(store["shelfCapacity"], store["usedShelfSpace"] + arriving)
            if shelf_next <= 0 or base <= 0:
                price = self.idle_price
            else:
                price = max(floor_p, ceil(self.R * (1 - shelf_next / base)))
                while price < self.idle_price and self.wanted(base, price) > shelf_next:
                    price += 1
            if self.priced.get(sid) != price and (yield quote(sid, price)) == 200:
                self.priced[sid] = price

class Policy(Tracker):
    timers = (230,)
