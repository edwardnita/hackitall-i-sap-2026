"""Bot 7 of practice game 13 (0.02M): the LADDER65 bot (rival_p_omega) opening at 500 with a 38,457 cap, whose
trading breaks after a few ticks. It matters only as an auction bidder. See docs/RIVALS-PRACTICE.md, "Field"."""
from .rival_p_omega import Policy as Omega


class Policy(Omega):
    first_cap, opening = 38457, 500
    knots = ((0, .67), (1, .67))

    def on_tick(self, v):
        if v.get("tick", 0) <= 8:
            yield from super().on_tick(v)
