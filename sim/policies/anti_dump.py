"""Sell at one credit in short pulses to trigger the defender's dump timer."""

from .rival_best import Policy as Generalist


class Policy(Generalist):
    def __init__(self, ticks=None):
        super().__init__(ticks=ticks, rating="pulse")
