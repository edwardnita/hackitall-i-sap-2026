"""Public map, auction ledger and integer-demand calculations shared by rivals."""
from collections import defaultdict
from functools import lru_cache
from math import ceil, floor
import random
from hashlib import sha512

SKU = dict(productCategory="PRODUCE", qualityTier="STANDARD")


def rounded(x):
    return floor(x + .5)


def quote(sid, p):
    return dict(type="price", storeId=sid, price=p, **SKU)


def order(sid, pid, q, d, offer):
    return dict(type="contract", storeId=sid, supplierId=pid, quantityPerTick=q,
                durationTicks=d, offeredPrice=offer)


@lru_cache(maxsize=16384)
def demand_curve(parts, reservation):
    # Shared pure function of observed customer pools, independent of policy state.
    return tuple(sum(rounded(b * max(0., 1 - p / reservation)) for b in parts)
                 for p in range(ceil(reservation) + 1))


def willing(parts, p, r):
    if p >= r or r <= 0:
        return 0
    if r <= 256:
        return demand_curve(parts, r)[p]
    return sum(rounded(b * (1 - p / r)) for b in parts)


class Model:
    """Base settings shared by the forecast and archetype factories.

    ticks, duration_fraction, demand, elasticity, target, reward, penalty, price_scale,
    min_rating, max_rating and cancel_percent are announced values or player priors.
    seed drives local randomness. start_tick delays trade. premium overrides the offer
    above list. react and tail toggle rating and terminal behavior. bid_scale multiplies
    the auction ceiling. trade_duration constrains trading without changing auction values.
    """
    tick_zero = True
    style = "fixed"
    timers = ()

    def __init__(self, ticks=50, duration_fraction=.1, demand=1.5, elasticity=3,
                 target=.8, reward=.02, penalty=.05, price_scale=.05,
                 min_rating=.5, max_rating=5, cancel_percent=20, seed=0,
                 start_tick=0, premium=None, react=True, tail=True, bid_scale=1.0, trade_duration=None):
        self.T = ticks
        self.limit = max(1, min(ticks, floor(ticks * duration_fraction)))
        self.demand, self.k = demand, elasticity
        self.target, self.reward, self.penalty = target, reward, penalty
        self.scale, self.lo, self.hi = price_scale, min_rating, max_rating
        self.cancel_fraction = 1 - cancel_percent / 100
        self.seed, self.start_tick = seed, start_tick
        self.trade_duration = trade_duration
        self.premium, self.react, self.tail, self.bid_scale = premium, react, tail, bid_scale

    def reset(self, v):
        self.name = v["me"]["teamName"]
        material = f"{self.seed}/{self.name}".encode("utf-8")
        self.rng = random.Random(int.from_bytes(material + sha512(material).digest(), "big"))
        self.au = v["auctionSettings"]
        self.population = {z["name"]: z["population"] for z in v["zones"]}
        self.ids = {s["name"]: s["id"] for s in v["storeDetails"]}
        self.shelf = {s["name"]: s["shelfCapacity"] for s in v["storeDetails"]}
        self.zones = {s: () for s in self.ids}
        data = v.get("map", {}).get("data")
        if data:
            self.zones.update((s["name"], tuple(s["zones"])) for s in data["stores"])
        self.members = defaultdict(set)
        for s, zones in self.zones.items():
            for z in zones:
                self.members[z].add(s)
        self.drills = sorted(v["suppliers"], key=lambda p: (p["pricePerUnit"], p["id"]))
        self.M = len(v["teamDisplayNames"])
        self.cost = self.drills[0]["pricePerUnit"] if self.drills else 0
        self.R = self.k * sum(p["pricePerUnit"] for p in self.drills) / max(1, len(self.drills))
        self.base = min(self.limit, 12)
        self.capacity = sum(p["capacityPerTick"] for p in self.drills)
        total = 0
        self.p35 = self.cost
        for p in self.drills:
            total += p["capacityPerTick"]
            if total >= .35 * self.capacity:
                self.p35 = p["pricePerUnit"]
                break
        self.progress = set()
        self.prepriced = set()
        self.batch = None
        self.accepted = {}
        self.attempted = set()
        self.last_bid = -float("inf")
        self.memory = {}
        self.misses = defaultdict(int)
        self.signed = self.highest_contract_id = 0
        self.congested = 0
        self.last_clock = None
        if self.style == "sol":
            self.timers = (max(180, round(.1 * self.au["roundDurationSeconds"] * 1000)),)

    def on_bid_result(self, rid, amount, status):
        if status == 200:
            self.accepted[rid] = amount

    def prepare(self, v, rounds):
        batch = rounds[0]["roundId"]
        if self.batch == batch:
            return
        self.batch = batch
        self.accepted.clear()
        self.probed = set()
        self.final_bids = defaultdict(int)
        self.attempted.clear()
        self.last_clock = None
        self.cash = v["me"]["balance"]
        self.owners = {s["name"]: s["owner"] for s in v["stores"] if s["owner"]}
        self.mine = [s for s, owner in self.owners.items() if owner == self.name]
        self.left = len(self.ids) - len(self.progress)
        self.storeless = self.M - len(set(self.owners.values()))
        self.h = 1 - self.left / len(self.ids)
        for a in rounds:
            s = a["storeName"]
            self.zones[s] = tuple(a["zoneNames"])
            for z in self.zones[s]:
                self.members[z].add(s)
        self.remaining = set(self.ids) - self.progress
        self.progress.update(a["storeName"] for a in rounds)
        self.final_batch = len(self.progress) == len(self.ids)
        self.values = {}
        self.cutoff = 0
        if self.style == "sol" and self.h < .5 and not self.mine:
            values = sorted(self.value(s)[0] for s in self.ids if s in self.remaining)
            self.cutoff = values[int(.35 * (len(values) - 1))]
        for a in rounds:
            self.value(a["storeName"])

    def pool(self, s, candidate=None):
        occupancy = min(1., max(0., (min(len(self.ids), 1.3 * self.M) - len(self.owners))
                                  / max(1, len(self.remaining) - 1))) if self.style == "sol" else 1.
        parts = []
        for z in self.zones[s]:
            members = self.members[z]
            occupied = sum(n in self.owners or n in (s, candidate) for n in members)
            uncertain = sum(n in self.remaining and n not in (s, candidate) for n in members)
            n = max(1, occupied + occupancy * uncertain)
            parts.append(rounded(self.demand * rounded(self.population[z] / n)))
        return tuple(parts)

    def economics(self, s, parts):
        b, d, r = sum(parts), self.base, self.R
        if not b or r <= 0 or d < 2:
            return 0, 0
        e = (self.cost + 1) * d / (d - 1)
        q = min(self.shelf[s], max(0, rounded(b * (1 - e / r) / 2)))
        p = rounded(max((r + e) / 2, r * (1 - q / b)))
        return max(0, (p - e) * q) * (self.T - 1), q

    def value(self, s):
        if s not in self.values:
            parts = self.pool(s)
            value, q = self.economics(s, parts)
            portfolio_q = q
            for other in self.mine:
                before, _ = self.economics(other, self.pool(other))
                after, other_q = self.economics(other, self.pool(other, s))
                portfolio_q += other_q
                value += after - before
            self.values[s] = value, portfolio_q, sum(parts) / max(.001, self.demand)
        return self.values[s]

    def ceiling(self, s, rid):
        owned = len(self.mine)
        if owned >= self.au["maxStoresPerTeam"]:
            return 0
        if self.style in ("astra", "sol") and owned + len(self.accepted) - int(rid in self.accepted) >= min(2, self.au["maxStoresPerTeam"]):
            return 0
        return floor(min(self.au["maxBid"], self.cash, self.raw_cap(s, rid) * self.bid_scale))

    def raw_cap(self, s, rid):
        return min(.22 * self.cash, max(self.au["minBid"], self.value(s)[0] * .25))

    def bid(self, a, remaining, opening):
        s, rid, high = a["storeName"], a["roundId"], a["currentHighBid"]
        if a["currentLeader"] == self.name:
            return
        cap = self.ceiling(s, rid)
        ask = max(self.au["minBid"], high + 1)
        if cap < ask:
            return
        return self.proposal(s, rid, high, cap, ask, remaining, opening)

    def proposal(self, s, rid, high, cap, ask, remaining, opening):
        if opening:
            return max(ask, min(cap, max(1, int(.12 * self.cash))))

    def on_auction(self, v):
        a = v["auction"]
        rounds = v.get("auctions") or [a]
        self.prepare(v, rounds)
        now = v.get("nowMs", a["endsAtEpochMs"] - self.au["roundDurationSeconds"] * 1000)
        if now - self.last_bid < self.au["bidCooldownMs"]:
            return
        remaining = a["endsAtEpochMs"] - now
        if self.last_clock != now:
            self.last_clock = now
            self.pick = None
            best = None
            for item in rounds:
                key = item["roundId"], remaining
                if key in self.attempted:
                    continue
                amount = self.bid(item, remaining, remaining == self.au["roundDurationSeconds"] * 1000)
                if amount is None:
                    continue
                priority = (self.value(item["storeName"])[0] - item["currentHighBid"], -self.ids[item["storeName"]])
                if best is None or priority > best:
                    best, self.pick = priority, (item["roundId"], amount)
        if self.pick and self.pick[0] == a["roundId"]:
            self.last_bid = now
            self.probed.add(a["roundId"])
            if self.style == "sol" and remaining <= self.timers[0]:
                self.final_bids[a["roundId"]] += 1
            self.attempted.add((a["roundId"], remaining))
            return self.pick[1]
