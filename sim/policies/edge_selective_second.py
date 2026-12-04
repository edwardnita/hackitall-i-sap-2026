"""Use the stricter remaining-site comparison on the second store in every round."""
from .edge_class_position import Policy as ClassPosition


class Policy(ClassPosition):
    def __init__(self, params=None):
        super().__init__((params or {}) | {"series_mode": "catch_up"})
