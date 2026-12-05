"""Flexible supply strategy values customer access against supplier scarcity.
It passes weak lots, saves funds for contracts, and adapts bids to competition.
Orders switch away from queues and adjust quantity, duration, and premium.
Prices react to demand, shelf stock, and rival occupancy."""

from collections import Counter, defaultdict
from math import ceil
from random import Random
from re import search

from .common import order, quote, rounded


class Policy:
    timers = (800, 140)
    tick_zero = True

    def __init__(self, ticks=None):
        self.ticks = ticks
        self.horizon = ticks if ticks is not None else 500
        self.duration_cap = max(1, ticks // 10) if ticks is not None else 42

    def reset(self, view):
        self.team = view['me']['teamName']
        self.random = Random(self.team)
        self.pop = {z['name']: z['population'] for z in view['zones']}
        self.store_zones = {}
        self.shelves = {s['name']: s['shelfCapacity'] for s in view['storeDetails']}
        map_data = view['map'].get('data')
        if map_data:
            self.store_zones = {s['name']: tuple(s['zones']) for s in map_data['stores']}
        self.zone_counts = Counter(z for zones in self.store_zones.values() for z in zones)
        self.store_count = len(view['stores'])
        self.team_count = max(1, len(view['teamDisplayNames']))
        self.skus = {s['id'] for s in view['suppliers']
                     if (s['productCategory'], s['qualityTier']) == ('PRODUCE', 'STANDARD')}
        costs = [s['pricePerUnit'] for s in view['suppliers'] if s['id'] in self.skus]
        self.wholesale = min(costs, default=1)
        self.reservation = 3 * sum(costs) / max(1, len(costs))
        total_supply = sum(s['capacityPerTick'] for s in view['suppliers'] if s['id'] in self.skus)
        self.auction_supply = 1.8 * total_supply / max(1, 2 * self.team_count)
        self.store_bias = {name: self.random.uniform(0.94, 1.06) for name in sorted(self.shelves)}
        self.visited = set()
        self.challenged = set()
        self.attempted = set()
        self.last_bid = -10**12
        self.bid_bias = self.random.uniform(0.88, 1.12)
        self.term_bias = self.random.randrange(-3, 4)
        self.supplier_bias = {pid: self.random.uniform(-1.1, 1.1) for pid in sorted(self.skus)}
        self.prices = {}
        self.queue_failures = defaultdict(float)
        self.learned_end = None
        self.contracts_signed = 0

    def _value(self, name, owned_zones):
        zones = self.store_zones.get(name, ())
        customers = sum(self.pop.get(z, 0) / max(1, self.zone_counts[z])
                        * (0.63 if z in owned_zones else 1) for z in zones)
        if not zones:
            customers = sum(self.pop.values()) / max(1, self.store_count)
        shelf = self.shelves.get(name) or 100
        pool = max(1, 1.5 * customers)
        ideal = (self.reservation + self.wholesale) / 2
        rate = min(shelf, pool * max(0, 1 - ideal / max(1, self.reservation)))
        plentiful_profit = rate * (max(ideal, self.reservation * (1 - rate / pool)) - self.wholesale)
        limited_rate = min(rate, self.auction_supply)
        scarce_profit = limited_rate * (self.reservation * (1 - limited_rate / pool) - self.wholesale)
        return (0.65 * plentiful_profit + 0.35 * scarce_profit) * self.store_bias.get(name, 1)

    def on_auction(self, view):
        lot = view['auction']
        name = lot['storeName']
        if name not in self.store_zones:
            self.store_zones[name] = tuple(lot['zoneNames'])
            self.zone_counts.update(lot['zoneNames'])
        self.visited.add(name)
        if lot['roundId'] in self.attempted and lot['currentLeader'] not in (None, self.team):
            self.challenged.add(lot['roundId'])
        if self.horizon < 20 or not self.skus or lot['currentLeader'] == self.team:
            return
        left = lot['endsAtEpochMs'] - view['nowMs']
        settings = view['auctionSettings']
        if not 0 < left <= 800 or view['nowMs'] - self.last_bid < settings['bidCooldownMs']:
            return
        owned = {s['name'] for s in view['stores'] if s['owner'] == self.team}
        other_leads = [a for a in view['auctions'] if a['roundId'] != lot['roundId']
                       and a['currentLeader'] == self.team]
        slots = settings['maxStoresPerTeam'] - len(owned) - len(other_leads)
        if slots <= 0:
            return
        owned_zones = {z for s in owned for z in self.store_zones.get(s, ())}
        value = self._value(name, owned_zones)
        future = sorted((self._value(s, owned_zones) for s in self.shelves if s not in self.visited),
                        reverse=True)
        alternatives = sum(v > value * 1.06 for v in future)
        allowance = (7 if not owned else 10) + len(self.visited) // 5
        if alternatives > allowance or (lot['currentHighBid'] > 500 and alternatives > allowance - 3):
            return
        cash = view['me']['balance'] - sum(a['currentHighBid'] for a in other_leads)
        starting = settings['startingBalance']
        reserve = int(starting * (0.5 if not owned else 0.39))
        ceiling = min(cash - reserve, settings['maxBid'],
                      int(starting * (0.29 if not owned else 0.22)),
                      int(self.horizon * value * 0.055 * self.bid_bias))
        required = max(settings['minBid'], lot['currentHighBid'] + 1)
        if required > ceiling:
            return
        self.last_bid = view['nowMs']
        self.attempted.add(lot['roundId'])
        if lot['roundId'] in self.challenged or left <= 250:
            increment = int(min(1800, max(35, value * 0.22)) * self.bid_bias)
        else:
            increment = min(90, required // 8)
        return min(ceiling, required + increment)

    def _pools(self, view, stores):
        pools = {s['storeId']: [] for s in stores}
        zone_stats = view.get('zone-stats')
        if zone_stats:
            for zone in zone_stats['zones']:
                owned = [s for s in zone['stores'] if s['ownerTeam']]
                total = sum(s['rating'] for s in owned)
                if total:
                    pop = zone['population']
                    for s in owned:
                        if s['storeId'] in pools:
                            pools[s['storeId']].append(rounded(1.5 * rounded(pop * s['rating'] / total)))
            return pools
        owned_counts = Counter(z for s in view['stores'] if s['owner']
                               for z in self.store_zones.get(s['name'], ()))
        for s in stores:
            zones = self.store_zones.get(s['storeName'], ())
            pools[s['storeId']] = [rounded(1.5 * rounded(self.pop.get(z, 0) / max(1, owned_counts[z])))
                                   for z in zones]
        return pools

    def _demand(self, pools, price):
        fraction = max(0, 1 - price / self.reservation)
        return sum(rounded(pool * fraction) for pool in pools)

    def _price(self, pools, target, cost):
        if target <= 0 or not any(pools):
            return max(1, min(1_000_000, ceil(self.reservation)))
        highest = max(1, min(1_000_000, ceil(self.reservation)))
        ideal = min(highest, max(1, int((self.reservation + cost) / 2)))
        if self._demand(pools, ideal) <= target:
            lo, hi = max(1, ideal - 3), min(highest, ideal + 4)
        else:
            lo, hi = ideal, highest
            while hi - lo > 1:
                middle = (lo + hi) // 2
                if self._demand(pools, middle) >= target:
                    lo = middle
                else:
                    hi = middle
            lo, hi = max(1, lo - 1), min(highest, lo + 4)
        return max(range(lo, hi + 1), key=lambda p: (
            (p - cost) * min(target, self._demand(pools, p)), p))

    def _duration(self, ticks_left, cash, need, cost):
        return min(self.duration_cap, ticks_left, 41 + self.term_bias,
                   max(5, int(cash * 0.52 / max(1, need * cost))))

    def on_response(self, action, status, body):
        if self.ticks is not None or status != 400 or action['type'] != 'contract':
            return
        message = str(body).lower()
        limit = search(r'(?:limit of|at most|maximum of|max_contract_duration\D{0,8})\s*(\d+)', message)
        attempted = action['durationTicks']
        if limit and 1 <= int(limit[1]) < attempted:
            self.duration_cap = int(limit[1])
            self.learned_end = self.duration_cap * 10
        else:
            self.duration_cap = min(self.duration_cap, max(1, (attempted + 1) // 2))

    def on_tick(self, view):
        stores = view['market']['stores']
        if not stores or not self.skus:
            return
        tick = view['tick']
        left = self.ticks - tick if self.ticks is not None else self.duration_cap + 1
        if self.ticks is None:
            expected_end = self.learned_end or self.horizon
            if expected_end - 14 <= tick <= expected_end + 9:
                left = min(left, max(3, expected_end - tick))
        cash = view['me']['balance']
        pools = self._pools(view, stores)
        suppliers = [s for s in view['suppliers'] if s['id'] in self.skus]
        free = {s['id']: s['capacityPerTick'] - s['usedCapacity'] for s in suppliers}
        now, later, delivery_cost, ending = Counter(), Counter(), Counter(), Counter()
        for c in view['contracts']['contracts']:
            sid, pid = c['storeId'], c['supplierId']
            q = c['quantityPerTick']
            if c['status'] == 'ACTIVE':
                now[sid] += q
                delivery_cost[sid] += q * c['offeredPrice']
                if c['endTick'] > tick + 1:
                    later[sid] += q
                if c['endTick'] <= tick + 3:
                    ending[sid] += q
            elif c['status'] == 'QUEUED':
                if c['durationTicks'] + tick == c['endTick']:
                    later[sid] += q
                    free[pid] = free.get(pid, 0) - q
                else:
                    self.queue_failures[pid] = min(6, self.queue_failures[pid] + 1.4)
                    status = yield dict(type='cancel', contractId=c['contractId'])
                    if status == 200:
                        cash += q * c['offeredPrice'] * c['durationTicks'] * 4 // 5
        for pid in self.queue_failures:
            self.queue_failures[pid] *= 0.985
        total_supply = sum(s['capacityPerTick'] for s in suppliers)
        contested = sum(free.values()) < 0.28 * total_supply
        suppliers.sort(key=lambda s: (
            s['pricePerUnit'] + 0.55 * self.queue_failures[s['id']]
            + (self.supplier_bias[s['id']] if contested else 0), -free[s['id']]))
        base_price = (self.reservation + self.wholesale) / 2
        base_needs = {}
        if contested:
            base_needs = {s['storeId']: max(
                0, min(s['shelfCapacity'], self._demand(pools[s['storeId']], base_price))
                - later[s['storeId']] - s['usedShelfSpace'] // 12) for s in stores}
        for store in sorted(stores, key=lambda s: -sum(pools[s['storeId']])):
            sid = store['storeId']
            base_needs.pop(sid, None)
            demand = pools[sid]
            shelf = store['shelfCapacity']
            inventory = store['usedShelfSpace']
            available = min(shelf, inventory + now[sid])
            usable = [s for s in suppliers if free[s['id']] > 0]
            listed = usable[0]['pricePerUnit'] if usable else self.wholesale
            price_cost = min(self.reservation - 1, delivery_cost[sid] / now[sid] if now[sid] else listed)
            if left <= 4 and self.ticks is not None:
                target = min(available, now[sid] + ceil(inventory / max(1, left)))
                price_cost = min(price_cost, self.wholesale)
            else:
                buffer = min(max(0, shelf - now[sid]), ending[sid] // 3) if contested else 0
                target = min(available, max(1, now[sid] + ceil((inventory - buffer) / 3)))
                pressure = max(0, inventory + now[sid] * 2 - shelf - target)
                price_cost = max(self.wholesale * 0.65, price_cost - 0.45 * price_cost * pressure / max(1, shelf))
            price = self._price(demand, target, price_cost)
            if price != self.prices.get(sid):
                status = yield quote(sid, price)
                if status == 200:
                    self.prices[sid] = price
            if left < 2 or self.duration_cap < 2 or not demand:
                continue
            ideal_price = (self.reservation + listed) / 2
            ideal_rate = min(shelf, self._demand(demand, ideal_price))
            duration = self._duration(left, cash, ideal_rate, listed)
            excess = max(0, inventory - max(0, ideal_rate - now[sid]))
            need = max(0, ideal_rate - later[sid] - excess // max(2, (duration - 1) // 2))
            if later[sid] and need <= max(2, ideal_rate // 12):
                continue
            other_need = sum(base_needs.values())
            if other_need and need:
                available_supply = sum(max(0, free[s['id']]) for s in usable)
                need = min(need, ceil(available_supply * need / (need + other_need)))
            for supplier in usable:
                if need <= 0 or duration < 2 or self.contracts_signed >= 5000:
                    break
                pid = supplier['id']
                cost = supplier['pricePerUnit']
                if cost + 2 >= self.reservation:
                    break
                offer = min(1_000_000, cost + int(self.queue_failures[pid]))
                effective_cost = offer * duration / (duration - 1)
                if effective_cost >= min(self.reservation, 1_000_000):
                    continue
                profitable = self._demand(demand, (self.reservation + effective_cost) / 2)
                count = min(need, profitable - later[sid], free[pid], cash // (offer * duration))
                if count <= 0:
                    continue
                split = 2 if contested and count >= 12 else 1
                first = count // split
                for chunk in (first, count - first) if split == 2 else (count,):
                    if self.contracts_signed >= 5000:
                        break
                    status = yield order(sid, pid, chunk, duration, offer)
                    if status in (400, 429):
                        break
                    if status == 200:
                        self.contracts_signed += 1
                        cash -= chunk * duration * offer
                        free[pid] -= chunk
                        need -= chunk
                        later[sid] += chunk
                if status in (400, 429) or self.contracts_signed >= 5000:
                    break
