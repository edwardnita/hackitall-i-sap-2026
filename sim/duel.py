"""Replay the round-one Astra–Opus head-to-head on fresh Sunday maps."""

import argparse
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
import random

from .gauntlet import EXPERIMENTS, field_for
from .mapgen import FAMILIES
from .tournament import ROOT, game_map, play

ASTRA = "ours_v2"
OPUS = "ours_opus1"


def schedule():
    mixed = json.loads((EXPERIMENTS / "baseline_field.json").read_text())
    map_seeds = list(range(100, 220))
    random.Random(9417).shuffle(map_seeds)
    for profile_index, profile in enumerate(sorted(FAMILIES)):
        for pair in range(5):
            settings_index = (profile_index + pair) % 6
            settings = dict(
                auctionStrategy="SEQUENTIAL",
                auctionRoundDurationSeconds=3 + settings_index % 3,
                auctionMaxStoresPerTeam=2,
                startingBalance=100_000,
                playingTicks=500,
                maxContractDurationFraction=0.1,
            )
            announced = settings_index < 3
            for astra_first in (True, False):
                index = profile_index * 10 + pair * 2 + int(astra_first)
                seed = 941_710_000 + index
                first, last = (ASTRA, OPUS) if astra_first else (OPUS, ASTRA)
                # Swap the anonymous team names independently of tick order.
                left, right = (ASTRA, OPUS) if (profile_index + pair + int(astra_first)) % 2 else (OPUS, ASTRA)
                cell = dict(teams=20, seed=seed, field="mixed")
                field = field_for(cell, left, (), (), mixed)
                field[-1] = (field[-1][0], right, {})
                filename = f"sunday-{profile}-t20-s{map_seeds[index]}.json"
                yield seed, filename, settings, announced, field, first, last


def match(task):
    seed, filename, settings, announced, field, first, last = task
    if len(field) != 20 or len(game_map(filename)[0]["stores"]) != 38:
        raise ValueError(f"Unexpected match shape for {filename}")
    rows = play(field, filename, settings, seed, f"first:{first},last:{last}", announced=announced)
    pinned = {row["policy"]: row for row in rows if row["pinned"]}
    if pinned.keys() != {first, last}:
        raise ValueError(f"Unexpected tick order pins for {filename}")
    return dict(seed=seed, map=filename, settings=settings, announced=announced,
                first=first, last=last, astra=pinned[ASTRA], opus=pinned[OPUS])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=8)
    parser.add_argument("--output", type=Path, default=ROOT / "logs/duel-round1/head-to-head.jsonl")
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    partial = args.output.with_suffix(".partial")
    with ProcessPoolExecutor(args.workers) as pool, partial.open("w") as out:
        for row in pool.map(match, schedule()):
            out.write(json.dumps(row, separators=(",", ":")) + "\n")
    partial.replace(args.output)


if __name__ == "__main__":
    main()
