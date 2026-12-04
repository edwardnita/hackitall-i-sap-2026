"""Use the interchangeable-site bid and the insured wholesale block together."""
from .edge_priority_ladder import Policy as PriorityLadder
from .edge_twin_bid import Policy as TwinBid


class Policy(TwinBid, PriorityLadder):
    """The auction and procurement overrides act at separate decision points."""
