"""Wait for a better second site, discount unoffered twins and insure an order block."""
from .edge_selective_second import Policy as SelectiveSecond
from .edge_twin_ladder import Policy as TwinLadder


class Policy(SelectiveSecond, TwinLadder):
    """Combine the site filter, counterbid and wholesale decisions."""
