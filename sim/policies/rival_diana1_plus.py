"""Diana 1 with a fallback bid near the end and more conservative supplier orders."""

from .rival_diana1 import Policy as Diana1


class Plus:
    replica = Diana1
    grab_ms = 230
    cap_share = .72
    step = 800

    def reset(self, v):
        super().reset(v)
        # Use the original seat's random stream for unchanged bids in paired replays.
        self.rng.seed(f"{self.seed}/{self.name}/{self.replica.__module__}")

    def on_auction(self, v):
        self.lots = len(v["stores"]) or 1
        return super().on_auction(v)

    def bid(self, rid, remaining, progress, owned, cash, high, cust, multi):
        amount = super().bid(rid, remaining, progress, owned, cash, high, cust, multi)
        if amount and int(min(amount, cash)) > high:
            return amount
        slots = self.want - owned
        if slots <= 0 or remaining != self.grab_ms:
            return None
        left = self.lots - len(self.seen) + 1
        if left > slots + (2 if high == 0 else 1) or not self.once(rid, "grab"):
            return None
        cap = int(self.cap_share * cash)
        ask = high + self.step if high else max(self.step, int(50 * cust))
        return min(cap, ask) if cap > high else None

    def supplier_for(self, qty, used, tick):
        # Prefer a full order with headroom. Fall back to the largest safe partial order.
        best, best_qty = None, 0
        for supplier in self.suppliers:
            if self.avoid.get(supplier["id"], -1) >= tick:
                continue
            capacity = supplier["capacityPerTick"]
            free = capacity - (supplier.get("usedCapacity") or 0) - used.get(supplier["id"], 0)
            free -= supplier.get("queuedQuantity") or 0
            safe_qty = min(qty, int(free - self.headroom * capacity))
            if safe_qty >= qty > 0:
                return supplier, qty
            if safe_qty > best_qty:
                best, best_qty = supplier, safe_qty
        return best, best_qty

    def on_tick(self, v):
        # A one-tick contract expires at its first activation opportunity.
        actions = super().on_tick(v)
        status = None
        while True:
            try:
                action = actions.send(status)
            except StopIteration:
                return
            if action["type"] == "contract" and action["durationTicks"] < 2:
                status = 400
            else:
                status = yield action


class Policy(Plus, Diana1):
    pass
