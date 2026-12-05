"""Wildcard 2 with a fallback at its last timer and safer supplier orders."""

from .rival_diana1_plus import Plus
from .rival_wildcard2 import Policy as Wildcard2


class Policy(Plus, Wildcard2):
    replica = Wildcard2
    grab_ms = 250
    cap_share = .63
