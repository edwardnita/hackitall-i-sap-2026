"""Use same-expiry supplier refinancing with both site rules, the ladder and local receipts."""
from .edge_local_receipts import Policy as LocalReceipts
from .edge_refinance import Policy as Refinance
from .edge_selective_twin_ladder import Policy as SelectiveTwinLadder


class Policy(Refinance, LocalReceipts, SelectiveTwinLadder):
    def __init__(self, params=None):
        super().__init__((params or {}) | {"require_public_quotes": True})
