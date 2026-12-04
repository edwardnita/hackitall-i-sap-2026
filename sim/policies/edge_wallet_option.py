"""Use actual second-award prices to value the option of keeping a second slot."""
from collections import Counter
from math import ceil

from .versions.ours_v2 import Ours


class Policy(Ours):
    def reset(self, view):
        super().reset(view)
        self.second_prices = []
        self.last_wallets = {}
        self.last_counts = Counter()

    def _auction_batch(self, view, rounds):
        counts = Counter(s["owner"] for s in view["stores"])
        wallets = {r["teamName"]: r["balance"] for r in view["leaderboard"]}
        for team, balance in wallets.items():
            if self.last_counts[team] == 1 and counts[team] == 2:
                self.second_prices.append(self.last_wallets[team] - balance)
        self.last_counts, self.last_wallets = counts, wallets
        super()._auction_batch(view, rounds)

    def _auction_choice(self, rounds, now, deadline):
        original = self.alternative
        if len(rounds) == 1 and not self.owned_count and not self.urgent and original:
            value, flow = self.lot_values[rounds[0]["roundId"]]
            if value >= original and self.settings["maxStoresPerTeam"] > 1:
                payments = sorted(self.second_prices)
                reserve = (payments[len(payments)//2] if payments
                           else .20 * self.settings["startingBalance"])
                capital = ceil(self.p["reserve_factor"] * flow * self.minimum *
                               min(self.limit, self.p["opening_duration"]))
                spendable = self.cash - capital
                if 0 < reserve < spendable:
                    # Preserve the site's eligibility, and translate the observed
                    # reserve into v2's first-lot value/(value+alternative) split.
                    self.alternative = min(original, value * reserve / (spendable - reserve))
        try:
            return super()._auction_choice(rounds, now, deadline)
        finally:
            self.alternative = original
