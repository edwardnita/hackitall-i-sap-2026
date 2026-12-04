"""What the atlas has covered: field types, known/varied, pressure cells planned and met, switch
ranges, auction caps, map families. One table for the report, one line for status.json."""
from collections import Counter
import json
from pathlib import Path

from .cases import FIELD_TYPES
from .genome import SWITCHES, initial_ranges, range_index

MIN_PER_RANGE = 10
LEVEL = ("low", "medium", "high", "extreme")


def met_cell(p):
    """Measured pressure -> (auction, drills, outposts) levels 0..3, from a full-match row's `p`."""
    if not p or len(p) < 8:
        return None
    lot, free, rivals, low = p[0], p[3], p[4], p[5]
    a = 0 if lot < 1000 else 1 if lot < 10000 else 2 if lot < 30000 else 3
    d = 0 if free > .6 else 1 if free > .3 else 2 if free > .1 else 3
    if rivals == 0 or low == 0:
        o = 0
    else:
        o = 0 if low > .6 else 1 if low > .4 else 2 if low > .25 else 3
    return a, d, o


def load_plans(folders):
    """Genomes and the latest ranges from the plan files of every folder."""
    genomes, ranges = {}, None
    from .genome import genome_id
    for folder in folders:
        latest = None
        for path in sorted((Path(folder) / "plan").glob("gen-*.json")):
            try:
                plan = json.loads(path.read_text(encoding="utf-8"))
            except (OSError, ValueError):
                continue
            for genes in plan.get("population", []):
                genomes[genome_id(genes)] = genes
            latest = plan.get("ranges") or latest
        for path in sorted((Path(folder) / "plan").glob("lab-*.json")):
            try:
                genes = json.loads(path.read_text(encoding="utf-8")).get("base")
            except (OSError, ValueError):
                continue
            if genes:
                genomes[genome_id(genes)] = genes
        try:
            final = json.loads((Path(folder) / "plan" / "final.json").read_text(encoding="utf-8"))
        except (OSError, ValueError):
            final = {}
        for strategy in final.get("strategies", []):
            if strategy.get("genes"):
                genomes[genome_id(strategy["genes"])] = strategy["genes"]
        if latest and (ranges is None or sum(map(len, latest.values())) > sum(map(len, ranges.values()))):
            ranges = latest
    return genomes, ranges or initial_ranges()


def table(rows, genomes, ranges):
    """[(dimension, covered, total, note)]"""
    games = [r for r in rows if r["k"] in ("race", "final", "invade")]
    labs = [r for r in rows if r["k"] == "lab"]
    out = []
    by_field = Counter(r["f"] for r in games)
    types = [t for t, _ in FIELD_TYPES]
    out.append(("field types", sum(by_field[t] >= MIN_PER_RANGE for t in types), len(types),
                ", ".join(f"{t} {by_field[t]}" for t in types)))
    known = sum(r["kn"] for r in games)
    out.append(("known settings share", known, len(games), f"{known / max(1, len(games)):.0%} known, aim 75%"))
    planned = {r["cl"] for r in games if "cl" in r}
    out.append(("pressure cells planned", len(planned), 64, "auction x drills x outposts, 4 levels each"))
    met = Counter(met_cell(r.get("p")) for r in games)
    met.pop(None, None)
    out.append(("pressure cells met", len(met), 64, "measured in the match, not set"))
    for ch, name in enumerate(("auction", "drills", "outposts")):
        levels = Counter(c[ch] for c in met.elements())
        out.append((f"{name} pressure met", sum(levels[i] > 0 for i in range(4)), 4,
                    ", ".join(f"{LEVEL[i]} {levels[i]}" for i in range(4))))
    cells, hit = 0, 0
    played = Counter(r["s"] for r in games)
    for name, (block, kind, options, step, _) in SWITCHES.items():
        counts = Counter()
        for sid, n in played.items():
            genes = genomes.get(sid)
            if genes is None:
                continue
            key = range_index(ranges, name, genes[name]) if kind == "num" else options.index(genes[name]) \
                if genes[name] in options else None
            counts[key] += n
        total = len(ranges[name]) if kind == "num" else len(options)
        cells += total
        hit += sum(counts[i] >= MIN_PER_RANGE for i in range(total))
    out.append(("switch options and ranges", hit, cells, f">= {MIN_PER_RANGE} matches each"))
    for which in ("cap1", "cap2"):
        grid = {r["lab"][1] for r in labs if r.get("lab", [None])[0] == which and r["lab"][1] % 1000 == 0}
        fine = {r["lab"][1] for r in labs if r.get("lab", [None])[0] == which and r["lab"][1] % 1000}
        out.append((f"auction-only {which} steps", len(grid), 101, f"0..100,000 by 1,000; {len(fine)} finer steps"))
    fams = Counter(r.get("fa") for r in games)
    fams.pop(None, None)
    out.append(("map families", len(fams), 12, ""))
    out.append(("robustness slice", sum(1 for r in games if r.get("rb")), len(games), "8/12 teams, other lengths"))
    return out


def line(tab, matches):
    parts = [f"{matches} matches"]
    short = {"field types": "fields", "pressure cells planned": "cells", "pressure cells met": "met",
             "switch options and ranges": "ranges", "auction-only cap1 steps": "cap1",
             "auction-only cap2 steps": "cap2", "map families": "families"}
    for name, got, total, note in tab:
        if name in short:
            parts.append(f"{short[name]} {got}/{total}")
        if name == "known settings share":
            parts.append(f"known {got / max(1, total):.0%}")
    return ", ".join(parts)


def coverage_line(folder, rows):
    genomes, ranges = load_plans([folder])
    return line(table(rows, genomes, ranges), sum(1 for r in rows if r["k"] in ("race", "final", "invade")))
