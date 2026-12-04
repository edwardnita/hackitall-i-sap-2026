"""Enter a recurring cheap-capacity release one pass ahead of reactive houses."""
from collections import Counter, defaultdict

from .versions.ours_v2 import Ours


class Policy(Ours):
    def reset(self, view):
        super().reset(view)
        self.rival_used = {}
        self.drops = defaultdict(list)
        self.release = {}
        self.tickets = set()

    def on_tick(self, view):
        if view["phase"] != "PLAYING" or view["tick"] <= self.last_tick:
            return super().on_tick(view)
        tick = view["tick"]
        own = Counter()
        held_ids, held_stores = set(), set()
        for c in view["contracts"]["contracts"]:
            if c["status"] == "ACTIVE":
                own[c["supplierId"]] += c["quantityPerTick"]
            signature = (c["supplierId"], c["storeId"], c["endTick"], c["quantityPerTick"], c["offeredPrice"])
            if c["status"] == "QUEUED" and signature in self.tickets:
                held_ids.add(c["contractId"])
                held_stores.add(c["storeId"])
        self.tickets.clear()
        self.release = {}
        for d in view["suppliers"]:
            key = d["id"]
            used = d["usedCapacity"] - own[key]
            drop = self.rival_used.get(key, used) - used
            self.rival_used[key] = used
            history = self.drops[key]
            if drop >= max(5, d["capacityPerTick"] * .08):
                history.append((tick, drop))
                del history[:-3]
            if len(history) == 3:
                (a, qa), (b, qb), (c, qc) = history
                if 3 <= c - b <= 60 and abs((c-b) - (b-a)) <= 1 and c + (c-b) == tick + 1:
                    self.release[key] = min(qa, qb, qc, used)
        self.held_stores = held_stores
        actions = super().on_tick(view)
        return [a for a in actions if not (a["type"] == "cancel" and a["contractId"] in held_ids)]

    def _order(self, sid, quantity, target, tick, remaining, budget, free, contracts, actions):
        if sid in self.held_stores:
            return 0
        for drill in self.drills:
            key = drill["id"]
            q = min(self.release.get(key, 0), quantity)
            if not q or free[key] >= q or self.blocked_until.get(key, 0) > tick:
                continue
            if any(free[d["id"]] >= q and d["pricePerUnit"] <= drill["pricePerUnit"]
                   for d in self.drills):
                continue
            duration = min(8, self.limit, remaining)
            price = drill["pricePerUnit"] + 1
            q = min(q, budget // (price * max(1, duration)))
            if (duration < 4 or q < 1 or price > self.p["price_limit"] or
                (duration - 2) * target <= price * duration or self.live_planned >= self.p["live_limit"]
                or self.submissions >= self.p["contract_limit"]):
                continue
            actions.append(dict(type="contract", storeId=sid, supplierId=key, quantityPerTick=q,
                                offeredPrice=price, durationTicks=duration))
            self.submissions += 1
            self.live_planned += 1
            self.tickets.add((key, sid, tick + duration, q, price))
            self.release[key] -= q
            return price * q * duration
        return super()._order(sid, quantity, target, tick, remaining, budget, free, contracts, actions)
