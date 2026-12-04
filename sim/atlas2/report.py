"""Pool every folder's rows, choose the champion, write the tables and champion.json.

Choice (brief section 4): no DNQ; then the field type where the strategy does worst, measured as
regret (best score on the same case minus ours), smallest first; then the mean capped ratio.
Varied cases are a guard: a candidate that collapses there (vs the v2 house policy) is skipped.
"""
from collections import Counter, defaultdict
import json
import math
import time
from pathlib import Path

from .cases import FIELD_TYPES
from .coverage import LEVEL, load_plans, met_cell, table as coverage_table
from .genome import SWITCHES, clean, genome_id, v2_genes
from .search import read_json, read_rows, score, write_json

V2 = genome_id(v2_genes())
TYPES = [t for t, _ in FIELD_TYPES]


def pool(folders):
    rows, seen, per_machine = [], set(), Counter()
    for folder in folders:
        for row in read_rows(Path(folder) / "rows"):
            key = (row["u"], row.get("m"))
            if key in seen:
                continue
            seen.add(key)
            rows.append(row)
            if row["k"] in ("race", "final", "invade"):
                per_machine[row.get("m", "?")] += 1
    return rows, per_machine


def stats(rows):
    if not rows:
        return None
    ratios = sorted(r["r"] for r in rows)
    n = len(rows)
    return dict(n=n, dnq=sum(r["o"] == 0 for r in rows), rank=sum(r["rk"] for r in rows) / n,
                top3=sum(r["rk"] <= 3 for r in rows) / n, top7=sum(r["rk"] <= 7 for r in rows) / n,
                ratio=sum(ratios) / n, p10=ratios[max(0, math.ceil(.1 * n) - 1)])


def label(sid, genomes):
    if sid.startswith("f:"):
        return sid[2:]
    genes = genomes.get(sid)
    if genes is None:
        return sid
    base = v2_genes()
    diff = [f"{k}={genes[k]}" for k in SWITCHES if genes[k] != base[k]]
    return sid + (" (v2)" if not diff else "")


def diff_text(genes):
    base = v2_genes()
    return ", ".join(f"{k}={genes[k]}" for k in SWITCHES if genes[k] != base[k]) or "the v2 house policy"


def regrets(rows, candidates):
    """Per strategy: {field type: [regret per case]} with the best of the candidates as reference."""
    by_case = defaultdict(dict)
    for r in rows:
        if r["s"] in candidates:
            by_case[r["c"]][r["s"]] = r
    out = defaultdict(lambda: defaultdict(list))
    for case, got in by_case.items():
        if len(got) < 2:
            continue
        best = max(score(r) for r in got.values())
        for s, r in got.items():
            out[s][r["f"]].append(best - score(r))
    return out


def choose(rows, genomes):
    """Returns (champion id, candidates sorted, notes)."""
    games = [r for r in rows if r["k"] == "final" and not r.get("rb")]
    source = "final stage"
    if len({r["s"] for r in games}) < 2:
        games = [r for r in rows if r["k"] == "race" and not r.get("rb")]
        source = "race (no final stage yet)"
    count = Counter(r["s"] for r in games)
    if not count:
        return None, [], dict(source="no matches")
    top = max(count.values())
    candidates = {s for s, n in count.items() if n >= .5 * top and (s.startswith("f:") or s in genomes)}
    known = [r for r in games if r["kn"] and r["s"] in candidates]
    if not candidates:
        return None, [], dict(source=source + ", no candidate with enough matches")
    dnq = Counter(r["s"] for r in known if r["o"] == 0)
    played = Counter(r["s"] for r in known)

    def dnq_rate(s):
        return round(dnq.get(s, 0) / max(1, played.get(s, 0)), 3)
    least = min((dnq_rate(s) for s in candidates), default=0)
    eligible = {s for s in candidates if dnq_rate(s) == least}
    reg = regrets(known, candidates)
    ratio = {s: stats([r for r in known if r["s"] == s]) for s in candidates}
    ranked = []
    for s in eligible:
        per_type = {t: sum(v) / len(v) for t, v in reg[s].items() if len(v) >= 2}
        worst = max(per_type.values()) if per_type else 9.
        worst_type = max(per_type, key=per_type.get) if per_type else "-"
        ranked.append((worst, -(ratio[s]["ratio"] if ratio[s] else 0), s, worst_type))
    ranked.sort()
    varied = [r for r in games if not r["kn"]]
    guard = stats([r for r in varied if r["s"] == V2])
    notes = dict(source=source, candidates=len(candidates), least_dnq=least, skipped=[])
    champion = None
    for worst, neg, s, worst_type in ranked:
        mine = stats([r for r in varied if r["s"] == s])
        if guard and mine and mine["n"] >= 4 and (mine["ratio"] < guard["ratio"] - .05 or
                                                   mine["dnq"] / mine["n"] > guard["dnq"] / guard["n"] + .02):
            notes["skipped"].append(s)
            continue
        champion = s
        break
    if champion is None and ranked:
        champion = ranked[0][2]
    return champion, ranked, notes


# ------------------------------------------------------------------------- value table --
FEATURES = ["1", "no outpost", "outposts", "site customers /1000", "shelf /1000", "cash left /1000"]


def features(r):
    return [1., float(r["o"] == 0), float(r["o"]), r["cu"] / 1000, r["sh"] / 1000, r["cash"] / 1000]


def solve(xs, ys, ridge=1e-6):
    k = len(xs[0])
    a = [[sum(x[i] * x[j] for x in xs) + (ridge if i == j else 0) for j in range(k)] for i in range(k)]
    b = [sum(x[i] * y for x, y in zip(xs, ys)) for i in range(k)]
    for col in range(k):
        piv = max(range(col, k), key=lambda i: abs(a[i][col]))
        a[col], a[piv], b[col], b[piv] = a[piv], a[col], b[piv], b[col]
        if abs(a[col][col]) < 1e-12:
            continue
        for i in range(k):
            if i != col:
                f = a[i][col] / a[col][col]
                a[i] = [x - f * y for x, y in zip(a[i], a[col])]
                b[i] -= f * b[col]
    return [b[i] / a[i][i] if abs(a[i][i]) > 1e-12 else 0. for i in range(k)]


def r2(coef, xs, ys):
    if len(ys) < 2:
        return None
    mean = sum(ys) / len(ys)
    tot = sum((y - mean) ** 2 for y in ys) or 1.
    res = sum((y - sum(c * x for c, x in zip(coef, row))) ** 2 for row, y in zip(xs, ys))
    return 1 - res / tot


def value_table(rows):
    """Net worth (thousands) from what the auction left us; fitted on 80% of cases, checked on the rest."""
    games = [r for r in rows if r["k"] in ("race", "final") and not r.get("rb") and "nw" in r and r["kn"]]
    train = [r for r in games if int(r["c"][1:], 16) % 5]
    test = [r for r in games if not int(r["c"][1:], 16) % 5]
    if len(train) < 10:
        return None
    xs, ys = [features(r) for r in train], [r["nw"] / 1000 for r in train]
    coef = solve(xs, ys)
    return dict(coef=coef, n_train=len(train), n_test=len(test), r2_train=r2(coef, xs, ys),
                r2_test=r2(coef, [features(r) for r in test], [r["nw"] / 1000 for r in test]))


def predict(vt, r):
    return sum(c * x for c, x in zip(vt["coef"], features(r))) * 1000


def bid_rule(rows, vt):
    """Best cap per auction-pressure level from the auction-only sweeps, and what the rule loses
    against the best cap in hindsight on each case."""
    if vt is None:
        return None
    groups = defaultdict(dict)
    for r in rows:
        if r["k"] == "lab" and r.get("lab"):
            groups[(r["c"], r["lab"][0])][r["lab"][1]] = r
    out = {}
    for which in ("cap1", "cap2"):
        cases = []
        for (c, w), caps in groups.items():
            if w != which or 100000 not in caps:
                continue
            values = {cap: predict(vt, r) for cap, r in caps.items()}
            lot = (caps[100000].get("p") or [0])[0]
            level = 0 if lot < 1000 else 1 if lot < 10000 else 2 if lot < 30000 else 3
            cases.append(dict(values=values, level=level, best=max(values.values()), lot=caps[100000].get("ls"),
                              hindsight=max(values, key=lambda k: (values[k], -k))))
        if not cases:
            continue
        grid = sorted(set.intersection(*[set(c["values"]) for c in cases]))
        if not grid:
            continue

        def best_constant(subset):
            def loss(cap):
                return sum(c["best"] - c["values"][cap] for c in subset) / len(subset)
            cap = min(grid, key=lambda k: (loss(k), k))
            return cap, loss(cap)

        constant, constant_loss = best_constant(cases)
        uncapped_loss = sum(c["best"] - c["values"][100000] for c in cases) / len(cases)
        levels = {}
        total = 0.
        for lv in range(4):
            subset = [c for c in cases if c["level"] == lv]
            if not subset:
                continue
            cap, loss = best_constant(subset)
            levels[LEVEL[lv]] = dict(cap=cap, n=len(subset), loss=round(loss),
                                     hindsight=sorted(c["hindsight"] for c in subset)[len(subset) // 2])
            total += loss * len(subset)
        by_lot = {}
        for lot in sorted({c["lot"] for c in cases if c["lot"]}):
            subset = [c for c in cases if c["lot"] == lot]
            cap, loss = best_constant(subset)
            by_lot[f"{lot} s"] = dict(cap=cap, n=len(subset), loss=round(loss),
                                      hindsight=sorted(c["hindsight"] for c in subset)[len(subset) // 2])
        out[which] = dict(by_lot=by_lot, cases=len(cases), constant=constant, constant_loss=round(constant_loss),
                          uncapped_loss=round(uncapped_loss), by_level=levels,
                          level_rule_loss=round(total / len(cases)))
    return out


# --------------------------------------------------------------------------- if-rules --
def if_rules(rows, champion, genomes):
    """Map-dependent overrides: in a supply-ratio band, use another genome when it beats the
    champion there by more than two standard errors on paired cases."""
    if champion is None or champion not in genomes:
        return []
    games = [r for r in rows if r["k"] == "final" and not r.get("rb") and "sr" in r]
    values = sorted(r["sr"] for r in games if r["s"] == champion)
    if len(values) < 40:
        return []
    cuts = [0.] + [values[len(values) * i // 4] for i in (1, 2, 3)] + [1e9]
    rules = []
    base = genomes[champion]
    for lo, hi in zip(cuts, cuts[1:]):
        band = [r for r in games if lo <= r["sr"] < hi]
        mine = {r["c"]: score(r) for r in band if r["s"] == champion}
        best = None
        for s in {r["s"] for r in band if r["s"] in genomes and r["s"] != champion}:
            theirs = {r["c"]: score(r) for r in band if r["s"] == s}
            diffs = [theirs[c] - mine[c] for c in theirs if c in mine]
            if len(diffs) < 20:
                continue
            m = sum(diffs) / len(diffs)
            sd = math.sqrt(sum((x - m) ** 2 for x in diffs) / (len(diffs) - 1))
            if m - 2 * sd / math.sqrt(len(diffs)) > 0 and (best is None or m > best[0]):
                best = (m, s, len(diffs))
        if best:
            other = genomes[best[1]]
            change = {k: other[k] for k in SWITCHES if other[k] != base[k]}
            rules.append(dict(when=["supply_ratio", round(lo, 4), round(hi, 4)], set=change,
                              gain=round(best[0], 4), cases=best[2], source=best[1]))
    return rules


# ------------------------------------------------------------------------------ tables --
def fmt_stats(st):
    return (f'{st["n"]} | {st["dnq"]} | {st["rank"]:.2f} | {st["top3"]:.0%} | {st["top7"]:.0%} | '
            f'{st["ratio"]:.3f} | {st["p10"]:.3f}')


def top_table(rows, genomes, title, keep=6):
    lines = [f"### {title}", "", "strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10",
             "---|---|---|---|---|---|---|---"]
    by = defaultdict(list)
    for r in rows:
        by[r["s"]].append(r)
    most = max((len(v) for v in by.values()), default=0)
    ranked = sorted((s for s, v in by.items() if len(v) >= .5 * most),
                    key=lambda s: (-stats(by[s])["ratio"], s))
    for s in ranked[:keep]:
        lines.append(f"{label(s, genomes)} | {fmt_stats(stats(by[s]))}")
    if not ranked:
        lines.append("(no matches yet) | | | | | | |")
    return lines + [""]


def pressure_map(rows, sid, title):
    mine = [r for r in rows if r["s"] == sid and r["k"] in ("final", "race") and not r.get("rb")]
    cells = defaultdict(list)
    for r in mine:
        cell = met_cell(r.get("p"))
        if cell:
            cells[cell].append(r["r"])
    lines = [f"### {title}", "",
             "Mean capped ratio (matches) by the pressure met: rows auction / drills, columns outposts in our zones.", "",
             "auction / drills | " + " | ".join(f"outposts {x}" for x in LEVEL), "---|---|---|---|---"]
    for a in range(4):
        for d in range(4):
            parts = []
            for o in range(4):
                v = cells.get((a, d, o))
                parts.append(f"{sum(v) / len(v):.2f} ({len(v)})" if v else "-")
            if any(p != "-" for p in parts):
                lines.append(f"{LEVEL[a]} / {LEVEL[d]} | " + " | ".join(parts))
    return lines + [""]


def report(folders, out, champion_path):
    rows, per_machine = pool(folders)
    genomes, ranges = load_plans(folders)
    champion, ranked, notes = choose(rows, genomes)
    vt = value_table(rows)
    rule = bid_rule(rows, vt)
    rules = if_rules(rows, champion, genomes)
    games = [r for r in rows if r["k"] in ("race", "final", "invade")]
    final = [r for r in games if r["k"] == "final" and not r.get("rb")] or [r for r in games if r["k"] == "race"]
    lines = ["# Second atlas: tables", "",
             f"Written by `python -m sim.atlas2 report` at {time.strftime('%Y-%m-%d %H:%M')}, from "
             f"{len(games)} matches and {sum(r['k'] == 'lab' for r in rows)} auction-only runs, {sum(r['k'] == 'err' for r in rows)} crashed units in {len(folders)} folder(s).", ""]
    lines += ["## Champion", ""]
    if champion:
        what = diff_text(genomes[champion]) if champion in genomes else f"the fixed policy {champion[2:]}"
        worst = next((w for w in ranked if w[2] == champion), None)
        lines += [f"`{champion}`: {what}.", "",
                  f"Chosen on the {notes['source']} from {notes['candidates']} candidates: fewest DNQ on known cases "
                  f"({notes['least_dnq']}), then the smallest regret on its worst field type"
                  + (f" ({worst[3]}, {worst[0]:.3f})" if worst else "") + ", then the mean ratio. "
                  f"Skipped by the varied-cases guard: {', '.join(notes['skipped']) or 'none'}.", ""]
        if rules:
            lines += ["If-rules (map read before the first lot):", ""]
            lines += [f"- if supply ratio in [{r['when'][1]}, {r['when'][2]}): {r['set']} (gain {r['gain']} ratio, "
                      f"{r['cases']} cases)" for r in rules] + [""]
        lines += ["Ranking by worst-field regret (top 8):", "", "strategy | worst field | regret there | ratio mean (known)",
                  "---|---|---|---"]
        lines += [f"{label(s, genomes)} | {wt} | {w:.3f} | {-neg:.3f}" for w, neg, s, wt in ranked[:8]] + [""]
        named = [s for _, _, s, _ in ranked[:8] if s in genomes]
        if named:
            lines += ["Genomes above, as changes from the v2 house policy:", ""]
            lines += [f"- `{s}`: {diff_text(genomes[s])}" for s in named] + [""]
    else:
        lines += ["No champion yet: no matches.", ""]
    lines += ["## Top strategies per field type", ""]
    for t in TYPES:
        lines += top_table([r for r in final if r["f"] == t and r["kn"]], genomes, f"{t} (known settings)")
    lines += top_table([r for r in final if r["kn"]], genomes, "all known cases")
    lines += top_table([r for r in final if not r["kn"]], genomes, "all varied cases (guard)")
    lines += top_table([r for r in games if r.get("rb")], genomes, "robustness slice (8/12 teams, other lengths)")
    inv = [r for r in games if r["k"] == "invade"]
    if inv:
        lines += ["## Invasion: one X among 19 copies of Y (capped ratio)", "", "X \\ Y | " +
                  " | ".join(sorted({label(r['h'], genomes) for r in inv})), "---|" + "---|" * len({r['h'] for r in inv})]
        hosts = sorted({r["h"] for r in inv}, key=lambda s: label(s, genomes))
        for x in sorted({r["s"] for r in inv}, key=lambda s: label(s, genomes)):
            cells = []
            for h in hosts:
                v = [r["r"] for r in inv if r["s"] == x and r["h"] == h]
                cells.append(f"{sum(v) / len(v):.2f}" if v else "-")
            lines.append(f"{label(x, genomes)} | " + " | ".join(cells))
        lines.append("")
    lines += ["## Pressure map", ""]
    if champion:
        lines += pressure_map(games, champion, f"champion {label(champion, genomes)}")
    lines += pressure_map(games, V2, "v2 house policy")
    lines += ["## Auction: value table and bid rule", ""]
    if vt:
        lines += [f"Net worth fitted on {vt['n_train']} full matches, checked on {vt['n_test']} matches of unseen cases: "
                  f"R² {vt['r2_train']:.3f} fitted, {vt['r2_test'] if vt['r2_test'] is None else round(vt['r2_test'], 3)} unseen.", "",
                  "feature | credits of net worth per unit", "---|---"]
        lines += [f"{f} | {c * 1000:,.0f}" for f, c in zip(FEATURES, vt["coef"])] + [""]
    else:
        lines += ["Too few matches for the value table.", ""]
    if rule:
        for which, r in rule.items():
            lines += [f"**{which}** ({r['cases']} auction-only cases): one cap for all, {r['constant']:,}, loses "
                      f"{r['constant_loss']:,} credits of predicted net worth per case against the best cap in hindsight "
                      f"(no cap loses {r['uncapped_loss']:,}). By the auction level met, the rule below loses "
                      f"{r['level_rule_loss']:,}.", "",
                      "auction level (mean closing price) | cases | cap | median best cap in hindsight | loss vs hindsight",
                      "---|---|---|---|---"]
            lines += [f"{lv} | {v['n']} | {v['cap']:,} | {v['hindsight']:,} | {v['loss']:,}" for lv, v in r["by_level"].items()]
            lines.append("")
            if r.get("by_lot"):
                lines += ["lot length | cases | cap | median best cap in hindsight | loss vs hindsight", "---|---|---|---|---"]
                lines += [f"{k} | {v['n']} | {v['cap']:,} | {v['hindsight']:,} | {v['loss']:,}" for k, v in r["by_lot"].items()]
                lines.append("")
        lines += ["Levels: low under 1,000, medium under 10,000, high under 30,000, extreme above (mean closing price). "
                  "A bot reads the level from the first lots' closing prices.", ""]
    else:
        lines += ["No auction-only sweeps yet.", ""]
    tab = coverage_table(rows, genomes, ranges)
    lines += ["## Coverage", "", "dimension | covered | of | detail", "---|---|---|---"]
    lines += [f"{a} | {b} | {c} | {d}" for a, b, c, d in tab] + [""]
    refined = []
    for folder in folders:
        plans = sorted((Path(folder) / "plan").glob("gen-*.json"))
        if plans:
            refined += (read_json(plans[-1], {}) or {}).get("refined", [])
    if refined:
        lines += ["Ranges split where neighbours disagreed:", ""]
        lines += [f"- gen {x['gen']}: {x['switch']} {x['range']} -> {x['into']}" for x in refined[:40]] + [""]
    lines += ["## Matches per machine", "", "machine | matches", "---|---"]
    lines += [f"{m} | {n}" for m, n in sorted(per_machine.items())] + [""]
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    Path(out).write_text("\n".join(lines), encoding="utf-8")
    if champion:
        doc = dict(policy="atlas2_gene" if champion in genomes else champion[2:], strategy_id=champion,
                   genes=clean(genomes[champion]) if champion in genomes else None,
                   fixed=None if champion in genomes else champion[2:], rules=rules if champion in genomes else [],
                   bid_rule=rule, chosen=time.strftime("%Y-%m-%dT%H:%M:%S%z"), matches=len(games),
                   basis=notes["source"])
        write_json(champion_path, doc)
    return f"{out}: {len(games)} matches; champion {champion}"
