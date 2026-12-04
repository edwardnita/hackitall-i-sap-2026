"""Value outpost portfolios, finance supply in stages and price for rating returns."""

from collections import Counter, defaultdict
from math import ceil, floor, sqrt
import re
from zlib import crc32

from .common import demand_curve, order, quote, rounded


class LargePriceCurve:
    """Evaluate demand at candidate prices without allocating a dense price grid."""

    def __init__(self, parts, reservation):
        self.parts = parts
        self.reservation = reservation

    def __len__(self):
        return min(1_000_000, ceil(self.reservation)) + 1

    def __getitem__(self, price):
        fraction = max(0., 1 - price / self.reservation)
        return sum(rounded(pool * fraction) for pool in self.parts)


class Generalist:
    """Shared trading and auction rules with the first attack control's defaults."""

    tick_zero = True
    timers = (900, 325)
    shield_at_award = True

    def __init__(self, ticks=None, auction="portfolio", supply="staged", rating=True, insure=False):
        self.announced_ticks = ticks
        self.auction_style = auction
        self.supply_style = supply
        self.invest = rating
        self.insure = insure

    def reset(self, view):
        self.name = view["me"]["teamName"]
        self.settings = view["auctionSettings"]
        self.population = {z["name"]: z["population"] for z in view["zones"]}
        self.shelves = {s["name"]: s["shelfCapacity"] for s in view["storeDetails"]}
        geometry = (view.get("map") or {}).get("data") or {}
        self.members = {s["name"]: tuple(s["zones"]) for s in geometry.get("stores", ())}
        self.team_count = len(view["teamDisplayNames"])
        self.completed = set()
        self.batch = None
        self.bid_clock = self.last_bid = -float("inf")
        self.pick = None
        self.horizon = self.announced_ticks or 500
        self.limit = min(self.horizon, max(1, self.horizon // 10))
        self.probe_sent = False
        self.drills = tuple(sorted(view["suppliers"], key=lambda d: (d["pricePerUnit"], d["id"])))
        self.minimum = self.drills[0]["pricePerUnit"] if self.drills else 0
        self.mean_cost = sum(d["pricePerUnit"] for d in self.drills) / max(1, len(self.drills))
        self.reserve_price = max(1., 3 * self.mean_cost)
        self.total_capacity = sum(d["capacityPerTick"] for d in self.drills)
        self.demand = 1.5
        self.observations = []
        self.economies = tuple((d, k) for d in (1.5, 1., 2.) for k in (3., 2., 4.))
        self.last_tick = -1
        self.previous = {}
        self.last_revenue = {}
        self.previous_rating = {}
        self.peer_estimates = {}
        self.signal = Counter()
        self.last_lead = {}
        self.misses = Counter()
        self.last_miss_tick = {}
        self.last_probe = -100

    def on_award(self, view):
        return [quote(s["storeId"], 1_000_000) for s in view["market"]["stores"]
                if self._posted(view, s["storeId"]) != 1_000_000]

    def _forecast_site(self, name, occupied, pending, mine):
        shops = min(len(self.shelves), self.team_count * self.settings["maxStoresPerTeam"])
        capacity = self.total_capacity / max(1, shops)
        zones = self.members.get(name)
        if zones:
            people = sum(self.population[z] /
                         (1 + occupied[z] + self.occupancy * max(0, pending[z] - 1)) *
                         (1 - mine[z] / (1 + occupied[z] + max(0, pending[z] - 1)))
                         for z in zones)
        else:
            people = sum(self.population.values()) / max(1, len(self.population)) / 4
        pool = people * self.demand
        term = max(2, min(8, self.limit))
        cost = (self.minimum + 1) * term / (term - 1)
        flow = min(self.shelves[name], 1.5 * capacity, pool * max(0., 1 - cost / self.reserve_price) / 2)
        retail = self.reserve_price * (1 - flow / pool) if pool else 0
        return flow * max(0, retail - cost), flow

    def _prepare_auction(self, view, rounds):
        self.batch = rounds[0]["roundId"]
        self.batch_bids = set()
        self.cash = view["me"]["balance"]
        self.funds = {x["teamName"]: x["balance"] for x in view["leaderboard"]}
        for lot in rounds:
            self.members[lot["storeName"]] = tuple(lot["zoneNames"])
        stores = view["stores"]
        self.owners = {s["name"]: s["owner"] for s in stores if s["owner"]}
        self.own = [s for s, owner in self.owners.items() if owner == self.name]
        self.awards = Counter(self.owners.values())
        self.remaining = set(self.shelves) - self.completed
        self.completed.update(lot["storeName"] for lot in rounds)
        self.at_risk = self.team_count - len(self.awards)
        self.slots = min(2, self.settings["maxStoresPerTeam"])
        self.occupancy = min(1., (self.team_count * self.settings["maxStoresPerTeam"] -
                                 len(self.owners)) / max(1, len(self.remaining)))
        occupied = Counter(z for s in self.owners for z in self.members.get(s, ()))
        pending = Counter(z for s in self.remaining for z in self.members.get(s, ()))
        mine = Counter(z for s in self.own for z in self.members.get(s, ()))
        self.site = {s: self._forecast_site(s, occupied, pending, mine) for s in self.remaining}
        # An award in a shared zone can be a better outcome than a rival taking that same site.
        self.opening_flow = sum(self._forecast_site(
            s, occupied - Counter(self.members.get(s, ())), pending, Counter())[1] for s in self.own)
        self.site_order = sorted((value for value, _ in self.site.values()), reverse=True)

    def _auction_bid(self, lot, slack, rounds):
        name = lot["storeName"]
        daily, flow = self.site[name]
        left = len(self.remaining)
        owned = len(self.own)
        if owned >= self.slots or lot["currentLeader"] == self.name:
            return None
        first = owned == 0
        # The number of credible later alternatives determines when an award is worth a slot.
        qualify = first and left <= max(4, ceil(1.35 * self.at_risk))
        force = first and left <= max(2, self.at_risk)
        insurance = (self.insure and self.slots == 1 and qualify and len(rounds) > 1
                     and not any(item["currentLeader"] == self.name for item in rounds))
        if (lot["roundId"] not in self.batch_bids and owned + len(self.batch_bids) >= self.slots
                and not insurance):
            return None
        broad = self.auction_style == "broad"
        selective = self.auction_style == "selective"
        fraction = .48 if broad else .20 if selective else .30 if owned else .23
        acceptable = max(1, ceil(left * fraction))
        if left <= (5 if selective else 8) or qualify:
            acceptable = left
        if daily < self.site_order[acceptable - 1]:
            return None
        if not daily and not first:
            return None
        cost = self.minimum + 2
        reserve = min(self.cash * .55, ceil((self.opening_flow + flow) * cost * (3 if selective else 4)))
        capital = self.cash - reserve
        if first and self.slots > 1 and not qualify:
            if selective:
                premier = daily >= self.site_order[min(2, len(self.site_order) - 1)]
                fraction = .76 if premier else .52
            else:
                fraction = .44 if broad else .65
            capital = min(capital, self.cash * fraction)
        if force:
            capital = max(capital, self.cash * (.98 if left > len(rounds) else 1))
        value = daily * max(0, self.horizon - 2)
        ceiling = min(self.settings["maxBid"], floor(capital),
                      max(self.settings["minBid"], floor(value * .55)) if not qualify else self.cash)
        high = lot["currentHighBid"]
        ask = max(high + 1, self.settings["minBid"])
        if ask > ceiling:
            return None
        if slack > 900:
            if high and not force:
                return None
            bid = min(ceiling, max(ask, 21 if not force else floor(ceiling * .75)))
        elif slack > 325 and not force:
            return None
        else:
            bid = ceiling if high or force else ask
        priority = daily / ask if insurance else daily - bid / max(1, self.horizon)
        return (priority, crc32((self.name + name).encode()), bid)

    def _record_auction(self, rounds):
        for lot in rounds:
            rid = lot["roundId"]
            leader = lot["currentLeader"]
            high = lot["currentHighBid"]
            if self.last_lead.get(rid) == (leader, high):
                continue
            self.last_lead[rid] = leader, high
            if leader and leader != self.name and high == 11:
                self.signal[leader] += 1

    def on_auction(self, view):
        current = view["auction"]
        if not current:
            return None
        rounds = view.get("auctions") or [current]
        if self.batch != rounds[0]["roundId"]:
            self._prepare_auction(view, rounds)
        self._record_auction(rounds)
        now = view["nowMs"]
        if now != self.bid_clock:
            self.bid_clock = now
            self.pick = None
            if now - self.last_bid >= self.settings["bidCooldownMs"]:
                slack = current["endsAtEpochMs"] - now
                choices = []
                for lot in rounds:
                    bid = self._auction_bid(lot, slack, rounds)
                    if bid is not None:
                        choices.append((*bid, lot["roundId"]))
                if choices:
                    _, _, bid, rid = max(choices)
                    self.pick = rid, bid
        if self.pick and self.pick[0] == current["roundId"]:
            self.last_bid = now
            return self.pick[1]
        return None

    def on_bid_result(self, rid, amount, status):
        if status == 200:
            self.batch_bids.add(rid)

    def on_response(self, action, status, body):
        if status == 400 and body:
            match = re.search(r"duration must not exceed the limit of (\d+) ticks", body.get("error", ""))
            if match:
                self.limit = int(match[1])
                if self.announced_ticks is None:
                    self.horizon = max(2, 10 * self.limit)

    @staticmethod
    def _posted(view, sid):
        for row in view["stores"]:
            if row["id"] == sid:
                pricing = row.get("pricing")
                return pricing[0]["price"] if pricing else None

    def _topology(self, view):
        self.play_owners = {s["id"]: s["owner"] for s in view["stores"] if s["owner"]}
        self.play_members = defaultdict(list)
        self.zone_shops = defaultdict(list)
        zones = (view.get("zone-stats") or {}).get("zones", ())
        if zones:
            for z in zones:
                name = z["zoneName"]
                self.population[name] = z["population"]
                for s in z["stores"]:
                    sid = s["storeId"]
                    if sid in self.play_owners:
                        self.play_members[sid].append(name)
                        self.zone_shops[name].append(sid)
        else:
            for s in view["stores"]:
                sid = s["id"]
                if sid in self.play_owners:
                    for z in self.members.get(s["name"], ()):
                        self.play_members[sid].append(z)
                        self.zone_shops[z].append(sid)
        self.zone_shops = dict(self.zone_shops)

    def _fit(self, shops, tick):
        if self.last_tick != tick - 1:
            return
        for shop in shops:
            last = self.previous.get(shop["storeId"])
            if last is None:
                continue
            customers, price, available = last
            remainder = shop["usedShelfSpace"]
            if 0 < remainder < available and 0 < price < 1_000_000:
                self.observations.append((customers, price, available - remainder))
        self.observations = self.observations[-12:]
        if not self.observations or not self.mean_cost or len(self.economies) == 1:
            return
        plausible = []
        for d, k in self.economies:
            if all(abs(sum(rounded(rounded(n * d) * max(0., 1 - price / (k * self.mean_cost)))
                           for n in customers) - sold) <= len(customers)
                   for customers, price, sold in self.observations):
                plausible.append((d, k))
        if plausible:
            self.economies = tuple(plausible)
            self.demand, k = plausible[0]
            self.reserve_price = self.mean_cost * k

    def _market(self, view, tick):
        rows = [s for s in view["stores"] if s["owner"]]
        self.ratings = {s["id"]: s["rating"] for s in rows}
        self.visible = {s["id"]: s["pricing"][0]["price"] for s in rows if s.get("pricing")}
        self.zone_ratings = {z: sum(self.ratings[s] for s in ids) for z, ids in self.zone_shops.items()}
        revenue = {row["teamName"]: row["totalRevenue"] for row in view["leaderboard"]}
        self.recent_revenue = {n: r - self.last_revenue.get(n, 0) for n, r in revenue.items()}
        self.last_revenue = revenue
        self.rated_delta = {sid: rating - self.previous_rating.get(sid, rating)
                            for sid, rating in self.ratings.items()}
        self.previous_rating = self.ratings
        if tick == 0:
            return
        counts = Counter(self.play_owners.values())
        # Receipts alone have two possible prices. Use the high branch as a conservative
        # margin prior, and update it only for single-store teams with meaningful sales.
        for sid, owner in self.play_owners.items():
            earned = self.recent_revenue.get(owner, 0)
            if owner == self.name or counts[owner] != 1 or earned <= 0 or self.rated_delta[sid] < -.025:
                continue
            demand = sum(self.population[z] * self.ratings[sid] * self.demand / self.zone_ratings[z]
                         for z in self.play_members[sid])
            if demand > 0:
                r = self.reserve_price
                low = r * .50
                guess = low * (1 + sqrt(max(0., 1 - 4 * earned / (demand * r))))
                if guess < .78 * r:
                    old = self.peer_estimates.get(sid, .65 * r)
                    self.peer_estimates[sid] = .8 * old + .2 * guess

    def _opponents(self, sid, zones):
        anchors = []
        rating = self.ratings[sid]
        for z, customers in zones:
            others = [other for other in self.zone_shops[z] if self.play_owners[other] != self.name
                      and self.recent_revenue.get(self.play_owners[other], 0) > 0
                      and self.rated_delta[other] >= -.037
                      and 0 < self.visible.get(other, 1) < self.reserve_price]
            if others:
                price = sum(self.visible.get(other, self.peer_estimates.get(other, .63 * self.reserve_price))
                            for other in others) / len(others)
                fraction = len(others) / len(self.zone_shops[z])
                derivative = customers * fraction * (1 - rating / self.zone_ratings[z]) / rating
                anchors.append((derivative, price))
        weight = sum(w for w, _ in anchors)
        if not weight:
            return 0., self.reserve_price
        return weight, sum(w * price for w, price in anchors) / weight

    def _optimize(self, curve, total, stock, cost, rating, rivals, remaining):
        r = self.reserve_price
        if not stock or not total or r <= 1:
            return 1_000_000
        weight, anchor = rivals
        cap = min(len(curve) - 1, ceil(r), 1_000_000)
        peak = (r + cost) / 2
        fit = r * (1 - stock / total)
        best = -float("inf"), 1
        main = max(peak, fit)
        prices = {min(cap, max(1, rounded(main) + d)) for d in range(-2, 4)}
        value = 0.
        if self.invest and weight and remaining > 12:
            prices.update(min(cap, max(1, rounded(max(fit, anchor * scale))))
                          for scale in (.83, .91, .98, 1.06, 1.13))
            value = min(150, remaining - 8) * weight * self.demand * max(0., peak - cost) * (1 - peak / r)
        for price in prices:
            wanted = curve[price]
            if not wanted:
                continue
            sold = min(stock, wanted)
            fill = sold / wanted - .8
            service = fill * (.02 if fill >= 0 else .05)
            # Other shops share their own price effect. Shrink the effect as the quote
            # moves away from a real competitive price, and stop paying beyond the cap.
            comparison = 1 - price / max(.48 * r, anchor)
            drift = service + .035 * comparison
            contribution = (price - cost) * sold
            merit = contribution + value * max(.5 - rating, min(5 - rating, drift))
            if self.invest == "relative" and value:
                # Even at our cap, a markdown can prevent a paying peer from
                # gaining customers through its own price-driven rating drift.
                merit += value * .022 * comparison
            best = max(best, (merit, price))
        return best[1] if best[0] > -float("inf") else 1_000_000

    def _supply_offer(self, drill, free, qty, tick):
        listed = drill["pricePerUnit"]
        key = drill["id"]
        queued = drill.get("queuedQuantity", 0)
        if self.supply_style == "short":
            return listed + 1
        stress = queued + qty > free or free < drill["capacityPerTick"] * .20
        first = self.drills[0]["id"] == key
        premium = (3 if first else 1) if tick <= 2 else int(first or stress)
        return min(1_000_000, listed + min(7, premium + self.misses[key]))

    def _supply_target(self, shop, curve, peak, buffer, tick):
        return min(shop["shelfCapacity"], curve[min(len(curve) - 1, peak)] + buffer)

    def _order_duration(self, tick, remaining, cash, offer, quantity):
        if remaining < 2:
            return 0
        if self.supply_style == "short":
            return min(remaining, self.limit, 8)
        productive = max(2, min(self.limit, remaining))
        if tick < 2:
            return min(productive, 10, max(4, cash // max(1, offer * quantity)))
        return min(productive, max(4, cash // max(1, offer * quantity)))

    def _procure(self, sid, quantity, ceiling, cash, drills, free, tick, remaining, actions):
        if quantity <= 0 or remaining < 2 or self.limit < 2:
            return cash
        options = []
        for drill in drills:
            key = drill["id"]
            if free[key] <= 0 or drill["pricePerUnit"] > 1_000_000:
                continue
            offer = self._supply_offer(drill, free[key], min(free[key], quantity), tick)
            options.append((offer, -free[key], key))
        options.sort()
        for offer, _, key in options:
            q = min(free[key], quantity)
            duration = self._order_duration(tick, remaining, cash, offer, q)
            if duration < 2 or offer * duration >= ceiling * (duration - 1):
                continue
            q = min(q, cash // (offer * duration))
            if q <= 0:
                continue
            # Leave a fitting fallback only where capacity or queue visibility suggests a race.
            split = q >= 12 and (free[key] < 2 * q or tick == 0)
            head = (2 * q + 2) // 3 if split else q
            actions.append(order(sid, key, head, duration, offer))
            if head < q:
                actions.append(order(sid, key, q - head, duration, offer))
            free[key] -= q
            cash -= offer * duration * q
            quantity -= q
            if quantity <= 0:
                break
        return cash

    def _price_override(self, sid, tick, available, curve, actual, target, remaining):
        if (self.invest in ("pulse", "frontload_pulse") and 2 <= tick <= 150 and remaining > 41 and tick % 7 in (2, 3)
                and available >= max(1, curve[1] * .33) and self._shared(sid)):
            return 1, target, False
        if (self.invest in ("frontload", "frontload_pulse") and tick <= 195
                and remaining > 45 and self.ratings[sid] < 4.97):
            paying_peer = any(self.play_owners[other] != self.name and
                              self.recent_revenue.get(self.play_owners[other], 0) > 0
                              for z in self.play_members[sid] for other in self.zone_shops[z])
            if paying_peer:
                markdown = min(len(curve) - 1, max(self.minimum + 3, rounded(.48 * self.reserve_price)))
                if available < curve[markdown] * .92:
                    return actual, min(target, markdown + 2), False
                return min(actual, markdown), min(target, markdown), False
        return actual, target, False

    def _shared(self, sid):
        return any(self.play_owners[other] != self.name
                   for z in self.play_members[sid] for other in self.zone_shops[z])

    def _extra_orders(self, view, drills, free, cash, shops, tick, remaining):
        return [], cash

    def on_tick(self, view):
        tick = view["tick"]
        shops = view["market"]["stores"]
        if view["phase"] != "PLAYING" or not shops or tick <= self.last_tick or not self.drills:
            return []
        if self.last_tick <= 0:
            self._topology(view)
        if self.announced_ticks is None and tick >= self.horizon:
            self.horizon += max(10, self.limit)
        remaining = self.horizon - tick
        self._fit(shops, tick)
        self._market(view, tick)
        drills = sorted(view["suppliers"], key=lambda d: (d["pricePerUnit"], d["id"]))
        free = {d["id"]: d["capacityPerTick"] - d["usedCapacity"] for d in drills}
        active = defaultdict(list)
        actions = []
        for c in view["contracts"]["contracts"]:
            key = c["supplierId"]
            if c["status"] == "ACTIVE":
                active[c["storeId"]].append(c)
            elif tick > c["endTick"] - c["durationTicks"]:
                actions.append(dict(type="cancel", contractId=c["contractId"]))
                if self.last_miss_tick.get(key) != tick:
                    self.misses[key] = min(5, self.misses[key] + 1)
                    self.last_miss_tick[key] = tick
            else:
                free[key] = max(0, free[key] - c["quantityPerTick"])
        for key in list(self.misses):
            if tick - self.last_miss_tick.get(key, tick) > 35:
                if self.misses[key] == 1:
                    del self.misses[key]
                else:
                    self.misses[key] -= 1
                self.last_miss_tick[key] = tick
        cash = view["me"]["balance"]
        extra, cash = self._extra_orders(view, drills, free, cash, shops, tick, remaining)
        actions.extend(extra)
        cancelled = {a["contractId"] for a in extra if a["type"] == "cancel"}
        orders = []
        previous = {}
        for shop in shops:
            sid, shelf, rating = shop["storeId"], shop["shelfCapacity"], shop["rating"]
            zones = [(z, rounded(self.population[z] * rating / self.zone_ratings[z]))
                     for z in self.play_members[sid]]
            customers = tuple(n for _, n in zones)
            parts = tuple(rounded(n * self.demand) for n in customers)
            total = sum(parts)
            if not total:
                if self.visible.get(sid) != 1_000_000:
                    actions.append(quote(sid, 1_000_000))
                continue
            curve = (demand_curve(parts, self.reserve_price) if self.reserve_price <= 512
                     else LargePriceCurve(parts, self.reserve_price))
            lines = [c for c in active[sid] if c["contractId"] not in cancelled] if cancelled else active[sid]
            incoming = sum(c["quantityPerTick"] for c in lines)
            following = sum(c["quantityPerTick"] for c in lines if c["endTick"] > tick + 1)
            available = min(shelf, shop["usedShelfSpace"] + incoming)
            lasting = sum(c["quantityPerTick"] for c in lines if c["endTick"] > tick + 2)
            cheapest_free = next((d["pricePerUnit"] for d in drills if free[d["id"]] > 0), self.minimum)
            offer = min(cheapest_free, self.minimum + 2) + 1
            cost = offer * max(2, self.limit) / max(1, self.limit - 1)
            if incoming:
                cost = sum(c["quantityPerTick"] * c["offeredPrice"] for c in lines) / incoming
            rivals = self._opponents(sid, zones)
            planned = self._optimize(curve, total, shelf, cost, rating, rivals, remaining)
            spare = sum(free.values())
            # Price for the shelf we can actually serve when a synchronized expiry
            # leaves no supplier that can bridge next tick.
            if remaining > 1 and following < incoming and spare < incoming - following:
                available_for_price = min(available, max(following, (available + following + spare) // 2))
            else:
                available_for_price = available
            actual = self._optimize(curve, total, available_for_price, self.minimum if remaining == 1 else cost,
                                    rating, rivals, remaining)
            actual, planned, hold = self._price_override(sid, tick, available, curve, actual, planned, remaining)
            if self.visible.get(sid) != actual:
                actions.append(quote(sid, actual))
            carry = available - min(available, curve[actual] if actual < len(curve) else 0)
            previous[sid] = (customers, actual, available)
            if hold or planned >= len(curve):
                continue
            needed = curve[planned]
            # Buffer against a missed activation, and stagger capacity by growing
            # an established base only when the change exceeds the planning noise.
            term = max(2, min(self.limit, remaining))
            buffer = min(max(0, shelf - needed), needed // 2) if remaining > term else 0
            desired = self._supply_target(shop, curve, planned, ceil((buffer - carry) / (term - 1)), tick)
            shortage = max(0, desired - following)
            if following and lasting and shortage < max(4, needed * .09):
                shortage = 0
            if shortage and remaining > 1:
                ceiling = max(planned, actual if actual < len(curve) else 0)
                orders.append((sid, shortage, ceiling))
        total = sum(q for _, q, _ in orders)
        # Each storefront gets starter capital in proportion to its uncovered demand.
        for sid, q, ceiling in orders:
            budget = cash * q // total
            cash -= budget - self._procure(sid, q, ceiling, budget, drills, free, tick, remaining, actions)
            total -= q
        if not self.probe_sent:
            d = drills[0]
            actions.append(order(shops[0]["storeId"], d["id"], 1, max(1, self.limit + 100_000), d["pricePerUnit"]))
            self.probe_sent = True
        self.previous = previous
        self.last_tick = tick
        return actions


class Policy(Generalist):
    """The configuration selected on the full cycle-one gauntlet."""

    def __init__(self, ticks=None, auction="selective", supply="staged", rating="frontload", insure=True):
        super().__init__(ticks=ticks, auction=auction, supply=supply, rating=rating, insure=insure)
