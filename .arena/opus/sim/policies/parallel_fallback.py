from .variants import Fallback


class Policy(Fallback):
    """Rank simultaneous lots by surplus and carry affordable fallback bids across the batch.

    bid_scale scales the ordinary store ceiling, subject to a 35% cash cap on each bid.
    """
    style = "fallback"

