"""Price the reachable supply curve into the auction instead of an equal quota."""
from .versions.ours_v2 import Ours


class Policy(Ours):
    def _lot(self, lot, occupied, slots, owners):
        value, opening_units = super()._lot(lot, occupied, slots, owners)
        zones = self.members[lot["storeName"]]
        if not zones or self.limit < 2 or not self.drills:
            return value, opening_units
        people = 0.
        for z in zones:
            n = max(occupied[z], self.zone_counts[z] - 1)
            people += self.population.get(z, self.mean_population) / (1 + n) * (1 - owners[z] / max(1, n))
        pool = people * self.demand
        if pool <= 0:
            return 0., opening_units
        stocked = spend = best = 0.
        for drill in self.drills:
            # Planning prior: only a quarter of the store slots actively pursue each supplier.
            availability = drill["capacityPerTick"] / max(1, slots / 4)
            cost = drill["pricePerUnit"] * 1.05
            optimum = pool * (1 - cost / self.reservation) / 2
            take = min(availability, lot["shelfCapacity"] - stocked, max(0, optimum - stocked))
            stocked += take
            spend += take * cost
            best = max(best, stocked * self.reservation * (1 - stocked / pool) - spend)
            if take < availability:
                break
        return best * max(0, self.horizon - 2), opening_units
