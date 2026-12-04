"""Recompute the volume-weighted rating benchmark for each possible own quote."""
from .versions.ours_v2 import Ours, nearest, willing


class Policy(Ours):
    def reset(self, view):
        super().reset(view)
        self.traded_price = {}

    def _retail(self, sid, pools, zones, available, cost, remaining, tick, prices):
        fallback = super()._retail(sid, pools, zones, available, cost, remaining, tick, prices)
        if not available or not sum(pools):
            return fallback
        rating = self.current_rating[sid]
        reservation = self.reservation
        # Apportion each house's published receipts by its current traffic if
        # revenue covers several stores/zones. This attribution is an estimate.
        receipts = []
        outside = []
        for z, pool in zip(zones, pools):
            revenue = 0.
            others = [i for i in self.peers[z] if i != sid]
            for other in others:
                owner = self.owners[other]
                if owner == self.name:
                    zones_served = len(self.members[self.names[other]])
                    revenue += self.sales.get(other, 0) * prices.get(other, 0) / max(1, zones_served)
                    continue
                earned = self.revenue_change.get(owner, 0)
                if earned <= 0:
                    continue
                traffic = sum(self.population[k] * self.current_rating[j] / max(1e-9, self.rating_sum[k])
                              for j, house in self.owners.items() if house == owner
                              for k in self.members[self.names[j]])
                local = self.population[z] * self.current_rating[other] / max(1e-9, self.rating_sum[z])
                revenue += earned * local / traffic if traffic else 0
            receipts.append(revenue)
            outside.append(sum(self.current_rating[i] for i in others if self.owners[i] != self.name))
        if not sum(receipts):
            return fallback
        # In a one-zone store the previous observed average A, our sales q
        # and total rival receipts V imply rival units (p*q + V)/A - q.
        avg = self.effective.get(sid)
        last_q = self.sales.get(sid, 0)
        if avg and last_q and len(zones) == 1:
            units = (last_q * prices.get(sid, 0) + receipts[0]) / avg - last_q
            inferred = receipts[0] / units if units > 0 else 0
            if 1 <= inferred < reservation:
                self.traded_price[sid] = tick, inferred
        seen, peer_price = self.traded_price.get(sid, (-100, 0))
        if tick - seen > 5:
            peer_price = .60 * reservation
        rival_units = [v / max(1, peer_price) for v in receipts]
        margin_cost = self.minimum if remaining == 1 else cost
        monopoly = (reservation + margin_cost) / 2
        feasible = min(self.shelves[self.names[sid]], sum(pools) * max(0, 1 - monopoly / reservation))
        per_extra_demand = reservation * (feasible / sum(pools)) ** 2
        marginal = sum(pool * other / max(1e-9, rating * self.rating_sum[z])
                       for pool, other, z in zip(pools, outside, zones))
        future = min(remaining - 1, 160) * per_extra_demand * marginal
        candidates = {fallback[1], max(1, nearest(monopoly))}
        candidates.update(max(1, nearest(reservation * step / 100)) for step in (38, 45, 50, 55, 60, 65, 70, 75))
        best = None
        for desired in candidates:
            quote = self._shelf_price(pools, available, desired)
            sold = min(available, willing(pools, quote, reservation))
            if not sold:
                continue
            fraction = max(0., 1 - quote / reservation)
            demands = [nearest(pool * fraction) for pool in pools]
            wanted = sum(demands)
            fill = sold / wanted - self.p["fill_target"]
            drift = fill * (self.p["reward_scale"] if fill >= 0 else self.p["stockout_scale"])
            for want, value, units in zip(demands, receipts, rival_units):
                if want and units > 0:
                    q = sold * want / wanted
                    avg = (quote * q + value) / (q + units)
                    drift += want / wanted * self.p["price_scale"] * (1 - quote / avg)
            realized = min(self.p["rating_max"] - rating, max(self.p["rating_min"] - rating, drift))
            choice = (sold * (quote - margin_cost) + future * realized, quote, desired)
            if best is None or choice > best:
                best = choice
        return (best[1], best[2], False) if best is not None else fallback
