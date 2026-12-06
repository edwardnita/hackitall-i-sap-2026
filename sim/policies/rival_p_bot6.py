"""Bot 6 of practice game 13 (0.07M): the LADDER65 bot (rival_p_omega) with a 55,000 cap that sells at 0.40 R and
goes broke. See docs/RIVALS-PRACTICE.md, "Field"."""
from .rival_p_omega import Policy as Omega


class Policy(Omega):
    first_cap = 55000
    knots = ((0, .404), (1, .404))
