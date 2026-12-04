from .trading import Trader


class Policy(Trader):
    """Fix price at the rounded midpoint of reservation and cheapest list cost.

    ticks controls planning, premium overrides the list offer, start_tick delays opening,
    and bid_scale scales the acquisition ceiling.
    """
    style = "fixed"

