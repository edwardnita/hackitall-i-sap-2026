"""Worker setup and the simulator adapter for a paired field case."""
from functools import lru_cache
import random
import signal
import time

from . import admit, maps
from .study import MIRROR, seed_for

REGISTRY = admit.registry()

from .. import tournament
from ..atlas2.genome import GeneBot, edge_genes
from .sites import SiteMeter, lobby_scores


class Timeout(BaseException):
    def __init__(self, label=None):
        self.label = label


def on_alarm(_signal, _frame):
    raise Timeout(admit.CURRENT[0])


def alarm(seconds):
    if hasattr(signal, "setitimer"):
        signal.signal(signal.SIGALRM, on_alarm)
        signal.setitimer(signal.ITIMER_REAL, seconds)


class Reference(REGISTRY["reference"]):
    """The field reference enters its usual lots at one credit."""
    compact_auction = True
    compact_trade = True

    def on_auction(self, view):
        return 1 if super().on_auction(view) is not None else None


REGISTRY["field_reference"] = Reference
REGISTRY["field_genome"] = GeneBot


def settings(ticks, lot):
    return dict(playingTicks=ticks, auctionStrategy="SEQUENTIAL",
                auctionRoundDurationSeconds=lot, auctionMaxStoresPerTeam=2, startingBalance=100000)


def mapped(family, data):
    outline, stores, zones = maps.renderer_data(family, data)
    geometry = tournament.freeze(dict(outline=outline, stores=stores, zones=zones))
    return data, geometry


def map_for(family, seed):
    return mapped(family, maps.generate(family, seed))


def rival(label):
    if label.startswith("team_") or label == "reference":
        return admit.PREFIX + label, {}
    return label, {}


def smoke_match(label):
    rivals = ["reference"] * 9 + ["ours_v2"] * 5 + [
        "blind_opus", "blind_astra", "blind_sol", "zone_follower", "late_starter"
    ]
    field = [(1, *rival(label))] + [(i, *rival(name)) for i, name in enumerate(rivals, 2)]
    return tournament.play(field, None, settings(300, 10), 4242, "seeded",
                           announced=True, map_data=map_for("default_like", 4242))


def entry(spec):
    if "fixed" in spec:
        return spec["fixed"], {}
    if "team" in spec:   # a teammate bot as a challenger, from the same guarded copy rivals use
        return admit.PREFIX + spec["team"], {}
    if "champion" in spec:
        return "ours_atlas2", {"champion": spec["champion"]}
    return "field_genome", {"genes": edge_genes() if spec.get("edge") else spec["genes"]}


def initialize(sources, challengers):
    global CHALLENGERS, ACTIVE_SOURCES
    ACTIVE_SOURCES = sources
    CHALLENGERS = {label: entry(spec) for label, spec in challengers.items()}


@lru_cache(maxsize=8)
def prepared(family, map_seed, ticks, lot, seed):
    game_map = map_for(family, map_seed)
    cfg = settings(ticks, lot)
    return game_map, cfg, lobby_scores(game_map, cfg, seed)


def play_match(case, label):
    """Replay the same case for one challenger, with fresh instances and team modules."""
    started = time.monotonic()
    admit.begin_match()
    random.seed(seed_for(case["seed"], "policy module RNG"))
    for team in case["hashes"]:
        alarm(admit.SMOKE_WALL_S)
        try:
            admit.install(team, ACTIVE_SOURCES[team][0])
        except (Timeout, Exception, SystemExit) as error:
            return None, team, f"worker import failed ({type(error).__name__})"
        finally:
            alarm(0)
    game_map, cfg, lobby = prepared(case["map"], case["map_seed"], case["ticks"], case["lot"], case["seed"])
    challenger = CHALLENGERS[label]
    labels = [label] + [label if r == MIRROR else r for r in case["rivals"]]
    field = [(1, *challenger)] + [(i, *(challenger if r == MIRROR else rival(r)))
                                 for i, r in enumerate(case["rivals"], 2)]
    meter = SiteMeter(lobby)
    alarm(45)
    try:
        rows = tournament.play(field, None, cfg, case["seed"], "seeded",
                               announced=True, map_data=game_map, meter=meter)
        zones, sites = meter.rows(rows)
    except Timeout as error:
        return None, error.label, "match timed out"
    finally:
        alarm(0)
    seats = [[bot, row["rank"], row["net_worth"], row["outposts_won"], row["auction_spend"]]
             for bot, row in zip(labels, sorted(rows, key=lambda row: row["team"]), strict=True)]
    return case | {"challenger": label, "seats": seats, "errors": dict(admit.ERRORS), "zones": zones,
                   "sites": sites, "seconds": round(time.monotonic() - started, 3)}, None, None
