"""Remove settled, ownerless competitors from future lot valuations."""
from collections import Counter

from .versions.ours_v2 import Ours


class Policy(Ours):
    def _auction_batch(self, view, rounds):
        open_names = {r["storeName"] for r in rounds}
        settled = self.auctioned - open_names
        self.vacancies = Counter(z for row in view["stores"]
                                 if row["name"] in settled and not row["owner"]
                                 for z in self.members.get(row["name"], ()))
        super()._auction_batch(view, rounds)

    def _lot(self, lot, occupied, slots, owners):
        original = self.zone_counts
        self.zone_counts = original - self.vacancies
        try:
            return super()._lot(lot, occupied, slots, owners)
        finally:
            self.zone_counts = original
