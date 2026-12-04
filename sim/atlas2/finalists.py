"""Choose the finalists of the second atlas once, from the race rows of every machine.

    python3 -m sim.atlas2.finalists            # writes sim/atlas2/finalists.json and docs/reviews/atlas2-finalists.md
    python3 -m sim.atlas2.finalists --dry      # prints only

Why: each machine searched alone. Left alone, each would send its own favourites to the final stage, picked by
a plain mean over as few as four matches, and the pooled report could not compare them on the same footing.
Here every genome is scored against the v2 house policy on the same cases, pooled over all machines, and a
genome counts only if it met new cases after the generation it was born in (48 paired cases or more). It is
ranked by its lower bound (mean minus two standard errors), not by its mean.

The list every machine then plays, on its own final cases:
  consensus         per switch, the middle value (numbers) or the most common option of the best 24 genomes
  consensus, no cap the same with both outpost caps at 100,000: does the cap cost outposts against copies?
  proven            the best genomes by lower bound, at most four from one machine's search
  variants          the consensus with one undecided switch turned the other way
While sim/atlas2/finalists.json exists, a machine ends its race and starts the final stage (search.py).
"""
import argparse
from collections import Counter
from datetime import datetime, timezone
import json
import math
from pathlib import Path
import sys

from .genome import SWITCHES, clean, genome_id, v2_genes
from .search import FINALISTS, ROOT, centred, lower_bound, read_rows, rounded, write_json

MIN_CASES = 48
PROVEN = 7
PER_MACHINE = 4
CONSENSUS_FROM = 24
UNDECIDED = ("ladder", "duration_goal", "bid_timing")  # options the best genomes split on


def pooled(folders):
    """genome id -> (paired differences to v2, machine it came from), and genome id -> genes."""
    diffs, origin, genes = {}, {}, {}
    races = 0
    for folder in folders:
        rows = [r for r in read_rows(Path(folder) / "rows") if r.get("k") == "race" and "r" in r and "o" in r]
        races += len(rows)
        for s, values in centred(rows).items():
            diffs.setdefault(s, []).extend(values)
            origin.setdefault(s, Path(folder).name)
        for path in sorted((Path(folder) / "plan").glob("gen-*.json")):
            try:
                plan = json.loads(path.read_text(encoding="utf-8"))
            except (OSError, ValueError):
                continue
            for g in plan.get("population", []):
                if isinstance(g, dict):
                    genes[genome_id(g)] = clean(g)
    return diffs, origin, genes, races


def consensus(group):
    out = {}
    for name, spec in SWITCHES.items():
        values = [g[name] for g in group]
        if spec[1] == "cat":
            count = Counter(values)
            top = max(count.values())
            tied = [v for v in spec[2] if count.get(v) == top]
            out[name] = spec[4] if spec[4] in tied else tied[0]
        else:
            out[name] = rounded(name, sorted(values)[len(values) // 2])
    return clean(out)


def second_choice(group, name):
    count = Counter(g[name] for g in group)
    return [v for v, _ in count.most_common()]


def choose(folders):
    diffs, origin, genes, races = pooled(folders)
    v2 = genome_id(v2_genes())
    tested = sorted(((lower_bound(v), s) for s, v in diffs.items()
                     if len(v) >= MIN_CASES and s in genes and s != v2), reverse=True)
    if len(tested) < PROVEN:
        raise SystemExit(f"only {len(tested)} genomes with {MIN_CASES} paired cases: too early to choose finalists")

    def evidence(s):
        v = diffs[s]
        return dict(cases=len(v), mean=round(sum(v) / len(v), 4), lower_bound=round(lower_bound(v), 4),
                    machine=origin[s][-4:])
    group = [genes[s] for _, s in tested[:CONSENSUS_FROM]]
    middle = consensus(group)
    entries = [dict(name="consensus", genes=middle),
               dict(name="consensus, no cap", genes=clean(middle | {"cap1": 100000, "cap2": 100000}))]
    per = Counter()
    proven = 0
    for _, s in tested:
        if proven >= PROVEN:
            break
        if per[origin[s]] >= PER_MACHINE or any(e["genes"] == genes[s] for e in entries):
            continue
        per[origin[s]] += 1
        proven += 1
        entries.append(dict(name=f"proven {proven}", genes=genes[s], evidence=evidence(s)))
    for name in UNDECIDED:
        # Turned back to the v2 value when the consensus left it; otherwise to the runner-up among the best.
        other = SWITCHES[name][4]
        if other == middle[name]:
            other = next((v for v in second_choice(group, name) if v != middle[name]),
                         next(v for v in SWITCHES[name][2] if v != middle[name]))
        variant = clean(middle | {name: other})
        if all(e["genes"] != variant for e in entries):
            entries.append(dict(name=f"consensus, {name} {other}", genes=variant))
    # The invasion table takes the first four: both consensus genomes and the two best proven ones.
    for e in entries:
        e["id"] = genome_id(e["genes"])
    return dict(format=1, made=datetime.now(timezone.utc).isoformat(timespec="seconds"),
                source=dict(folders=len(folders), race_rows=races, genomes=len(diffs), tested=len(tested),
                            min_cases=MIN_CASES, consensus_from=len(group)),
                genomes=entries)


def changes(genes):
    v2 = v2_genes()
    return ", ".join(f"{k} {v}" for k, v in genes.items() if v != v2[k]) or "none"


def page(doc):
    src = doc["source"]
    lines = ["# Second atlas: finalists", "",
             f"Chosen at {doc['made']} from {src['race_rows']:,} race matches of {src['folders']} machines: "
             f"{src['genomes']:,} genomes tried, {src['tested']} of them met again on new cases "
             f"({src['min_cases']} paired cases or more). Ranked by lower bound against the v2 house policy "
             f"(score = net worth over the best rival, capped at 2, minus 1 without an outpost). "
             f"Every machine plays this same list in its final stage.", "",
             "finalist | id | paired cases | mean | lower bound | found on", "---|---|---|---|---|---"]
    for e in doc["genomes"]:
        ev = e.get("evidence")
        lines.append(f"{e['name']} | `{e['id']}` | " + (f"{ev['cases']} | {ev['mean']:+.3f} | {ev['lower_bound']:+.3f} | …{ev['machine']}"
                                                         if ev else "new | - | - | built from the best " + str(src["consensus_from"])))
    lines += ["", "Changes from the v2 house policy:", ""]
    lines += [f"- {e['name']} (`{e['id']}`): {changes(e['genes'])}" for e in doc["genomes"]]
    return "\n".join(lines) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dry", action="store_true")
    opts = ap.parse_args(argv)
    folders = [ROOT / "data/atlas2"] + sorted(p for p in (ROOT / "data/atlas2-in").glob("*") if p.is_dir())
    doc = choose([f for f in folders if (f / "rows").is_dir()])
    text = page(doc)
    print(text)
    if not opts.dry:
        (ROOT / "docs/reviews/atlas2-finalists.md").write_text(text, encoding="utf-8")
        write_json(FINALISTS, doc)
        print(f"written: {FINALISTS.relative_to(ROOT)}", file=sys.stderr)


if __name__ == "__main__":
    main()
