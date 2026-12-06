"""Replica of "Ioan 1" (games 7 and 12, 3rd both times). Selling: floor 28 (0.70 x the one-store optimum) for
the first third, then a climb to the optimum; contracts from the supplier with most free room, whatever its list
price (it bought at 21 while 18 was listed). Auction from 20% of the lots (p_common_winners.Ioan)."""
from .p_common_winners import Ioan


class Policy(Ioan):
    low_share = .70
    ramp_start = .30
    prefer_room = True
    start_from = .2
