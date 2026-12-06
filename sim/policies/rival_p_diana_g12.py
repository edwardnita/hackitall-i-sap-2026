"""Older Diana (game 12, 01:06): Diana 1 and 3 never bid on a big lot; past mid-auction they sniped a small
single lot at 1.38 x the high (78,962 and 79,179 for 117- and 93-customer lots), then took a cheap single.
That version finished 12th and 13th; the later games show it fixed. See rival_p_diana."""
from .p_common_winners import Diana


class Policy(Diana):
    old_single_snipe = True
