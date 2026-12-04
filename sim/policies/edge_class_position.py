"""Use the recorded two-round standing to change the value of qualification insurance."""
from .versions.ours_v2 import Ours


class Policy(Ours):
    def _auction_batch(self, view, rounds):
        mode = self.p.get("series_mode", "normal")
        earned = any(s["owner"] == self.name for s in view["stores"])
        if mode == "protect" and not earned:
            self.p["site_quantile"] = .50
            self.p["qualify_lots_per_seeker"] = 1.65
        elif mode == "catch_up" and earned:
            self.p["site_quantile"] = .90
        elif mode == "already_dnq" and not earned:
            self.p["qualify_lots_per_seeker"] = .80
        else:
            super()._auction_batch(view, rounds)
            return
        try:
            super()._auction_batch(view, rounds)
        finally:
            self.p["site_quantile"] = self.original_quantile
            self.p["qualify_lots_per_seeker"] = self.original_urgency

    def reset(self, view):
        super().reset(view)
        self.original_quantile = self.p["site_quantile"]
        self.original_urgency = self.p["qualify_lots_per_seeker"]
