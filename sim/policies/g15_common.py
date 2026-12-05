"""Shared parts of the replicas of five seats recorded in the 5 Dec practice game
(rival_andrei1/2/3, rival_ra7van, rival_yolooo). Rules were read from the recording's
bid trail, contracts, price changes and per-tick store rows; docs/STRATEGY.md has the evidence.

A replica is a `Replica` subclass that overrides a few hooks: `bid`, `quote_for`,
`duration_for`, `wanted`. Everything is scaled to the map (zone population per outpost,
supplier list prices, starting balance, game length) so the styles also run on other maps.
"""
from collections import Counter
from hashlib import sha256
from math import ceil, floor
import random

from .common import order, quote


def cancel(contract_id):
    return dict(type="cancel", contractId=contract_id)


def half_up(x):
    return floor(x + .5)


class Replica:
    event_only = True       # auction callbacks only on published snapshots (set False to use `timers`)
    tick_zero = True        # trades from tick 0, as every recorded seat did
    timers = ()             # ms before a lot closes at which a non-event_only bot is called
    elasticity = 3.0        # announced demand elasticity: nobody buys above elasticity x mean list price
    per_customer = 1.5

    tip = 0                 # offer above the supplier's list price
    tight_tip = 0           # extra tip when the supplier is nearly full
    block = 20              # largest contract, units per tick
    parallel = 6            # contracts per outpost per tick
    buffer = 1.0            # shelf stock to hold, in ticks of demand
    buffer_needs = 0        # ... only once cash covers this many ticks of full supply
    margin = .02
    cancel_before_end = False   # cancel every running contract one tick before it expires
    cancel_queued = False       # cancel an order the supplier did not start
    fallback_suppliers = 2      # how many of the cheapest suppliers are used

    def __init__(self, ticks=500, seed=None, **_):
        self.ticks = ticks
        self.seed = seed
        self.limit = max(1, min(ticks, floor(ticks * .1)))
        self.reset_state()

    def reset_state(self):
        self.name = None
        self.rng = random.Random(0)
        self.share, self.zones_of = {}, {}
        self.start_balance, self.max_stores, self.round_ms = 100000, 2, 10000
        self.reservation = 0.0
        self.state = {}
        self.lot = {}           # per-round private numbers
        self.rounds_seen = []

    # ---- map -----------------------------------------------------------------------------
    def reset(self, v):
        self.reset_state()
        self.name = v["me"]["teamName"]
        digest = sha256(f"{self.seed}|{self.name}|{type(self).__module__}".encode()).digest()
        self.rng = random.Random(int.from_bytes(digest[:8], "big"))
        a = v.get("auctionSettings") or {}
        self.start_balance = a.get("startingBalance", v["me"]["balance"])
        self.max_stores = a.get("maxStoresPerTeam", 2)
        self.round_ms = a.get("roundDurationSeconds", 10) * 1000
        population = {z["name"]: z["population"] for z in v.get("zones") or ()}
        data = (v.get("map") or {}).get("data") or {}
        self.zones_of = {s["name"]: list(s.get("zones") or ()) for s in data.get("stores") or ()}
        crowd = Counter(z for zones in self.zones_of.values() for z in zones)
        # Customers an outpost can expect: each zone's population split evenly between its outposts.
        self.share = {name: sum(population.get(z, 0) / crowd[z] for z in zones)
                      for name, zones in self.zones_of.items()}

    def owned(self, v):
        return sum(1 for s in v["stores"] if s.get("owner") == self.name)

    def customers(self, name):
        if name in self.share:
            return self.share[name]
        values = sorted(self.share.values())
        return values[len(values) // 2] if values else 150.0

    def best_share(self):
        return max(self.share.values(), default=1.0)

    def median_share(self):
        values = sorted(self.share.values())
        return values[len(values) // 2] if values else 1.0

    # ---- auction ---------------------------------------------------------------------------
    def on_auction(self, v):
        a = v.get("auction")
        if not a or a.get("status", "OPEN") != "OPEN":
            return None
        rid = a["roundId"]
        if rid not in self.lot:
            self.lot[rid] = {}
            self.rounds_seen.append(rid)
        if self.owned(v) >= self.max_stores or a.get("currentLeader") == self.name:
            return None
        left = a.get("endsAtEpochMs", 0) - v.get("nowMs", 0)
        balance = v["me"]["balance"]
        amount = self.bid(a, self.lot[rid], a.get("currentHighBid") or 0, balance, self.owned(v), left)
        if amount is None:
            return None
        amount = int(min(amount, balance))
        return amount if amount > (a.get("currentHighBid") or 0) and amount >= 1 else None

    def bid(self, a, memo, high, balance, owned, left_ms):
        return None

    # ---- trading ---------------------------------------------------------------------------
    def base_price(self):
        """The revenue-maximising price, half the reservation price plus a little (34 on the recorded map)."""
        return max(1, half_up(.52 * self.reservation))

    def quote_for(self, tick, clearing, memo):
        return self.base_price()

    def duration_for(self, tick, cover):
        """`cover` = how many ticks of full supply the cash on hand would pay for."""
        return self.limit

    def wanted(self, tick, memo, demand, next_supply, next_stock, cover):
        target = self.buffer * demand if cover >= self.buffer_needs else 0
        return demand * (1 + self.margin) - next_supply + (target - next_stock) / 4

    def on_tick(self, v):
        if v["phase"] != "PLAYING":
            return
        tick = v["tick"]
        rows = v["market"]["stores"]
        if not rows:
            return
        suppliers = sorted(v["suppliers"], key=lambda p: (p["pricePerUnit"], p["id"]))
        if not suppliers:
            return
        self.reservation = self.elasticity * sum(p["pricePerUnit"] for p in suppliers) / len(suppliers)
        free = {p["id"]: p["capacityPerTick"] - p["usedCapacity"] for p in suppliers}
        cheapest = suppliers[0]["pricePerUnit"]
        balance = v["me"]["balance"]
        live = [c for c in v["contracts"]["contracts"] if c["status"] in ("QUEUED", "ACTIVE")]

        kept = []
        for c in live:
            stuck = self.cancel_queued and c["status"] == "QUEUED"
            ending = (self.cancel_before_end and c["status"] == "ACTIVE" and c["endTick"] - tick <= 1
                      and c["durationTicks"] >= 3)
            if (stuck or ending) and (yield cancel(c["contractId"])) == 200:
                left = c["durationTicks"] if stuck else 2
                balance += int(left * c["quantityPerTick"] * c["offeredPrice"] * .8)
                if c["supplierId"] in free and not stuck:
                    free[c["supplierId"]] += c["quantityPerTick"]
                continue
            kept.append(c)
        last = (lambda c: c["endTick"] - 1) if self.cancel_before_end else (lambda c: c["endTick"])

        # Demand at the price each outpost is about to quote.
        plans = []
        for row in rows:
            sid = row["storeId"]
            memo = self.state.setdefault(sid, dict(stock=0, due=0, price=None, scale=None, id=sid))
            stock = row.get("usedShelfSpace") or 0
            if memo["scale"] is None:
                memo["scale"] = self.customers(row.get("storeName")) * self.per_customer
            if tick and memo["price"] and memo["price"] < self.reservation:
                sold = memo["stock"] + memo["due"] - stock
                seen = sold / (1 - memo["price"] / self.reservation)
                if stock > 0 and sold >= 0:
                    memo["scale"] = seen
                elif sold > 0:      # sold out: the demand was at least this
                    memo["scale"] = max(memo["scale"], seen * 1.1)
            mine = [c for c in kept if c["storeId"] == sid]
            arriving = sum(c["quantityPerTick"] for c in mine if c["status"] == "ACTIVE")
            clearing = self.reservation * (1 - (stock + arriving) / memo["scale"]) if memo["scale"] > 0 else 0
            price = int(self.quote_for(tick, clearing, memo))
            demand = memo["scale"] * max(0., 1 - price / self.reservation)
            plans.append((row, memo, mine, stock, arriving, price, demand))
        total = sum(p[-1] for p in plans)
        cover = balance / max(1, total * cheapest)
        duration = max(1, min(self.limit, self.duration_for(tick, cover), max(2, self.ticks - tick)))

        for row, memo, mine, stock, arriving, price, demand in plans:
            sid = memo["id"]
            if memo["price"] != price and (yield quote(sid, price)) == 200:
                memo["price"] = price
            next_supply = sum(c["quantityPerTick"] for c in mine if last(c) >= tick + 2)
            next_stock = max(0, stock + arriving - demand)
            need = floor(self.wanted(tick, memo, demand, next_supply, next_stock, cover))
            placed = 0
            while need >= 2 and placed < self.parallel:
                qty = min(need, self.block)
                choice = None
                for rank, p in enumerate(suppliers):
                    if rank >= self.fallback_suppliers and not (next_stock <= 0 and placed == 0):
                        break
                    if free[p["id"]] >= min(qty, 3):
                        choice = p
                        break
                if choice is None:
                    break
                qty = min(qty, free[choice["id"]])
                tight = free[choice["id"]] < .15 * choice["capacityPerTick"]
                offer = choice["pricePerUnit"] + self.tip + (self.tight_tip if tight else 0)
                qty = min(qty, int(balance * .95) // (offer * duration))
                if qty < 1:
                    break
                if (yield order(sid, choice["id"], qty, duration, offer)) != 200:
                    break
                balance -= qty * offer * duration
                free[choice["id"]] -= qty
                need -= qty
                placed += 1
                # Spread the next block over the other cheap supplier, as the recorded seats did.
                if len(suppliers) > 1 and suppliers[1]["pricePerUnit"] == suppliers[0]["pricePerUnit"]:
                    suppliers[0], suppliers[1] = suppliers[1], suppliers[0]
            memo["stock"] = stock
            memo["due"] = arriving
