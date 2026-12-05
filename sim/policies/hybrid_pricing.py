"""Proven 2 auction and supply with Fable pricing.

Frozen from plan 6 genome g4ba641db43 (ours_v2 and atlas2.genome) and
fable_frozen. Kept self-contained for field source admission.
"""
from collections import Counter, defaultdict
from functools import lru_cache
from math import ceil, floor
from re import search

from .common import quote


# Proven 2 genes used by this hybrid and the corresponding v2 defaults.
SETTINGS = {
    "duration_fraction": 0.1,
    "demand_per_customer": 1.5,
    "elasticity_k": 3.0,
    "cancel_percent": 20,
    "price_limit": 1000000,
    "live_limit": 256,
    "contract_limit": 5000,
    "max_game_ticks": 100000,
    "probe_duration": True,
    "duration_goal": 32,
    "chunk_count": 4,
    "buffer_ticks": 0.2423,
    "flow_deadband": 0.0574,
    "retry_ticks": 2,
    "scarce_fraction": 0.1228,
    "hoard_ticks": 2,
    "horizon_prior": 500,
    "cash_reserve": 0.0391,
    "end_stop": 2,
    "unknown_members_per_zone": 4.0,
    "opening_duration": 3,
    "reserve_factor": 0.9591,
    "second_value_fraction": 0.54,
    "site_quantile": 0.7636,
    "qualify_lots_per_seeker": 1.2263,
    "bid_guard_ms": 150,
    "opening_bid": 8,
    "round_number_base": 10,
    "second_quantile": 0.891,
    "twin_discount": 0.9395,
    "cap1": 93879,
    "cap2": 98787,
    "first_split": 1.0,  # weight of a plausible second purchase when capping the first bid
}
DURATION_ERROR = r"duration must not exceed the limit of (\d+) ticks"

LO, HI = 0.5, 5.0
FULL, OUT, SCALE = 0.004, -0.04, 0.05
KAPPA, PSI, FLOOR_MULT = 0.3, 2.0, 1.05


def nearest(x):
    lower = floor(x)
    return lower + (x - lower >= .5)


def willing(pools, price, reservation):
    fraction = max(0., 1 - price / reservation)
    return sum(nearest(b * fraction) for b in pools)


def clamp_rating(rating):
    return LO if rating < LO else HI if rating > HI else rating


@lru_cache(maxsize=1024)
def crc32(data):
    """Reproduce Proven 2's auction tiebreak using allowed imports."""
    checksum = 0xffffffff
    for byte in data:
        checksum ^= byte
        for _ in range(8):
            checksum = (checksum >> 1) ^ (0xedb88320 if checksum & 1 else 0)
    return checksum ^ 0xffffffff


class Policy:
    tick_zero = True
    timers = (150,)

    def __init__(self, playing_ticks=None):
        self.p = SETTINGS | {"playing_ticks": playing_ticks}

    def reset(self, view):
        p = self.p
        self.name = view["me"]["teamName"]
        self.settings = view["auctionSettings"]
        self.shelves = {r["name"]: r["shelfCapacity"] for r in view["storeDetails"]}
        self.names = {s["id"]: s["name"] for s in view["stores"]}
        self.members = {}
        self.population = {z["name"]: z["population"] for z in view["zones"]}
        geometry = (view.get("map") or {}).get("data") or {}
        # Prefer the state endpoint's public memberships when it supplies them.
        for store in geometry.get("stores", ()):
            self.members[store["name"]] = tuple(
                z if isinstance(z, str) else z["name"] for z in store.get("zones", ())
            )
        public_members = defaultdict(list)
        for zone in view["zones"]:
            for sid in zone.get("storeIds") or ():
                if sid in self.names:
                    public_members[self.names[sid]].append(zone["name"])
        self.members.update((name, tuple(zones)) for name, zones in public_members.items())
        self.auctioned = set()
        self.batch = self.slot_choice = None
        self.slot = -1
        self.last_bid_ms = float("-inf")
        self.exposure = {}
        self.teams = {n: (self.settings["startingBalance"], 0) for n in view["teamDisplayNames"]}
        self.owners = {}
        self.blocked_until = {}
        self.congested_ticks = {}
        self.hoarded = set()
        self.last_tick = -1
        self.submissions = 0
        self.demand = p["demand_per_customer"]
        self.duration_limit = None
        self.probed = False
        self.contract_error = ""
        self.horizon = p["playing_ticks"] or p["horizon_prior"]
        self.reservation = 1.
        self.elasticity = p["elasticity_k"]
        self._suppliers(view)

        self.prev = None
        self.pest = {}
        self.sell = {}
        self.lastd = {}
        self.plan_flow = {}
        self.full_map = False

    def _suppliers(self, view):
        self.drills = sorted(view["suppliers"], key=lambda d: (d["pricePerUnit"], d["id"]))
        prices = [d["pricePerUnit"] for d in self.drills]
        self.minimum = min(prices, default=0)
        self.mean_list = sum(prices) / max(1, len(prices))
        self.reservation = max(1., self.elasticity * self.mean_list)
        self.free = {d["id"]: d["capacityPerTick"] - d["usedCapacity"] for d in self.drills}

    def _horizon(self, view, tick):
        p = self.p
        # The public rejection gives L, not T: floor(T*f)=L is only invertible to a range.
        error = self.contract_error or (view.get("contractError") or {}).get("error", "")
        self.contract_error = ""
        match = search(DURATION_ERROR, error)
        if match:
            self.duration_limit = int(match[1])
            if not p["playing_ticks"] and p["duration_fraction"] > 0:
                self.horizon = ceil(self.duration_limit / p["duration_fraction"])
        fraction = p["duration_fraction"]
        if tick == 0 and self.duration_limit and not p["playing_ticks"] and fraction > 0:
            self.horizon = max(1, ceil(self.duration_limit / fraction))
        # Surviving tick t proves T >= t+1; extend the forecast if the earlier prior expired.
        if not p["playing_ticks"] and tick >= self.horizon:
            self.horizon = max(2 * self.horizon, tick + p["horizon_prior"])
        lower = p["playing_ticks"] or max(p["horizon_prior"], tick + 1)
        self.limit = self.duration_limit or max(1, min(lower, floor(lower * fraction)))

    def _finances(self, view):
        if "leaderboard" in view:
            self.teams = {r["teamName"]: (r["balance"], r["totalRevenue"]) for r in view["leaderboard"]}

    # Proven 2 auction

    def _lot(self, lot, occupied, slots, owners):
        p = self.p
        name = lot["storeName"]
        if self.limit < 2:
            return 0., 0.
        share = 0.
        # Forecast occupied rivals by zone; our existing store loses 1/(n+1) of its share.
        for zone in self.members[name]:
            known = self.zone_counts[zone]
            rivals = occupied[zone]
            unknown = max(0., p["unknown_members_per_zone"] - known) if self.incomplete_map else 0
            others = rivals + (max(0, known - rivals - 1) + unknown) * self.occupancy
            pop = self.population.get(zone, self.mean_population)
            share += pop / (1 + others) * (1 - owners[zone] / max(1., others))
        if not self.members[name]:
            share = self.mean_population / max(1., p["unknown_members_per_zone"] * self.occupancy)
        # One activation tick is prepaid: marginal cost = offer*D/(D-1).
        d = max(2, min(p["opening_duration"], self.limit))
        cost = self.minimum * d / (d - 1)
        price = (self.reservation + cost) / 2
        units = min(lot["shelfCapacity"], max(0., share * self.demand * (1 - price / self.reservation)),
                    sum(self.free.values()) / max(1, slots))
        # When supply binds, the clearing price is R*(1-units/pool).
        if share > 0 and self.demand > 0:
            price = max(price, self.reservation * (1 - units / (share * self.demand)))
        return units * max(0., price - cost) * max(0, self.horizon - 2), units

    def _value_auction_batch(self, view, rounds):
        # Until settlement only highs and leaders change; cache the rest across cooldown slots.
        p, settings = self.p, self.settings
        self._finances(view)
        rows = view["stores"]
        self.owners = {r["id"]: r["owner"] for r in rows}
        counts = Counter(self.owners.values())
        self.owned_count = counts[self.name]
        store_cap = settings["maxStoresPerTeam"]
        self.cash = view["me"]["balance"]
        eligible = [n for n in self.teams if n != self.name and counts[n] < store_cap]
        self.richest = max((self.teams[n][0] for n in eligible), default=0)
        seekers = 1 + sum(counts[n] == 0 for n in eligible)
        self.remaining_lots = len(rows) - len(self.auctioned) + len(rounds)
        self.urgent = not self.owned_count and self.remaining_lots <= p["qualify_lots_per_seeker"] * seekers
        self.expected_slots = min(len(rows), len(self.teams) * store_cap)
        self.occupancy = self.expected_slots / max(1, len(rows))
        self.zone_counts = Counter(z for zones in self.members.values() for z in zones)
        self.occupied, self.our_zone_count = Counter(), Counter()
        for row in rows:
            if row["owner"]:
                for z in self.members.get(row["name"], ()):
                    self.occupied[z] += 1
                    self.our_zone_count[z] += row["owner"] == self.name
        self.incomplete_map = len(self.members) < len(rows)
        self.mean_population = sum(self.population.values()) / max(1, len(self.population))
        self._horizon(view, 0)
        # A slot stays occupied all game. Compare each OPEN with the other sites
        # on the public renderer, using the same traffic and shelf forecasts.
        future = []
        for name, shelf in self.shelves.items():
            if name in self.auctioned or name not in self.members:
                continue
            site = {"storeName": name, "shelfCapacity": shelf}
            value, _ = self._lot(site, self.occupied, self.expected_slots, self.our_zone_count)
            future.append(value)
        future.sort()
        self.alternative = future[floor((len(future) - 1) * p["site_quantile"])] if future else 0
        self.lot_values = {lot["roundId"]: self._lot(lot, self.occupied, self.expected_slots,
                                                     self.our_zone_count) for lot in rounds}

    def _auction_batch(self, view, rounds):
        base_quantile = self.p["site_quantile"]
        earned = any(s["owner"] == self.name for s in view["stores"])
        self.p["site_quantile"] = self.p["second_quantile"] if earned else base_quantile
        try:
            self._value_auction_batch(view, rounds)
        finally:
            self.p["site_quantile"] = base_quantile

    def _raw_auction_choice(self, rounds, now, deadline):
        p, settings = self.p, self.settings
        owned, cash = self.owned_count, self.cash
        store_cap = settings["maxStoresPerTeam"]
        if owned >= min(2, store_cap) or now - self.last_bid_ms < settings["bidCooldownMs"]:
            return None
        # In a qualification squeeze, a beaten bid is a fallback. Continue
        # looking for an affordable substitute while we lead no public lot.
        seeking = self.urgent and not any(lot["currentLeader"] == self.name for lot in rounds)
        exposure = {} if seeking else self.exposure
        reserved = sum(exposure.values())
        best = None
        for lot in rounds:
            rid, high = lot["roundId"], lot["currentHighBid"]
            if lot["currentLeader"] == self.name or lot.get("status") == "CLOSED":
                continue
            other_bids = len(exposure) - (rid in exposure)
            if owned + other_bids >= min(2, store_cap):
                continue
            value, units = self.lot_values[rid]
            if other_bids:
                projected = Counter(z for other in rounds if other["roundId"] != rid and
                                    other["roundId"] in exposure for z in self.members[other["storeName"]])
                value, units = self._lot(lot, self.occupied + projected, self.expected_slots,
                                         self.our_zone_count + projected)
            if not self.urgent and value < self.alternative:
                continue
            capital = ceil(p["reserve_factor"] * (self.owned_units + units + sum(
                self.pending_units[k] for k in exposure if k != rid))
                * self.minimum * min(self.limit, p["opening_duration"]))
            budget = cash - reserved + exposure.get(rid, 0)
            cap = budget - capital
            first = not owned and not other_bids
            last_chance = first and self.remaining_lots == len(rounds)
            if first:
                cap = max(cap, min(budget, max(settings["minBid"], p["opening_bid"])))
                if not self.urgent and store_cap > 1 and self.alternative:
                    # Split the available acquisition money by the earning power
                    # of this outpost and a plausible second purchase.
                    cap = floor(cap * value / (value + p["first_split"] * self.alternative))
            else:
                cap = min(cap, floor(value * p["second_value_fraction"]))
            ask = max(settings["minBid"], high + 1)
            if owned and not other_bids and cap < ask and value > 0:
                # The full opening order does not fit after another purchase.
                # Reserve a profitable seed order for the actual traffic at both
                # shops; early receipts can pay for the rest of the flow.
                owned_flow = 0
                for sid, owner in self.owners.items():
                    if owner == self.name:
                        name = self.names[sid]
                        others = self.occupied - Counter(self.members.get(name, ()))
                        site = {"storeName": name, "shelfCapacity": self.shelves[name]}
                        _, flow = self._lot(site, others, self.expected_slots, Counter())
                        owned_flow += flow
                price = (self.reservation + self.minimum) / 2
                if price > self.minimum:
                    term = min(self.limit, floor(price / (price - self.minimum)) + 1)
                    seed_cash = ceil(p["reserve_factor"] * (owned_flow + units) * self.minimum * term)
                    cap = min(max(cap, budget - seed_cash), floor(value * p["second_value_fraction"]))
            if last_chance and len(rounds) == 1 and high >= cap:
                cap = budget
            legal = min(settings["maxBid"], max(settings["minBid"], self.richest + 1), cap)
            if legal < ask:
                continue
            # Open cheaply. Use a single decisive counter for a selected site.
            # When qualification is at risk act on the first affordable quote.
            if high and not self.urgent and now + settings["bidCooldownMs"] + p["bid_guard_ms"] < deadline:
                continue
            if high or (last_chance and len(rounds) == 1):
                bid = legal
            else:
                bid = min(legal, max(ask, p["opening_bid"]))
            if bid % p["round_number_base"] == 0 and not last_chance:
                if bid < legal:
                    bid += 1
                elif bid > ask:
                    bid -= 1
            if bid < ask or (not first and bid >= value):
                continue
            tie = crc32((self.name + lot["storeName"]).encode())
            # Insurance first seeks an uncontested lot, then the best return
            # per credit of visible competition among the available bids.
            priority = value / ask if seeking and len(rounds) > 1 else value - bid
            candidate = (priority, tie, rid, bid, units)
            if best is None or candidate > best:
                best = candidate
        if best:
            _, _, rid, bid, units = best
            self.pending_units[rid] = units
            return rid, bid
        return None

    def _auction_choice(self, rounds, now, deadline):
        bid = self._raw_auction_choice(rounds, now, deadline)
        if bid is None:
            return None
        rid, amount = bid
        lot = next(lot for lot in rounds if lot["roundId"] == rid)
        high = lot["currentHighBid"]
        if not self.urgent and len(rounds) == 1 and high:
            zones = set(self.members.get(lot["storeName"], ()))
            shelf = self.shelves[lot["storeName"]]
            twins = sum(1 for name, members in self.members.items()
                        if name not in self.auctioned and zones and set(members) == zones
                        and self.shelves[name] >= shelf)
            if twins:
                amount = int(amount / (1 + self.p["twin_discount"] * min(2, twins)))
        cap = self.p["cap1"] if self.owned_count == 0 else self.p["cap2"]
        amount = min(amount, cap)
        if amount <= high or amount < self.settings["minBid"]:
            return None
        return rid, amount

    def on_auction(self, view):
        current = view["auction"]
        if not current:
            return None
        rounds = view.get("auctions") or [current]
        deadline = current["endsAtEpochMs"]
        batch = (deadline, rounds[0]["roundId"])
        if batch != self.batch:
            self.batch = batch
            self.exposure = {}
            self.pending_units = {}
            self.slot = -1
            self.owned_units = 0
            for lot in rounds:
                self.members[lot["storeName"]] = tuple(lot["zoneNames"])
                self.auctioned.add(lot["storeName"])
            for store in view["stores"]:
                if store["owner"] != self.name:
                    continue
                self.owned_units += min(self.shelves[store["name"]], sum(self.population.get(z, 0)
                    for z in self.members.get(store["name"], ())) * self.demand /
                    max(1, self.p["unknown_members_per_zone"]) / 2)
            self._auction_batch(view, rounds)
        # The runner visits the whole batch once per cooldown. A live adapter can supply nowMs.
        if current["roundId"] == rounds[0]["roundId"]:
            self.slot += 1
            self.now = view.get("nowMs", deadline - self.settings["roundDurationSeconds"] * 1000
                                + self.slot * self.settings["bidCooldownMs"])
            self.slot_choice = None
            if self.now < deadline and self.now <= deadline - self.p["bid_guard_ms"]:
                self.slot_choice = self._auction_choice(rounds, self.now, deadline)
        if self.slot_choice and self.slot_choice[0] == current["roundId"]:
            rid, bid = self.slot_choice
            self.before_bid = self.exposure.get(rid)
            self.exposure[rid] = bid
            self.last_bid_ms = self.now
            self.slot_choice = None
            return bid
        return None

    def on_bid_result(self, rid, amount, status):
        # Admission failure leaves any earlier accepted fallback bid on this lot outstanding.
        if status != 200 and self.exposure.get(rid) == amount:
            if self.before_bid is None:
                self.exposure.pop(rid)
            else:
                self.exposure[rid] = self.before_bid

    def on_response(self, action, status, body):
        if status == 400 and body and action.get("type") == "contract":
            error = str(body.get("error", ""))
            if search(DURATION_ERROR, error):
                self.contract_error = error

    # Proven 2 supply

    def _order(self, sid, quantity, target, tick, remaining, budget, free, contracts, actions):
        p = self.p
        if remaining <= p["end_stop"]:
            return 0
        budget = int(budget * (1 - p["cash_reserve"]))
        start = len(actions)
        spent = self._place_orders(sid, quantity, target, tick, remaining, budget, free, contracts, actions)
        groups = defaultdict(list)
        for a in actions[start:]:
            if a.get("type") == "contract":
                groups[a["supplierId"]].append(a)
        listed = {d["id"]: d["pricePerUnit"] for d in self.drills}
        for supplier, chunks in groups.items():
            if len(chunks) < 2:
                continue
            price = listed[supplier]
            duration = chunks[0]["durationTicks"]
            gross = sum(a["quantityPerTick"] * a["offeredPrice"] for a in chunks)
            units = sum(a["quantityPerTick"] for a in chunks)
            insured = min(chunks, key=lambda a: a["quantityPerTick"])
            allowance = gross - units * price + (budget - spent) // duration
            extra = min(3, self.p["price_limit"] - price, allowance // insured["quantityPerTick"])
            if extra < 2 or price + extra >= target:
                continue
            for a in chunks:
                a["offeredPrice"] = price + extra if a is insured else price
            spent += (units * price + extra * insured["quantityPerTick"] - gross) * duration
        return spent

    def _place_orders(self, sid, quantity, target, tick, remaining, budget, free, contracts, actions):
        p = self.p
        if quantity <= 0 or remaining < 2 or self.limit < 2:
            return 0
        initial_budget = budget
        drills = [d for d in self.drills if free[d["id"]] > 0 and
                  self.blocked_until.get(d["id"], 0) <= tick]
        # Sustained rival occupancy is indistinguishable from hoarding. Prefer an equally cheap clear drill.
        drills.sort(key=lambda d: (d["pricePerUnit"], d["id"] in self.hoarded))
        # At T+1 the extra paid tick buys a two-tick refund; compare integer penalty against its cost.
        for index, drill in enumerate(drills):
            if quantity <= 0:
                break
            key, listed = drill["id"], drill["pricePerUnit"]
            q = min(quantity, free[key])
            duration = min(self.limit, p["duration_goal"], remaining)
            if remaining < min(self.limit, p["duration_goal"]) and 2 * p["cancel_percent"] < 100:
                duration += 1
            if listed <= 0:
                continue
            # D*(p-o)>p pays for the lost activation tick; buy fewer units if cash limits D.
            min_profitable = floor(target / (target-listed)) + 1 if target > listed else duration
            duration = min(duration, max(2, min_profitable, budget // (quantity * listed)))
            if duration < 2:
                break
            # A premium helps only against queued contracts; active allocations cannot be displaced.
            trading_houses = len(self.owner_count) - (None in self.owner_count)
            rival_used = drill["usedCapacity"] - self.own_used[key]
            if "queuedQuantity" in drill:
                contenders = drill["queuedQuantity"]
            elif not contracts:
                contenders = q * max(0, trading_houses - 1)
            else:
                contenders = rival_used * p["scarce_fraction"]
            # Estimated fraction of this leg that loses the fit test at list price.
            at_risk = min(1., max(0., (q + contenders - free[key]) / q))
            scarce = at_risk > 0 or key in self.hoarded
            deliveries = min(duration, remaining) - 1
            # A +1 costs D per unit. Lost priority costs either missing sales or the fallback's markup.
            lost_margin = max(0, target * deliveries - listed * duration)
            fallback_loss = lost_margin
            if index + 1 < len(drills):
                backup = drills[index+1]
                covered = min(1., free[backup["id"]] / q)
                extra = (backup["pricePerUnit"] - listed) * duration
                fallback_loss = covered * min(lost_margin, extra) + (1 - covered) * lost_margin
            premium = int(at_risk * fallback_loss > duration and listed < p["price_limit"])
            offer = listed + premium
            q = min(q, budget // (offer * duration))
            net = q * offer * duration
            if duration > remaining:
                unused = 2 * q * offer
                net -= unused - unused * p["cancel_percent"] // 100
            if net >= q * target * deliveries:
                continue
            # Split the requested flow geometrically; the small tail fits behind a rival's winning leg.
            parts = p["chunk_count"] if scarce or not contracts else 1
            for part in range(parts):
                if not q or self.submissions >= p["contract_limit"] or self.live_planned >= p["live_limit"]:
                    break
                chunk = q if part + 1 == parts else ceil(q / 2)
                actions.append(dict(type="contract", storeId=sid, supplierId=key, offeredPrice=offer,
                                    quantityPerTick=chunk, durationTicks=duration))
                self.live_planned += 1
                self.submissions += 1
                budget -= chunk * offer * duration
                quantity -= chunk
                free[key] -= chunk
                q -= chunk
        return initial_budget - budget

    # Fable pricing

    def harvest(self, customers, shelf, cost):
        """Best profit per tick from this many customers: closed form with the shelf cap."""
        b = self.demand * customers
        if b <= 0:
            return 0.0
        r = self.reservation
        q = b * (r - cost) / (2 * r)
        if q <= shelf:
            return b * (r - cost) ** 2 / (4 * r)
        return max(0.0, shelf * (r * (1 - shelf / b) - cost))

    def observe(self, rating):
        """Recover rivals' prices of the last tick from the rating steps everyone can see."""
        prev = self.prev
        r0, base, myq = prev["rating"], prev["base"], prev["myq"]
        r, mine = self.reservation, set(self.mine)
        info = {}
        for j in self.owner:
            if j in mine:
                continue
            d = rating[j] - r0[j]
            if rating[j] <= LO + 1e-12 or rating[j] >= HI - 1e-12:
                continue                                    # clipped step: keep the last estimate
            if abs(d) < 1e-12:
                self.sell[j], self.lastd[j] = False, 0.0
            elif abs(d - OUT) < 1e-9:
                self.sell[j], self.lastd[j] = False, OUT
            else:
                self.sell[j], self.lastd[j] = True, d
                info[j] = (d - FULL) / SCALE
        if not info:
            return
        pest, sell = self.pest, self.sell
        for _ in range(6):
            qty, tot, val, cnt = {}, {}, {}, {}
            for z, ms in self.trading.items():
                q_sum = v_sum = 0.0
                n = 0
                for j in ms:
                    if j in mine:
                        q = myq.get((j, z), 0)
                        p = prev["price"][j]
                    elif sell[j]:
                        p = pest[j]
                        q = nearest(base.get((j, z), 0) * max(0.0, 1 - p / r))
                    else:
                        continue
                    if q > 0:
                        qty[j, z] = q
                        q_sum += q
                        v_sum += q * p
                        n += 1
                tot[z], val[z], cnt[z] = q_sum, v_sum, n
            moved = 0.0
            for j, target in info.items():
                sold = 0
                for z in self.tz[j]:
                    sold += qty.get((j, z), 0)
                if sold <= 0:
                    pest[j] = max(1.0, pest[j] - 2.0)       # priced out in the model, yet it sells
                    moved += 2.0
                    continue
                wsum = inv = 0.0
                for z in self.tz[j]:
                    q = qty.get((j, z), 0)
                    if q and cnt[z] >= 2 and val[z] > 0:
                        w = q / sold
                        wsum += w
                        inv += w * tot[z] / val[z]
                if inv <= 0:
                    continue
                new = (wsum - target) / inv
                new = 1.0 if new < 1.0 else r - 0.5 if new > r - 0.5 else new
                moved += abs(new - pest[j])
                pest[j] += 0.7 * (new - pest[j])
            if moved < 0.05:
                break

    def evaluate(self, sid, rating, base, available, inflow, cost, weight, rho,
                 others, fixed, outside_steps, lowest):
        """Score the same prices for an unconstrained order and today's stocked shelf."""
        r = self.reservation
        zones = self.tz[sid]
        shelf = self.shelf[sid]
        wanted = stocked = None
        best_wanted = best_stocked = float("-inf")
        top = min(self.p["price_limit"], ceil(r) - 1)
        zone_index = {z: i for i, z in enumerate(dict.fromkeys(z for s in self.mine for z in self.tz[s]))}
        zone_ratings = [sum(rating[j] for j in self.trading[z]) for z in zone_index]
        customers = {s: [(zone_index[z], self.population[z]) for z in self.tz[s]] for s in self.mine}
        rivals = tuple(outside_steps)
        rival_index = {j: i for i, j in enumerate(rivals)}
        rival_ratings = [rating[j] for j in rivals]
        rival_zones = [tuple(zone_index[z] for z in self.tz[j] if z in zone_index) for j in rivals]
        baseline_steps = [outside_steps[j] for j in rivals]
        zone_inputs = []
        for z in zones:
            exposure = [(rival_index[j], SCALE * q / sold, p) for j, q, sold, p in fixed[z] if q > 0]
            zone_inputs.append((base[sid, z], others[z],
                                [(index, share, share * p) for index, share, p in exposure]))
        base_rating = rating[sid]

        def future(price, demand_by_zone, demand, sold):
            ratio = sold / demand
            diff = ratio - 0.8
            step = diff * (0.02 if diff >= 0 else 0.05)
            rival_steps = [0.0] * len(rivals)
            for wanted, (_, (units, value, sellers), entries) in zip(demand_by_zone, zone_inputs):
                q = wanted * ratio
                if q <= 0 or sellers < 1 or units <= 0:
                    continue
                average = (value + q * price) / (units + q)
                step += (q / sold) * (average - price) / average * SCALE
                inverse = 1 / average
                for index, share, weighted_price in entries:
                    rival_steps[index] += share - weighted_price * inverse
            totals = zone_ratings.copy()
            own_rating = clamp_rating(base_rating + step)
            for zone, _ in customers[sid]:
                totals[zone] += own_rating - base_rating
            for previous, baseline, drift, affected in zip(
                rival_ratings, baseline_steps, rival_steps, rival_zones
            ):
                delta = clamp_rating(previous + (baseline + drift)) - previous
                if delta:
                    for zone in affected:
                        totals[zone] += delta
            profit = 0.0
            for store in self.mine:
                new_rating = own_rating if store == sid else rating[store]
                reach = sum(pop * new_rating / totals[zone] for zone, pop in customers[store])
                profit += self.harvest(reach, self.shelf[store], cost)
            return rho * profit

        # A dense overlap multiplies the cost of each candidate. On those maps,
        # sample the full range and refine both winners using the same score.
        levels = top - lowest + 1
        links = sum(len(entries) for _, _, entries in zone_inputs) + sum(map(len, rival_zones))
        stride = max(1, ceil(levels / 256), ceil(levels * links / 1250))

        def score_prices(prices):
            nonlocal wanted, stocked, best_wanted, best_stocked
            for price in prices:
                fraction = max(0.0, 1 - price / r)
                by_zone = [nearest(pool * fraction) for pool, _, _ in zone_inputs]
                demand = sum(by_zone)
                if not demand:
                    continue
                per_unit = weight * (price - cost)
                full_value = future(price, by_zone, demand, demand) if rho else 0.0
                target_score = per_unit * demand + full_value
                if wanted is None or (target_score, -price) > (best_wanted, -wanted):
                    wanted, best_wanted = price, target_score
                if not available:
                    continue
                sold = min(available, demand)
                waste = max(0, inflow - (shelf - available + sold))
                stock_value = full_value if sold == demand or not rho else future(price, by_zone, demand, sold)
                stocked_score = per_unit * sold - cost * waste + stock_value
                if stocked is None or (stocked_score, -price) > (best_stocked, -stocked):
                    stocked, best_stocked = price, stocked_score

        score_prices(range(lowest, top + 1, stride))
        if stride > 1:
            score_prices((top,))
            nearby = set()
            for winner in (wanted, stocked):
                if winner is not None:
                    first = max(lowest, winner - stride + 1)
                    last = min(top, winner + stride - 1)
                    step = max(1, ceil((last - first + 1) / 24))
                    nearby.update(range(first, last + 1, step))
            score_prices(price for price in sorted(nearby) if (price - lowest) % stride and price != top)
        return wanted, stocked

    def _trading_map(self, view):
        stats = (view.get("zone-stats") or {}).get("zones", ())
        if self.prev is not None and (self.full_map or not stats):
            return
        if stats:
            memberships = defaultdict(list)
            for zone in stats:
                name = zone["zoneName"]
                self.population[name] = zone["population"]
                for store in zone["stores"]:
                    memberships[store["storeName"]].append(name)
            self.members.update(memberships)
            self.full_map = True
        self.owner = {row["id"]: row["owner"] for row in view["stores"] if row["owner"]}
        self.owner_count = Counter(self.owner.values())
        self.mine = sorted(sid for sid, owner in self.owner.items() if owner == self.name)
        self.tz = {sid: self.members.get(self.names[sid], ()) for sid in self.owner}
        self.trading = defaultdict(list)
        for sid, zones in self.tz.items():
            for zone in zones:
                self.trading[zone].append(sid)
        self.shelf = {sid: self.shelves[self.names[sid]] for sid in self.owner}
        for sid in self.owner:
            self.pest.setdefault(sid, (self.reservation + self.minimum) / 2)
            self.sell.setdefault(sid, False)
            self.lastd.setdefault(sid, 0.0)

    def _market_prices(self, view, stores, available, remaining, contracts):
        """Read hidden quotes from rating steps, then price the stock and target flow."""
        tick = view["tick"]
        rating = {row["id"]: row["rating"] for row in view["stores"] if row["id"] in self.owner}
        previous = self.prev
        if previous is not None and previous["tick"] == tick - 1:
            myq = {}
            for store in stores:
                sid = store["storeId"]
                sold = previous["avail"][sid] - store["usedShelfSpace"]
                demand_by_zone = previous["dz"][sid]
                demand = sum(demand_by_zone.values())
                if demand > 0 and sold > 0:
                    myq.update(((sid, z), d * sold / demand) for z, d in demand_by_zone.items())
            previous["myq"] = myq
            self.observe(rating)

        base = {}
        for zone, members in self.trading.items():
            total = sum(rating[sid] for sid in members)
            population = self.population[zone]
            for sid in members:
                customers = nearest(population * rating[sid] / total) if total > 0 else population // len(members)
                base[sid, zone] = nearest(customers * self.demand)
        reservation = self.reservation
        # Fable weights current profit more when the contract book is still short.
        list_cost = next((d["pricePerUnit"] for d in self.drills if self.free[d["id"]] >= 20),
                         self.drills[-1]["pricePerUnit"] if self.drills else self.minimum)
        projected = Counter()
        book = 0
        for contract in contracts:
            time_left = contract["endTick"] - tick - 1
            if time_left > 0:
                quantity = contract["quantityPerTick"]
                projected[contract["storeId"]] += quantity
                book += quantity * contract["offeredPrice"] * time_left
        need_book = sum(self.plan_flow.values()) * list_cost * min(self.limit, max(1, remaining - 1))
        cash = view["me"]["balance"]
        shortfall = max(0.0, 1 - 2 * (cash + book) / need_book) if need_book > 0 else 1.0
        weight = 1 + PSI * shortfall
        rho = KAPPA * max(0, remaining - 1)
        dmax = min(self.limit, remaining)
        typical = max(4, min(dmax, 12 if shortfall > 0.3 else self.limit))
        cost = list_cost * typical / (typical - 1) if dmax >= 3 else self.minimum
        lowest = max(1, ceil(cost * FLOOR_MULT))
        shield = min(self.p["price_limit"], ceil(reservation) + 1)

        # Estimate each rival's sales by zone without access to its stock.
        qty, sold_all, rival_zones = {}, {}, {}
        rivals = self.owner.keys() - set(self.mine)
        for sid in self.owner:
            if sid not in rivals:
                continue
            sold = 0
            if self.sell[sid]:
                fraction = max(0.0, 1 - self.pest[sid] / reservation)
                for zone in self.tz[sid]:
                    q = nearest(base[sid, zone] * fraction)
                    if q:
                        qty[sid, zone] = q
                        sold += q
                        units, value, sellers = rival_zones.get(zone, (0, 0.0, 0))
                        rival_zones[zone] = (units + q, value + q * self.pest[sid], sellers + 1)
            sold_all[sid] = sold

        actual, target, demand_by_store, my_now = {}, {}, {}, {}
        for sid in sorted(self.mine, key=lambda i: -sum(base[i, z] for z in self.tz[i])):
            zones = self.tz[sid]
            others, fixed = {}, {}
            for zone in zones:
                units = value = sellers = 0
                rows = []
                for other in self.trading[zone]:
                    if other in my_now:
                        price, planned = my_now[other]
                        q = planned[zone]
                    elif other in rivals:
                        q, price = qty.get((other, zone), 0), self.pest[other]
                        rows.append((other, q, sold_all[other] if q > 0 else 1, price))
                    else:
                        continue
                    if q > 0:
                        units += q
                        value += q * price
                        sellers += 1
                others[zone], fixed[zone] = (units, value, sellers), rows

            constant_steps = self._outside_steps(zones, fixed, qty, sold_all, rival_zones)
            want, now = self.evaluate(sid, rating, base, available[sid], projected[sid],
                                      cost, weight, rho, others, fixed, constant_steps, lowest)
            price = actual[sid] = now if now is not None else shield
            target[sid] = want
            fraction = max(0.0, 1 - price / reservation)
            demand = demand_by_store[sid] = {zone: nearest(base[sid, zone] * fraction) for zone in zones}
            total = sum(demand.values())
            ratio = min(available[sid], total) / total if total else 0
            my_now[sid] = (price, {z: d * ratio for z, d in demand.items()})
            self.plan_flow[sid] = willing(
                (base[sid, z] for z in zones), want, reservation
            ) if want is not None else 0
        self.prev = dict(tick=tick, rating=rating, base=base, price=actual, avail=available,
                         dz=demand_by_store)
        return actual, target

    def _outside_steps(self, own_zones, fixed, qty, sold_all, rival_zones):
        """Rating drift from zones that the current shop's price cannot affect."""
        steps = {}
        for rows in fixed.values():
            for sid, q, sold, price in rows:
                if sid in steps:
                    continue
                if not self.sell[sid]:
                    steps[sid] = self.lastd[sid]
                    continue
                step = FULL
                for zone in self.tz[sid]:
                    if zone in own_zones or not (q_zone := qty.get((sid, zone), 0)):
                        continue
                    units, value, sellers = rival_zones[zone]
                    if sellers >= 2 and value > 0:
                        average = value / units
                        step += (q_zone / sold_all[sid]) * (average - price) / average * SCALE
                steps[sid] = step
        return steps

    def on_tick(self, view):
        p = self.p
        phase, tick = view["phase"], view["tick"]
        if phase not in ("PLAYING", "AUCTION"):
            return []
        stores = view["market"]["stores"]
        if not stores:
            return []
        own_ids = {s["storeId"] for s in stores}
        prices = {r["id"]: r["pricing"][0]["price"] for r in view["stores"]
                  if r["id"] in own_ids and r.get("pricing")}
        if phase == "AUCTION":
            return [quote(sid, p["price_limit"]) for sid in sorted(own_ids)
                    if prices.get(sid) != p["price_limit"]]
        if tick <= self.last_tick:
            return []
        self._horizon(view, tick)
        remaining = max(1, self.horizon - tick)
        self._suppliers(view)
        self._trading_map(view)

        contracts = view["contracts"]["contracts"]
        self.live_planned = len(contracts)
        free = self.free.copy()
        incoming, following, self.own_used = Counter(), Counter(), Counter()
        actions = []
        for contract in contracts:
            supplier = contract["supplierId"]
            quantity = contract["quantityPerTick"]
            if contract["status"] == "ACTIVE":
                sid = contract["storeId"]
                incoming[sid] += quantity
                if contract["endTick"] >= tick + 2:
                    following[sid] += quantity
                self.own_used[supplier] += quantity
            elif contract["status"] == "QUEUED":
                if tick > contract["endTick"] - contract["durationTicks"]:
                    actions.append(dict(type="cancel", contractId=contract["contractId"]))
                    self.blocked_until[supplier] = tick + p["retry_ticks"]
                else:
                    free[supplier] = max(0, free[supplier] - quantity)
        self.hoarded.clear()
        for drill in self.drills:
            supplier = drill["id"]
            rival_load = drill["usedCapacity"] - self.own_used[supplier]
            if rival_load >= (1 - p["scarce_fraction"]) * drill["capacityPerTick"]:
                self.congested_ticks[supplier] = self.congested_ticks.get(supplier, 0) + 1
            else:
                self.congested_ticks[supplier] = 0
            if self.congested_ticks[supplier] >= p["hoard_ticks"]:
                self.hoarded.add(supplier)
        available = {s["storeId"]: min(s["shelfCapacity"], s["usedShelfSpace"] + incoming[s["storeId"]])
                     for s in stores}
        actual, target = self._market_prices(view, stores, available, remaining, contracts)
        duration = max(2, min(self.limit, p["duration_goal"], remaining))
        orders = []
        for store in stores:
            sid, shelf = store["storeId"], store["shelfCapacity"]
            if prices.get(sid) != actual[sid]:
                actions.append(quote(sid, actual[sid]))
            if target[sid] is None:
                continue
            carry = max(0, available[sid] - sum(self.prev["dz"][sid].values()))
            sales = min(shelf, self.plan_flow[sid])
            buffer = min(shelf - sales, sales * p["buffer_ticks"]) if remaining > duration else 0
            flow = ceil(sales + (buffer - carry) / (duration - 1))
            need = max(0, min(shelf - carry, flow) - following[sid])
            if following[sid] and need <= sales * p["flow_deadband"]:
                need = 0
            if need > 0:
                orders.append((sid, need, target[sid]))

        cash = view["me"]["balance"]
        volume = sum(q for _, q, _ in orders)
        for sid, quantity, price in orders:
            budget = cash * quantity // volume
            cash -= self._order(sid, quantity, price, tick, remaining, budget, free, contracts, actions)
            volume -= quantity
        if p["probe_duration"] and not self.probed and self.duration_limit is None and self.drills:
            drill = self.drills[0]
            actions.append(dict(type="contract", storeId=stores[0]["storeId"], supplierId=drill["id"],
                                offeredPrice=drill["pricePerUnit"], quantityPerTick=1,
                                durationTicks=p["max_game_ticks"] + 1))
            self.probed = True
        self.last_tick = tick
        return actions


class Firm(Policy):
    """Challenger: keeps less money back for a second outpost when bidding for the first."""

    def __init__(self, playing_ticks=None):
        super().__init__(playing_ticks)
        self.p = self.p | {"first_split": 0.4}
