"""Combine the two site rules, wholesale ladder, refund financing and gated local pricing."""
from .edge_local_receipts import Policy as LocalReceipts
from .edge_refund_float import Policy as RefundFloat
from .edge_selective_twin_ladder import Policy as SelectiveTwinLadder


class Policy(RefundFloat, LocalReceipts, SelectiveTwinLadder):
    def __init__(self, params=None):
        super().__init__((params or {}) | {"require_public_quotes": True})
