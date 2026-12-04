"""Matched three-round finals on fresh maps, keeping each rival house's policy fixed."""
import argparse
import json
from pathlib import Path

from .edge_hunt import FIELDS, VISIBILITY, check_mechanics, selected, write_results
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
    field, schedule, name, number, label, visibility, rival_policy, rival_copies = task
    matches = []
    details = []
    for filename, cfg, seed, announced in schedule:
        mode = mode_after_two(matches) if name == "edge_class_position" else "normal"
        options = {"series_mode": mode} if name == "edge_class_position" else {}
        if name == "edge_local_receipts":
            options = {"require_public_quotes": True}
        houses = [(seat, name, options) if seat == 1 else (seat, rival, params)
                  for seat, rival, params in field]
        rows = play(houses, filename, cfg, seed, "seeded", announced=announced)
        own = next(r for r in rows if r["team"] == "House 01")
        details.append(dict(map=filename, seed=seed, worth=own["net_worth"], stores=own["outposts_won"],
                            mode=mode, spend=own["auction_spend"]))
        matches.append({"standings": [dict(teamName=r["team"], teamId=r["team_id"], finalScore=r["net_worth"],
                           classificationStatus=None if r["outposts_won"] else "DNQ") for r in rows]})
    standings = competition_standings(matches)
    rank, own = next((i, r) for i, r in enumerate(standings, 1) if r["teamName"] == "House 01")
    return dict(series=number, field=label, policy=name, rounds=details, rank=rank, visibility=visibility,
                rival_policy=rival_policy, rival_copies=rival_copies,
                overall=own["overallScore"], classification=own["classificationStatus"])


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--policies", nargs="+", required=True)
    p.add_argument("--per-field", type=int, default=24)
    p.add_argument("--visibility", choices=VISIBILITY, default="kit")
    p.add_argument("--rival-policy", help="replace a fixed set of rival seats in every paired final")
    p.add_argument("--rival-copies", type=int, default=0, help="number of consecutive seats after House 01 to replace")
    p.add_argument("--output", type=Path, required=True)
    opts = p.parse_args()
    if not 0 <= opts.rival_copies <= 19 or bool(opts.rival_policy) != bool(opts.rival_copies):
        p.error("--rival-policy requires a matching --rival-copies count from 1 to 19")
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
            if opts.rival_copies:
                base_field = [(seat, opts.rival_policy, {}) if 2 <= seat <= 1 + opts.rival_copies
                              else (seat, rival, params) for seat, rival, params in base_field]
            schedule = []
            for rnd in range(3):
                map_seed = 914_000 + 3*number + rnd
                family = families[(i + 4*rnd + field_idx) % len(families)]
                cfg = settings | {"auctionRoundDurationSeconds": 3 + (number + rnd) % 3} | VISIBILITY[opts.visibility]
                schedule.append((f"sunday-{family}-t20-s{map_seed}.json", cfg, 817_000 + 3*number + rnd,
                                 (number + rnd) % 2 == 0))
            tasks.extend((base_field, schedule, name, number, label, opts.visibility,
                          opts.rival_policy, opts.rival_copies) for name in opts.policies)
    write_results(opts.output, series, tasks)


if __name__ == "__main__":
    main()
