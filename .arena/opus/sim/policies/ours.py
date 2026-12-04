"""Spice Rush, single-SKU policy. Inputs are player snapshots or announced settings."""
from collections import Counter, defaultdict, deque
from math import ceil, floor
from statistics import median
import re
from zlib import crc32


DEFAULTS = {
    # Announcements/engine priors. An adapter may forward the public contract error.
    "playing_ticks": None, "max_duration": None, "horizon_prior": 50,
    "duration_fraction": .1, "demand_per_customer": 1.5, "elasticity_k": 3.,
    "rating_min": .5, "rating_max": 5., "fill_target": .8,
    "reward_scale": .02, "stockout_scale": .05, "price_scale": .05,
    "cancel_percent": 20, "price_limit": 1_000_000, "live_limit": 256,
    "contract_limit": 5000, "max_game_ticks": 100_000, "probe_duration": True,
    # Acquisition, operations and estimation knobs.
    "unknown_members_per_zone": 4., "opening_duration": 5,
    "reserve_factor": 1.1, "early_cash_fraction": .32, "second_value_fraction": .55,
    "qualify_lots_per_seeker": 1.25, "counter_increment": .08, "clearing_window": 7,
    "bid_guard_ms": 150, "opening_bid": 11, "round_number_base": 10,
    "build_horizon": 180, "harvest_ticks": 40, "build_discount": .12,
    "dump_ratio": .65, "dump_probe_ticks": 4, "rating_value_ticks": 100,
    "duration_goal": 32, "chunk_count": 3, "buffer_ticks": .65,
    "flow_deadband": .08, "retry_ticks": 2, "calibration_price_gap": .12,
    "scarce_fraction": .12, "hoard_ticks": 2, "rating_epsilon": 1e-12,
    # Lot selection on a known map: bid only on lots among the best still to come.
    "select_rank": 3, "select_ratio": .9, "select_cash_fraction": .5,
    # Stock left on the shelf proves sales = willing(price): refit R when the model sells more.
    "nosale_step": .15,
    # Rating investment never prices more than this fraction below the monopoly price.
    "build_floor": .15,
}


def nearest(x):
    lower = floor(x)
    return lower + (x - lower >= .5)


def willing(pools, price, reservation):
    fraction = max(0., 1 - price / reservation)
    return sum(nearest(b * fraction) for b in pools)


class Ours:
    tick_zero = True

    def __init__(self, params=None):
        self.p = DEFAULTS | (params or {})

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
        self.clearing = deque(maxlen=p["clearing_window"])
        self.timers = (p["bid_guard_ms"],)
        self.last_balances = {}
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
        if not self.members[name] and self.incomplete_map:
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
        self.lot_values = {lot["roundId"]: self._lot(lot, self.occupied, self.expected_slots,
                                                     self.our_zone_count) for lot in rounds}
        # With every membership known, rank this batch against all stores not yet auctioned.
        self.future_values = None
        if not self.incomplete_map:
            self.future_values = sorted([self._lot(dict(storeName=r["name"], shelfCapacity=self.shelves.get(r["name"], 0)),
                                                   self.occupied, self.expected_slots, self.our_zone_count)[0]
                                         for r in rows if r["name"] not in self.auctioned]
                                        + [v for v, _ in self.lot_values.values()], reverse=True)

    def _auction_choice(self, rounds, now, deadline):
        p, settings = self.p, self.settings
        owned, cash = self.owned_count, self.cash
        store_cap = settings["maxStoresPerTeam"]
        if owned >= min(2, store_cap) or now - self.last_bid_ms < settings["bidCooldownMs"]:
            return None
        # Even an overtaken parallel bid can win via fallback: reserve every outstanding bid.
        reserved = sum(self.exposure.values())
        best = None
        for lot in rounds:
            rid, high = lot["roundId"], lot["currentHighBid"]
            if lot["currentLeader"] == self.name or lot.get("status") == "CLOSED":
                continue
            other_bids = len(self.exposure) - (rid in self.exposure)
            if owned + other_bids >= min(2, store_cap):
                continue
            value, units = self.lot_values[rid]
            if other_bids:
                projected = Counter(z for other in rounds if other["roundId"] != rid and
                                    other["roundId"] in self.exposure for z in self.members[other["storeName"]])
                value, units = self._lot(lot, self.occupied + projected, self.expected_slots,
                                         self.our_zone_count + projected)
            # Fund opening volume for all possible awards, including previously awarded stores.
            capital = ceil(p["reserve_factor"] * (self.owned_units + units + sum(
                self.pending_units[k] for k in self.exposure if k != rid))
                * self.minimum * min(self.limit, p["opening_duration"]))
            budget = cash - reserved + self.exposure.get(rid, 0)
            cap = budget - capital
            first = not owned and not other_bids
            last_chance = first and self.remaining_lots == len(rounds)
            # With many lots per unqualified bidder, a whale's expensive lot is replaceable.
            # Unqualified and urgent: any lot may be the one that qualifies, including in a parallel batch.
            selective = self.future_values and not (not owned and self.urgent) and not last_chance
            if selective:
                # Pass a lot unless it ranks among the best (need x select_rank) lots still to come.
                need = min(2, store_cap) - owned - other_bids
                bar = self.future_values[min(len(self.future_values), need * p["select_rank"]) - 1]
                if value < p["select_ratio"] * bar:
                    continue
            if first:
                # A starting balance below the full opener can still fund a cheap qualifying lot.
                cap = max(cap, min(budget, max(settings["minBid"], p["opening_bid"])))
                if not self.urgent:
                    fraction = p["select_cash_fraction"] if selective else p["early_cash_fraction"]
                    cap = min(cap, max(settings["minBid"], floor(fraction * cash)))
            if last_chance and high >= cap:
                cap = budget
            if not first:
                cap = min(cap, floor(value * p["second_value_fraction"]))
            floor_bid = max(settings["minBid"], high + 1)
            # Strictly above the richest legal rival wins. Otherwise only defend an actual contest.
            legal = min(settings["maxBid"], max(settings["minBid"], self.richest + 1), cap)
            target = floor_bid
            if last_chance and self.richest:
                target = legal
            elif first and self.urgent:
                target = max(target, ceil(max(high, self.clearing_price) * (1 + p["counter_increment"])))
            elif high:
                target = min(legal, max(target, ceil(high * (1 + p["counter_increment"]))))
            elif first and self.clearing_price:
                target = max(target, self.clearing_price + 1)
            elif self.richest:
                target = max(target, p["opening_bid"])
            # A multiple of the round-number base moves up one if legal, otherwise down one.
            bid = min(legal, target)
            if bid % p["round_number_base"] == 0:
                bid += 1 if bid < min(cap, settings["maxBid"]) else -1
            if bid < floor_bid or (not first and bid >= value):
                continue
            # Keep one bid slot to counter; the last safe slot is deadline minus the timing guard.
            if high and not self.urgent and now + settings["bidCooldownMs"] + p["bid_guard_ms"] < deadline:
                continue
            # Prefer incremental profit; deterministic house-specific tie break spreads identical bidders.
            tie = crc32((self.name + lot["storeName"]).encode())
            candidate = (value - bid, tie, rid, bid, units)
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
            # Awarded-price history comes from balance debits across settlement; parallel debits can aggregate.
            balances = {r["teamName"]: r["balance"] for r in view.get("leaderboard", ())}
            for n, b in balances.items():
                spent = self.last_balances.get(n, b) - b
                if spent > 0 and n != self.name:
                    self.clearing.append(spent)
            self.clearing_price = int(median(self.clearing)) if self.clearing else 0
            self.last_balances = balances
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
            total = sum(pools)
            if (s["usedShelfSpace"] > 0 and price < p["price_limit"] and total
                    and willing(pools, price, self.reservation) > sold + len(pools)):
                # Holding d, B*(1-p/R)=sold gives R; no sale only bounds R by the price.
                fit = price / (1 - sold / total) if sold else min(self.reservation, price) * (1 - p["nosale_step"])
                self.reservation = max(self.minimum + 1., min(self.reservation, fit))
                if self.mean_list:
                    self.elasticity = self.reservation / self.mean_list
                self.sample = None
                continue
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
            # A floor relative to monopoly stops two followers from undercutting each other to cost.
            target = max(cost, monopoly * (1 - p["build_floor"]), min(monopoly, anchor * neutral) * (1 - discount))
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
