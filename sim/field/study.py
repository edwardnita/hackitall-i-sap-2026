"""Plan, paired case allocation, and append-only result storage."""
from collections import Counter, defaultdict
from datetime import datetime
import hashlib
import json
import os
from pathlib import Path
import random
import re
from functools import lru_cache
from itertools import cycle
from tempfile import NamedTemporaryFile

from .maps import PRACTICE_GAMES, practice_game, practice_record

ROOT = Path(__file__).resolve().parents[2]
PLAN_PATH = Path(__file__).with_name("plan.json")
DATA = ROOT / "data/field"
INCOMING = ROOT / "data/field-in"
REPORT = ROOT / "docs/reviews/field-tables.md"
FILLERS = (
    "blind_opus", "blind_astra", "blind_sol", "zone_follower", "undercutter", "late_starter",
    "deadline_sniper", "monopoly_fixed", "capacity_buyer", "price_dumper", "idle", "reference",
    "rating_raid", "auction_whale", "parallel_fallback", "random_bot", "auction_spoiler",
    "reputation_buyer", "cheap_drill_lock",
)
# Replicas of the 12 rival seats of practice game 15 (sim/policies/rival_*.py, docs/RIVALS-GAME15.md): our own
# trusted code, loaded from the registry like the fillers, not admitted team files (so not in a case's hashes).
GAME15 = (
    "rival_diana1", "rival_diana2", "rival_wildcard1", "rival_wildcard2", "rival_moto1", "rival_moto2",
    "rival_andrei1", "rival_andrei2", "rival_andrei3", "rival_ra7van", "rival_ra7van", "rival_yolooo",
)
GAME15_STYLES = tuple(dict.fromkeys(GAME15))
# Our guess at the three strongest styles after an overnight patch, each replacing its original.
GAME15_PLUS = {"rival_diana1": "rival_diana1_plus", "rival_wildcard2": "rival_wildcard2_plus",
               "rival_moto2": "rival_moto2_plus"}
# The 6 Dec practice games: seat -> replica (sim/policies/rival_p_*.py) per game, e.g. {"g12": {"Diana 2": "rival_p_diana2"}}.
# Seats without one play the closest game-15 replica (by seat name), else a filler.
PRACTICE_POOL = Path(__file__).with_name("practice_pool.json")
PRACTICE_CLOSEST = {"diana1": "rival_diana1", "diana2": "rival_diana2", "diana3": "rival_diana1",
                    "wildcard1": "rival_wildcard1", "wildcard2": "rival_wildcard2", "moto1": "rival_moto1",
                    "moto2": "rival_moto2", "andrei": "rival_andrei2", "andreea": "rival_andrei2"}
PRACTICE_FILLERS = tuple(label for label in FILLERS  # fillers that trade; these five end near 0 or 100,000
                         if label not in ("idle", "random_bot", "reference", "price_dumper", "auction_whale"))
# Harder variants of the decoded practice families (sim/policies/p_hard.py), parameters drawn per case and seat.
# practice_hard seats: the harder variant (rival_h_*) of a family where it scored at least as well as the plain
# replica in the same recorded seat, otherwise the plain replica, so this field is never weaker than the practice
# one. Hard kept: Diana, Andrei, γ, φ, Nutmeg, αZ, Sniper, Echipa, Erikobot. Plain (the hard one scored less): α,
# ω, π, Wildcard, Ioan, Andrei 5%, Octabot, Stefan, Moto, λ.
HARD_UNSEEN = ("rival_p_stefan", "rival_h_erikobot", "rival_p_octabot")
HARD_WHALE = "rival_p_alpha"
HARD = HARD_UNSEEN + (
    HARD_WHALE, "rival_h_diana", "rival_h_andrei", "rival_h_gamma", "rival_h_phi", "rival_h_nutmeg",
    "rival_h_quote", "rival_h_sniper", "rival_h_echipa", "rival_p_pi", "rival_p_omega", "rival_p_wildcard",
    "rival_p_ioan1", "rival_p_andrei_late", "rival_p_moto", "rival_p_lambda",
)
# Practice replicas left out of practice_hard: seats that never trade, broke, or ran an older version.
PRACTICE_WEAK = ("rival_p_absent", "rival_p_bot6", "rival_p_bot7", "rival_p_diana_g12")
MIXES = {
    "distinct": "Different admitted team bots with distinct fillers for spare seats.",
    "half_reference": "Up to ten different team bots, with nine one-credit reference seats.",
    "one_team_copied": "Thirteen copies of one admitted team bot and six other rivals.",
    "challenger_copies": "Sixteen rival seats and three copies of the featured challenger.",
    "strongest": "Copies of the six best-ranked admitted team bots, drawing on the distinct and half-reference fields.",
    "weak": "Twelve one-credit reference bots, five idle bots, and two rotating rivals.",
    "game15_field": "The twelve rival seats of practice game 15 (replicas) and seven distinct team bots or fillers.",
    "game15_styles": "The twelve game-15 replica seats and seven more seats drawn from the same eleven styles.",
    "game15_plus": "Improved Diana 1, Wildcard 2 and Moto 2 replicas, three seats each, and the other nine game-15 seats"
                   " with one more drawn from them.",
    "practice_field": "The recorded seats of one 6 Dec practice game (its own on a practice map, else a random one) as"
                      " replicas, closest game-15 replicas or fillers; one seat dropped from 20-team games.",
    "practice_hard": "Ten seats of the practice families, harder variants where they proved stronger (two unseen"
                     " snipers and two whales always), four more practice replicas, two copies of the challenger and three of the strongest team bots.",
}
MIRROR = "@challenger"
CASE_COLUMNS = ("v", "id", "machine", "mix", "map", "seed", "map_seed", "ticks", "lot", "rivals", "hashes")
SITE_COLUMNS = ("zones", "reachable_population", "shelf", "lot", "lobby_score", "shared_population",
                "shelf_capped_demand", "buyer_seat", "price", "units", "revenue", "trading_profit")
SHARD_BYTES = 2 * 1024 * 1024
MACHINE_RE = re.compile(r"[a-z0-9][a-z0-9-]{0,63}")


def load_json(path, default=None):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return default


def text_json(value):
    return json.dumps(value, separators=(",", ":"), ensure_ascii=True, allow_nan=False)


def save_text(path, contents):
    path.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(mode="w", encoding="utf-8", newline="\n", dir=path.parent,
                            prefix=".field-write-", suffix=".tmp", delete=False) as out:
        temporary = Path(out.name)
        out.write(contents)
    try:
        os.replace(temporary, path)
    finally:
        temporary.unlink(missing_ok=True)


def save_json(path, value):
    save_text(path, json.dumps(value, indent=2, allow_nan=False) + "\n")


def read_plan():
    with PLAN_PATH.open(encoding="utf-8") as plan:
        return json.load(plan)


def cells(plan):
    return {(mix, family): quota for mix in plan["mixes"] for family, quota in plan["maps"].items()}


def end_time(plan):
    return datetime.fromisoformat(plan["end"]).timestamp()


def seed_for(*parts):
    return int.from_bytes(hashlib.sha256(text_json(parts).encode()).digest()[:8], "big")


def challenger_teams(plan):
    """Teammate bots entered as challengers; their module is installed for every case."""
    return {spec["team"] for spec in plan["challengers"].values() if "team" in spec}


def practice_closest(seat):
    """The game-15 replica closest to a practice seat label, or None."""
    key = re.sub(r"[^a-z0-9]", "", seat.lower())
    return next((label for prefix, label in PRACTICE_CLOSEST.items() if key.startswith(prefix)), None)


@lru_cache(maxsize=None)
def practice_pool():
    return load_json(PRACTICE_POOL, {})


def practice_seats(game, fillers=PRACTICE_FILLERS, registered=None):
    """Seat -> policy for every recorded seat of a practice game, in recorded order (pool entries outside
    `registered`, when given, fall back like seats without one)."""
    pool = {seat: policy for seat, policy in practice_pool().get(game, {}).items()
            if registered is None or policy in registered}
    spare = cycle(fillers)
    return {seat: pool.get(seat) or practice_closest(seat) or next(spare) for seat in practice_record(game)["seats"]}


def practice_replicas():
    """The distinct practice replicas of the pool that play a real game, in pool order."""
    return tuple(label for label in dict.fromkeys(p for game in practice_pool().values() for p in game.values())
                 if label.startswith("rival_p_") and label not in PRACTICE_WEAK)


def make_case(plan, machine, number, cell, admitted, strongest):
    mix, family = cell
    seed = seed_for(plan["seed"], plan["version"], machine, number, mix, family)
    rng = random.Random(seed)
    teams = rng.sample(sorted(admitted), len(admitted))
    fillers = rng.sample(FILLERS, len(FILLERS))

    def distinct(count, exclude=()):
        return [label for label in teams + fillers if label not in exclude][:count]

    if mix == "distinct":
        rivals = distinct(19)
    elif mix == "half_reference":
        rivals = distinct(10, {"reference"}) + ["reference"] * 9
    elif mix == "one_team_copied":
        copied = teams[0] if teams else fillers[0]
        rivals = [copied] * 13 + distinct(6, {copied})
    elif mix == "challenger_copies":
        rivals = distinct(16) + [MIRROR] * 3
    elif mix == "strongest":
        elite = (list(strongest) + [team for team in teams if team not in strongest])[:6]
        elite = elite or fillers[:6]
        rivals = (rng.sample(elite, len(elite)) * 19)[:19]
    elif mix == "weak":
        rivals = ["reference"] * 12 + ["idle"] * 5 + distinct(2, {"reference", "idle"})
    elif mix == "game15_field":
        rivals = list(GAME15) + distinct(7)
    elif mix == "game15_styles":
        rivals = list(GAME15) + rng.choices(GAME15_STYLES, k=7)
    elif mix == "game15_plus":
        rest = [label for label in GAME15 if label not in GAME15_PLUS]
        rivals = [label for label in GAME15_PLUS.values() for _ in range(3)] + rest + [rng.choice(rest)]
    elif mix == "practice_field":
        game = practice_game(seed_for(seed, "map")) if family == "practice" else rng.choice(PRACTICE_GAMES)
        rivals = list(practice_seats(game, rng.sample(PRACTICE_FILLERS, len(PRACTICE_FILLERS))).values())
        if len(rivals) > 19:
            rivals.pop(rng.randrange(len(rivals)))
    elif mix == "practice_hard":
        elite = (list(strongest) + [team for team in teams if team not in strongest])[:6] or fillers[:6]
        rivals = (rng.choices(HARD_UNSEEN, k=2) + [HARD_WHALE] * 2 + rng.choices(HARD, k=6)
                  + rng.sample(practice_replicas(), 4) + [MIRROR] * 2 + rng.choices(elite, k=3))
    else:
        raise ValueError(f"Unknown mix {mix}")
    rng.shuffle(rivals)
    case = {
        "v": plan["version"], "id": f'{plan["version"]}:{machine}:{number}', "machine": machine,
        "mix": mix, "map": family, "seed": seed, "map_seed": seed_for(seed, "map"),
        "ticks": rng.choice(plan["ticks"]), "lot": rng.choice(plan["lot_seconds"]), "rivals": rivals,
        "hashes": {label: admitted[label][1] for label in sorted((set(rivals) | challenger_teams(plan))
                                                                  & admitted.keys())},
    }
    if plan.get("latency"):   # opt-in network delay (sim/latency.py); absent = the original auction, same rows
        case["latency"] = plan["latency"]
    return case


def shard_paths(local, incoming):
    yield from sorted(local.glob("rows-*.jsonl"))
    if incoming is not None:
        for folder in sorted(incoming.iterdir()) if incoming.is_dir() else ():
            if folder.is_dir() and MACHINE_RE.fullmatch(folder.name):
                yield from sorted(folder.glob("rows-*.jsonl"))


def match_rows(local, incoming, plan, *, extra=None):
    """Stream valid rows, counting each case and challenger only once across mirrors."""
    paths = list(shard_paths(local, incoming))
    if extra is not None and extra.resolve() != local.resolve():
        paths.extend(shard_paths(extra, None))
    seen = set()
    for path in paths:
        try:
            with path.open(encoding="utf-8", errors="replace") as stream:
                for line in stream:
                    try:
                        row = json.loads(line)
                        if row["v"] != plan["version"] or row["challenger"] not in plan["challengers"]:
                            continue
                        if row["mix"] not in plan["mixes"] or row["map"] not in plan["maps"]:
                            continue
                        ident = (row["id"], row["challenger"])
                        if ident in seen:
                            continue
                        if not isinstance(row["machine"], str) or not re.fullmatch(
                            rf'{plan["version"]}:{re.escape(row["machine"])}:[0-9]+', row["id"]
                        ):
                            continue
                    except (ValueError, KeyError, TypeError):
                        continue
                    seen.add(ident)
                    yield row
        except FileNotFoundError:
            continue


class Coverage:
    def __init__(self, plan):
        self.plan = plan
        self.required = cells(plan)
        self.total = sum(self.required.values())
        self.cases = {}
        self.partial = {}
        self.counts = Counter()
        self.by_machine = defaultdict(Counter)
        self.matches = Counter()
        self.max_case = Counter()
        self.league = defaultdict(lambda: [0., 0])
        self.full_set = (1 << len(plan["challengers"])) - 1
        self.bits = {label: 1 << i for i, label in enumerate(plan["challengers"])}

    def add(self, row):
        case_id, machine = row["id"], row["machine"]
        cell = row["mix"], row["map"]
        old = self.cases.get(case_id, 0)
        new = old | self.bits[row["challenger"]]
        if new == old:
            return
        self.cases[case_id] = new
        self.max_case[machine] = max(self.max_case[machine], int(case_id.rsplit(":", 1)[1]))
        self.matches[machine] += 1
        if new == self.full_set:
            self.partial.pop(case_id, None)
            self.counts[cell] += 1
            self.by_machine[machine][cell] += 1
        elif old == 0:
            self.partial[case_id] = {key: row[key] for key in CASE_COLUMNS + ("latency",) if key in row}
        if row["mix"] in ("distinct", "half_reference"):
            for label, rank, *_ in row["seats"][1:]:
                if label in row["hashes"]:
                    record = self.league[label, row["hashes"][label]]
                    record[0] += rank
                    record[1] += 1

    def strongest(self, admitted):
        records = {label: self.league.get((label, digest), (0, 0))
                   for label, (_, digest) in admitted.items()}
        return sorted((label for label, (_, n) in records.items() if n),
                      key=lambda label: (records[label][0] / records[label][1], -records[label][1], label))

    def merge_shared(self, status):
        """Use the latest server census on helpers for peers whose shards live on branches."""
        if status.get("plan_version") != self.plan["version"]:
            return
        shared = status.get("cells", {})
        for cell in self.required:
            mix, family = cell
            peers = shared.get(mix, {}).get(family, {}).get("machines", {})
            for machine, n in peers.items():
                counts = self.by_machine[machine]
                if n > counts[cell]:
                    self.counts[cell] += n - counts[cell]
                    counts[cell] = n
        for machine, serial in status.get("last_case_ids", {}).items():
            self.max_case[machine] = max(self.max_case[machine], serial)

    def remaining(self):
        return sum(max(0, goal - self.counts[cell]) for cell, goal in self.required.items())

    def next_cell(self, pending, rng):
        available = [cell for cell, quota in self.required.items() if self.counts[cell] + pending[cell] < quota]
        if not available:
            return None
        return min(rng.sample(available, len(available)),
                   key=lambda cell: (self.counts[cell] + pending[cell]) / self.required[cell])


class Shards:
    def __init__(self, folder, version, machine):
        self.folder = folder
        self.prefix = f"rows-v{version}-{machine}-"
        existing = sorted(folder.glob(self.prefix + "*.jsonl"))
        self.number = int(existing[-1].stem.rsplit("-", 1)[1]) if existing else 1

    def append(self, row):
        payload = (text_json(row) + "\n").encode("ascii")
        shard = self.folder / f"{self.prefix}{self.number:05}.jsonl"
        if shard.exists():
            with shard.open("rb") as stream:
                size = stream.seek(0, 2)
                if size:
                    stream.seek(-1, 2)
                    if size + len(payload) > SHARD_BYTES or stream.read(1) != b"\n":
                        self.number += 1
                        shard = self.folder / f"{self.prefix}{self.number:05}.jsonl"
        with shard.open("ab") as stream:
            stream.write(payload)
