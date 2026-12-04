"""Take a silent second site as the supply of future lots dwindles."""
from collections import Counter

from .versions.ours_v2 import Ours


class Policy(Ours):
    def _auction_choice(self, rounds, now, deadline):
        choice = super()._auction_choice(rounds, now, deadline)
        if choice or len(rounds) != 1 or self.owned_count != 1 or self.settings["maxStoresPerTeam"] < 2:
            return choice
        lot = rounds[0]
        cooldown = self.settings["bidCooldownMs"]
        if (lot["currentLeader"] or now - self.last_bid_ms < cooldown
                or deadline - now > cooldown + self.p["bid_guard_ms"]):
            return None
        # If fewer than one lot per eligible rival remains, a future bargain is uncertain.
        owners = Counter(self.owners.values())
        buyers = sum(owners[n] < self.settings["maxStoresPerTeam"] for n in self.teams if n != self.name)
        rid = lot["roundId"]
        value, units = self.lot_values[rid]
        ask = max(1, self.settings["minBid"])
        if self.remaining_lots <= buyers and value >= .45 * self.alternative and value > ask:
            if self.cash - ask >= 3 * max(1, self.minimum) * max(1, units):
                self.pending_units[rid] = units
                return rid, ask
        return None
