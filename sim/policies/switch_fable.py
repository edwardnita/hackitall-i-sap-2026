"""Proven 2 auction with the switch study's Fable trading rule.

Frozen from the Plan 7 Proven 2 genes (g4ba641db43), atlas2/genome.py,
versions/ours_v2.py and fable_frozen.py. Both implementations travel with the
policy so it can also run as a single admitted policy using only common.
"""
from collections import ChainMap, Counter, defaultdict
from functools import lru_cache
from math import ceil, floor
import re

from .common import order, quote


# Proven 2, including its original auction timing and fallback trading.
@lru_cache(maxsize=1024)
def crc32(data):
    """Reproduce Proven 2's auction tiebreak using allowed imports."""
    checksum = 0xffffffff
    for byte in data:
        checksum ^= byte
        for _ in range(8):
            checksum = (checksum >> 1) ^ (0xedb88320 if checksum & 1 else 0)
    return checksum ^ 0xffffffff


_PROVEN_GENES = {'outposts': 2,
 'site_quantile': 0.7636,
 'second_quantile': 0.891,
 'second_value_fraction': 0.54,
 'qualify_lots_per_seeker': 1.2263,
 'opening_bid': 8,
 'cap1': 93879,
 'cap2': 98787,
 'twin_discount': 0.9395,
 'bid_timing': 'v2',
 'reserve_factor': 0.9591,
 'opening_duration': 3,
 'duration_goal': 32,
 'chunk_count': 4,
 'buffer_ticks': 0.2423,
 'flow_deadband': 0.0574,
 'scarce_fraction': 0.1228,
 'ladder': 1,
 'cash_reserve': 0.0391,
 'price_mult': 1.0008,
 'build_discount': 0.1091,
 'build_horizon': 175.2826,
 'harvest_ticks': 38.3809,
 'dump_ratio': 0.5499,
 'rating_value_ticks': 101.4369,
 'end_stop': 2,
 'horizon_prior': 500}

OURS_KEYS = ("site_quantile", "second_value_fraction", "qualify_lots_per_seeker", "opening_bid",
             "reserve_factor", "opening_duration", "duration_goal", "chunk_count", "buffer_ticks",
             "flow_deadband", "scarce_fraction", "build_discount", "build_horizon", "harvest_ticks",
             "dump_ratio", "rating_value_ticks", "horizon_prior")


_PROVEN_DEFAULTS = {
    # Announcements/engine priors. An adapter may forward the public contract error.
    "playing_ticks": None, "max_duration": None, "horizon_prior": 50,
    "duration_fraction": .1, "demand_per_customer": 1.5, "elasticity_k": 3.,
    "rating_min": .5, "rating_max": 5., "fill_target": .8,
    "reward_scale": .02, "stockout_scale": .05, "price_scale": .05,
    "cancel_percent": 20, "price_limit": 1_000_000, "live_limit": 256,
    "contract_limit": 5000, "max_game_ticks": 100_000, "probe_duration": True,
    # Acquisition, operations and estimation knobs.
    "unknown_members_per_zone": 4., "opening_duration": 5,
    "reserve_factor": 1.1, "second_value_fraction": .55,
    "site_quantile": .75, "qualify_lots_per_seeker": 1.25,
    "bid_guard_ms": 150, "opening_bid": 11, "round_number_base": 10,
    "build_horizon": 180, "harvest_ticks": 40, "build_discount": .12,
    "dump_ratio": .65, "dump_probe_ticks": 4, "rating_value_ticks": 100,
    "duration_goal": 32, "chunk_count": 3, "buffer_ticks": .65,
    "flow_deadband": .08, "retry_ticks": 2, "calibration_price_gap": .12,
    "scarce_fraction": .12, "hoard_ticks": 2, "rating_epsilon": 1e-12,
}


def nearest(x):
    lower = floor(x)
    return lower + (x - lower >= .5)


def willing(pools, price, reservation):
    fraction = max(0., 1 - price / reservation)
    return sum(nearest(b * fraction) for b in pools)


class _ProvenBase:
    tick_zero = True

    def __init__(self, params=None):
        self.p = _PROVEN_DEFAULTS | (params or {})

    def reset(self, view):
        p = self.p
        self.name = view["me"]["teamName"]
        self.settings = view["auctionSettings"]
        self.shelves = {r["name"]: r["shelfCapacity"] for r in view["storeDetails"]}
        self.names = {s["id"]: s["name"] for s in view["stores"]}
        self.members = {}
        self.population = {z["name"]: z["population"] for z in view["zones"]}
        geometry = (view.get("map") or {}).get("data") or {}
        for s in geometry.get("stores", []):
            self.members[s["name"]] = tuple(s.get("zones", ()))
        self.auctioned = set()
        self.timers = (p["bid_guard_ms"],)
        self.batch = self.slot_choice = None
        self.slot = -1
        self.last_bid_ms = float("-inf")
        self.exposure = {}
        self.teams = {n: (self.settings["startingBalance"], 0) for n in view["teamDisplayNames"]}
        self.revenue_change = {}
        self.owners = {}
        self.ratings = {}
        self.previous = {}
        self.sales = {}
        self.zone_average = {}
        self.rival_price = {}
        self.blocked_until = {}
        self.congested_ticks = {}
        self.hoarded = set()
        self.dump_until = {}
        self.dump_anchor = {}
        self.last_tick = -1
        self.submissions = 0
        self.sample = None
        self.demand = p["demand_per_customer"]
        self.duration_limit = p["max_duration"]
        self.probed = False
        self.horizon = p["playing_ticks"] or p["horizon_prior"]
        self.reservation = 1.
        self.elasticity = p["elasticity_k"]
        self._suppliers(view)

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
        error = view.get("contractError") or {}
        match = re.search(r"duration must not exceed the limit of (\d+) ticks", error.get("error", ""))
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
        if "leaderboard" not in view:
            self.revenue_change = {}
            return
        previous = self.teams
        self.teams = {r["teamName"]: (r["balance"], r["totalRevenue"]) for r in view["leaderboard"]}
        self.revenue_change = {n: rev - previous.get(n, (bal, rev))[1]
                               for n, (bal, rev) in self.teams.items()}

        # Net contract debits in a playing interval equal revenue growth minus cash growth.
        self.net_spend = {n: self.revenue_change[n] - (bal - previous.get(n, (bal, rev))[0])
                          for n, (bal, rev) in self.teams.items()}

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

    def _auction_batch(self, view, rounds):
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

    def _auction_choice(self, rounds, now, deadline):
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
                    cap = floor(cap * value / (value + self.alternative))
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

    def _calibrate(self, customers, price, sold, pools):
        p = self.p
        # Uncensored sales/customer = d - (d/R)*price, with <= 1 unit rounding error per zone.
        n = sum(customers)
        if not n or not sold:
            return
        y, err = sold / n, len(customers) / n
        if self.sample is None:
            self.sample = price, y, err
            return
        q, v, uncertainty = self.sample
        if abs(q - price) < max(1, self.reservation * p["calibration_price_gap"]):
            return
        if abs(sold - willing(pools, price, self.reservation)) <= len(pools) and abs(
                v - self.demand * max(0., 1 - q/self.reservation)) <= uncertainty:
            return
        slope = (v - y) / (price - q)
        # Refuse a slope indistinguishable from rounding or a reservation below a traded price.
        if slope * abs(price - q) <= err + uncertainty:
            return
        demand = y + slope * price
        reservation = demand / slope
        if demand > 0 and reservation > max(price, q) and self.mean_list:
            self.elasticity = reservation / self.mean_list
            self.reservation, self.demand = reservation, demand

    def _observe(self, stores, rows, prices, tick):
        p = self.p
        self.zone_average = {}
        self.rival_price = {}
        if self.last_tick != tick - 1:
            return
        for s in stores:
            sid = s["storeId"]
            if sid not in self.previous:
                continue
            available, customers, pools, zones, old_rating = self.previous[sid]
            sold = available - s["usedShelfSpace"]
            price = prices.get(sid, 0)
            if sold < 0 or not price:
                continue
            self.sales[sid] = sold
            if sold and s["usedShelfSpace"] > 0:
                self._calibrate(customers, price, sold, pools)
            wanted = willing(pools, price, self.reservation)
            if not sold or not wanted or not p["price_scale"]:
                continue
            if not p["rating_min"] < s["rating"] < p["rating_max"]:
                continue
            # A positive residual needs a comparative sale; with full stock fill is known exactly.
            fill = 1. if s["usedShelfSpace"] else min(1., sold / wanted)
            diff = fill - p["fill_target"]
            service = diff * (p["reward_scale"] if diff >= 0 else p["stockout_scale"])
            residual = s["rating"] - old_rating - service
            if abs(residual) < p["rating_epsilon"] or not any(len(self.peers[z]) > 1 for z in zones):
                continue
            denominator = 1 - residual / p["price_scale"]
            if denominator <= 0:
                continue
            # Multiple zones identify only a sales-weighted effective harmonic average for this shop.
            avg = price / denominator
            self.effective[sid] = avg
            if len(zones) != 1:
                continue
            z = zones[0]
            self.zone_average[z] = avg
            for other in self.peers[z]:
                owner = self.owners[other]
                if (owner == self.name or len(self.members[self.names[other]]) != 1
                        or self.owner_count[owner] != 1 or self.revenue_change.get(owner, 0) <= 0
                        or other not in self.ratings):
                    continue
                rating = rows[other]["rating"]
                if p["rating_min"] < rating < p["rating_max"]:
                    # Unknown service lies in [-target*penalty, (1-target)*reward]; retain both endpoints.
                    delta = rating - self.ratings[other]
                    scale = p["price_scale"]
                    self.rival_price[other] = (
                        max(0., avg * (1 - (delta + p["fill_target"] * p["stockout_scale"]) / scale)),
                        max(0., avg * (1 - (delta - (1-p["fill_target"]) * p["reward_scale"]) / scale)))

    def _shelf_price(self, pools, available, desired):
        p, r = self.p, self.reservation
        total = sum(pools)
        # An empty shelf needs zero willing demand to preserve its rating.
        if not available or not total:
            return p["price_limit"]
        if willing(pools, desired, r) <= available:
            return min(desired, p["price_limit"])
        # Each rounded zone contributes at most half a unit of excess demand.
        if len(pools) == 1:
            # One zone has an exact breakpoint: willing <= X iff B*(1-p/R) < X+1/2.
            actual = max(desired, 1 + floor(r * (1 - (available + .5) / total)))
        else:
            actual = max(desired, ceil(r * (1 - (available - len(pools)/2) / total)))
        # On tiny shelves the first nonzero integer-price breakpoint can exceed stock.
        if not willing(pools, actual, r):
            actual = min(actual, floor(r * (1 - .5 / max(pools))))
        return min(p["price_limit"], max(1, actual))

    def _retail(self, sid, pools, zones, available, cost, remaining, tick, prices):
        p, r = self.p, self.reservation
        # Maximise (p-c)*B*(1-p/R); the last unit left over is worth the cheapest list price.
        margin_cost = self.minimum if remaining == 1 else cost
        monopoly = (r + margin_cost) / 2
        comparison = []
        cheap_rival = False
        trading_rival = False
        all_visible = True
        for z, pool in zip(zones, pools):
            rivals = [i for i in self.peers[z] if self.owners[i] != self.name]
            if not rivals:
                continue
            visible = [prices[i] for i in rivals if i in prices and 0 < prices[i] < r]
            all_visible &= all(i in prices for i in rivals)
            trading_rival |= bool(visible) or any(self.revenue_change.get(self.owners[i], 0) > 0 for i in rivals)
            evidence = [self.rival_price[i][1] for i in rivals if i in self.rival_price]
            cheap_rival |= any(x < cost * p["dump_ratio"] for x in visible + evidence)
            avg = self.zone_average.get(z) or (sum(visible)/len(visible) if visible else None)
            if avg:
                comparison.append((pool, avg))
        average = self.effective.get(sid)
        if comparison:
            weight = sum(w for w, a in comparison)
            if weight:
                average = weight / sum(w/a for w, a in comparison)
        if average and average < monopoly * p["dump_ratio"]:
            cheap_rival = True
        if cheap_rival:
            self.dump_until.setdefault(sid, tick + p["dump_probe_ticks"])
            self.dump_anchor[sid] = average or cost * p["dump_ratio"]
        elif all_visible:
            self.dump_until.pop(sid, None)
        # Fade rating investment continuously as the harvest approaches.
        build = min(1., max(0., (remaining - p["harvest_ticks"]) / p["build_horizon"]))
        price = monopoly
        if (trading_rival or average) and build and p["price_scale"]:
            # Full service buys (1-target)*reward/scale above the traded mean before rating declines.
            neutral = (1 + (1-p["fill_target"]) * p["reward_scale"] / p["price_scale"]
                       if p["price_scale"] else 1.)
            anchor = average or monopoly
            # At the cap an extra positive rating increment has no value.
            discount = p["build_discount"] if self.current_rating[sid] < p["rating_max"] else 0
            target = max(cost, min(monopoly, anchor * neutral) * (1 - discount))
            price += build * (target - monopoly)
        until = self.dump_until.get(sid)
        shield = False
        if until is not None and tick < until and build:
            # Follow vs freeze: contribution + future margin * share derivative * one tick's rating drift.
            anchor = average or self.dump_anchor[sid]
            follow = max(1, nearest(min(price, anchor)))
            executable = self._shelf_price(pools, available, follow)
            rating = max(p["rating_min"], self.current_rating[sid])
            derivative = sum(pool * (1 - rating / self.rating_sum[z]) / rating
                             for pool, z in zip(pools, zones) if self.rating_sum[z] > rating)
            future = min(remaining - 1, p["rating_value_ticks"]) * derivative * max(
                0., monopoly - cost) * max(0., 1 - monopoly/r)
            units = willing(pools, executable, r)
            fill = min(1., available / max(1, units))
            diff = fill - p["fill_target"]
            drift = diff * (p["reward_scale"] if diff >= 0 else p["stockout_scale"])
            drift += p["price_scale"] * (1 - executable / anchor)
            gain = min(units, available) * (executable - cost) + future * max(
                p["rating_min"] - rating, min(p["rating_max"] - rating, drift))
            price, shield = follow, gain < 0
        elif until is not None:
            # The shield hides our price signal; reopen for a sale after the bounded hold.
            self.dump_until.pop(sid, None)
        desired = max(1, nearest(price))
        actual = p["price_limit"] if shield else self._shelf_price(pools, available, desired)
        return actual, desired, shield

    def _order(self, sid, quantity, target, tick, remaining, budget, free, contracts, actions):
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

    def on_tick(self, view):
        p = self.p
        phase, tick = view["phase"], view["tick"]
        if phase not in ("PLAYING", "AUCTION"):
            return []
        stores = view["market"]["stores"]
        if not stores:
            return []
        rows = {r["id"]: r for r in view["stores"]}
        prices = {i: r["pricing"][0]["price"] for i, r in rows.items() if r.get("pricing")}
        if phase == "AUCTION":
            return [self._price(s["storeId"], p["price_limit"]) for s in stores
                    if prices.get(s["storeId"]) != p["price_limit"]]
        if tick <= self.last_tick:
            return []
        self._horizon(view, tick)
        remaining = max(1, self.horizon - tick)
        self._suppliers(view)
        self._finances(view)
        if self.last_tick <= 0:
            # Zone-stats is authoritative over renderer geometry; ownership is fixed throughout play.
            stats = (view.get("zone-stats") or {}).get("zones", [])
            if stats:
                memberships = defaultdict(list)
                for z in stats:
                    self.population[z["zoneName"]] = z["population"]
                    for s in z["stores"]:
                        memberships[s["storeName"]].append(z["zoneName"])
                self.members.update(memberships)
            self.owners = {i: row["owner"] for i, row in rows.items()}
            self.owner_count = Counter(self.owners.values())
            self.peers = defaultdict(list)
            for i, owner in self.owners.items():
                if owner:
                    for z in self.members.get(self.names[i], ()):
                        self.peers[z].append(i)
        self.current_rating = {i: row["rating"] for i, row in rows.items()}
        self.rating_sum = {z: sum(self.current_rating[i] for i in members)
                           for z, members in self.peers.items()}
        self.effective = {}
        self._observe(stores, rows, prices, tick)
        contracts = view["contracts"]["contracts"]
        self.live_planned = len(contracts)
        active = defaultdict(list)
        cash = view["me"]["balance"]
        free = self.free.copy()
        actions = []
        for c in contracts:
            if c["status"] == "ACTIVE":
                active[c["storeId"]].append(c)
            elif c["status"] == "QUEUED":
                key = c["supplierId"]
                # Submission = end-D. One missed activation costs lifespan; cancel before expiry.
                if tick > c["endTick"] - c["durationTicks"]:
                    actions.append(dict(type="cancel", contractId=c["contractId"]))
                    self.blocked_until[key] = tick + p["retry_ticks"]
                else:
                    free[key] = max(0, free[key] - c["quantityPerTick"])
        # Active capacity minus our live allocations is public rival load on each drill.
        self.own_used = Counter()
        for lines in active.values():
            for line in lines:
                self.own_used[line["supplierId"]] += line["quantityPerTick"]
        self.hoarded.clear()
        for drill in self.drills:
            key = drill["id"]
            rival_load = drill["usedCapacity"] - self.own_used[key]
            if rival_load >= (1 - p["scarce_fraction"]) * drill["capacityPerTick"]:
                self.congested_ticks[key] = self.congested_ticks.get(key, 0) + 1
            else:
                self.congested_ticks[key] = 0
            if self.congested_ticks[key] >= p["hoard_ticks"]:
                self.hoarded.add(key)
        next_snapshot = {}
        orders = []
        for s in stores:
            sid, shelf = s["storeId"], s["shelfCapacity"]
            zones = self.members.get(s["storeName"], ())
            # In each zone C=round(pop*r/sum(r)), B=round(C*d); a shared shelf sums willing units.
            customers = [nearest(self.population[z] * s["rating"] / self.rating_sum[z])
                         for z in zones if self.rating_sum.get(z)]
            pools = [nearest(n * self.demand) for n in customers]
            lines = active[sid]
            incoming = sum(c["quantityPerTick"] for c in lines)
            following = sum(c["quantityPerTick"] for c in lines if c["endTick"] >= tick + 2)
            available = min(shelf, s["usedShelfSpace"] + incoming)
            # At e the old line still occupies its drill during activation; reserve stock for e+1.
            spare = sum(free[k] for k in free if self.blocked_until.get(k, 0) <= tick)
            pricing_stock = available
            if remaining > 1 and incoming > following + spare:
                pricing_stock = min(available, (available + following + spare) // 2)
            list_cost = next((d["pricePerUnit"] for d in self.drills if free[d["id"]] > 0
                              and self.blocked_until.get(d["id"], 0) <= tick), self.minimum)
            if lines:
                cost = sum(c["quantityPerTick"] * c["offeredPrice"] * c["durationTicks"] /
                           (c["durationTicks"]-1) for c in lines) / incoming
            else:
                d = max(2, min(self.limit, p["duration_goal"]))
                cost = list_cost * d / (d-1)
            price, target, shield = self._retail(sid, pools, zones, pricing_stock, cost, remaining, tick, prices)
            if prices.get(sid) != price:
                actions.append(self._price(sid, price))
            next_snapshot[sid] = (available, customers, pools, zones, s["rating"])
            # Forecast shelf after next shopping, then size the missing t+2 flow, amortising buffer over D-1.
            carry = available - min(available, willing(pools, price, self.reservation))
            sales = min(shelf, willing(pools, target, self.reservation))
            duration = max(2, min(self.limit, p["duration_goal"], remaining))
            buffer = min(shelf-sales, sales * p["buffer_ticks"]) if remaining > duration else 0
            flow = ceil(sales + (buffer-carry) / (duration-1))
            need = max(0, min(shelf-carry, flow) - following)
            if following and need <= sales * p["flow_deadband"]:
                need = 0
            if not shield and need > 0:
                orders.append((sid, need, target))
        # Allocate scarce opening cash proportionally to required volume; unused funds roll to the next shop.
        volume = sum(q for _, q, _ in orders)
        for sid, q, target in orders:
            budget = cash * q // volume
            cash -= self._order(sid, q, target, tick, remaining, budget, free, contracts, actions)
            volume -= q
        # D > maximum legal game length always returns L before any debit. Send once, after useful orders.
        if p["probe_duration"] and not self.probed and self.duration_limit is None and self.drills:
            d = self.drills[0]
            actions.append(dict(type="contract", storeId=stores[0]["storeId"], supplierId=d["id"],
                                offeredPrice=d["pricePerUnit"], quantityPerTick=1,
                                durationTicks=p["max_game_ticks"] + 1))
            self.probed = True
        self.last_tick, self.previous, self.ratings = tick, next_snapshot, self.current_rating
        return actions

    @staticmethod
    def _price(sid, price):
        return dict(type="price", storeId=sid, productCategory="PRODUCE", qualityTier="STANDARD", price=price)


class _ProvenTwo(_ProvenBase):
    def __init__(self, playing_ticks):
        self.g = _PROVEN_GENES.copy()
        params = {key: self.g[key] for key in OURS_KEYS}
        params["playing_ticks"] = playing_ticks
        super().__init__(params)
        self._receipt = {}

    def reset(self, view):
        super().reset(view)
        self.base_quantile = self.p["site_quantile"]

    # --- auction -----------------------------------------------------------------------------
    def _auction_batch(self, view, rounds):
        earned = any(s["owner"] == self.name for s in view["stores"])
        self.p["site_quantile"] = self.g["second_quantile"] if earned else self.base_quantile
        try:
            super()._auction_batch(view, rounds)
        finally:
            self.p["site_quantile"] = self.base_quantile

    def _auction_choice(self, rounds, now, deadline):
        g = self.g
        if self.owned_count >= g["outposts"]:
            return None
        timing = g["bid_timing"]
        guard = self.p["bid_guard_ms"]
        if timing == "early":
            self.p["bid_guard_ms"] = -10 ** 9
        try:
            bid = super()._auction_choice(rounds, now, deadline)
        finally:
            self.p["bid_guard_ms"] = guard
        if not bid:
            return None
        rid, amount = bid
        lot = next((r for r in rounds if r["roundId"] == rid), None)
        if lot is None:
            return bid
        high = lot["currentHighBid"]
        if timing == "snipe" and now + self.settings["bidCooldownMs"] + guard < deadline:
            return None
        # Twin discount: a contested site whose economic twin is still to be auctioned.
        if g["twin_discount"] > 0 and not self.urgent and len(rounds) == 1 and high:
            zones = set(self.members.get(lot["storeName"], ()))
            shelf = self.shelves.get(lot["storeName"], 0)
            future = [n for n, m in self.members.items() if n not in self.auctioned
                      and zones and set(m) == zones and self.shelves.get(n, 0) >= shelf]
            if future:
                amount = int(amount / (1 + g["twin_discount"] * min(2, len(future))))
        cap = g["cap1"] if self.owned_count == 0 else g["cap2"]
        amount = min(amount, int(cap))
        if amount <= high or amount < self.settings["minBid"]:
            return None
        return rid, amount

    # --- supply ------------------------------------------------------------------------------
    def _order(self, sid, quantity, target, tick, remaining, budget, free, contracts, actions):
        g = self.g
        if remaining <= g["end_stop"]:
            return 0
        if g["cash_reserve"] > 0:
            budget = int(budget * (1 - g["cash_reserve"]))
        start = len(actions)
        spent = super()._order(sid, quantity, target, tick, remaining, budget, free, contracts, actions)
        if not g["ladder"]:
            return spent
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

    # --- price -------------------------------------------------------------------------------
    def _retail(self, sid, pools, zones, available, cost, remaining, tick, prices):
        actual, desired, shield = super()._retail(sid, pools, zones, available, cost, remaining, tick, prices)
        m = self.g["price_mult"]
        if m != 1.0 and not shield and actual < self.p["price_limit"]:
            actual = max(1, floor(actual * m + .5))
            desired = max(1, floor(desired * m + .5))
        return actual, desired, shield

    # --- the duration probe's answer (the house adapter forwards it the same way) ------------
    def on_response(self, action, status, body):
        if status == 400 and body and "duration must not exceed" in str(body.get("error", "")):
            self._receipt["contractError"] = body

    def on_tick(self, view):
        if self._receipt:
            view = ChainMap(self._receipt.copy(), view)
            self._receipt.clear()
        return super().on_tick(view)


# Frozen Fable trading. Acquisition and pre-trading award pricing are excluded.
LO, HI = 0.5, 5.0
FULL = 0.004          # rating step of a store that sells everything asked (reward 0.02 x 0.2)
OUT = -0.04           # rating step of a store with demand and no sales
SCALE = 0.05
PER_CUSTOMER = 1.5

_FABLE_DEFAULTS = dict(
    kappa=0.3,
    psi=2.0,
    burn_ticks=25,
    cushion=4000,
    dmin=4,
    cash_share=0.7,
    buffer=0.06,
    floor_mult=1.05,
    trim=0,
    blitz=0,
    war=1.0,
)


def jr(x):
    n = floor(x)
    return n + (x - n >= 0.5)


def clamp(x):
    return LO if x < LO else HI if x > HI else x


class _FableTrading:
    def __init__(self, ticks):
        self.T = ticks
        self.P = _FABLE_DEFAULTS.copy()

    def reset(self, v):
        self.name = v["me"]["teamName"]
        sup = v["suppliers"]
        self.R = 3.0 * sum(p["pricePerUnit"] for p in sup) / max(1, len(sup))
        self.cmin = min((p["pricePerUnit"] for p in sup), default=20)
        self.pop = {z["name"]: z["population"] for z in v["zones"]}
        self.sid = {s["name"]: s["id"] for s in v["stores"]}
        self.sname = {s["id"]: s["name"] for s in v["stores"]}
        self.shelf = {s["id"]: s["shelfCapacity"] for s in v["storeDetails"]}
        self.zones_of = {i: [] for i in self.sname}       # store id -> zone names
        self.members = {z: [] for z in self.pop}          # zone name -> store ids (all outposts)
        data = (v.get("map") or {}).get("data")
        if data:
            for s in data["stores"]:
                i = self.sid.get(s["name"])
                if i is not None:
                    for z in s["zones"]:
                        self.link(i, z if isinstance(z, str) else z["name"])
        for z in v["zones"]:
            for i in z.get("storeIds") or ():
                self.link(i, z["name"])
        self.limit = max(1, floor(self.T * 0.1))
        capacity = sum(p["capacityPerTick"] for p in sup)
        self.scarcity = capacity / max(1.0, sum(self.pop.values()) * PER_CUSTOMER * 0.36)
        self.owner = {}
        self.trading = None
        self.prev = None
        self.pest = {}
        self.sell = {}
        self.lastd = {}
        self.price = {}
        self.plan_flow = {}
        self.expected = {}

    def link(self, i, z):
        if z in self.members and i in self.zones_of:
            if z not in self.zones_of[i]:
                self.zones_of[i].append(z)
            if i not in self.members[z]:
                self.members[z].append(i)

    # ---------------------------------------------------------------- economics
    def harvest(self, customers, shelf, cost):
        """Best profit per tick from this many customers: closed form with the shelf cap."""
        b = PER_CUSTOMER * customers
        if b <= 0:
            return 0.0
        r = self.R
        q = b * (r - cost) / (2 * r)
        if q <= shelf:
            return b * (r - cost) ** 2 / (4 * r)
        return max(0.0, shelf * (r * (1 - shelf / b) - cost))

    def on_response(self, action, status, body):
        if status == 400 and body and action.get("type") == "contract":
            text = str(body.get("error", ""))
            if "duration must not exceed" in text:
                digits = [int(w) for w in text.replace(".", " ").split() if w.isdigit()]
                if digits:
                    self.limit = max(1, digits[-1])

    def setup(self, v):
        stats = v.get("zone-stats")
        if stats:
            for z in stats["zones"]:
                for s in z["stores"]:
                    self.link(s["storeId"], z["zoneName"])
        self.owner = {s["id"]: s["owner"] for s in v["stores"] if s["owner"]}
        self.trading = {z: [i for i in ms if i in self.owner] for z, ms in self.members.items()}
        self.tz = {i: [z for z in self.zones_of[i] if i in self.trading[z]] for i in self.owner}
        self.mine = sorted(i for i, who in self.owner.items() if who == self.name)
        prior = (self.R + self.cmin) / 2
        for i in self.owner:
            self.pest.setdefault(i, prior)
            self.sell.setdefault(i, False)
            self.lastd.setdefault(i, 0.0)
        self.full_map = bool(stats)

    def bases(self, rating):
        """Largest demand (price 0) of every trading store in every zone, as the engine rounds it."""
        out = {}
        for z, ms in self.trading.items():
            total = 0.0
            for j in ms:
                total += rating[j]
            pop = self.pop[z]
            for j in ms:
                customers = jr(pop * rating[j] / total) if total > 0 else pop // len(ms)
                out[j, z] = jr(customers * PER_CUSTOMER)
        return out

    def observe(self, rating):
        """Recover rivals' prices of the last tick from the rating steps everyone can see."""
        prev = self.prev
        r0, base, myq = prev["rating"], prev["base"], prev["myq"]
        r, mine = self.R, set(self.mine)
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
                        q = jr(base[j, z] * max(0.0, 1 - p / r))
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

    def unit_cost(self, v):
        """Cheapest list price that still has room, and the overhead of one lost delivery."""
        free = [(p["pricePerUnit"], p["capacityPerTick"] - p["usedCapacity"]) for p in v["suppliers"]]
        free.sort()
        for price, room in free:
            if room >= 20:
                return price
        return free[-1][0] if free else self.cmin

    def evaluate(self, s, rating, base, avail, inflow2, cost, weight, rho, others, fixed, lowest, free):
        """Best price of own store s. `others`: per zone (units, value, sellers) of every other
        store; `fixed`: rivals' steps from zones s is not in; `free`: ignore the stock limit."""
        r = self.R
        zones = self.tz[s]
        shelf = self.shelf[s]
        best, best_p, best_d = None, None, 0
        war = self.P["war"]
        top = int(ceil(r)) - 1
        own = self.mine
        for p in range(max(1, lowest), top + 1):
            frac = 1 - p / r
            if frac <= 0:
                break
            dz = [jr(base[s, z] * frac) for z in zones]
            demand = sum(dz)
            if demand <= 0:
                continue
            sold = demand if free else min(avail, demand)
            if sold <= 0:
                continue
            ratio = sold / demand
            diff = ratio - 0.8
            step = diff * (0.02 if diff >= 0 else 0.05)
            new = dict()
            rival_step = {}
            for k, z in enumerate(zones):
                q = dz[k] * ratio
                o_units, o_value, o_n = others[z]
                if q <= 0 or o_n < 1 or o_units <= 0:
                    continue
                avg = (o_value + q * p) / (o_units + q)
                step += (q / sold) * (avg - p) / avg * SCALE
                for j, qj, sold_j, pj in fixed[z]:
                    rival_step[j] = rival_step.get(j, 0.0) + (qj / sold_j) * (avg - pj) / avg * SCALE
            new[s] = clamp(rating[s] + step)
            for z in zones:
                for j, qj, sold_j, pj in fixed[z]:
                    if j not in new:
                        base_step = self.const[j]
                        new[j] = clamp(rating[j] + war * (base_step + rival_step.get(j, 0.0)))
            value = 0.0
            for o in own:
                customers = 0.0
                for z in self.tz[o]:
                    total = 0.0
                    for j in self.trading[z]:
                        total += new.get(j, rating[j])
                    customers += self.pop[z] * new.get(o, rating[o]) / total
                value += self.harvest(customers, self.shelf[o], cost)
            after = (avail - sold) if not free else 0
            waste = 0 if free else max(0, inflow2 - (shelf - after))
            score = weight * (p - cost) * sold - cost * waste + rho * value
            if best is None or score > best:
                best, best_p, best_d = score, p, demand
        return best_p, best_d

    def on_tick(self, v):
        if v["phase"] != "PLAYING":
            return None
        stores = v["market"]["stores"]
        if not stores:
            return None
        t = v["tick"]
        if self.trading is None or (not self.full_map and v.get("zone-stats")):
            self.setup(v)
        if t >= self.T:
            self.T = t + max(2, self.limit)                          # the round runs past its length
        rating = {s["id"]: s["rating"] for s in v["stores"] if s["id"] in self.owner}
        stock = {s["storeId"]: s["usedShelfSpace"] for s in stores}
        if self.prev is not None and self.prev["tick"] == t - 1:
            myq = {}
            for s in self.mine:
                sold = self.prev["avail"][s] - stock.get(s, 0)
                dz = self.prev["dz"].get(s) or {}
                demand = sum(dz.values())
                for z, d in dz.items():
                    myq[s, z] = d * sold / demand if demand > 0 and sold > 0 else 0
            self.prev["myq"] = myq
            self.observe(rating)
        base = self.bases(rating)
        r = self.R
        cash = v["me"]["balance"]
        contracts = v["contracts"]["contracts"]
        inflow1 = dict.fromkeys(self.mine, 0)      # delivered in the tick about to run
        inflow2 = dict.fromkeys(self.mine, 0)      # delivered in the tick after it
        book = 0.0
        remaining = self.T - t - 1
        dmax = max(0, min(self.limit, self.T - t))
        # A contract refunds 80% of (deliveries left + 1). With one delivery left that is 1.6
        # deliveries of cash for one delivery of goods, so the last delivery is always sold back
        # and replaced one tick earlier by the next contract.
        trim = bool(self.P["trim"]) and self.scarcity >= 1.6 and dmax >= 4
        horizon = t + 3 if trim else t + 2
        last = {s: [] for s in self.mine}
        for c in contracts:
            s = c["storeId"]
            if s not in inflow1:
                continue
            if c["status"] == "ACTIVE":
                inflow1[s] += c["quantityPerTick"]
                if trim and c["endTick"] == t + 1:
                    last[s].append(c)
            if c["endTick"] >= horizon:
                inflow2[s] += c["quantityPerTick"]
                book += c["quantityPerTick"] * c["offeredPrice"] * (c["endTick"] - t - 1)
        actions = []
        for s, rows in last.items():
            units = sum(c["quantityPerTick"] for c in rows)
            if units and stock.get(s, 0) + inflow1[s] - units >= 0.97 * self.plan_flow.get(s, 0):
                inflow1[s] -= units
                for c in rows:
                    actions.append(dict(type="cancel", contractId=c["contractId"]))
                    value = 2 * c["quantityPerTick"] * c["offeredPrice"]
                    cash += value - value * 20 // 100
        list_cost = self.unit_cost(v)
        # model of every other store this tick: units and price per zone
        qty, sold_all = {}, {}
        for j in self.owner:
            if j in self.mine:
                continue
            total = 0
            if self.sell[j]:
                frac = max(0.0, 1 - self.pest[j] / r)
                for z in self.tz[j]:
                    q = jr(base[j, z] * frac)
                    if q > 0:
                        qty[j, z] = q
                        total += q
            sold_all[j] = total
        plan = {}
        avail = {}
        flow_value = 0.0
        for s in self.mine:
            avail[s] = stock.get(s, 0) + min(inflow1[s], self.shelf[s] - stock.get(s, 0))
        # how short the contract book is: profit counts more until supply is prepaid for long
        need_book = sum(self.plan_flow.get(s, 0) for s in self.mine) * list_cost * min(self.limit, max(1, remaining))
        short = max(0.0, 1 - 2 * (cash + book) / need_book) if need_book > 0 else 1.0
        weight = 1 + self.P["psi"] * short
        rho = self.P["kappa"] * max(0, remaining)
        typical = max(self.P["dmin"], min(dmax, 12 if short > 0.3 else self.limit)) if dmax >= 2 else 2
        # one paid tick of every contract brings nothing; when buying is over, a unit is worth
        # what the final score pays for it
        cost = list_cost * typical / max(1, typical - 1) if dmax >= 3 else float(self.cmin)
        my_now = {}           # this tick's own decisions, for the sister store
        for s in sorted(self.mine, key=lambda i: -sum(base[i, z] for z in self.tz[i])):
            others, fixed = {}, {}
            self.const = {}
            for z in self.tz[s]:
                units = value = 0.0
                n = 0
                rows = []
                for j in self.trading[z]:
                    if j == s:
                        continue
                    if j in my_now:
                        q, p = my_now[j]["q"].get(z, 0), my_now[j]["p"]
                        total = my_now[j]["sold"]
                    elif j in self.mine:
                        q = total = 0
                        p = 0
                    else:
                        q, p, total = qty.get((j, z), 0), self.pest[j], sold_all[j]
                    if q > 0:
                        units += q
                        value += q * p
                        n += 1
                        rows.append((j, q, total, p))
                    elif j not in self.mine:
                        rows.append((j, 0, 1, self.pest[j]))
                others[z], fixed[z] = (units, value, n), rows
            mine_zones = set(self.tz[s])
            for z in self.tz[s]:
                for j, q, total, p in fixed[z]:
                    if j in self.const:
                        continue
                    if j in self.mine:
                        self.const[j] = FULL
                        continue
                    if not self.sell[j]:
                        self.const[j] = self.lastd[j]
                        continue
                    step = FULL
                    for z2 in self.tz[j]:
                        if z2 in mine_zones:
                            continue
                        q2 = qty.get((j, z2), 0)
                        if not q2:
                            continue
                        units = value = 0.0
                        n = 0
                        for k in self.trading[z2]:
                            if k in self.mine:
                                continue
                            qk = qty.get((k, z2), 0)
                            if qk:
                                units += qk
                                value += qk * self.pest[k]
                                n += 1
                        if n >= 2 and value > 0:
                            avg = value / units
                            step += (q2 / total) * (avg - p) / avg * SCALE
                    self.const[j] = step
            # rows of non-selling rivals carry no units: drop them from the zone-average loop
            fixed_units = {z: [row for row in rows if row[1] > 0 and row[0] not in self.mine] for z, rows in fixed.items()}
            idle = {z: [row for row in rows if row[1] <= 0] for z, rows in fixed.items()}
            self.idle = idle
            # lowest price the cash can carry
            lowest = max(1, int(ceil(cost * self.P["floor_mult"])))
            if self.P["blitz"]:
                spare = max(0.0, cash - self.P["cushion"] - need_book) / max(1, self.P["burn_ticks"]) / max(1, len(self.mine))
                guess = max(1.0, sum(base[s, z] for z in self.tz[s]) * 0.6)
                lowest = min(lowest, max(1, int(ceil(cost - spare / guess))))
            if dmax < 2 and avail[s] <= 0:
                continue
            want_p, want_d = self.evaluate(s, rating, base, 0, 0, cost, weight, rho, others,
                                           self.with_idle(fixed_units, idle), lowest, True)
            now_p, now_d = (None, 0)
            if avail[s] > 0:
                now_p, now_d = self.evaluate(s, rating, base, avail[s], inflow2[s], cost, weight, rho, others,
                                             self.with_idle(fixed_units, idle), lowest, False)
            shield = int(ceil(r)) + 1
            p = now_p if now_p is not None else shield
            if self.price.get(s) != p:
                self.price[s] = p
                actions.append(quote(s, p))
            frac = max(0.0, 1 - p / r)
            dz = {z: jr(base[s, z] * frac) for z in self.tz[s]}
            demand = sum(dz.values())
            sold = min(avail[s], demand)
            my_now[s] = dict(p=p, sold=sold, q={z: (d * sold / demand if demand else 0) for z, d in dz.items()})
            plan[s] = dict(dz=dz, sold=sold, want=want_d or 0, after=avail[s] - sold)
            self.plan_flow[s] = want_d or 0
        # supply for the tick after next
        actions += self.supply(v, t, cash, plan, inflow2, contracts, dmax)
        if self.P.get("debug") is not None:
            self.P["debug"].append((t, dict(self.pest), dict(self.sell), dict(self.price), weight, cost,
                                    dict(cash=cash, book=round(book), need=round(need_book), rho=rho, plan={s: (plan[s]["want"], plan[s]["sold"], plan[s]["after"], inflow1[s], inflow2[s]) for s in plan},
                                         orders=[(a["quantityPerTick"], a["durationTicks"], a["offeredPrice"]) if a["type"] == "contract" else a["type"] for a in actions if a["type"] != "price"])))
        self.prev = dict(tick=t, rating=rating, base=base, price=dict(self.price),
                         avail=avail, dz={s: plan[s]["dz"] for s in plan}, myq={})
        return actions

    def with_idle(self, units, idle):
        return {z: units[z] + idle[z] for z in units}

    def supply(self, v, t, cash, plan, inflow2, contracts, dmax):
        """Orders for the tick after next: one common length sized on the whole gap and the cash."""
        out = []
        suppliers = sorted(v["suppliers"], key=lambda p: (p["pricePerUnit"], p["id"]))
        room = {p["id"]: p["capacityPerTick"] - p["usedCapacity"] for p in suppliers}
        # A waiting contract keeps its full refund but loses a delivery every tick. Short ones are
        # cheap to take back; long ones wait a little, because cancelling costs 20% of everything.
        for c in contracts:
            if c["status"] != "QUEUED":
                continue
            d, q, s = c["durationTicks"], c["quantityPerTick"], c["storeId"]
            age = t - (c["endTick"] - d)
            counted = s in inflow2 and c["endTick"] >= t + 2
            fits = room.get(c["supplierId"], 0) >= q
            if age >= max(2, int(0.25 * d)) or c["endTick"] - t <= 2 or (age >= 1 and not fits and d <= 6):
                out.append(dict(type="cancel", contractId=c["contractId"]))
                cash += int(0.8 * q * c["offeredPrice"] * d)
                if counted:
                    inflow2[s] -= q
            elif fits:
                room[c["supplierId"]] -= q
            elif counted and age >= 1:
                inflow2[s] -= q                           # do not count on it yet
        if dmax < 3:
            return out
        gaps = []
        for s, row in plan.items():
            flow = row["want"]
            if flow <= 0:
                continue
            spare = max(2, int(self.P["buffer"] * flow))
            gap = flow + spare - row["after"] - inflow2[s]
            gap = min(gap, self.shelf[s] - row["after"] - inflow2[s])
            if gap >= max(2, int(0.04 * flow)):
                gaps.append((s, int(gap)))
            elif row["after"] + inflow2[s] > self.shelf[s]:
                over = row["after"] + inflow2[s] - self.shelf[s]
                live = sorted((c for c in contracts if c["storeId"] == s and c["status"] == "ACTIVE"),
                              key=lambda c: (c["endTick"], c["quantityPerTick"]))
                for c in live:
                    if over <= 0:
                        break
                    out.append(dict(type="cancel", contractId=c["contractId"]))
                    over -= c["quantityPerTick"]
        if not gaps:
            return out
        dmin = min(self.P["dmin"], dmax)
        scarce = self.scarcity < 1.6
        chunk = 60 if scarce else 10 ** 9
        if t == 0 and len(suppliers) >= 3:
            # every team orders now and the cheapest supplier is the crowded one
            suppliers = suppliers[1:] + suppliers[:1]
        picks = []
        for s, gap in gaps:
            left = gap
            for p in suppliers:
                if left <= 0:
                    break
                space = room[p["id"]]
                take = min(left, space)
                if t == 0:
                    take = min(take, (gap + 1) // 2)       # two suppliers, so one full queue is not fatal
                if take < min(left, 5):
                    continue
                thin = space < 3 * take
                offer = p["pricePerUnit"] + (2 if scarce and (thin or t == 0) else 1 if (thin or t == 0) else 0)
                room[p["id"]] -= take
                left -= take
                while take > 0:
                    part = take if take <= chunk * 1.5 else chunk
                    picks.append((s, p["id"], part, offer))
                    take -= part
        if not picks:
            return out
        tick_cost = sum(q * offer for _, _, q, offer in picks)
        budget = cash * self.P["cash_share"]
        d = min(dmax, int(budget // tick_cost))
        if t == 0:
            d = min(d, max(dmin, 6))
        cut = 1.0
        if d < dmin:
            d = dmin
            cut = budget / (tick_cost * d)
        if d < 3:
            return out
        for s, pid, q, offer in picks:
            q = int(q * cut)
            if q > 0:
                out.append(order(s, pid, q, d, offer))
        return out


def choose_fable(total_paid, own_total_shelf, min_shelf, max_shelf, own_shared_population):
    if total_paid <= 777442:
        return own_shared_population <= 521.291666 or min_shelf <= 115
    if own_total_shelf <= 767:
        return max_shelf > 412
    return own_shared_population <= 332.305555


class Policy(_ProvenTwo, _FableTrading):
    """Run one frozen trader per round, with flat state for live checkpoints."""

    def __init__(self, playing_ticks=None):
        super().__init__(playing_ticks)
        self.playing_ticks = playing_ticks

    def reset(self, view):
        super().reset(view)
        self.use_fable = None
        self.auction_balances = {}
        self.switch_features = None

    def _auction_batch(self, view, rounds):
        super()._auction_batch(view, rounds)
        counts = Counter(row["owner"] for row in view["stores"])
        self.auction_balances = {
            row["teamName"]: (counts[row["teamName"]], row["balance"])
            for row in view["leaderboard"]
        }

    def _awarded_spend(self, view, counts):
        starting_balance = self.settings["startingBalance"]
        total = 0
        for row in view["leaderboard"]:
            name = row["teamName"]
            owned = counts[name]
            if not owned:
                continue
            prior_owned, prior_balance = self.auction_balances.get(name, (0, starting_balance))
            if name == self.name:
                # The switch has placed no trading orders yet.
                cash = view["me"]["balance"] - row["totalRevenue"]
            elif owned == prior_owned:
                cash = prior_balance
            else:
                # A rival may have contracted before this callback. Mark its
                # inventory and refundable contracts back into cash at public
                # leaderboard values, then subtract its trading revenue.
                cash = row["score"] - row["totalRevenue"]
            total += starting_balance - min(prior_balance, max(0, cash))
        return total

    def _settlement(self, view):
        owned = {row["name"]: row["owner"] for row in view["stores"] if row["owner"]}
        memberships = self.members
        stats = view.get("zone-stats")
        if stats:
            memberships = defaultdict(list)
            for zone in stats["zones"]:
                for row in zone["stores"]:
                    memberships[row["storeName"]].append(zone["zoneName"])
        elif any(name not in memberships for name in owned):
            # The live projection can omit geometry. Its first committed
            # shopping tick supplies memberships through zone-stats.
            return None

        own_zones = Counter()
        awarded_zones = Counter()
        for name, owner in owned.items():
            zones = memberships.get(name, ())
            awarded_zones.update(zones)
            if owner == self.name:
                own_zones.update(zones)
        features = dict(
            total_paid=self._awarded_spend(view, Counter(owned.values())),
            own_total_shelf=sum(self.shelves[name] for name, owner in owned.items() if owner == self.name),
            min_shelf=min(self.shelves.values(), default=0),
            max_shelf=max(self.shelves.values(), default=0),
            own_shared_population=round(sum(self.population[zone] * count / awarded_zones[zone]
                                            for zone, count in own_zones.items()), 6),
        )
        return features, memberships

    def on_tick(self, view):
        if view["phase"] != "PLAYING":
            return None
        if self.use_fable is None:
            settlement = self._settlement(view)
            if settlement is None:
                return None
            self.switch_features, memberships = settlement
            self.use_fable = choose_fable(**self.switch_features)
            if self.use_fable:
                # Switch only now. Fable takes cash, stock and contracts from
                # the current player view, and builds its model from the awards.
                _FableTrading.__init__(self, self.playing_ticks or 500)
                _FableTrading.reset(self, view)
                for name, zones in memberships.items():
                    for zone in zones:
                        self.link(self.sid[name], zone)
        if self.use_fable:
            return _FableTrading.on_tick(self, view)
        return super().on_tick(view)

    def on_response(self, action, status, body):
        if self.use_fable:
            _FableTrading.on_response(self, action, status, body)
        else:
            super().on_response(action, status, body)
