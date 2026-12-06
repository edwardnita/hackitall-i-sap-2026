"""Diana replica that waits for mid-auction (from 45% of the lots) before bidding on a big two-zone lot,
buying a cheap single first (Diana 2 in games 13 and 17). See rival_p_diana."""
from .p_common_winners import Diana


class Policy(Diana):
    big_from = .45
