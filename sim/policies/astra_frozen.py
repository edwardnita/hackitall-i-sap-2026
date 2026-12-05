"""Frozen Astra challenger from docs/reviews/astra-strategy-second-opinion.md."""
from collections import Counter, defaultdict
from math import ceil, floor
from random import Random

from .astra_proven_frozen import GeneBot
from .astra_proven_base import nearest
from .common import order, quote


WINDOW = 10
RIVAL_PRICES = (.42, .62, .83)


def refund(value, penalty=20):
    return value - value * penalty // 100


class DeliveryPricing:
    """Predict sales and rating from public ratings, own stock and contract events."""

    def __init__(self, view):
        geometry = (view.get("map", {}).get("data") or {}).get("stores", ())
        self.zones = {row["name"]: tuple(row["zones"]) for row in geometry}
        self.pop = {row["name"]: row["population"] for row in view["zones"]}
        listed = [d["pricePerUnit"] for d in view["suppliers"]]
        self.minimum = min(listed)
        self.reservation = 3 * sum(listed) / len(listed)
        self.demand = 1.5
        self.weights = {}
        self.quotes = {}
        self.pending = {}
        self.last = {}
        self.sample = {}
        self.tick = -1

    def prepare(self, view):
        tick = view["tick"]
        if tick == self.tick:
            return
        self.stores = {s["storeId"]: s for s in view["market"]["stores"]}
        rows = {s["id"]: s for s in view["stores"] if s["owner"]}
        self.fixed = defaultdict(list)
        stats = (view.get("zone-stats") or {}).get("zones", ())
        if stats and self.tick <= 0:
            members = defaultdict(list)
            for zone in stats:
                for s in zone["stores"]:
                    members[s["storeName"]].append(zone["zoneName"])
            self.zones.update({name: tuple(zones) for name, zones in members.items()})
        for sid, row in rows.items():
            for z in self.zones.get(row["name"], ()):
                if sid not in self.stores:
                    self.fixed[z].append(row["rating"])
        self.members = {sid: self.zones.get(s["storeName"], ()) for sid, s in self.stores.items()}
        self.flow = {sid: [0] * WINDOW for sid in self.stores}
        self.lines = defaultdict(list)
        drills = {d["id"]: d for d in view["suppliers"]}
        for c in view["contracts"]["contracts"]:
            sid = c["storeId"]
            if sid not in self.stores:
                continue
            self.lines[sid].append(c)
            if c["startTick"] is not None:
                delay = 0
            else:
                d = drills[c["supplierId"]]
                if d["capacityPerTick"] - d["usedCapacity"] < c["quantityPerTick"]:
                    continue
                delay = 1
            for i in range(delay, min(WINDOW, c["endTick"] - tick)):
                self.flow[sid][i] += c["quantityPerTick"]
        for sid, old in self.last.items():
            if sid not in self.stores or self.tick != tick - 1:
                continue
            available, customers, price, scenarios = old
            row = self.stores[sid]
            sold = available - row["usedShelfSpace"]
            # A sold-out shop only tells us demand was at least its available stock.
            if sold < 0:
                continue
            if row["usedShelfSpace"] and customers and 0 < price < self.reservation:
                self.refit(sid, customers, price, sold)
            weights = self.weights.get(sid, (1 / 3,) * 3)
            errors = [min(4, abs(r - row["rating"]) / .025
                          + abs(units - sold) / max(4, available * .15))
                      for r, units in scenarios]
            fit = [(.15 + .85 * w) / (1 + e * e) for w, e in zip(weights, errors)]
            self.weights[sid] = tuple(.04 + .88 * w / sum(fit) for w in fit)
        self.last.clear()
        self.pending.clear()
        self.tick = tick

    def refit(self, sid, customers, price, sold):
        # The kit curve is the prior. Let uncensored sales adjust its scale gradually.
        exposure = customers * (1 - price / self.reservation)
        if exposure < 12:
            return
        observed = max(1.2, min(1.8, sold / exposure))
        self.sample[sid] = .9 * self.sample.get(sid, 1.5) + .1 * observed
        self.demand = sum(self.sample.values()) / len(self.sample)

    def geometry(self):
        sites = tuple(self.stores)
        indices = {z: i for i, z in enumerate(dict.fromkeys(z for zs in self.members.values() for z in zs))}
        zones = tuple((self.pop[z], sum(self.fixed[z]), len(self.fixed[z])) for z in indices)
        return sites, [tuple(indices[z] for z in self.members[sid]) for sid in sites], zones

    def project(self, model, prices, scenario, horizon):
        sites, membership, zones = model
        ratings = [self.stores[s]["rating"] for s in sites]
        stock = [self.stores[s]["usedShelfSpace"] for s in sites]
        shelves = [self.stores[s]["shelfCapacity"] for s in sites]
        flow = [self.flow[s] for s in sites]
        fractions = [max(0., 1 - price / self.reservation) for price in prices]
        rival_fraction = 1 - scenario
        rival_price = self.reservation * scenario
        receipts = 0
        first = []
        for tick in range(horizon):
            totals = [zone[1] for zone in zones]
            for i, indices in enumerate(membership):
                for z in indices:
                    totals[z] += ratings[i]
            customers = [[nearest(zones[z][0] * ratings[i] / totals[z]) for z in indices]
                         for i, indices in enumerate(membership)]
            demands = [[nearest(nearest(n * self.demand) * fractions[i]) for n in group]
                       for i, group in enumerate(customers)]
            wanted = list(map(sum, demands))
            available = [min(shelf, qty + supply[tick]) for shelf, qty, supply in zip(shelves, stock, flow)]
            sold = [min(need, have) for need, have in zip(wanted, available)]
            zone_sales = [zones[z][0] * zones[z][1] / total * self.demand * rival_fraction
                          for z, total in enumerate(totals)]
            zone_value = [units * rival_price for units in zone_sales]
            shop_sales = []
            for i, indices in enumerate(membership):
                per_zone = [q * sold[i] / wanted[i] if wanted[i] else 0 for q in demands[i]]
                shop_sales.append(per_zone)
                for z, q in zip(indices, per_zone):
                    zone_sales[z] += q
                    zone_value[z] += q * prices[i]
            for i, indices in enumerate(membership):
                diff = sold[i] / wanted[i] - .8 if wanted[i] else 0
                service = diff * (.02 if diff >= 0 else .05)
                price_delta = sum(q * (1 - prices[i] * zone_sales[z] / zone_value[z])
                                  for z, q in zip(indices, shop_sales[i])
                                  if q and zone_sales[z] > q and zone_value[z])
                ratings[i] = min(5., max(.5, ratings[i] + service
                                         + (.05 * price_delta / sold[i] if sold[i] else 0)))
                stock[i] = available[i] - sold[i]
                receipts += prices[i] * sold[i]
                if tick == 0:
                    first.append((available[i], sum(customers[i]), ratings[i], sold[i]))
        return receipts + self.minimum * sum(stock), first, ratings

    def select(self, sid, pools, cost, remaining, prices):
        flow = self.flow[sid]
        own = self.stores[sid]
        signature = tuple((c["contractId"], c["status"]) for c in self.lines[sid])
        cached = self.quotes.get(sid)
        horizon = max(1, min(WINDOW, remaining))
        if cached and cached[0] == signature and cached[1] == horizon and self.tick < cached[2] + 5:
            actual, target = cached[3:]
            self.pending[sid] = actual
            return actual, target, False

        pool = max(1, sum(pools))
        r = self.reservation
        midpoint = min(r, (r + cost) / 2)
        capacity = (own["usedShelfSpace"] + sum(flow[:horizon])) / horizon
        clearing = r * (1 - capacity / pool)
        limit = max(1, ceil(r) - 1)
        candidates = sorted({min(limit, max(1, nearest(p))) for p in
                             (midpoint - .12 * r, midpoint - .05 * r, midpoint, midpoint + .06 * r,
                              clearing - 1, clearing, clearing + 1)})
        model = self.geometry()
        sites, membership, zones = model
        i = sites.index(sid)
        anchor = [self.pending.get(s, prices.get(s, nearest(midpoint))) for s in sites]
        anchor = [p if p < r else nearest(midpoint) for p in anchor]
        weights = self.weights.get(sid, (1 / 3,) * 3)
        # A small continuation term values rating changes beyond the next delivery window.
        rating_value = 0
        for z in membership[i]:
            population, other, _ = zones[z]
            other += sum(self.stores[s]["rating"] for j, s in enumerate(sites) if j != i and z in membership[j])
            rating_value += (population * other / (own["rating"] + other) ** 2 if other else 0)
        rating_value *= max(0, midpoint - cost) * self.demand * max(0, 1 - midpoint / r)
        rating_value *= min(20, max(0, remaining - horizon))
        # Live refunds and prepayments are identical for every price on the same contract schedule.
        best = None
        for candidate in candidates:
            anchor[i] = candidate
            score = 0
            for weight, scenario in zip(weights, RIVAL_PRICES):
                money, _, ratings = self.project(model, anchor, scenario, horizon)
                score += weight * (money + rating_value * ratings[i])
            result = score, -abs(candidate - midpoint), candidate
            best = result if best is None else max(best, result)
        actual = best[2]
        target = min(actual, max(1, nearest(midpoint))) if capacity < pool / 3 else actual
        if not (own["usedShelfSpace"] or flow[0]):
            actual = 1_000_000
        self.quotes[sid] = signature, horizon, self.tick, actual, target
        self.pending[sid] = actual
        return actual, target, False

    def observe_next(self):
        if not self.pending:
            return
        model = self.geometry()
        sites = model[0]
        if not any(self.fixed.values()):
            return
        prices = [self.pending.get(s, 1_000_000) for s in sites]
        predictions = [self.project(model, prices, r, 1)[1] for r in RIVAL_PRICES]
        for i, sid in enumerate(sites):
            available, customers, _, _ = predictions[0][i]
            self.last[sid] = (available, customers, prices[i], tuple(rows[i][2:] for rows in predictions))


class AstraPricing(GeneBot):
    """Proven 2 with only its retail decision replaced."""

    def reset(self, view):
        super().reset(view)
        self.pricer = DeliveryPricing(view)

    def on_tick(self, view):
        if view["phase"] != "PLAYING" or not view["market"]["stores"]:
            return super().on_tick(view)
        self.pricer.prepare(view)
        actions = super().on_tick(view)
        self.pricer.observe_next()
        return actions

    def _retail(self, sid, pools, zones, available, cost, remaining, tick, prices):
        return self.pricer.select(sid, pools, cost, remaining, prices)


class AstraFull(AstraPricing):
    """Add portfolio bidding and marginal delivery procurement to Astra pricing."""

    timers = (150,)
    carry = None  # The study supplies fresh per-seat public measurements for each three-round series.

    def reset(self, view):
        super().reset(view)
        self.timers = (self.p["bid_guard_ms"],)
        self.memory = self.carry.setdefault(self.name, {}) if self.carry is not None else {}
        self.clearings = self.memory.setdefault("clearings", [])
        self.admissions = self.memory.setdefault("admissions", {})
        self.seen_active = set()
        self.cleared = None
        self.round_auction = set()
        self.last_lot = None
        self.last_lot_high = 0

    def close_observation(self, owners):
        if self.last_lot is None:
            return
        sold = owners.get(self.last_lot) is not None
        # The last public high can lag settlement by one publication.
        self.clearings.append((self.last_tier, self.last_lot_high if sold else 0))
        del self.clearings[:-60]
        self.last_lot = None

    def on_auction(self, view):
        lot = view["auction"]
        if self.last_lot != lot["storeName"]:
            self.close_observation({s["name"]: s["owner"] for s in view["stores"]})
        result = super().on_auction(view)
        self.last_lot = lot["storeName"]
        self.last_lot_high = max(lot["currentHighBid"], result or 0)
        return result

    def _auction_batch(self, view, rounds):
        rows = view["stores"]
        owners = {r["name"]: r["owner"] for r in rows if r["owner"]}
        self.mine = tuple(s for s, owner in owners.items() if owner == self.name)
        self.owned_count = len(self.mine)
        self.cash = view["me"]["balance"]
        self.site = rounds[0]["storeName"]
        self.future = sorted(set(self.members) - self.auctioned - owners.keys())
        self.remaining_lots = len(self.future) + 1
        counts = Counter(owners.values())
        max_sites = self.settings["maxStoresPerTeam"]
        rival_slots = sum(max_sites - counts[n] for n in self.teams if n != self.name)
        seekers = sum(not counts[n] for n in self.teams if n != self.name)
        self.urgent = not self.mine and self.remaining_lots <= max(2, .65 * (seekers + 1))
        sold_rate = (sum(price > 0 for _, price in self.clearings) + 8) / (len(self.clearings) + 9)
        self.occupancy = min(sold_rate, rival_slots / max(1, len(self.future)))
        occupied_zones = Counter(z for s in owners.keys() - set(self.mine) for z in self.members[s])
        unsold_zones = Counter(z for s in (*self.future, self.site) for z in self.members[s])
        self.auction_zones = {z: (occupied_zones[z], unsold_zones[z]) for z in self.population}
        expected_shops = max(1, sum(counts.values()) + self.remaining_lots * self.occupancy)
        self.tiers = [(d["pricePerUnit"], d["capacityPerTick"] / expected_shops) for d in self.drills]
        self.portfolios = {}
        self.last_tier = self.site_tier(self.site)
        # Compare buying now against six replays of remaining lot order and clearing quotes.
        samples = []
        rng = Random(f"Astra portfolio {self.name} {rounds[0]['roundId']}")
        tiers = {s: self.site_tier(s) for s in self.future}
        for _ in range(6):
            order_ = rng.sample(self.future, len(self.future))
            offers = {}
            for i, site in enumerate(order_):
                quotes = [price for tier, price in self.clearings if tier == tiers[site]]
                if not quotes:
                    quotes = [price for _, price in self.clearings]
                prior = min(self.settings["startingBalance"] // 2, (tiers[site] + 1) * 7500)
                visible_quote = rng.choice([*quotes, prior // 2, prior, 3 * prior // 2])
                late_discount = max(.5, 1 - .5 * i / max(1, rival_slots))
                offers[site] = max(self.settings["minBid"], floor(visible_quote * late_discount))
            samples.append(offers)
        self.bid_limit = self.option_value(samples)

    def portfolio(self, sites):
        key = tuple(sorted(sites))
        if key in self.portfolios:
            return self.portfolios[key]
        held = Counter(z for site in sites for z in self.members[site])
        # Every owned shop is guaranteed occupied. Untaken lots can remain empty.
        pools = []
        for site in sites:
            pool = 0
            for z in self.members[site]:
                rivals, future = self.auction_zones[z]
                own = held[z]
                won_before = sum(z in self.members[s] for s in self.mine)
                expected = rivals + own + self.occupancy * (future - own + won_before)
                pool += nearest(nearest(self.population[z] / max(1., expected)) * self.demand)
            pools.append(pool)
        r = self.reservation
        # Give each shop its own share of the supplier stack, then jointly finance them.
        profit, reserve = 0., 0
        for site, pool in zip(sites, pools):
            quantity = 0.
            for listed, capacity in self.tiers:
                cost = listed * 8 / 7
                demand = max(0, floor(pool * (1 - cost / r) / 2))
                extra = max(0, min(demand - quantity, capacity, self.shelves[site] - quantity))
                if extra:
                    quantity += extra
                    price = r * (1 - quantity / max(1, pool))
                    profit += extra * max(0, price - cost)
                    reserve += ceil(extra * listed * 3)
        result = profit * max(0, self.horizon - 2), reserve
        self.portfolios[key] = result
        return result

    def site_tier(self, site):
        traffic = sum(self.population[z] / max(1, sum(self.auction_zones[z]))
                      for z in self.members[site])
        return int(min(3, traffic * self.demand / max(1, self.shelves[site]) * 2))

    def option_value(self, samples):
        waiting, buying = [], []
        room = self.settings["maxStoresPerTeam"] - len(self.mine)
        base, _ = self.portfolio(self.mine)
        value, reserve = self.portfolio((*self.mine, self.site))
        for offers in samples:
            # Search the affordable frontier, including no purchases. Shortlist by stand-alone value.
            future = sorted(offers, key=lambda s: self.portfolio((*self.mine, s))[0] - offers[s],
                            reverse=True)[:8]
            pass_value = base
            buy_cap = max(0, min(self.cash - reserve, value - base))
            for i, site in enumerate(future):
                paid = offers[site]
                projected, cash = self.portfolio((*self.mine, site))
                if paid + cash <= self.cash:
                    pass_value = max(pass_value, projected - paid)
                if room == 2:
                    projected, cash = self.portfolio((self.site, site))
                    buy_cap = max(buy_cap, min(self.cash - paid - cash, projected - paid - base))
                    for other in future[i + 1:]:
                        price = paid + offers[other]
                        projected, cash = self.portfolio((site, other))
                        if price + cash <= self.cash:
                            pass_value = max(pass_value, projected - price)
            waiting.append(pass_value)
            # Convert profit and financing into the maximum price relative to passing.
            cap = min(self.cash - reserve, value - pass_value)
            if room == 2:
                for site in future:
                    projected, cash = self.portfolio((self.site, site))
                    paid = offers[site]
                    cap = max(cap, min(self.cash - paid - cash, projected - paid - pass_value))
            buying.append(min(cap, buy_cap))
        cap = floor(sum(buying) / len(buying))
        if self.urgent:
            # Pay for qualification while keeping enough to seed trade in this store.
            emergency = self.minimum * 3 if not self.future else min(reserve, self.cash // 5)
            if self.remaining_lots <= 2:
                cap = max(cap, self.cash - emergency)
            else:
                cap = max(cap, min(self.cash - emergency, max(self.cash // 2, self.settings["minBid"])))
        return min(cap, self.settings["maxBid"])

    def _auction_choice(self, rounds, now, deadline):
        lot = rounds[0]  # The frozen study uses sequential auctions.
        high = lot["currentHighBid"]
        if lot["currentLeader"] == self.name or now - self.last_bid_ms < self.settings["bidCooldownMs"]:
            return None
        ask = max(self.settings["minBid"], high + 1)
        if ask > self.bid_limit:
            return None
        if not self.urgent and high and deadline - now > self.settings["bidCooldownMs"] + self.p["bid_guard_ms"]:
            return None
        bid = self.bid_limit if high else min(self.bid_limit, max(ask, self.g["opening_bid"]))
        return lot["roundId"], bid

    def on_tick(self, view):
        if view["phase"] != "PLAYING" or not view["market"]["stores"]:
            return super().on_tick(view)
        tick = view["tick"]
        if tick <= self.last_tick:
            return []
        rows = view["stores"]
        self.close_observation({s["name"]: s["owner"] for s in rows})
        if self._receipt:
            self._horizon({"contractError": self._receipt.pop("contractError")}, tick)
        else:
            self._horizon(view, tick)
        remaining = max(1, self.horizon - tick)
        self._suppliers(view)
        self.pricer.prepare(view)
        prices = {s["id"]: s["pricing"][0]["price"] for s in rows if s["owner"] == self.name and s.get("pricing")}
        topology = self.pricer.geometry()
        sites, membership, zones = topology
        ratings = [self.pricer.stores[s]["rating"] for s in sites]
        totals = [other + sum(r for r, group in zip(ratings, membership) if z in group)
                  for z, (_, other, _) in enumerate(zones)]
        pools, actions = {}, []
        for i, sid in enumerate(sites):
            capacity = [nearest(nearest(zones[z][0] * ratings[i] / totals[z]) * self.pricer.demand)
                        for z in membership[i]]
            cost = next((d["pricePerUnit"] for d in self.drills if self.free[d["id"]] > 0), self.minimum)
            actual, target, _ = self.pricer.select(sid, capacity, cost, remaining, prices)
            if prices.get(sid) != actual:
                actions.append(quote(sid, actual))
            demand = sum(nearest(pop * max(0., 1 - target / self.reservation)) for pop in capacity)
            pools[sid] = min(self.pricer.stores[sid]["shelfCapacity"], demand), target
        self.pricer.observe_next()
        self.procure(pools, remaining, view["me"]["balance"], actions)
        if not self.probed:
            d = self.drills[0]
            actions.append(order(sites[0], d["id"], 1, self.p["max_game_ticks"] + 1, d["pricePerUnit"]))
            self.probed = True
        self.last_tick = tick
        return actions

    def procure(self, pools, remaining, cash, actions):
        tick = self.pricer.tick
        terms = sorted({min(d, self.limit, remaining) for d in (3, 5, 10)})
        if remaining < 2 or max(terms) < 2 or self.submissions >= self.p["contract_limit"]:
            return
        free = self.free.copy()
        rankings = {d["id"]: i for i, d in enumerate(self.drills)}
        plans = {sid: list(deliveries) for sid, deliveries in self.pricer.flow.items()}
        queued = []
        live = 0
        for sid, lines in self.pricer.lines.items():
            for c in lines:
                live += 1
                pid = c["supplierId"]
                key = rankings[pid]
                signed = c["endTick"] - c["durationTicks"]
                if c["startTick"] is not None:
                    cid = c["contractId"]
                    if cid not in self.seen_active:
                        lag = c["startTick"] - signed
                        seen, total = self.admissions.get(key, (0, 0))
                        self.admissions[key] = seen + 1, total + lag
                        self.seen_active.add(cid)
                else:
                    queued.append((sid, c, tick - signed))
                    if free[pid] >= c["quantityPerTick"]:
                        free[pid] -= c["quantityPerTick"]

        # Every accepted candidate consumes both shared cash and expected drill capacity.
        for _ in range(min(4, self.p["live_limit"] - live, self.p["contract_limit"] - self.submissions)):
            choice = None
            for sid, (demand, target) in pools.items():
                if not demand or not target or min(plans[sid][1:5]) >= demand:
                    continue
                store = self.pricer.stores[sid]
                forecast = min(WINDOW, remaining)
                baseline = self.cashflow(store, plans[sid], demand, target, forecast)
                for d in self.drills:
                    pid, listed = d["id"], d["pricePerUnit"]
                    if listed >= target or free[pid] < 1:
                        continue
                    seen, total = self.admissions.get(rankings[pid], (0, 0))
                    delay = min(3, max(1, nearest(total / seen))) if seen else 1
                    # A small priority premium can keep a tight supplier's ticket viable.
                    tight = free[pid] * 8 < d["capacityPerTick"]
                    # List-price and priority tickets compete on expected admission and cash cost.
                    offers = ((listed, delay + int(tight)), (listed + 2, delay)) if tight else ((listed, delay),)
                    for offer, lag in offers:
                        for term in terms:
                            if term <= lag:
                                continue
                            first, end = lag, min(forecast, term)
                            need = max(0, demand - min(plans[sid][first:end], default=demand))
                            # Split the requested flow so partial spare capacity can admit a ticket.
                            q = min(ceil(need / 2), free[pid], cash // (offer * term))
                            if q < 1:
                                continue
                            proposal = plans[sid].copy()
                            for i in range(first, end):
                                proposal[i] += q
                            cost = q * term * offer
                            gain = self.cashflow(store, proposal, demand, target, forecast) - baseline - cost
                            if gain <= 0:
                                continue
                            priority = gain / max(cost, self.settings["startingBalance"] / 10) if tick else gain
                            item = (priority, gain, -cost, sid, pid, q, term, offer, proposal)
                            if choice is None or item[:3] > choice[:3]:
                                choice = item
            if choice is None:
                break
            _, _, negative_cost, sid, pid, q, term, offer, plan = choice
            plans[sid] = plan
            cash += negative_cost
            free[pid] -= q
            self.submissions += 1
            actions.append(order(sid, pid, q, term, offer))

        for sid, c, age in queued:
            term_left = c["endTick"] - tick
            paid = c["quantityPerTick"] * c["offeredPrice"] * c["durationTicks"]
            payback = refund(paid, self.p["cancel_percent"])
            demand, target = pools[sid]
            pid, q = c["supplierId"], c["quantityPerTick"]
            if free[pid] >= q or term_left <= 0 or age < 1:
                continue
            # A stalled ticket's prepaid cash can be recovered when even an optimistic
            # delivery estimate loses to the refund, or when we have placed its replacement.
            drips = min(q, demand)
            optimistic = drips * max(0, term_left - 1) * target
            covered = min(plans[sid][1:4]) >= demand
            if payback >= optimistic or covered:
                actions.append(dict(type="cancel", contractId=c["contractId"]))

    def cashflow(self, store, flow, demand, price, horizon):
        receipts = 0
        stock = store["usedShelfSpace"]
        shelf = store["shelfCapacity"]
        for q in flow[:horizon]:
            stock = min(shelf, stock + q)
            sold = min(stock, demand)
            receipts += sold * price
            stock -= sold
        return receipts + stock * self.minimum
