"""Diana replica that bids on a big two-zone lot only in the last 20% of the auction, after a cheap single
(Diana 1 in games 17 and 20, Diana 3 in game 20). See rival_p_diana."""
from .p_common_winners import Diana


class Policy(Diana):
    big_from = .8
