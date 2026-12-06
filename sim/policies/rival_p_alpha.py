"""Replica of the "whale" family of the 6 Dec practice field: α (g17 winner, 2.52M); with parameters κ (g20 0.63M,
rival_p_kappa) and β (g20 1.70M, rival_p_beta). See docs/RIVALS-PRACTICE.md, "Field".

Auction (α): on the prime lots (at least 93% of the best lot's expected customers) it opens at 4.5-5% of its cash
at once and answers every rival bid with 1.45-1.55 x the standing bid on the next snapshot, up to 85% of its cash;
elsewhere it leaves a token opening (0.4% of cash). The second outpost waits for the last 20% of the lots: opening
at 2.5-4.5% of what is left, re-raising 1.25-1.75 x up to 78% of it; it often gets a quiet lot for a few hundred.

Selling: 0.467 R from tick 12 (the first ticks clear higher on a short shelf), rising to the profit optimum by
tick 450. Contracts of 50 ticks, each cancelled one tick before its end.
"""
from .p_common_field import FieldBot


class Policy(FieldBot):
    knots = ((0, .467), (.1, .467), (.5, .51), (.7, .55), (.8, .60), (.9, "top"))
    cancel_before_end = True
    prime = .93                     # share of the best lot's customers that makes a lot prime
    first_open, first_mult, first_cap = (.045, .05), (1.45, 1.55), .85
    token = .004                    # opening on lots that are not prime (0 = none)
    second_from, second_open, second_mult, second_cap = .8, (.025, .045), (1.25, 1.75), .78
    second_min_cust = 0

    def bid(self, rid, remaining, progress, owned, cash, high, cust, multi):
        if not owned:
            if cust >= self.prime * self.best_cust:
                opening = int(cash * self.rng.uniform(*self.first_open))
                return self.ladder(rid, remaining, high, self.first_cap * cash, self.first_mult, opening)
            if self.token and self.once(rid, "token") and not high:
                return int(cash * self.token)
            return None
        if progress < self.second_from or cust < self.second_min_cust:
            return None
        opening = int(cash * self.rng.uniform(*self.second_open))
        return self.ladder(rid, remaining, high, self.second_cap * cash, self.second_mult, opening)
