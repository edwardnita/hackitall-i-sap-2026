"""β of practice game 20 (1.70M): the whale (rival_p_alpha) opening at 50 on the prime lots and raising 1.26-1.5 x
up to 65% of its cash; from 75% of the lots it ladders any lot of 130+ customers the same way up to 30% of its
cash, which is how it bought both its outposts (26,034 and 23,878). See docs/RIVALS-PRACTICE.md, "Field"."""
from .rival_p_alpha import Policy as Whale


class Policy(Whale):
    knots = ((0, .494), (.3, .51), (.6, .545), (.8, .562), (.9, .579))
    prime = .9
    token = 0
    first_mult, first_cap = (1.26, 1.5), .65
    second_from, second_mult, second_cap, second_min_cust = .75, (1.26, 1.5), .30, 130

    def bid(self, rid, remaining, progress, owned, cash, high, cust, multi):
        if not owned and cust >= self.prime * self.best_cust:
            return self.ladder(rid, remaining, high, self.first_cap * cash, self.first_mult, 50)
        if progress < self.second_from or cust < self.second_min_cust:
            return None
        return self.ladder(rid, remaining, high, self.second_cap * cash, self.second_mult, 50)
