"""Generate and play one paired block across all rival-copying fields."""
from dataclasses import dataclass
from functools import lru_cache
import random
import time

from ..field import admit, play
from ..field.study import seed_for
from ..run_match import competition_standings
from .visible import site_features, wrapper

SEATS = 20
ARMS = ("ours_v2", "proven_2", "copy_winner", "copy_visible", "switch_proven_2")
FIELDS = {
    "stay": (0, "stay"),
    "winner_30": (6, "copy_winner"),
    "top3_30": (6, "copy_top3"),
    "winner_60": (11, "copy_winner"),
    "top3_60": (11, "copy_top3"),
}
VERSION = 1


@dataclass(frozen=True)
class Bot:
    label: str
    observations: tuple = ()


OURS = Bot("ours_v2")
PROVEN = Bot("proven_2")


def make_case(number, plan, roster):
    seed = seed_for(plan["seed"], "copy-rounds", number)
    rng = random.Random(seed)
    # Use each admitted policy once when the pool fits, then fill with distinct duplicates.
    candidates = rng.sample(roster, min(len(roster), SEATS - 1))
    while len(candidates) < SEATS - 1:
        candidates.extend(rng.sample(roster, min(len(roster), SEATS - 1 - len(candidates))))
    rng.shuffle(candidates)
    other = {name: weight for name, weight in plan["maps"].items() if name != "default_like"}
    rounds = []
    for index in range(3):
        family = "default_like" if rng.random() < .6 else rng.choices(list(other), other.values())[0]
        rounds.append(dict(map=family, map_seed=seed_for(seed, index, "map"),
                           seed=seed_for(seed, index, "engine"), ticks=rng.choice(plan["ticks"]),
                           lot=rng.choice(plan["lot_seconds"])))
    return dict(id=number, seed=seed, rounds=rounds, rivals=candidates,
                switch_order=rng.sample(range(1, SEATS), SEATS - 1))


class AuctionMeter:
    """Capture the public owner, amount paid and accepted winning bid time."""
    @staticmethod
    def seat(name):
        return int(name.rsplit(" ", 1)[1]) - 1

    def start(self, engine, team, auctions):
        self.team = team
        self.sites = site_features(((z["population"], members)
                                    for z, members in zip(engine.zones, engine.members, strict=True)),
                                   dict(enumerate(engine.shelves)))
        duration = engine.cfg["auctionRoundDurationSeconds"] * 1000
        poll = engine.cfg["auctionPollIntervalMs"]
        stride = ((duration + poll - 1) // poll) * poll
        self.auction = []
        for lot, in auctions:  # every batch is one sequential lot
            site = lot["store"]
            owner = engine.owner[site]
            if owner < 0:
                self.auction.append([site, None, 0, None])
                continue
            amount, timestamp, _ = next(bid for bid in reversed(lot["bids"]) if bid[2] == owner)
            remaining = duration + (lot["round"] - 1) * stride - timestamp
            self.auction.append([site, self.seat(engine.names[owner]), amount, remaining])

    def capacity(self, _engine):
        pass

    def shop(self, _engine):
        pass


def initialize(sources, challengers):
    global SOURCES, CHALLENGERS
    SOURCES = sources
    CHALLENGERS = {label: play.entry(spec) for label, spec in challengers.items()}


@lru_cache(maxsize=3)
def prepared(family, seed):
    return play.map_for(family, seed)


def match(spec, bots):
    admit.begin_match()
    random.seed(seed_for(spec["seed"], "policy module RNG"))
    game_map = prepared(spec["map"], spec["map_seed"])
    cfg = play.settings(spec["ticks"], spec["lot"])
    meter = AuctionMeter()
    aliases = {}
    entries = []
    registry = play.REGISTRY
    play.alarm(45)
    try:
        for label in sorted({bot.label for bot in bots} & SOURCES.keys()):
            admit.install(label, SOURCES[label][0])
        for seat, bot in enumerate(bots, 1):
            policy, params = CHALLENGERS.get(bot.label, play.rival(bot.label))
            if bot.observations:
                if bot not in aliases:
                    alias = f"rounds_visible_{len(aliases)}"
                    base = registry[policy]
                    adapter = play.tournament.uses_ours_adapter(policy)
                    compact = getattr(base, "compact_trade", base in play.tournament.BUILTIN_TYPES)
                    registry[alias] = wrapper(base, bot.observations, compact_trade=compact, ours_adapter=adapter)
                    aliases[bot] = alias
                policy = aliases[bot]
            entries.append((seat, policy, params))
        rows = play.tournament.play(entries, None, cfg, spec["seed"], "seeded", announced=False,
                                    map_data=game_map, meter=meter)
    finally:
        play.alarm(0)
        for alias in aliases.values():
            del registry[alias]
    rows.sort(key=lambda row: row["team"])
    # A published score tie uses the leaderboard's team-ID order to choose a model to copy.
    ranking = sorted(range(SEATS), key=lambda s: (rows[s]["rank"], rows[s]["team_id"]))
    round_row = dict(bots=[bot.label for bot in bots],
                     visible={s: bot.observations for s, bot in enumerate(bots) if bot.observations},
                     places=[r["rank"] for r in rows], scores=[r["net_worth"] for r in rows],
                     outposts=[r["outposts_won"] for r in rows], ranking=ranking,
                     auction=meter.auction, errors=dict(admit.ERRORS))
    standings = dict(standings=[dict(teamName=r["team"], teamId=r["team_id"], finalScore=r["net_worth"],
                                     classificationStatus=None if r["classification"] == "OK" else r["classification"])
                                for r in rows])
    return round_row, meter.sites, standings


def transition(bots, row, sites, case, round_index, selected, rule, arm):
    ranking = row["ranking"]
    winner = ranking[0]
    next_bots = list(bots)
    copies = []
    for seat in selected:
        target = winner
        if rule == "copy_top3":
            rng = random.Random(seed_for(case["seed"], round_index, seat, "top3"))
            target = rng.choice(ranking[:3])
        next_bots[seat] = bots[target]
        if next_bots[seat] != bots[seat]:
            copies.append([seat, target])
    if arm == "copy_winner" and row["places"][0] != 1:
        next_bots[0] = bots[winner]
    elif arm == "copy_visible" and row["places"][0] != 1:
        duration = case["rounds"][round_index]["lot"] * 1000
        observations = [(*sites[site], price, remaining, duration)
                        for site, owner, price, remaining in row["auction"] if owner in ranking[:3]]
        next_bots[0] = Bot(bots[0].label, tuple(sorted(observations)))
    elif arm == "switch_proven_2" and len(copies) >= SEATS // 2:
        next_bots[0] = PROVEN
    return tuple(next_bots), copies


def play_case(case):
    started = time.monotonic()
    games, cache, fields = [], {}, {}
    rivals = tuple(map(Bot, case["rivals"]))
    for field, (count, rule) in FIELDS.items():
        selected = case["switch_order"][:count]
        arms = fields[field] = {}
        for arm in ARMS:
            bots = (PROVEN if arm == "proven_2" else OURS,) + rivals
            rounds, standings, copies = [], [], []
            for i, spec in enumerate(case["rounds"]):
                key = (i, bots)
                if key not in cache:
                    row, features, board = match(spec, bots)
                    cache[key] = (len(games), features, board)
                    games.append(dict(round=i + 1, **row))
                index, features, board = cache[key]
                rounds.append(index)
                standings.append(board)
                if i < 2:
                    bots, moved = transition(bots, games[index], features, case, i, selected, rule, arm)
                    copies.append(moved)
            overall = competition_standings(standings)
            index, mine = next((i, r) for i, r in enumerate(overall) if r["teamName"] == "House 01")
            rank = 1 + sum((r["classificationStatus"], r["overallScore"]) !=
                           (mine["classificationStatus"], mine["overallScore"]) for r in overall[:index])
            arms[arm] = dict(games=rounds, copies=copies, rank=rank, score=mine["overallScore"],
                             qualified=mine["classificationStatus"] is None)
    return case | dict(v=VERSION, fields=fields, games=games, seconds=round(time.monotonic() - started, 3))


def worker(case):
    try:
        return play_case(case), None
    except play.Timeout as error:
        return None, f"round timed out ({error.label or 'no callback identified'})"
