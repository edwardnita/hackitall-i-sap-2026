#!/usr/bin/env python3
"""Scoreboard of the bot challenge: every team bot against our bots, from the field study's rows.

    python3 tools/bot_scoreboard.py [--version N] [--output docs/reviews/bot-challenge.md]

Reads data/field/rows-v<N>-*.jsonl and data/field-in/<machine>/rows-v<N>-*.jsonl (N = the current plan's
version by default). Each row is one 20-team match: seat 0 is one of our bots (the challenger), the other
seats are team bots and fillers. A team bot is "ahead" when its seat ends with more net worth than ours.
"""
import argparse
from collections import defaultdict
from datetime import datetime
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
PREFIX = "field_"


def rows(version):
    paths = sorted((ROOT / "data/field").glob(f"rows-v{version}-*.jsonl"))
    paths += sorted((ROOT / "data/field-in").glob(f"*/rows-v{version}-*.jsonl"))
    seen = set()
    for path in paths:
        with path.open(encoding="utf-8") as f:
            for line in f:
                try:
                    row = json.loads(line)
                except ValueError:
                    continue  # a line still being written
                key = row.get("id"), row.get("challenger")  # one case = one row per challenger
                if row.get("v") != version or key in seen or not row.get("seats"):
                    continue
                seen.add(key)
                yield row


def team(label):
    label = label.removeprefix(PREFIX)
    return label if re.fullmatch(r"team_[a-z0-9_]+", label) else None


def order(label):
    return (0 if label.startswith("team_m_") else 1, label)


def build(version):
    plan = json.loads((ROOT / "sim/field/plan.json").read_text(encoding="utf-8"))
    ours = list(plan["challengers"]) if plan.get("version") == version else []
    stats = defaultdict(lambda: {"matches": 0, "rank": 0.0, "top7": 0})
    # (team, challenger) -> [team seats, seats ahead, matches, our rank sum]
    duel = defaultdict(lambda: [0, 0, 0, 0.0])
    total = 0
    for row in rows(version):
        total += 1
        mine = row["seats"][0]
        challenger, our_rank, our_worth = row["challenger"], mine[1], mine[2]
        if challenger not in ours:
            ours.append(challenger)
        seats = defaultdict(list)
        for seat in row["seats"][1:]:
            label = team(seat[0])
            if label:
                seats[label].append(seat)
        for label, mine_seats in seats.items():
            s = stats[label]
            ranks = [seat[1] for seat in mine_seats]
            s["matches"] += 1
            s["rank"] += sum(ranks) / len(ranks)
            s["top7"] += sum(r <= 7 for r in ranks) / len(ranks)
            d = duel[label, challenger]
            d[0] += len(mine_seats)
            d[1] += sum(seat[2] > our_worth for seat in mine_seats)
            d[2] += 1
            d[3] += our_rank
    return plan, ours, stats, duel, total


def pct(a, b):
    return f"{100 * a / b:.0f}%" if b else "–"


def render(version, plan, ours, stats, duel, total):
    stamp = datetime.now().astimezone().strftime("%Y-%m-%d %H:%M")
    lines = [
        "# Bot challenge: scoreboard",
        "",
        f"Field study plan {version}, {total:,} matches of 20 teams, as of {stamp}. Lower rank is better. "
        "\"Ahead of\" is the share of the bot's seats that ended with more net worth than our bot in the same match; "
        "\"ours\" is our bot's own mean rank in those matches. Teammates' bots are `team_m_*`; the others were "
        "written blind overnight and are here for reference. How to enter: docs/BOT-CHALLENGE.md.",
        "",
    ]
    if not stats:
        lines.append("No matches with team bots yet in this plan. The table fills in as the field study runs.")
        return "\n".join(lines) + "\n"
    head = ["Bot", "Matches", "Mean rank", "Top 7"]
    for c in ours:
        head += [f"Ahead of {c}", f"{c} rank"]
    lines += ["| " + " | ".join(head) + " |", "|" + " --- |" * len(head)]
    for label in sorted(stats, key=order):
        s = stats[label]
        cells = [f"**{label}**" if label.startswith("team_m_") else label, f"{s['matches']:,}",
                 f"{s['rank'] / s['matches']:.2f}", pct(s["top7"], s["matches"])]
        for c in ours:
            seats, ahead, n, rank = duel.get((label, c), (0, 0, 0, 0.0))
            cells += [pct(ahead, seats), f"{rank / n:.2f}" if n else "–"]
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines) + "\n"


def main():
    plan = json.loads((ROOT / "sim/field/plan.json").read_text(encoding="utf-8"))
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--version", type=int, default=plan["version"])
    ap.add_argument("--output", default="docs/reviews/bot-challenge.md")
    args = ap.parse_args()
    text = render(args.version, *build(args.version))
    if args.output == "-":
        sys.stdout.write(text)
    else:
        out = ROOT / args.output
        tmp = out.with_suffix(".tmp")
        tmp.write_text(text, encoding="utf-8")
        tmp.replace(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
