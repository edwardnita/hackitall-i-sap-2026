"""Build rating with a sustained markdown while the defender is still investing."""

from .rival_best import Policy as Generalist


class Policy(Generalist):
    def __init__(self, ticks=None):
        super().__init__(ticks=ticks, rating="frontload")
