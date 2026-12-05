"""Wildcard 2, improved: rival_wildcard2's late one-bid style plus the endgame and cheap-lot rules of
rival_diana1_plus.Plus, fired at its 0.25 s timer (so a lot it bid on earlier at 1.3 or 0.77 s can be re-raised
in the endgame). Selling, supply and its own bids are unchanged; same 63% cash cap.
"""
from .rival_diana1_plus import Plus
from .rival_wildcard2 import Policy as Wildcard2


class Policy(Plus, Wildcard2):
    grab_ms = 250
    grab_from = .80
    cap_share = .63
