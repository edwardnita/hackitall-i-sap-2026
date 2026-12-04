"""One-SKU inventory planning using observed stock, active contracts and public ratings."""
from collections import deque
from functools import lru_cache
from math import ceil, floor

from .common import Model, demand_curve, willing, rounded, quote, order


def large_price_candidates(parts, stock, reservation, cost):
    centers = ((reservation + cost) / 2, reservation * (1 - stock / max(1, sum(parts))))
    candidates = {1, min(1000000, ceil(reservation))}
    for center in centers:
        near = [center]
        for pool in parts:
            if pool:
                demand = rounded(pool * max(0, 1 - center / reservation))
                # Test both sides of the nearest half-unit rounding boundaries.
                near.extend(reservation * (1 - (demand + edge) / pool) for edge in (-.5, .5))
        for value in near:
            candidates.update(max(1, min(1000000, rounded(value) + j)) for j in range(-3, 4))
    return candidates


@lru_cache(maxsize=32768)
def price_options(style, parts, stock, r, cost):
    if r <= 0:
        return ((0, 1, 0, 0),)
    center = max((r + cost) / 2, r * (1 - stock / max(1, sum(parts))))
    if style in ("sol", "opus") and r <= 512:
        prices = range(1, ceil(r) + 1)
    elif style == "sol":
        prices = large_price_candidates(parts, stock, r, cost)
    else:
        prices = {max(1, min(1000000, rounded(c) + j)) for c in (center, (r + cost) / 2, ceil(r / 2), r)
                  for j in range(-3, 4)}
    # Within each class, the fulfillment bonus is constant or monotone in price.
    # Only the highest stocked-out price and the best fully served price can win.
    best = {}
    curve = demand_curve(parts, r) if 0 < r <= 256 else ()
    for p in prices:
        w = curve[p] if curve and p < len(curve) else willing(parts, p, r)
        sold = w if w <= stock else stock
        group = 0 if not w else 1 if w <= stock else 2
        score = (p - cost) * sold
        if group not in best or (score, p) > best[group][:2]:
            best[group] = score, p, w, sold
    return tuple(best.values())


class Trader(Model):
    max_chunks = 1

    def on_response(self, action, status, body):
        if status != 400 or not body or action.get("type") != "contract":
            return
        message = body.get("error", "")
        prefix = "Contract duration must not exceed the limit of "
        if message.startswith(prefix) and message.endswith(" ticks"):
            self.limit = int(message[len(prefix):-len(" ticks")])
            self.base = min(12, self.limit)

    def on_award(self, v):
        """Post the shield immediately after settlement, including the final batch."""
        for store in v["market"]["stores"]:
            sid = store["storeId"]
            if sid not in self.prepriced:
                status = yield quote(sid, max(1, min(1000000, ceil(self.R))))
                if status == 200:
                    self.prepriced.add(sid)

    def init_store(self, s):
        sid = s["storeId"]
        price = max(1, min(1000000, ceil(self.R))) if sid in self.prepriced else 0
        self.memory[sid] = mem = dict(price=price, expected=0, wanted=0,
            inferred=(self.R + self.cost) / 2, rating=s["rating"], recent=deque(maxlen=3),
            zones=[], shared=False)
        return mem

    def pools(self, v, s, mem):
        zones = v.get("zone-stats", {}).get("zones", ())
        if not zones:
            owners = {st["name"] for st in v["stores"] if st["owner"]}
            rivals = {st["name"] for st in v["stores"] if st["owner"] and st["owner"] != self.name}
            mem["shared"] = any(self.members[z] & rivals for z in self.zones[s["storeName"]])
            return tuple(rounded(self.demand * rounded(self.population[z] / max(1, len(self.members[z] & owners))))
                         for z in self.zones[s["storeName"]])
        if not mem["zones"]:
            for z in zones:
                if any(row["storeId"] == s["storeId"] for row in z["stores"]):
                    mem["zones"].append(z["zoneId"])
                    mem["shared"] |= any(row["ownerTeam"] and row["ownerTeam"] != self.name for row in z["stores"])
        # The zone order and membership are static for the game.
        if "indices" not in mem:
            mem["indices"] = [i for i, z in enumerate(zones) if z["zoneId"] in mem["zones"]]
        result = []
        for i in mem["indices"]:
            z = zones[i]
            total = sum(row["rating"] for row in z["stores"] if row["ownerTeam"])
            result.append(rounded(self.demand * rounded(z["population"] * s["rating"] / total)) if total else 0)
        return tuple(result)

    def effective(self, suppliers, d, live):
        if live:
            qty = sum(c["quantityPerTick"] for c in live)
            return sum(c["quantityPerTick"] * c["offeredPrice"] * c["durationTicks"] / max(1, c["durationTicks"] - 1)
                       for c in live) / qty
        available_offers = (p["pricePerUnit"] + self.offer_extra(p, 1) for p in suppliers
                            if p["usedCapacity"] < p["capacityPerTick"])
        return min(available_offers, default=self.cost) * d / max(1, d - 1)

    def offer_extra(self, p, q):
        return self.premium or 0

    def infer(self, mem, rating, stock):
        sold = max(0, mem["expected"] - stock)
        wanted = mem["wanted"]
        if wanted and sold and self.lo < rating < self.hi and self.scale:
            diff = sold / wanted - self.target
            price_delta = rating - mem["rating"] - diff * (self.reward if diff >= 0 else self.penalty)
            divisor = 1 - price_delta / self.scale
            if divisor > 0:
                mem["inferred"] = min(self.R, max(1, mem["price"] / divisor))
        return sold

    def price(self, t, s, mem, parts, x, e, sold, v):
        return rounded((self.R + self.cost) / 2)

    def desired(self, parts, e, mem, t):
        p = max(1, rounded((self.R + e) / 2))
        if self.style == "sol":
            sustainable = .85 * self.capacity / max(1, min(len(self.ids), 1.3 * self.M))
            p = max(p, rounded(self.R * (1 - sustainable / max(1, sum(parts)))))
        if self.style in ("dump", "drain", "raid", "reputation", "follower", "undercutter", "fixed", "random"):
            p = mem["price"] or p
        if self.style == "astra" and self.R > 0:
            return max(0, rounded(sum(parts) * (1 - e / self.R) / 2))
        w = willing(parts, p, self.R)
        return ceil(1.1 * w) if self.style == "opus" else w

    def forecast(self, parts, shelf, stock, tick, steps, active, replacement, extra=None):
        """Value sales and remaining units at fixed observed ratings under a proposed supply path."""
        proceeds = 0
        for offset in range(1, steps + 1):
            clock = tick + offset
            arriving = sum(c["quantityPerTick"] for c in active if c["endTick"] >= clock)
            if extra and 2 <= offset <= extra[1]:
                arriving += extra[0]
            x = min(shelf, stock + arriving)
            if x:
                marginal = self.cost if clock == self.T else replacement
                _, p, _, sales = max(price_options(self.style, parts, x, self.R, marginal))
                proceeds += p * sales
                stock = x - sales
        return proceeds + stock * (self.cost if tick + steps == self.T else replacement)

    def cancel_value(self, c, t):
        remaining = c["durationTicks"] if c["startTick"] is None else max(0, c["durationTicks"] - t + c["startTick"])
        value = remaining * c["quantityPerTick"] * c["offeredPrice"]
        return value - value * round(100 * (1 - self.cancel_fraction)) // 100

    def should_cancel(self, c, t, d, parts, shelf, stock, active, contracts, suppliers):
        remain = self.T - t
        cancel = False
        if c["status"] == "QUEUED":
            pid = c["supplierId"]
            if t == c["endTick"] - c["durationTicks"] + 1:
                self.misses[pid] += 1
            alt = any(p["id"] != pid and p["capacityPerTick"] > p["usedCapacity"] for p in suppliers)
            cancel = self.style not in ("astra", "sol") or alt or c["endTick"] <= t + 1 or t >= self.T - 1
            if self.style == "sol":
                release = any(o["supplierId"] == pid and o["status"] == "ACTIVE" and o["endTick"] == t + 1 for o in contracts)
                cancel |= not release or t - (c["endTick"] - c["durationTicks"]) >= 2
        elif self.style == "opus" and c["endTick"] == t + 1:
            cancel = any(other["endTick"] > c["endTick"] for other in active)
        elif self.style in ("astra", "sol") and (c["endTick"] == t + 1 or self.tail and
                remain <= (d if self.style == "sol" else 2)):
            # Evaluate lost deliveries against the exact integer cash refund.
            steps = min(remain, c["endTick"] - t)
            alt = [other for other in active if other is not c]
            replacement = c["offeredPrice"] * c["durationTicks"] / max(1, c["durationTicks"] - 1)
            keep = self.forecast(parts, shelf, stock, t, steps, active, replacement)
            drop = self.forecast(parts, shelf, stock, t, steps, alt, replacement)
            later = self.cancel_value(c, t + steps) if c["endTick"] > t + steps else 0
            cancel = self.cancel_value(c, t) + drop > keep + later
        return cancel

    def quantity(self, parts, e, mem, t, shelf, stock, x, d, active, suppliers):
        q = min(shelf, self.desired(parts, e, mem, t))
        if self.style == "opus":
            q = min(q, max(0, shelf - stock))
        elif self.style == "astra":
            carry = max(0, x - mem["wanted"])
            total = gap = 0
            for offset in range(2, d + 1):
                total += q - sum(c["quantityPerTick"] for c in active if c["endTick"] >= t + offset)
                gap = max(gap, ceil((total - carry) / (offset - 1)))
            q = min(shelf, gap)
        elif self.style == "sol":
            carry = max(0, x - mem["wanted"])
            q = max(0, ceil(q + (min(floor(.15 * q), max(0, shelf - q)) - carry) / (d - 1)))
        if self.style == "random":
            q = self.rng.randint(1, max(1, q))
        if self.style in ("lock", "capacity", "hoard"):
            q = self.lock_quantity(suppliers, q)
        if self.style in ("astra", "sol") and q:
            carry = max(0, x - mem["wanted"])
            target_sales = self.desired(parts, e, mem, t)
            for offset in range(2, d + 1):
                overlap = sum(c["quantityPerTick"] for c in active if c["endTick"] >= t + offset)
                q = min(q, max(0, shelf - carry - overlap))
                carry = max(0, min(shelf, carry + q + overlap) - target_sales)
        return q

    def place_orders(self, plans, cash, d, duration, t, stores, contracts, suppliers, released, actions):
        remain = self.T - t
        spare = {p["id"]: p["capacityPerTick"] - p["usedCapacity"] + released.get(p["id"], 0) for p in suppliers}
        for c in contracts:
            if c["status"] == "QUEUED" and not any(a.get("contractId") == c["contractId"] for a in actions):
                spare[c["supplierId"]] -= c["quantityPerTick"]
        if self.style == "sol" and t == 0:
            spare = {pid: int(.65 * n) for pid, n in spare.items()}
        live_slots = 256 - len(contracts) + sum(a["type"] == "cancel" for a in actions)
        slots = min(5000 - self.signed, live_slots)
        for _, sid, q, blocked, parts, shelf, active in sorted(plans, key=lambda row: (-row[0], row[1])):
            candidates = [p for p in suppliers if p["id"] not in blocked and spare[p["id"]] > 0]
            if self.style == "opus":
                candidates = [p for p in candidates if spare[p["id"]] >= min(q, cash // max(1, (p["pricePerUnit"] + self.offer_extra(p, q)) * d))]
            if self.style in ("lock", "capacity", "hoard"):
                candidates = [p for p in candidates if p["id"] in self.targets]
            if self.style == "random":
                self.rng.shuffle(candidates)
            else:
                candidates.sort(key=lambda p: (p["pricePerUnit"] + self.offer_extra(p, q),
                    -spare[p["id"]] if self.style == "sol" else 0, p["id"]))
            chunks = 0
            for supplier in candidates:
                if slots <= 0:
                    return
                pid = supplier["id"]
                offer = supplier["pricePerUnit"] + self.offer_extra(supplier, q)
                chunk = min(q, spare[pid], cash // (d * offer))
                if self.style == "sol" and (t == 0 or chunk < q):
                    chunk = min(chunk, ceil(.35 * supplier["capacityPerTick"]))
                if self.style in ("astra", "sol"):
                    unit_cost = offer * d / (d - 1)
                    forecast_price = max((self.R + unit_cost) / 2, self.R * (1 - chunk / max(1, sum(parts))))
                    if forecast_price < ceil(unit_cost) + 1:
                        continue
                if self.style == "sol" and active:
                    chunk = min(chunk, max(0, shelf - max(0, self.memory[sid]["expected"] - self.memory[sid]["wanted"])
                                          -sum(c["quantityPerTick"] for c in active if c["endTick"] >= t + 2)))
                if chunk < 1:
                    continue
                if self.style == "sol" and self.tail and remain <= duration:
                    stock = next(s["usedShelfSpace"] for s in stores if s["storeId"] == sid)
                    replacement = offer * d / (d - 1)
                    keep = self.forecast(parts, shelf, stock, t, remain, active, replacement)
                    sign = self.forecast(parts, shelf, stock, t, remain, active, replacement, (chunk, d))
                    if sign - keep <= chunk * d * offer:
                        continue
                actions.append(order(sid, pid, chunk, d, offer))
                slots -= 1
                spare[pid] -= chunk
                cash -= chunk * d * offer
                q -= chunk
                chunks += 1
                if chunks >= self.max_chunks or not q:
                    break

    def on_tick(self, v):
        t = v["tick"]
        stores = v["market"]["stores"]
        if not stores or v["phase"] != "PLAYING" or t < self.start_tick:
            return ()
        suppliers = v["suppliers"]
        contracts = v["contracts"]["contracts"]
        highest = self.highest_contract_id
        for contract in contracts:
            if contract["contractId"] > self.highest_contract_id:
                self.signed += 1
                highest = max(highest, contract["contractId"])
            if contract["startTick"] == t:
                self.misses[contract["supplierId"]] = 0
        self.highest_contract_id = highest
        self.congested = self.congested + 1 if sum(p["usedCapacity"] for p in suppliers) > .85 * self.capacity else 0
        duration = self.limit if self.style in ("opus", "lock", "hoard", "capacity") else self.base
        if self.style == "sol" and self.congested >= 3:
            extended = min(24, self.limit)
            expected_flow = sum(min(s["shelfCapacity"], self.memory.get(s["storeId"], {}).get("wanted", 1)) for s in stores)
            if expected_flow * (self.p35 + 2) * extended <= v["me"]["balance"]:
                duration = extended
        if self.trade_duration is not None:
            duration = min(duration, self.trade_duration)
        remain = self.T - t
        d = min(duration, remain + int(self.style == "opus")) if self.tail else duration
        cash = v["me"]["balance"]
        if self.style == "sol" and t == 0:
            cash = int(.85 * cash)
        actions, plans = [], []
        released = {}
        for s in stores:
            sid, shelf, stock = s["storeId"], s["shelfCapacity"], s["usedShelfSpace"]
            mem = self.memory.get(sid) or self.init_store(s)
            if self.style == "sol" and "visible" not in mem:
                mem["visible"] = any("inventory" in row and row["owner"] != self.name for row in v["storeDetails"])
            parts = self.pools(v, s, mem)
            sold = self.infer(mem, s["rating"], stock)
            live = [c for c in contracts if c["storeId"] == sid]
            active = [c for c in live if c["status"] == "ACTIVE"]
            blocked = set()
            for c in live:
                if c["status"] == "QUEUED":
                    blocked.add(c["supplierId"])
                cancel = self.should_cancel(c, t, d, parts, shelf, stock, active, contracts, suppliers)
                if cancel:
                    cash += self.cancel_value(c, t)
                    if c["status"] == "ACTIVE":
                        pid = c["supplierId"]
                        released[pid] = released.get(pid, 0) + c["quantityPerTick"]
                    actions.append(dict(type="cancel", contractId=c["contractId"]))
                    if c in active:
                        active.remove(c)
            incoming = sum(c["quantityPerTick"] for c in active)
            x = min(shelf, stock + incoming)
            e = self.effective(suppliers, max(2, duration), active)
            if self.style == "opus" and duration > 2:
                # Chained cancellation recovers two prepaid ticks less the penalty.
                e *= (duration - 2 * self.cancel_fraction) / (duration - 2) * (duration - 1) / duration
            p = max(1, min(1000000, self.price(t, s, mem, parts, x, e, sold, v)))
            if p != mem["price"]:
                actions.append(quote(sid, p))
            mem.update(price=p, wanted=willing(parts, p, self.R), expected=x, rating=s["rating"])
            mem["recent"].append(s["rating"])
            if d < 2 or (self.tail and remain < 2) or not suppliers:
                continue
            if any(c["status"] == "QUEUED" and not any(a.get("contractId") == c["contractId"] for a in actions) for c in live):
                continue
            lead = 2 if self.style in ("opus", "astra") else 1
            if active and max(c["endTick"] for c in active) > t + lead:
                continue
            q = self.quantity(parts, e, mem, t, shelf, stock, x, d, active, suppliers)
            margin = max(0, (self.R - e) / 2) * min(q, shelf)
            plans.append((margin / max(1, q * e * d), sid, q, blocked, parts, shelf, active))
        if not plans:
            return actions
        self.place_orders(plans, cash, d, duration, t, stores, contracts, suppliers, released, actions)
        return actions
