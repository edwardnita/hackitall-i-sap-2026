"""κ of practice game 20 (0.63M): the whale (rival_p_alpha) that treats every two-zone lot as prime, opens at about
4% of its cash, raises 1.3-1.5 x up to 77% and does the same for its second outpost. It lost every two-zone lot
and sells low (0.49 R rising to 0.58 R). See docs/RIVALS-PRACTICE.md, "Field"."""
from .rival_p_alpha import Policy as Whale


class Policy(Whale):
    knots = ((0, .494), (.3, .51), (.6, .545), (.8, .562), (.9, .579))
    prime = 0                       # every lot it considers, but only two-zone ones (see bid)
    first_open, first_mult, first_cap = (.038, .042), (1.3, 1.5), .77
    token = 0
    second_from, second_open, second_mult, second_cap = 0, (.038, .042), (1.3, 1.5), .77

    def bid(self, rid, remaining, progress, owned, cash, high, cust, multi):
        return super().bid(rid, remaining, progress, owned, cash, high, cust, multi) if multi else None
