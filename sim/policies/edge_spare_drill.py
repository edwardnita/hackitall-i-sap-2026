"""Send the opening flow to a roomy alternative when cheapest-first houses bunch up."""
from .versions.ours_v2 import Ours


class Policy(Ours):
    def _order(self, sid, quantity, target, tick, remaining, budget, free, contracts, actions):
        if tick <= 2 and quantity and self.drills:
            first = self.drills[0]
            shops = sum(v for k, v in self.owner_count.items() if k is not None)
            # One moderate request per other shop is enough to exhaust the cheap seam.
            if free[first["id"]] < max(1, shops - 1) * quantity / 2:
                alternatives = [d for d in self.drills[1:] if free[d["id"]] >= quantity
                                and d["pricePerUnit"] <= min(first["pricePerUnit"] * 1.25, target - 1)]
                if alternatives:
                    roomy = max(alternatives, key=lambda d: free[d["id"]] / d["pricePerUnit"] ** 2)
                    offered = {k: v if k == roomy["id"] else 0 for k, v in free.items()}
                    spent = super()._order(sid, quantity, target, tick, remaining, budget, offered, contracts, actions)
                    free[roomy["id"]] = offered[roomy["id"]]
                    return spent
        return super()._order(sid, quantity, target, tick, remaining, budget, free, contracts, actions)
