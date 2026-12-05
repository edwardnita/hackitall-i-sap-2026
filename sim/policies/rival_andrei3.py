"""Replica of the "Andrei 3" seat in the 5 Dec practice game (won game 12 with 3.22M): the prime-lot whale.

Auction: for its first outpost it bids only on the lots with the largest customer base (the best
two-zone outposts): opens at ~4% of cash, re-raises every rival bid by 1.25-1.65x on the next snapshot
and goes up to 83% of cash. With what is left it opens every later lot at ~2% of cash and re-raises
1.24-1.61x up to ~40% of cash. Selling is the Andrei 2 routine.
"""
from .rival_andrei2 import Policy as LateBidder


class Policy(LateBidder):
    event_only = True
    timers = ()

    def bid(self, a, memo, high, balance, owned, left_ms):
        prime = self.customers(a.get("storeName")) >= .97 * self.best_share()
        if not owned and not prime:
            # Bargain mode only if every prime lot has already gone.
            if len(self.rounds_seen) < .75 * len(self.zones_of):
                return None
        whale = not owned and prime
        if "open" not in memo:
            memo["open"] = balance * (self.rng.uniform(.038, .047) if whale else self.rng.uniform(.014, .026))
            memo["cap"] = balance * (.83 if whale else .40)
        lo, hi = (1.25, 1.65) if whale else (1.24, 1.61)
        amount = max(memo["open"], high * self.rng.uniform(lo, hi))
        if high > memo["cap"]:
            return None
        return min(amount, memo["cap"])
