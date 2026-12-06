"""Ioan 1 as in game 7: no bid before 70% of the lots. See rival_p_ioan1."""
from .rival_p_ioan1 import Policy as Ioan1


class Policy(Ioan1):
    start_from = .7
