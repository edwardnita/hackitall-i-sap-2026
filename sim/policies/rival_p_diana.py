"""Replica of the Diana seats of the 6 Dec practice games (games 12, 13, 17, 20: four wins), early big-lot buyer:
it goes for a two-zone lot from the first lot (Diana 2 in games 12 and 20, Diana 1 and 3 in game 13, Diana 3 in
game 17). Rules in p_common_winners.Diana; evidence in docs/RIVALS-PRACTICE.md, section "Winners"."""
from .p_common_winners import Diana


class Policy(Diana):
    big_from = 0.
