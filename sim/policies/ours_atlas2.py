"""ours_atlas2: plays the second atlas's champion (data/atlas2/champion.json), read once at construction.

The champion is either a genome of the switch bot (sim/atlas2/genome.py, player-visible data only)
with optional if-rules on the map, or the name of a fixed policy. No champion file: the v2 genome.
Set SPICE_ATLAS2_CHAMPION to play another file.
"""
import json
import os
from pathlib import Path

CHAMPION = Path(__file__).resolve().parents[2] / "data" / "atlas2" / "champion.json"


def load(path=None):
    path = Path(path or os.environ.get("SPICE_ATLAS2_CHAMPION") or CHAMPION)
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


class Policy:
    def __init__(self, champion=None, playing_ticks=None):
        doc = champion if isinstance(champion, dict) else load(champion)
        from . import REGISTRY
        fixed = doc.get("fixed")
        if fixed and fixed not in REGISTRY:
            raise KeyError(f"champion names policy {fixed!r}, which is not registered")
        if fixed:
            factory = REGISTRY[fixed]
            try:
                self._bot = factory(playing_ticks=playing_ticks)
            except TypeError:
                self._bot = factory()
        else:
            from ..atlas2.genome import GeneBot
            self._bot = GeneBot(genes=doc.get("genes"), rules=doc.get("rules"), playing_ticks=playing_ticks)
        self.champion = doc.get("strategy_id", "v2-default")

    def __getattr__(self, name):
        return getattr(self.__dict__["_bot"], name)
