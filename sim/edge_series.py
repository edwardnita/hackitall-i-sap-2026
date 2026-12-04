"""Matched three-round finals on fresh maps, keeping each rival house's policy fixed."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path

from .edge_hunt import FIELDS, check_mechanics, selected
from .gauntlet import EXPERIMENTS, arguments
from .run_match import competition_standings
from .tournament import play


def mode_after_two(matches):
    if len(matches) != 2:
        return "normal"
    standings = competition_standings(matches)
    own = next(r for r in standings if r["teamName"] == "House 01")
    if own["classificationStatus"]:
        return "already_dnq"
    clean_others = [r for r in standings if r is not own and not r["classificationStatus"]]
    if len(clean_others) < 7:
        return "protect"
    # Seventh other clean house is the boundary for our pitch place.
    gap = own["overallScore"] - clean_others[6]["overallScore"]
    cushion = max(500_000, own["overallScore"] / 4)
    if gap > cushion:
        return "protect"
    return "catch_up" if gap < 0 else "normal"


def series(task):
    field, schedule, name, number, label = task
    matches = []
    details = []
    for filename, cfg, seed, announced in schedule:
        mode = mode_after_two(matches) if name == "edge_class_position" else "normal"
        houses = [(seat, name, {"series_mode": mode}) if seat == 1 and name == "edge_class_position"
                  else (seat, name, {}) if seat == 1 else (seat, rival, params) for seat, rival, params in field]
        rows = play(houses, filename, cfg, seed, "seeded", announced=announced)
        own = next(r for r in rows if r["team"] == "House 01")
        details.append(dict(map=filename, seed=seed, worth=own["net_worth"], stores=own["outposts_won"],
                            mode=mode, spend=own["auction_spend"]))
        matches.append({"standings": [dict(teamName=r["team"], teamId=r["team_id"], finalScore=r["net_worth"],
                           classificationStatus=None if r["outposts_won"] else "DNQ") for r in rows]})
    standings = competition_standings(matches)
    rank, own = next((i, r) for i, r in enumerate(standings, 1) if r["teamName"] == "House 01")
    return dict(series=number, field=label, policy=name, rounds=details, rank=rank,
                overall=own["overallScore"], classification=own["classificationStatus"])


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--policies", nargs="+", required=True)
    p.add_argument("--per-field", type=int, default=24)
    p.add_argument("--output", type=Path, required=True)
    opts = p.parse_args()
    check_mechanics()
    spec = json.loads((EXPERIMENTS / "gauntlet_holdout.json").read_text())
    templates = list(selected(spec, 1))
    families = sorted({c["family"] for c in templates})
    tasks = []
    for field_idx, label in enumerate(FIELDS):
        for i in range(opts.per_field):
            number = 3*i + field_idx
            template = next(c for c in templates if c["field"] == label and c["family"] == families[i % len(families)])
            base_field, _, settings, _, _ = arguments(spec, template | {"seed": 713_000 + number}, "ours_v2")
            schedule = []
            for rnd in range(3):
                map_seed = 914_000 + 3*number + rnd
                family = families[(i + 4*rnd + field_idx) % len(families)]
                cfg = settings | {"auctionRoundDurationSeconds": 3 + (number + rnd) % 3}
                schedule.append((f"sunday-{family}-t20-s{map_seed}.json", cfg, 817_000 + 3*number + rnd,
                                 (number + rnd) % 2 == 0))
            tasks.extend((base_field, schedule, name, number, label) for name in opts.policies)
    opts.output.parent.mkdir(parents=True, exist_ok=True)
    with opts.output.open("x", buffering=1) as output, ProcessPoolExecutor(8) as pool:
        for r in pool.map(series, tasks):
            print(json.dumps(r, separators=(",", ":")), file=output)


if __name__ == "__main__":
    main()
