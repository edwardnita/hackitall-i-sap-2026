"""Value the traffic a strong shop can capture after ratings separate."""
from .versions.ours_v2 import Ours


class Policy(Ours):
    def _lot(self, lot, occupied, slots, owners):
        value, opening_units = super()._lot(lot, occupied, slots, owners)
        zones = self.members[lot["storeName"]]
        neutral = upside = 0.
        for zone in zones:
            others = max(occupied[zone], self.zone_counts[zone] - 1)
            population = self.population.get(zone, self.mean_population)
            neutral += population / (1 + others)
            # Our other shop also gets the strong rating in this counterfactual.
            upside += population / (1 + owners[zone] + .5 * max(0, others - owners[zone]))
        if neutral:
            # A full shelf can still realize part of the traffic gain via higher prices.
            spare = 1 - opening_units / max(1, lot["shelfCapacity"])
            value *= 1 + (upside / neutral - 1) * (.35 + .65 * spare)
        return value, opening_units
