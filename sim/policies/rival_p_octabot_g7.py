"""Octabot as it played practice game 7 (1.37M): the Octabot replica (rival_p_octabot) whose unseen snipe 0.12 s
before close is 90-93% of its cash (90,075 on a 258-customer lot). See docs/RIVALS-PRACTICE.md, "Field"."""
from .rival_p_octabot import Policy as Octabot


class Policy(Octabot):
    snipe = (.90, .93)
