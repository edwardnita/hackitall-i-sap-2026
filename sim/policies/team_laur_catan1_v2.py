"""Balanced settlement strategy for a broad mix of maps and auction patterns.
It pairs selective lot valuation with adaptive pricing and supplier planning.
Contracts account for inventory, capacity, ratings, queues, and time remaining.
Its trading combines Proven 2 supply planning with Fable pricing."""

from collections import Counter, defaultdict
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
    "rating_min": 0.5,
    "rating_max": 5.0,
    "fill_target": 0.8,
    "reward_scale": 0.02,
    "stockout_scale": 0.05,
    "price_scale": 0.05,
    "build_horizon": 175.2826,
    "harvest_ticks": 38.3809,
    "build_discount": 0.1091,
    "dump_ratio": 0.5499,
    "dump_probe_ticks": 4,
    "rating_value_ticks": 101.4369,
    "calibration_price_gap": 0.12,
    "rating_epsilon": 1e-12,
    "price_mult": 1.0008,
}
DURATION_ERROR = r"duration must not exceed the limit of (\d+) ticks"

LO, HI = 0.5, 5.0
PER_CUSTOMER = 1.5

# Clearing prices seen in the recorded field auctions (median, 75th percentile) by lots left
# (this one included) and by the lot's rank among the sites still unsold (top 10%, 10-30%,
# 30-60%, rest). Only a prior: it is rescaled inside a match by the prices actually paid.
PRICES = (
    (30, (49661, 35193, 22660, 19395), (55798, 51249, 33563, 30938)),
    (20, (30355, 25060, 12001, 12000), (48015, 35413, 18812, 15813)),
    (10, (18449, 15942, 7302, 10560), (31200, 26422, 13245, 12000)),
    (5, (12000, 10560, 1907, 2652), (19337, 17994, 10560, 10560)),
    (2, (5702, 3128, 1155, 200), (10974, 12000, 5490, 1864)),
    (0, (200, 200, 100, 100), (4582, 4582, 1985, 1985)),
)


def nearest(x):
    lower = floor(x)
    return lower + (x - lower >= .5)


def willing(pools, price, reservation):
    fraction = max(0., 1 - price / reservation)
    return sum(nearest(b * fraction) for b in pools)


class Policy:
    tick_zero = True
    timers = (150,)

    def __init__(self, playing_ticks=None):
        self.p = SETTINGS | {"playing_ticks": playing_ticks}

    def reset(self, view):
        p = self.p
        self.name = view["me"]["teamName"]
        self.settings = view["auctionSettings"]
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
        self.teams = {n: (self.settings["startingBalance"], 0) for n in view["teamDisplayNames"]}
        self.revenue_change = {}
        self.owners = {}
        self.ratings = {}
        self.previous = {}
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
        self.duration_limit = None
        self.probed = False
        self.contract_error = ""
        self.horizon = p["playing_ticks"] or p["horizon_prior"]
        self.reservation = 1.
        self.elasticity = p["elasticity_k"]
        self._suppliers(view)

        self.sid = {name: sid for sid, name in self.names.items()}
        self.shelf = {s["id"]: s["shelfCapacity"] for s in view["storeDetails"]}
        self.zones_of = {sid: [] for sid in self.names}
        self.zone_members = {zone: [] for zone in self.population}
        for name, zones in self.members.items():
            if name in self.sid:
                for zone in zones:
                    self.link(self.sid[name], zone)
        self.owner = {}
        self.cash = {}
        self.seen_lots = {}
        self.done_lots = set()
        self.ratio = []
        self.ceil_cache = {}
        self.last_bid = -10 ** 9
        self.start_cash = self.settings["startingBalance"]
        self.all_names = tuple(view["teamDisplayNames"])
        self.expected = {}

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

    # Fable auction

    def link(self, i, z):
        if z in self.zone_members and i in self.zones_of:
            if z not in self.zones_of[i]:
                self.zones_of[i].append(z)
            if i not in self.zone_members[z]:
                self.zone_members[z].append(i)

    def harvest(self, customers, shelf, cost):
        """Best profit per tick from this many customers: closed form with the shelf cap."""
        b = PER_CUSTOMER * customers
        if b <= 0:
            return 0.0
        r = self.reservation
        q = b * (r - cost) / (2 * r)
        if q <= shelf:
            return b * (r - cost) ** 2 / (4 * r)
        return max(0.0, shelf * (r * (1 - shelf / b) - cost))

    def site_customers(self, i, mine, dominant):
        total = 0.0
        for z in self.zones_of[i]:
            n = len(self.zone_members[z])
            own = sum(1 for j in self.zone_members[z] if j in mine or j == i)
            if dominant:
                share = HI / (HI * own + LO * max(0, n - own))
            else:
                share = 1.0 / max(1, n)
            total += self.population[z] * share
        return total

    def site_value(self, i, mine=()):
        """Expected profit of the round from site i, given the sites already held."""
        cost = self.minimum * 1.04

        def worth(k, group):
            eq = self.harvest(self.site_customers(k, group, False), self.shelf[k], cost)
            dom = self.harvest(self.site_customers(k, group, True), self.shelf[k], cost)
            return (eq + dom) / 2
        value = worth(i, mine)
        for o in mine:
            if set(self.zones_of[o]) & set(self.zones_of[i]):
                value += worth(o, [i]) - worth(o, [])
        return max(0.0, value) * max(1, self.horizon - 2)

    def equal_customers(self, i):
        return sum(self.population[z] / max(1, len(self.zone_members[z])) for z in self.zones_of[i])

    def track(self, v):
        for s in v["stores"]:
            if s["owner"]:
                self.owner[s["id"]] = s["owner"]
        board = {row["teamName"]: row["balance"] for row in v.get("leaderboard") or ()}
        live = bool(board) and any(b != self.start_cash for b in board.values())
        rounds = v.get("auctions") or ([v["auction"]] if v.get("auction") else [])
        for a in rounds:
            i = self.sid.get(a["storeName"])
            if i is None:
                continue
            for z in a.get("zoneNames") or ():
                self.link(i, z)
            self.members[self.names[i]] = tuple(self.zones_of[i])
            self.seen_lots[a["roundId"]] = (i, a["currentHighBid"])
        open_ids = {a["roundId"] for a in rounds}
        for rid, (i, high) in self.seen_lots.items():
            if rid in open_ids or rid in self.done_lots:
                continue
            self.done_lots.add(rid)
            expected = self.expected.pop(rid, None)
            who = self.owner.get(i)
            if not who:
                continue
            before = self.cash.get(who, self.start_cash)
            paid = before - board[who] if live and who in board and before > board[who] else max(high, 1)
            self.cash[who] = before - paid
            if expected:
                self.ratio.append(min(3.0, max(0.2, paid / expected)))
        if live:
            self.cash.update(board)

    def scale(self):
        if not self.ratio:
            return 1.0
        recent = sorted(self.ratio[-8:])
        mid = recent[len(recent) // 2]
        w = min(1.0, len(recent) / 5.0)
        return 1.0 + w * (mid - 1.0)

    def rivals_cash(self):
        held = {}
        for i, who in self.owner.items():
            held[who] = held.get(who, 0) + 1
        out = []
        for name in self.all_names:
            if name != self.name and held.get(name, 0) < self.settings["maxStoresPerTeam"]:
                out.append(self.cash.get(name, self.start_cash))
        return sorted(out, reverse=True)

    def table(self, lots_left, bucket, quantile, top_cash, scale):
        for bound, med, hi in PRICES:
            if lots_left > bound:
                base = med[bucket] + quantile * (hi[bucket] - med[bucket])
                return max(self.settings["minBid"], min(top_cash + 1, base * scale))
        return self.settings["minBid"]

    def ceiling(self, cur, budget, slots, mine, unsold):
        """Highest price worth paying now: what this site earns above the site that waiting
        would bring, in cash terms. Waiting is assumed to bring a middling site for almost
        nothing (rivals fight over the same few sites and leave many lots unsold), and nothing
        at all once the lots left are about as many as the free slots."""
        rest = sorted((self.site_value(i, mine) for i in unsold if i != cur), reverse=True)
        m = len(rest)
        if m < 3 * slots:
            alt = 0.0
        else:
            q = 0.35 + 0.4 * max(0.0, 1 - m / 20.0)
            alt = rest[min(m - 1, int(q * m))]
        gain = self.site_value(cur, mine) - alt
        hi = int(budget - 7000 * (len(mine) + slots))
        if gain <= 0 or hi <= 0:
            return 0
        need = 30000 * (len(mine) + 1) / 2

        def worth(cash):
            # the first credits after the auction buy the first contracts and compound
            return cash + 2.5 * min(cash, need)

        if worth(budget) - worth(budget - hi) <= gain:
            return hi
        lo, best = 0, 0
        while lo <= hi:
            mid = (lo + hi) // 2
            if worth(budget) - worth(budget - mid) <= gain:
                best, lo = mid, mid + 1
            else:
                hi = mid - 1
        return best

    def on_auction(self, v):
        a = v.get("auction")
        if not a:
            return None
        self.track(v)
        rid = a["roundId"]
        cur = self.sid.get(a["storeName"])
        if cur is None or a["currentLeader"] == self.name:
            return None
        mine = [i for i, who in self.owner.items() if who == self.name]
        slots = self.settings["maxStoresPerTeam"] - len(mine)
        if slots <= 0:
            return None
        unsold = [i for i in self.names if i not in self.owner]
        lots_left = len(unsold)
        ranked = sorted(unsold, key=self.equal_customers, reverse=True)
        f = ranked.index(cur) / max(1, len(ranked) - 1) if cur in ranked else 1.0
        bucket = 0 if f <= 0.1 else 1 if f <= 0.3 else 2 if f <= 0.6 else 3
        rivals = self.rivals_cash()
        top = rivals[0] if rivals else 0
        if rid not in self.expected:
            self.expected[rid] = self.table(lots_left, bucket, 0.0, self.start_cash, 1.0)
        now = v["nowMs"]
        left = a["endsAtEpochMs"] - now
        if not 0 < left <= self.timers[0] or now - self.last_bid < self.settings["bidCooldownMs"]:
            return None
        balance = v["me"]["balance"]
        key = (rid, len(mine))
        if key not in self.ceil_cache:
            self.ceil_cache[key] = self.ceiling(cur, balance, slots, mine, unsold)
        cap = min(self.ceil_cache[key], balance, self.settings["maxBid"])
        ask = max(self.settings["minBid"], a["currentHighBid"] + 1)
        if cap < ask:
            return None
        if rivals:
            want = 1.15 * self.table(lots_left, bucket, 1.0, top, self.scale())
            want = max(want, a["currentHighBid"] * 1.12 + 300)
        else:
            want = ask
        if lots_left - 1 < 3 * slots:
            want = cap                                    # few chances left: an empty slot costs far more
        self.last_bid = now
        return int(max(ask, min(cap, want)))

    # Proven 2 trading

    def _finances(self, view):
        if "leaderboard" not in view:
            self.revenue_change = {}
            return
        previous = self.teams
        self.teams = {r["teamName"]: (r["balance"], r["totalRevenue"]) for r in view["leaderboard"]}
        self.revenue_change = {n: rev - previous.get(n, (bal, rev))[1]
                               for n, (bal, rev) in self.teams.items()}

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
        if not shield and actual < p["price_limit"]:
            actual = max(1, nearest(actual * p["price_mult"]))
            desired = max(1, nearest(desired * p["price_mult"]))
        return actual, desired, shield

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
            return [quote(s["storeId"], p["price_limit"]) for s in stores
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
            price, target, shield = self._retail(
                sid, pools, zones, pricing_stock, cost, remaining, tick, prices
            )
            if prices.get(sid) != price:
                actions.append(quote(sid, price))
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

    def on_response(self, action, status, body):
        if status == 400 and body and action.get("type") == "contract":
            error = str(body.get("error", ""))
            if search(DURATION_ERROR, error):
                self.contract_error = error
