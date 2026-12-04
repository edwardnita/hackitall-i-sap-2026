"""Sell at one credit in short pulses to trigger the defender's dump timer."""

from .rival_best import Generalist


class Policy(Generalist):
    def __init__(self, ticks=None, auction="portfolio", insure=False, frontload=False):
        super().__init__(ticks=ticks, auction=auction, insure=insure,
                         rating="frontload_pulse" if frontload else "pulse")
