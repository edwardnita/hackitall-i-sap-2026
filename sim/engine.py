"""Deterministic single-game state machine for the kit's PRODUCE/STANDARD catalog."""
from __future__ import annotations

import json
import math
from operator import attrgetter
import random
import re
from dataclasses import dataclass

from .maps import load_map

SKU = {"productCategory": "PRODUCE", "qualityTier": "STANDARD"}
LONG_MAX = (1 << 63) - 1
DEFAULTS = dict(
    name="Offline match", competitionLabel=None, mapId=1, participatingTeamIds=None,
    tickIntervalMs=2000, playingTicks=50, auctionRoundDurationSeconds=10,
    startingBalance=100000, auctionPollIntervalMs=250, auctionBidCooldownMs=500,
    auctionMaxStoresPerTeam=2, auctionMinBid=1, auctionMaxBid=1000000,
    contractCancelPenaltyPercent=20, maxContractDurationFraction=0.1,
    initialRating=3.0, minRating=0.5, maxRating=5.0, demandPerCustomer=1.5,
    fulfillmentTarget=0.8, fulfillmentRewardScale=0.02, stockoutPenaltyScale=0.05,
    ratingDeltaScale=0.05, demandElasticityK=3.0, publicStoreVisibility=False,
    exposeQueuedDemand=False, spectatorPriceVisibility=True, playerStoreRevenueVisibility=False,
    playerStoreRevenueSummaryVisibility=False, playerSupplierAssociationsVisibility=False,
    auctionStrategy="SEQUENTIAL",
)


def jround(x):
    # floor(x + .5) rounds the double just below .5 up on the addition itself.
    n = math.floor(x)
    return n + (x - n >= 0.5)


def java_sum(values):
    """DoubleStream.sum uses compensated summation in encounter order."""
    total = correction = 0.0
    for value in values:
        adjusted = value - correction
        updated = total + adjusted
        correction = (updated - total) - adjusted
        total = updated
    return total - correction


@dataclass(slots=True)
class Contract:
    id: int
    team: int
    store: int
    supplier: int
    qty: int
    offer: int
    duration: int
    end: int
    start: int | None = None
    status: str = "QUEUED"

    def refund(self, tick, penalty):
        remaining = self.duration if self.start is None else max(0, self.duration - (tick - self.start))
        if self.start is None and tick >= self.end:
            return 0
        value = remaining * self.qty * self.offer
        return min(self.duration * self.qty * self.offer, max(0, value - value * penalty // 100))


def error(status, message, code=None):
    body = {"error": message}
    if code:
        body["code"] = code
    return status, body


class Engine:
    """Team arguments are zero-based indexes. REST IDs are independent of indexes."""

    def __init__(self, game_map, settings, teams, seed=0):
        self.cfg = DEFAULTS.copy()
        for key, value in (settings or {}).items():
            if key not in DEFAULTS:
                raise ValueError(f"Unknown game setting {key}")
            if value is not None:
                self.cfg[key] = value
        for key, low, high in (("playingTicks", 1, 100000), ("tickIntervalMs", 500, 60000),
                               ("startingBalance", 1, 10000000), ("auctionRoundDurationSeconds", 1, 600)):
            if type(self.cfg[key]) is not int or not low <= self.cfg[key] <= high:
                raise ValueError(f"{key} must be an integer in [{low}, {high}]")
        if not isinstance(self.cfg["name"], str) or not self.cfg["name"].strip() or len(self.cfg["name"]) > 200:
            raise ValueError("Invalid game name")
        if self.cfg["competitionLabel"] and len(self.cfg["competitionLabel"]) > 255:
            raise ValueError("Invalid competition label")
        self.names = list(teams)
        self.ids = self.cfg["participatingTeamIds"] or list(range(1, len(teams) + 1))
        if len(set(self.ids)) != len(teams) or len(self.ids) != len(teams) or len(set(teams)) != len(teams) or not teams or "Spectator" in teams:
            raise ValueError("Provide unique participating team names and matching IDs")
        self.rng = random.Random(seed)
        self.connected = [True] * len(teams)
        self.order = list(range(len(teams)))
        self.rng.shuffle(self.order)
        self.stores, self.zones, self.suppliers = (
            [{"id": i} | row for i, row in enumerate(game_map[k], 1)]
            for k in ("stores", "zones", "suppliers"))
        reachable = {name for z in self.zones for name in z["stores"]}
        self.stores = [s for s in self.stores if s["name"] in reachable]
        for rows in (self.stores, self.zones, self.suppliers):
            rows.sort(key=lambda row: row["id"])
        self.si = {s["id"]: i for i, s in enumerate(self.stores)}
        self.pi = {s["id"]: i for i, s in enumerate(self.suppliers)}
        self.by_name = {s["name"]: i for i, s in enumerate(self.stores)}
        self.members = [sorted((self.by_name[n] for n in z["stores"]), key=lambda s: self.stores[s]["id"]) for z in self.zones]
        self.zone_names = [sorted(z["name"] for z in self.zones if s["name"] in z["stores"]) for s in self.stores]
        n, m = len(self.stores), len(self.names)
        self.owner = [-1] * n
        self.owned = [[] for _ in teams]
        self.balance = [0] * m
        self.revenue = [0] * m
        self.rating = [3.0] * n
        self.stock = [0] * n
        self.has_stock_row = [False] * n
        self.price = [0] * n
        self.shelves = [s["shelfCapacity"] for s in self.stores]
        self.capacity = [s["capacityPerTick"] for s in self.suppliers]
        self.cost = [s["pricePerUnit"] for s in self.suppliers]
        if any(s.get(k, v) != v for s in self.suppliers for k, v in SKU.items()):
            raise ValueError("Unknown product in the kit catalog")
        self.minimum = min(self.cost, default=0)
        self.reservation = (java_sum(self.cost) / len(self.cost) * self.cfg["demandElasticityK"]) if self.cost else 0
        self.fraction = [1.0 if self.cost else 0.0] * n
        self.used = [0] * len(self.suppliers)
        self.contracts = {}
        self.live = {}
        self.live_by_team = [{} for _ in teams]
        self._due = []
        self._queued = []
        self.count = [0] * m
        self.live_count = [0] * m
        self.shared_limit_refusals = [0] * len(teams)
        self.next_contract = 1
        self.expired = [[] for _ in teams]
        self.cancelled = [[] for _ in teams]
        self.tick = self.now = 0
        self.phase = "LOBBY"
        self.last_bid = {}
        self.buckets = {}
        self.rounds = {}
        self.bids = {}
        self.demand = [0] * n
        self.sold = [0] * n
        self.delivered = [0] * n
        self.store_revenue = [0] * n
        self.history = [[0] * 10 for _ in self.stores]
        self._changed()

    def _changed(self):
        self._public = None
        self._contracts_changed = True

    def start_auction(self):
        if self.phase != "LOBBY":
            raise ValueError("Auction requires lobby")
        self.phase = "AUCTION"
        self.balance[:] = [self.cfg["startingBalance"]] * len(self.names)
        self.rating[:] = [float(self.cfg["initialRating"])] * len(self.stores)
        self._changed()

    def batches(self):
        seen, batches = set(), []
        for members in self.members:
            batch = [s for s in members if s not in seen]
            if batch:
                seen.update(batch)
                batches.append(batch)
        if self.cfg["auctionStrategy"] == "SEQUENTIAL":
            order = sorted(seen)
            self.rng.shuffle(order)
            return [[s] for s in order]
        if self.cfg["auctionStrategy"] != "ZONE_PARALLEL":
            raise ValueError("Unknown auctionStrategy")
        i = 0
        while len(batches) > 1 and i < len(batches):
            if len(batches[i]) > 1:
                i += 1
                continue
            neighbor = i + 1 if i + 1 < len(batches) else i - 1
            batches[neighbor].extend(batches.pop(i))
            i = 0
        return batches

    def open_round(self, rid, store, end_ms):
        self.rounds[rid] = (store, end_ms)
        self.bids[rid] = []

    def auction_event(self, rid, outcome=None):
        store, end = self.rounds[rid]
        bids = self.bids[rid]
        return dict(roundId=rid, storeName=self.stores[store]["name"], shelfCapacity=self.shelves[store],
                    currentHighBid=bids[-1][0] if bids else 0,
                    currentLeader=self.names[bids[-1][2]] if bids else None, endsAtEpochMs=end,
                    restricted=False, status="CLOSED" if outcome else "OPEN", winOutcome=outcome,
                    zoneNames=self.zone_names[store].copy())

    def close_round(self, rid):
        s, _ = self.rounds[rid]
        bids = self.bids[rid]
        outcome = "NO_WINNER" if bids else "NO_BIDS"
        for index, (amount, _, t) in enumerate(reversed(bids)):
            if len(self.owned[t]) < self.cfg["auctionMaxStoresPerTeam"] and amount <= self.balance[t]:
                self.balance[t] -= amount
                self.owner[s] = t
                self.owned[t].append(s)
                outcome = "FALLBACK" if index else "HIGH_BIDDER"
                break
        event = self.auction_event(rid, outcome)
        del self.rounds[rid], self.bids[rid]
        self._changed()
        return event

    def close_batch(self):
        order = sorted(self.rounds, key=lambda rid: (-self.bids[rid][-1][0], self.bids[rid][-1][1]) if self.bids[rid] else (0, math.inf))
        return [self.close_round(rid) for rid in order]

    def start_play(self):
        if self.phase != "AUCTION" or self.rounds:
            raise ValueError("Close open auctions before play")
        self.phase = "PLAYING"
        self._changed()
        # Preallocate zone-store demand and sale arrays once ownership is settled.
        self.trading = sorted(s for stores in self.owned for s in stores)
        self.edges = [[] for _ in self.stores]
        self.markets = []
        for z, members in enumerate(self.members):
            stores = [s for s in members if self.owner[s] >= 0]
            demand, sales = [0] * len(stores), [0] * len(stores)
            self.markets.append((self.zones[z]["population"], stores, demand, sales))
            for i, s in enumerate(stores):
                self.edges[s].append((demand, sales, i))
        self.price_delta = [0.0] * len(self.stores)
        self.sale_store_order = list(dict.fromkeys(s for _, stores, _, _ in self.markets for s in stores))
        self.zones_for_store = [[] for _ in self.stores]
        for z, (_, stores, _, sales) in enumerate(self.markets):
            for i, s in enumerate(stores):
                self.zones_for_store[s].append((z, sales, i))
        self.seen_zone = [0] * len(self.markets)
        self.zone_order = []

    def _admit(self, t, mutation):
        # A match models participating teams sharing one IP, on its virtual clock.
        for key, rate in ((-1, 4000), (t, 1000), (("write", t), 100) if mutation else (None, 0)):
            if key is None:
                break
            burst = rate * 2
            tokens, last = self.buckets.get(key, (burst, self.now))
            tokens = min(burst, tokens + max(0, self.now - last) * rate / 1000)
            self.buckets[key] = (tokens - (tokens >= 1), self.now)
            if tokens < 1:
                if key == -1:
                    self.shared_limit_refusals[t] += 1
                return error(429, "Too many requests; retry shortly", "REQUEST_LIMIT")

    def action(self, t, method, path, body=None, now_ms=None):
        """Apply one player mutation. Return (HTTP status, decoded body or None)."""
        if now_ms is not None:
            self.now = now_ms
        if body is not None and len(json.dumps(body, separators=(",", ":"), ensure_ascii=False).encode()) > 65536:
            return error(413, "JSON request body exceeds the configured size limit")
        rejected = self._admit(t, method != "GET")
        if rejected:
            return rejected
        bid = path == "/auction/bid" and method == "POST"
        sign = path == "/contracts" and method == "POST"
        if bid:
            if self.phase != "AUCTION":
                return error(409, "Bidding is only available during AUCTION", "WRONG_PHASE")
            if t not in range(len(self.names)):
                return error(403, "Team is not an auction participant", "NOT_PARTICIPANT")
            wait = self.last_bid.get(t, -LONG_MAX) + self.cfg["auctionBidCooldownMs"] - self.now
            if wait > 0:
                return 429, dict(code="BID_RATE_LIMITED", error="Wait before bidding again", retryAfterMs=wait)
            self.last_bid[t] = self.now
        cancel = re.fullmatch(r"/contracts/(-?\d+)", path) if method == "DELETE" else None
        pricing = re.fullmatch(r"/stores/(-?\d+)/pricing", path) if method == "PUT" else None
        if not (bid or sign or cancel or pricing):
            return error(404, "Unknown endpoint")
        if not cancel and not isinstance(body, dict):
            return error(400, "Request body must contain valid JSON")
        if not cancel:
            invalid = validate_body(body, bid, sign)
            if invalid:
                return invalid
        if cancel or pricing:
            entity = int((cancel or pricing)[1])
            if entity < 1:
                msg = "contract id" if cancel else "store id"
                field = "cancel.id" if cancel else "setPrice.id"
                return 400, {"errors": {field: msg + " must be positive"}}
        if bid:
            return self._bid(t, body["roundId"], body["amount"])
        if self.phase != "PLAYING" and not (pricing and self.phase == "AUCTION"):
            msg = "Prices can only change during AUCTION or PLAYING" if pricing else "Supplier contracts are only available during PLAYING"
            return error(409, msg, "WRONG_PHASE")
        if t not in range(len(self.names)):
            return error(403, "Team is not a game participant", "NOT_PARTICIPANT")
        if cancel:
            return self._cancel(t, entity)
        if sign and body["supplierId"] not in self.pi:
            return error(409, "Supplier is outside the selected game map", "OUTSIDE_GAME_MAP")
        sid = body["storeId"] if sign else entity
        if sid not in self.si:
            return error(409, "Store is outside the selected game map", "OUTSIDE_GAME_MAP")
        s = self.si[sid]
        if self.owner[s] != t:
            return error(400, f"Team does not own store {sid}")
        if sign:
            return self._sign(t, s, self.pi[body["supplierId"]], body)
        if any(body[k] != v for k, v in SKU.items()):
            return error(400, f"Unknown product category and quality tier: {body['productCategory']}/{body['qualityTier']}")
        if self.price[s] == body["price"]:
            return 200, None
        self.price[s] = body["price"]
        self.fraction[s] = max(0., 1. - self.price[s] / self.reservation) if self.reservation > 0 else float(bool(self.cost))
        if self.view_cfg["publicStoreVisibility"]:
            self._changed()
        return 200, None

    def _bid(self, t, rid, amount):
        lo, hi = self.cfg["auctionMinBid"], self.cfg["auctionMaxBid"]
        if not lo <= amount <= hi:
            return error(400, f"Bid must be between {lo} and {hi}", "BID_OUT_OF_RANGE")
        if rid not in self.rounds:
            return error(409, "No open auction round with that id", "NO_OPEN_ROUND")
        if self.now >= self.rounds[rid][1]:
            return error(409, "Auction round has expired", "ROUND_EXPIRED")
        if len(self.owned[t]) >= self.cfg["auctionMaxStoresPerTeam"]:
            return error(409, "Team has reached the store ownership limit", "STORE_LIMIT_REACHED")
        bids = self.bids[rid]
        if bids and amount <= bids[-1][0]:
            return error(400, f"Bid must exceed current high bid of {bids[-1][0]}", "BID_TOO_LOW")
        if bids and t == bids[-1][2]:
            return error(409, "Team is already leading this auction", "ALREADY_LEADING")
        if amount > self.balance[t]:
            return error(400, f"Insufficient balance: have {self.balance[t]}, bid {amount}", "INSUFFICIENT_FUNDS")
        bids.append((amount, self.now, t))
        return 200, None

    def _sign(self, t, s, p, body):
        qty, offer, duration = (body[k] for k in ("quantityPerTick", "offeredPrice", "durationTicks"))
        limit = max(1, min(self.cfg["playingTicks"], math.floor(self.cfg["playingTicks"] * self.cfg["maxContractDurationFraction"])))
        cost = qty * offer * duration
        if offer < self.cost[p]:
            return error(400, f"offeredPrice must be at least the supplier's listed price of {self.cost[p]}")
        if qty > self.capacity[p]:
            return error(400, f"Quantity per tick must not exceed supplier capacity of {self.capacity[p]}")
        if duration > limit:
            return error(400, f"Contract duration must not exceed the limit of {limit} ticks")
        if cost > LONG_MAX:
            return error(400, "Contract cost exceeds the supported range")
        if self.count[t] >= 5000 or self.live_count[t] >= 256:
            return error(429, "The team contract budget is exhausted", "CONTRACT_LIMIT")
        if self.balance[t] < cost:
            return error(400, f"Insufficient balance: need {cost}")
        c = Contract(self.next_contract, t, s, p, qty, offer, duration, self.tick + duration)
        self.balance[t] -= cost
        self.contracts[c.id] = self.live[c.id] = self.live_by_team[t][c.id] = c
        self.next_contract += 1
        self.count[t] += 1
        self.live_count[t] += 1
        self._contracts_changed = True
        return 200, None

    def _terminate(self, c, status):
        c.status = status
        del self.live[c.id], self.live_by_team[c.team][c.id]
        self.live_count[c.team] -= 1
        if c.start is not None:
            self.used[c.supplier] -= c.qty
        (self.expired if status == "EXPIRED" else self.cancelled)[c.team].append(c.id)

    def _cancel(self, t, cid):
        c = self.contracts.get(cid)
        if c is None:
            return error(400, f"Contract not found: {cid}")
        if c.team != t:
            return error(400, "Contract does not belong to this team")
        if cid not in self.live:
            return error(409, f"Contract already {c.status}")
        self.balance[t] += c.refund(self.tick, self.cfg["contractCancelPenaltyPercent"])
        self._terminate(c, "CANCELLED")
        self._contracts_changed = True
        return 200, None

    def step(self):
        if self.phase != "PLAYING":
            raise ValueError("Tick requires PLAYING")
        self.tick += 1
        self.now += self.cfg["tickIntervalMs"]
        for s in self.trading:
            self.delivered[s] = 0
        due, queued = self._due, self._queued
        due.clear()
        queued.clear()
        for c in self.live.values():
            if c.start is None:
                queued.append(c)
            else:
                s = c.store
                delivered = min(c.qty, self.shelves[s] - self.stock[s])
                if delivered:
                    self.stock[s] += delivered
                    self.delivered[s] += delivered
                    self.has_stock_row[s] = True
                if self.tick >= c.end:
                    due.append(c)
        # Stable sort retains the scoped query's contract-ID tie break.
        queued.sort(key=attrgetter("offer"), reverse=True)
        for c in queued:
            if self.tick >= c.end:
                self._terminate(c, "EXPIRED")
            elif self.capacity[c.supplier] - self.used[c.supplier] >= c.qty:
                c.start, c.status = self.tick, "ACTIVE"
                self.used[c.supplier] += c.qty
        for c in due:
            self._terminate(c, "EXPIRED")
        self._shop()
        if self.tick >= self.cfg["playingTicks"]:
            self.phase = "FINISHED"
        self._changed()

    def _shop(self):
        rating, stock, price = self.rating, self.stock, self.price
        per_customer = self.cfg["demandPerCustomer"]
        for s in self.trading:
            self.demand[s] = 0
            self.price_delta[s] = 0.0
        for population, stores, demand, sales in self.markets:
            total = java_sum(rating[s] for s in stores)
            for i, s in enumerate(stores):
                customers = jround(population * rating[s] / total) if total > 0 else population // len(stores)
                demand[i] = jround(jround(customers * per_customer) * self.fraction[s])
                self.demand[s] += demand[i]
        for s in self.trading:
            wanted = self.demand[s]
            take = min(stock[s], wanted)
            self.sold[s] = take
            stock[s] -= take
            earned = price[s] * take
            self.revenue[self.owner[s]] += earned
            self.balance[self.owner[s]] += earned
            self.store_revenue[s] += earned
            self.history[s][self.tick % 10] = earned
            edges = self.edges[s]
            if len(edges) == 1:
                _, sales, i = edges[0]
                sales[i] = take
            elif take == 0 or take == wanted:
                for demand, sales, i in edges:
                    sales[i] = demand[i] if take else 0
            else:
                left = take
                remainders = []
                for n, (demand, sales, i) in enumerate(edges):
                    sales[i], remainder = divmod(take * demand[i], wanted)
                    left -= sales[i]
                    remainders.append((-remainder, n))
                for _, n in sorted(remainders)[:left]:
                    _, sales, i = edges[n]
                    sales[i] += 1
        scale = self.cfg["ratingDeltaScale"]
        # updateRatings groups sales in *first sale* encounter order. With three
        # overlapping zones this can change the last bit of the accumulated delta.
        self.zone_order.clear()
        for s in self.sale_store_order:
            for z, sales, i in self.zones_for_store[s]:
                if sales[i] and self.seen_zone[z] != self.tick:
                    self.zone_order.append(z)
                    self.seen_zone[z] = self.tick
        for z in self.zone_order:
            _, stores, _, sales = self.markets[z]
            if sum(q > 0 for q in sales) < 2:
                continue
            avg = java_sum(float(price[s]) * q for s, q in zip(stores, sales) if q) / sum(sales)
            if avg:
                for s, q in zip(stores, sales):
                    if q:
                        self.price_delta[s] += (q / self.sold[s]) * ((avg - price[s]) / avg) * scale
        target, reward, penalty = (self.cfg[k] for k in ("fulfillmentTarget", "fulfillmentRewardScale", "stockoutPenaltyScale"))
        lo, hi = self.cfg["minRating"], self.cfg["maxRating"]
        for s in self.trading:
            diff = self.sold[s] / self.demand[s] - target if self.demand[s] > 0 else 0.0
            delta = diff * (reward if diff >= 0 else penalty) + self.price_delta[s]
            rating[s] = min(hi, max(lo, rating[s] + delta))

    def _values(self):
        refunds = [0] * len(self.names)
        for c in self.live.values():
            refunds[c.team] += c.refund(self.tick, self.cfg["contractCancelPenaltyPercent"])
        inventory = [0] * len(self.names)
        for s, t in enumerate(self.owner):
            if t >= 0:
                inventory[t] += self.stock[s] * self.minimum
        scores = [b + v + r for b, v, r in zip(self.balance, inventory, refunds)]
        if any(s > LONG_MAX for s in scores):
            raise OverflowError("Score exceeds the supported range")
        return inventory, refunds, scores

    def standings(self):
        inventory, refunds, scores = self._values()
        rows = []
        for t, name in enumerate(self.names):
            rows.append(dict(teamName=name, teamId=self.ids[t], active=True, balance=self.balance[t],
                             totalRevenue=self.revenue[t], inventoryValue=inventory[t], contractRefundValue=refunds[t],
                             ownedStores=len(self.owned[t]), finalScore=scores[t]))
        rows.sort(key=lambda row: (-row["finalScore"], row["teamId"]))
        prev = None
        for i, row in enumerate(rows, 1):
            if row["finalScore"] != prev:
                rank, prev = i, row["finalScore"]
            row["rank"] = rank
        return rows

    def leaderboard(self):
        _, _, scores = self._values()
        order = sorted(range(len(scores)), key=lambda t: (-scores[t], self.ids[t]))
        return [dict(teamName=self.names[t], score=scores[t], balance=self.balance[t], totalRevenue=self.revenue[t],
                     classificationStatus="DNQ" if self.phase == "FINISHED" and not self.owned[t] else None,
                     dsqReason=None) for t in order]

    def contract_event(self, t, expired=0, cancelled=0):
        rows = []
        for c in self.live_by_team[t].values():
            p = self.suppliers[c.supplier]
            rows.append(dict(contractId=c.id, supplierId=p["id"], supplierName=p["name"],
                             storeId=self.stores[c.store]["id"], quantityPerTick=c.qty, offeredPrice=c.offer,
                             durationTicks=c.duration, startTick=c.start, endTick=c.end, status=c.status))
        event = {"contracts": rows}
        for key, ids in (("expired", self.expired[t][expired:]), ("cancelled", self.cancelled[t][cancelled:])):
            if ids:
                event[key] = sorted(ids)
        return event

    def inventory(self, s):
        return [dict(**SKU, quantity=self.stock[s])] if self.has_stock_row[s] else []

    def pricing(self, s):
        return [dict(**SKU, price=self.price[s])] if self.price[s] else []

    def market(self, t):
        return {"stores": [dict(storeId=self.stores[s]["id"], storeName=self.stores[s]["name"],
                                rating=self.rating[s], shelfCapacity=self.shelves[s], usedShelfSpace=self.stock[s],
                                inventory=self.inventory(s)) for s in sorted(self.owned[t])]}

    def zone_stats(self):
        return {"zones": [dict(zoneId=z["id"], zoneName=z["name"], population=z["population"],
                               stores=[dict(storeId=self.stores[s]["id"], storeName=self.stores[s]["name"],
                                            rating=self.rating[s], ownerTeam=self.owner_name(s)) for s in members])
                          for z, members in zip(self.zones, self.members)]}

    def owner_name(self, s):
        return None if self.owner[s] < 0 else self.names[self.owner[s]]

    def supplier_view(self):
        result = []
        for i, p in enumerate(self.suppliers):
            row = dict(SKU, id=p["id"], name=p["name"], capacityPerTick=self.capacity[i],
                       pricePerUnit=self.cost[i], usedCapacity=self.used[i], activeTeams=None)
            if self.view_cfg["playerSupplierAssociationsVisibility"]:
                row["activeTeams"] = sorted({self.names[c.team] for c in self.live.values() if c.supplier == i and c.start is not None})
            if self.view_cfg["exposeQueuedDemand"]:
                row["queuedQuantity"] = sum(c.qty for c in self.live.values() if c.supplier == i and c.start is None)
            result.append(row)
        return result

    def supplier_links(self):
        links = dict.fromkeys((c.supplier, c.store, c.team) for c in self.live.values() if c.start is not None)
        return [dict(supplierId=self.suppliers[p]["id"], storeId=self.stores[s]["id"],
                     teamName=self.names[t], status="ACTIVE") for p, s, t in links]

    def financials(self, s):
        total, summary = self.view_cfg["playerStoreRevenueVisibility"], self.view_cfg["playerStoreRevenueSummaryVisibility"]
        if not (total or summary):
            return None
        data = {"tick": self.tick}
        if total:
            data["totalRevenue"] = self.store_revenue[s]
        if summary:
            recent = sum(self.history[s][(self.tick - i) % 10] for i in range(5))
            data.update(windowTicks=5, recentRevenue=recent, previousRevenue=sum(self.history[s]) - recent)
        return data

    def detail(self, s, t):
        d = dict(id=self.stores[s]["id"], name=self.stores[s]["name"], rating=self.rating[s], owner=self.owner_name(s),
                 shelfCapacity=self.shelves[s], financials=self.financials(s))
        if t == self.owner[s] or self.view_cfg["publicStoreVisibility"]:
            d.update(pricing=self.pricing(s), inventory=self.inventory(s))
        return d

    @property
    def view_cfg(self):
        return DEFAULTS if self.phase == "FINISHED" else self.cfg

    def state(self, t, details=None):
        cfg = self.view_cfg
        keys = ("startingBalance", "roundDurationSeconds", "pollIntervalMs", "bidCooldownMs", "maxStoresPerTeam", "minBid", "maxBid")
        auction = {k: cfg[k if k == "startingBalance" else "auction" + k[0].upper() + k[1:]] for k in keys}
        stores = []
        for d in details if details is not None else (self.detail(s, t) for s in range(len(self.stores))):
            stores.append({k: d.get(k) for k in ("id", "name", "rating", "owner", "pricing", "financials")})
        state = dict(phase=self.phase, gameName=None if self.phase == "FINISHED" else cfg["name"], mapId=self.cfg["mapId"], auctionSettings=auction,
                     teamDisplayNames=dict(zip(self.names, self.names)), tick=self.tick,
                     storeRevenueVisible=cfg["playerStoreRevenueVisibility"],
                     storeRevenueSummaryVisible=cfg["playerStoreRevenueSummaryVisibility"],
                     supplierAssociationsVisible=cfg["playerSupplierAssociationsVisibility"], stores=stores,
                     zones=[{k: z[k] for k in ("id", "name", "population")} for z in self.zones])
        if self.phase == "LOBBY":
            state["lobbyTeams"] = [dict(name=n, displayName=n, connected=connected) for n,connected in zip(self.names,self.connected)]
        return state

    def results(self):
        stores = [dict(storeId=r["id"], storeName=r["name"], ownerTeamId=self.ids[self.owner[s]] if self.owner[s] >= 0 else None,
                       ownerTeamName=self.owner_name(s), rating=self.rating[s], inventory=self.inventory(s), prices=self.pricing(s))
                  for s, r in enumerate(self.stores)]
        suppliers = [dict(**SKU, supplierId=p["id"], supplierName=p["name"], capacityPerTick=self.capacity[i],
                          usedCapacity=self.used[i]) for i, p in enumerate(self.suppliers)]
        return dict(standings=self.standings(), stores=stores, suppliers=suppliers)


def validate_body(body, bid, sign):
    ids = ("roundId",) if bid else ("supplierId", "storeId") if sign else ()
    numbers = ("amount",) if bid else ("quantityPerTick", "offeredPrice", "durationTicks") if sign else ("price",)
    # Jackson reads present fields in wire order, then resolves absent record
    # arguments in declaration order. Bean Validation runs after deserialization.
    for key, value in body.items():
        if key in ids and value is None:
            continue
        if key in ids or key in numbers:
            max_value = (1 << 31) - 1 if key in ("quantityPerTick", "durationTicks") else LONG_MAX
            if type(value) is not int:
                return error(400, "Entity IDs must be integer JSON numbers" if key in ids else key + " must be an integer JSON number")
            if not -max_value - 1 <= value <= max_value:
                return error(400, "Request body must contain valid JSON")
        elif key in SKU and isinstance(value, (dict, list)):
            return error(400, "Request body must contain valid JSON")
    errors = {}
    for key in ids + numbers:
        value = body.get(key)
        if key in ids and value is None:
            errors[key] = key + " is required"
            continue
        if key not in body:
            return error(400, key + " must be an integer JSON number")
        if value < 1:
            errors[key] = (key + " must be positive" if key in ids else ("bid amount" if bid else key) + " must be at least 1")
        if key in ("price", "offeredPrice") and value > 1000000:
            errors[key] = key + " must not exceed 1000000"
    if not (bid or sign):
        for key in SKU:
            value = body.get(key)
            if value is not None and not isinstance(value, str):
                value = str(value).lower() if isinstance(value, bool) else str(value)
            if value is None or not value.strip():
                errors[key] = key + " is required"
            elif not re.fullmatch("[A-Z][A-Z0-9_]{1,19}", value):
                errors[key] = key + " must be an uppercase identifier (e.g. " + SKU[key] + ")"
    return (400, {"errors": errors}) if errors else None
