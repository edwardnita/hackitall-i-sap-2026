"""Ioan 2 as in game 12: no bid before 85% of the lots. See rival_p_ioan2."""
from .rival_p_ioan2 import Policy as Ioan2


class Policy(Ioan2):
    start_from = .85
