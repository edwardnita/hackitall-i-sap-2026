"""Replica of "Ioan 2" (games 7 and 12): a flat price of about 35 (0.88 x the one-store optimum) all game,
the two cheapest suppliers with a tip of 2. Auction from half of the lots (p_common_winners.Ioan)."""
from .p_common_winners import Ioan


class Policy(Ioan):
    low_share = top_share = .88
    tip = 2
    list_cap = None
    start_from = .5
