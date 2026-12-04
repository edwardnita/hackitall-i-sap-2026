"""Insure a small block of a crowded order and pay list for the balance."""
from collections import defaultdict

from .versions.ours_v2 import Ours


class Policy(Ours):
    def _order(self, sid, quantity, target, tick, remaining, budget, free, contracts, actions):
        start = len(actions)
        spent = super()._order(sid, quantity, target, tick, remaining, budget, free, contracts, actions)
        groups = defaultdict(list)
        for a in actions[start:]:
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
