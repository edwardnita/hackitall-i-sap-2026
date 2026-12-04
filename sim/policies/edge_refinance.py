"""Lock a cheaper replacement to the same expiry before selling back the old line."""
from collections import ChainMap

from .versions.ours_v2 import Ours


class Policy(Ours):
    def reset(self, view):
        super().reset(view)
        self.swap = None
        self.retry_after = {}

    def on_tick(self, view):
        tick = view["tick"]
        if view["phase"] != "PLAYING" or tick <= self.last_tick:
            for action in super().on_tick(view):
                yield action
            return
        live = view["contracts"]["contracts"]
        if self.swap:
            old_id, supplier, sid, quantity, price, duration, end = self.swap
            old = next((c for c in live if c["contractId"] == old_id), None)
            matches = [c for c in live if (c["supplierId"], c["storeId"], c["quantityPerTick"],
                       c["offeredPrice"], c["durationTicks"], c["endTick"])
                       == (supplier, sid, quantity, price, duration, end)]
            self.swap = None
            if old and len(matches) == 1:
                new = matches[0]
                discard = old if new["status"] == "ACTIVE" else new
                status = yield dict(type="cancel", contractId=discard["contractId"])
                if status == 200:
                    ticks = discard["durationTicks"]
                    if discard["status"] == "ACTIVE":
                        ticks -= tick - discard["startTick"]
                    basis = max(0, ticks) * discard["quantityPerTick"] * discard["offeredPrice"]
                    refund = basis - basis * self.p["cancel_percent"] // 100
                    live = [c for c in live if c["contractId"] != discard["contractId"]]
                    suppliers = [dict(d, usedCapacity=d["usedCapacity"] - discard["quantityPerTick"])
                                 if discard["status"] == "ACTIVE" and d["id"] == discard["supplierId"]
                                 else d for d in view["suppliers"]]
                    view = ChainMap(dict(me=dict(view["me"], balance=view["me"]["balance"] + refund),
                                         contracts=dict(view["contracts"], contracts=live), suppliers=suppliers), view)
                    if discard is new:
                        self.retry_after[supplier] = tick + 10
        planned = super().on_tick(view)
        cash = view["me"]["balance"]
        free = self.free.copy()
        for a in planned:
            status = yield a
            if status == 200 and a["type"] == "contract":
                cash -= a["quantityPerTick"] * a["offeredPrice"] * a["durationTicks"]
                free[a["supplierId"]] -= a["quantityPerTick"]
        best = None
        for c in live:
            q, end = c["quantityPerTick"], c["endTick"]
            duration = end - tick
            if c["status"] != "ACTIVE" or not 6 <= duration <= min(self.limit, self.horizon - tick):
                continue
            # At tick+1 the old line has delivered normally. A prompt substitute
            # then delivers precisely the same q on tick+2 through end.
            basis = (c["durationTicks"] - (tick + 1 - c["startTick"])) * q * c["offeredPrice"]
            proceeds = basis - basis * self.p["cancel_percent"] // 100
            for d in self.drills:
                key, offer = d["id"], d["pricePerUnit"] + 1
                if (key == c["supplierId"] or free[key] < 2*q or self.retry_after.get(key, 0) > tick
                        or offer > self.p["price_limit"]):
                    continue
                outlay = duration * q * offer
                saving = proceeds - outlay
                if saving > .05 * outlay and cash >= 2 * outlay:
                    candidate = (saving, c["contractId"], key, c["storeId"], q, offer, duration, end)
                    if best is None or candidate > best:
                        best = candidate
        if best and self.submissions < self.p["contract_limit"] and self.live_planned < self.p["live_limit"]:
            _, old, key, sid, q, offer, duration, end = best
            # Distinct signature from every order already sent at this tick.
            if any(a["type"] == "contract" and (a["storeId"], a["supplierId"], a["quantityPerTick"],
                   a["offeredPrice"], a["durationTicks"]) == (sid, key, q, offer, duration) for a in planned):
                return
            status = yield dict(type="contract", storeId=sid, supplierId=key, quantityPerTick=q,
                                offeredPrice=offer, durationTicks=duration)
            if status == 200:
                self.submissions += 1
                self.swap = old, key, sid, q, offer, duration, end
