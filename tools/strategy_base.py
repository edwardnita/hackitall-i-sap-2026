"""The strategy base: what the matches already played say, switch by switch and situation by situation.

    python3 tools/strategy_base.py            # rewrites the tables of docs/reviews/strategy-base.md
    python3 tools/strategy_base.py --dry      # prints the tables only

Reads the second atlas as it is on disk (data/atlas2 and data/atlas2-in/*, read only): race, lab, final and
invade rows, the genomes and cases of the plan files. Plays nothing, no AI, no game server.

How a switch is judged: every genome is compared with the v2 house policy on the same case (paired), then
one regression over all switches at once gives each value's own effect, so a switch does not get the credit
of the values it travelled with. Errors are clustered by generation (the cases of one generation are shared
by its genomes). Each effect is shown as "effect ± two standard errors" with its number of matches.

The page keeps a hand-written reading above the marker line; everything below it is rewritten on each run.
"""
import argparse
from collections import Counter, defaultdict, namedtuple
from datetime import datetime
import json
import math
from operator import mul
import os
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
os.environ.setdefault("SPICE_NO_KIT", "1")

from sim.atlas2.cases import FIELD_TYPES, make_case, pressure_cell  # noqa: E402
from sim.atlas2.coverage import met_cell  # noqa: E402
from sim.atlas2.genome import SWITCHES, clean, genome_id, v2_genes  # noqa: E402

PAGE = ROOT / "docs/reviews/strategy-base.md"
MARK = "<!-- Everything below this line is rewritten by tools/strategy_base.py. Write above it. -->"
V2 = genome_id(v2_genes())
LEVEL = ("low", "medium", "high", "extreme")
Row = namedtuple("Row", "fo k s c sc nw o sp r rk cu p sr h")

# Values that switch a feature off or mean "no limit": their own bin, apart from the range next to them.
EXACT = {"twin_discount": 0, "cash_reserve": 0, "end_stop": 0, "price_mult": 1.0, "cap1": 100000, "cap2": 100000}
CAP_EDGES = [0, 15000, 30000, 60000, 70000, 80000, 90000, 100000]
MIN_BIN = 300        # matches a value needs before it can be called the best
MIN_CELL = 150       # matches a value needs inside one situation


# ------------------------------------------------------------------------------------ bins --
def edges(name):
    if name in ("cap1", "cap2"):
        return CAP_EDGES
    ranges = SWITCHES[name][2]
    return [r[0] for r in ranges] + [ranges[-1][1]]


def bins(name):
    """Labels of a switch's bins and the index of the bin holding the v2 value."""
    spec = SWITCHES[name]
    if spec[1] == "cat":
        return [str(v) for v in spec[2]], spec[2].index(spec[4])
    e = edges(name)
    labels = [f"{a:g} to {b:g}" for a, b in zip(e, e[1:])]
    if name in EXACT:
        labels.append(f"exactly {EXACT[name]:g}")
        return labels, len(labels) - 1
    return labels, bin_of(name, spec[4])


def bin_of(name, value):
    spec = SWITCHES[name]
    if spec[1] == "cat":
        return spec[2].index(value)
    e = edges(name)
    if name in EXACT and value == EXACT[name]:
        return len(e) - 1
    for i in range(len(e) - 1):
        if value < e[i + 1]:
            return i
    return len(e) - 2


FEATURES = [("1", None)]          # (switch, bin) of every regression column; column 0 is the constant
COLUMN = {}
for _name in SWITCHES:
    _labels, _ref = bins(_name)
    for _i in range(len(_labels)):
        if _i != _ref:
            COLUMN[(_name, _i)] = len(FEATURES)
            FEATURES.append((_name, _i))
P = len(FEATURES)


def active(genes):
    cols = [0]
    for name in SWITCHES:
        col = COLUMN.get((name, bin_of(name, genes[name])))
        if col:
            cols.append(col)
    return tuple(cols)


# ------------------------------------------------------------------------------------ data --
def folders():
    out = [ROOT / "data/atlas2"] + sorted(p for p in (ROOT / "data/atlas2-in").glob("*") if p.is_dir())
    return [f for f in out if (f / "rows").is_dir()]


def short(folder):
    return "server" if folder.name == "atlas2" else "…" + folder.name[-4:]


def read_json(path):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def stream(folder):
    for path in sorted((folder / "rows").glob("*.jsonl")):
        with path.open(encoding="utf-8", errors="replace") as f:
            for line in f:
                try:
                    row = json.loads(line)
                except ValueError:
                    continue
                if isinstance(row, dict) and "u" in row:
                    yield row


def features(case):
    s = case["settings"]
    ticks = s["playingTicks"]
    sunday = case["slice"] == "sunday"
    told = {"announced": "announced", "inferred": "not told"}.get(case["horizon"])
    if told is None:
        told = "told 500, true" if ticks == 500 else "told 500, false"
    frac = s["maxContractDurationFraction"]
    f = {"field": case["field"], "map settings": "known" if case["known"] else "varied",
         "slice": "Sunday shape" if sunday else "other shapes",
         "round length": ("300 or 400" if ticks < 500 else "500" if ticks == 500 else "600 or 700") if sunday
         else "other shapes (50, 300, 1800)",
         "what we know of the length": told,
         "lot seconds": str(s["auctionRoundDurationSeconds"]),
         "longest contract": "up to 10% of the round" if frac <= .1 else "20 to 30%" if frac < .5 else "50% or more",
         "map type": case["map"]["family"],
         "starting cash": f'{s["startingBalance"]:,}'}
    if case.get("cell"):
        a, d, o = case["cell"]
        f["rivals' auction pressure (set)"] = LEVEL[a]
        f["rivals' drill pressure (set)"] = LEVEL[d]
        f["rivals' price pressure (set)"] = LEVEL[o]
    return f


def row_features(D, row):
    f = dict(D.cases.get(row.c) or {})
    if row.sr is not None:
        f["supply on the map"] = "scarce (under 0.8)" if row.sr < .8 else "balanced" if row.sr <= 1.5 else "ample (over 1.5)"
    cell = met_cell(row.p) if row.p else None
    if cell:
        f["auction heat met"] = ("lots under 1,000", "1,000 to 10,000", "10,000 to 30,000", "over 30,000")[cell[0]]
        f["free drill capacity met"] = ("over 60%", "30 to 60%", "10 to 30%", "under 10%")[cell[1]]
        f["cheapest rival next door"] = ("none or dear", "40 to 60% of top price", "25 to 40%", "under 25%")[cell[2]]
    return f


class Data:
    pass


def load():
    D = Data()
    D.folders = folders()
    D.labels = [short(f) for f in D.folders]
    D.genes, D.cases, D.gen, D.rows, D.lab, D.names = {}, {}, {}, [], [], {}
    D.counts = [Counter() for _ in D.folders]
    final_seed = {}
    for fi, folder in enumerate(D.folders):
        for path in sorted((folder / "plan").glob("gen-*.json")):
            plan = read_json(path)
            if not plan:
                continue
            for genes in plan.get("population", []):
                D.genes[genome_id(genes)] = clean(genes)
            for case in plan.get("cases", []):
                D.cases[case["id"]] = features(case)
                D.gen[(fi, case["id"])] = plan.get("gen", 0)
        for path in sorted((folder / "plan").glob("lab-*.json")):
            plan = read_json(path)
            if plan and plan.get("case"):
                D.cases[plan["case"]["id"]] = features(plan["case"])
        final = read_json(folder / "plan" / "final.json") or {}
        for strategy in final.get("strategies", []):
            if strategy.get("genes"):
                D.genes[genome_id(strategy["genes"])] = clean(strategy["genes"])
        if "case_seed" in final:
            final_seed[fi] = final["case_seed"]
        missing = set()
        for r in stream(folder):
            k = r.get("k")
            D.counts[fi][k] += 1
            if k == "lab":
                if "lab" in r and "o" in r:
                    D.lab.append((fi, r["c"], r["lab"][0], r["lab"][1], r["o"], r.get("sp", 0), r.get("cu", 0),
                                  (r.get("p") or [0])[0]))
                continue
            if k not in ("race", "final", "invade") or "r" not in r or "o" not in r:
                continue
            sc = r["r"] - (1. if r["o"] == 0 else 0.)
            D.rows.append(Row(fi, k, r["s"], r["c"], sc, r.get("nw", 0), r["o"], r.get("sp", 0), r["r"],
                              r.get("rk", 0), r.get("cu", 0), tuple(r["p"]) if r.get("p") else None,
                              r.get("sr"), r.get("h")))
            if k != "race" and r["c"] not in D.cases:
                missing.add(r["c"])
        # Final cases are not in a plan file: rebuild them the way search.py numbers them.
        index, types = 0, [t for t, _ in FIELD_TYPES]
        limit = 12 * (len(missing) // 12 + 60)
        while missing and fi in final_seed and index < limit:
            field = types[index % len(types)] if index % 3 else "pressure"
            cell = pressure_cell(index // 3) if field == "pressure" else None
            case = make_case(final_seed[fi], "final", index, field=field, cell=cell, known=(index % 4) != 3)
            if case["id"] in missing:
                missing.discard(case["id"])
                D.cases[case["id"]] = features(case)
            index += 1
    doc = read_json(ROOT / "sim/atlas2/finalists.json") or {}
    for e in doc.get("genomes", []):
        D.names[e.get("id")] = e.get("name")
    D.names[V2] = "v2 house policy"
    D.ref = {(r.fo, r.c): r for r in D.rows if r.s == V2 and r.k in ("race", "final")}
    return D


def paired(row, ref):
    """Differences to v2 on the same case: score, net worth (share of v2's, cut at ±100%), no outpost, outposts."""
    nw = max(-1., min(1., row.nw / ref.nw - 1.)) if ref.nw > 0 else 0.
    return row.sc - ref.sc, nw, (row.o == 0) - (ref.o == 0), row.o - ref.o


def mean_se(values):
    n = len(values)
    if not n:
        return 0., 0.
    m = sum(values) / n
    if n < 2:
        return m, 0.
    return m, math.sqrt(sum((x - m) ** 2 for x in values) / (n - 1) / n)


def pm(m, se, pct=False):
    return f"{100 * m:+.1f}% ± {200 * se:.1f}" if pct else f"{m:+.3f} ± {2 * se:.3f}"


# ------------------------------------------------------------------------------ regression --
def invert(a):
    n = len(a)
    m = [row[:] + [1. if i == j else 0. for j in range(n)] for i, row in enumerate(a)]
    for i in range(n):
        pivot = max(range(i, n), key=lambda r: abs(m[r][i]))
        m[i], m[pivot] = m[pivot], m[i]
        inv = 1. / m[i][i]
        m[i] = [x * inv for x in m[i]]
        base = m[i]
        for r in range(n):
            if r != i and m[r][i]:
                f = m[r][i]
                m[r] = [x - f * y for x, y in zip(m[r], base)]
    return [row[n:] for row in m]


class Fit:
    """Least squares of the paired differences on the switch bins, errors clustered by generation."""

    def __init__(self, entries, act, errors=(0, 1)):
        # entries: {(cluster, genome): [n, y0, y1, y2, y3]}
        per = defaultdict(lambda: [0, 0., 0., 0., 0.])
        clusters = defaultdict(list)
        for (cluster, s), v in entries.items():
            t = per[s]
            for i in range(5):
                t[i] += v[i]
            clusters[cluster].append((s, v))
        self.n = sum(v[0] for v in per.values())
        self.rows, self.genomes = [0] * P, [0] * P
        a = [[0.] * P for _ in range(P)]
        xty = [[0.] * P for _ in range(4)]
        for s, v in per.items():
            cols, n = act[s], v[0]
            for i in cols:
                self.rows[i] += n
                self.genomes[i] += 1
                ai = a[i]
                for j in cols:
                    ai[j] += n
                for k in range(4):
                    xty[k][i] += v[k + 1]
        for i in range(1, P):
            a[i][i] += 1.  # a light ridge: an empty bin gets zero, a thin one is pulled a little to zero
        inv = invert(a)
        self.beta = [[sum(map(mul, row, xty[k])) for row in inv] for k in range(4)]
        self.se = [None] * 4
        for k in errors:
            beta = self.beta[k]
            var = [0.] * P
            for members in clusters.values():
                score = [0.] * P
                for s, v in members:
                    cols = act[s]
                    resid = v[k + 1] - v[0] * sum(beta[i] for i in cols)
                    for i in cols:
                        score[i] += resid
                for j, row in enumerate(inv):
                    t = sum(map(mul, row, score))
                    var[j] += t * t
            self.se[k] = [math.sqrt(x) for x in var]

    def effect(self, name, b, k=0):
        """(effect, standard error, matches) of bin b of a switch against the v2 bin; the v2 bin is (0, 0, n)."""
        col = COLUMN.get((name, b))
        if col is None:
            others = sum(self.rows[COLUMN[(name, i)]] for i in range(len(bins(name)[0])) if (name, i) in COLUMN)
            return 0., 0., self.n - others
        return self.beta[k][col], (self.se[k][col] if self.se[k] else 0.), self.rows[col]


def tag(effect, se, fits_split, name, b):
    """sure / likely / weak / none for one global effect, with the two halves of the data as a check."""
    if not se:
        return "-"
    t = abs(effect) / se
    signs = []
    for f in fits_split:
        e, s, n = f.effect(name, b)
        if n >= 100:
            signs.append(e * effect > 0)
    if t >= 4 and len(signs) == 2 and all(signs):
        return "sure"
    if t >= 2.5 and all(signs):
        return "likely"
    if t >= 1.5:
        return "weak"
    return "flat" if abs(effect) + 2 * se < .03 else "unclear"


def analyse(D):
    """All fits: the whole data, the two halves (…8zkx and the rest), and one per situation."""
    race = [r for r in D.rows if r.k == "race" and r.s != V2 and r.s in D.genes and (r.fo, r.c) in D.ref]
    act = {s: active(D.genes[s]) for s in {r.s for r in race}}
    groups = defaultdict(lambda: defaultdict(lambda: [0, 0., 0., 0., 0.]))
    big = max(range(len(D.folders)), key=lambda i: D.counts[i]["race"])
    D.big = big
    for r in race:
        d = paired(r, D.ref[(r.fo, r.c)])
        key = ((r.fo, D.gen.get((r.fo, r.c), 0)), r.s)
        keys = [("all", "all"), ("half", "big" if r.fo == big else "rest")]
        keys += list(row_features(D, r).items())
        for g in keys:
            v = groups[g][key]
            v[0] += 1
            for i in range(4):
                v[i + 1] += d[i]
    D.race = race
    D.fits = {}
    for g, entries in groups.items():
        n = sum(v[0] for v in entries.values())
        if n < 1500 and g[0] not in ("all", "half"):
            continue
        D.fits[g] = Fit(entries, act, errors=(0, 1, 2, 3) if g == ("all", "all") else (0,))
    D.split = [D.fits[("half", h)] for h in ("big", "rest") if ("half", h) in D.fits]
    D.dims = defaultdict(list)
    for dim, level in D.fits:
        if dim not in ("all", "half"):
            D.dims[dim].append(level)
    for dim in D.dims:
        D.dims[dim].sort(key=lambda x: (LEVEL.index(x) if x in LEVEL else 9, x))


def choice(D, name):
    """The value the whole data backs: the best bin if it beats the v2 bin by 2.5 standard errors, else v2's."""
    fit = D.fits[("all", "all")]
    labels, ref = bins(name)
    best, top = ref, 0.
    for b in range(len(labels)):
        e, se, n = fit.effect(name, b)
        if b != ref and n >= MIN_BIN and se and e / se >= 2.5 and e > top:
            best, top = b, e
    return best


def exceptions(D, name):
    """Situations where another value beats the chosen one clearly: candidates for an if-rule."""
    labels, ref = bins(name)
    best = choice(D, name)
    out = []
    for (dim, level), fit in D.fits.items():
        if dim in ("all", "half"):
            continue
        e0, s0, n0 = fit.effect(name, best)
        if n0 < MIN_CELL:
            continue
        for b in range(len(labels)):
            if b == best:
                continue
            e, s, n = fit.effect(name, b)
            if n < MIN_CELL:
                continue
            gap, se = e - e0, math.sqrt(s * s + s0 * s0)
            if se and gap > .04 and gap / se >= 3:
                out.append((gap / se, dim, level, labels[b], gap, se, n, n0))
    return sorted(out, reverse=True)


# --------------------------------------------------------------------------------- sections --
def table(head, rows):
    out = [" | ".join(head), "|".join(["---"] * len(head))]
    out += [" | ".join(str(c) for c in r) for r in rows]
    return out + [""]


def sec_read(D):
    lines = ["## What was read", ""]
    rows = []
    for fi, label in enumerate(D.labels):
        c = D.counts[fi]
        rows.append([label, f'{c["race"]:,}', f'{c["lab"]:,}', f'{c["final"]:,}', f'{c["invade"]:,}', f'{c["err"]:,}'])
    total = sum((c for c in D.counts), Counter())
    rows.append(["all", f'{total["race"]:,}', f'{total["lab"]:,}', f'{total["final"]:,}', f'{total["invade"]:,}',
                 f'{total["err"]:,}'])
    lines += table(["machine", "search matches", "auction-only runs", "final matches", "invasion matches", "crashed"], rows)
    lines += [f"Genomes with known switches: {len(D.genes):,}. Search matches paired with v2 on the same case: "
              f"{len(D.race):,}. Regression columns: {P - 1} values of {len(SWITCHES)} switches. "
              "Score = net worth over the best rival (cut at 2), minus 1 without an outpost; "
              "\"net worth\" columns are the difference to v2's net worth on the same case, cut at ±100%.", ""]
    return lines


def sec_plateau(D):
    """Genomes carried into a generation meet new cases there: an honest reading of how good the best are."""
    pops = defaultdict(set)
    for fi, folder in enumerate(D.folders):
        for path in sorted((folder / "plan").glob("gen-*.json")):
            plan = read_json(path) or {}
            pops[(fi, plan.get("gen", 0))] = {genome_id(g) for g in plan.get("population", [])}
    buckets = [(1, 8), (9, 24), (25, 72), (73, 144), (145, 10 ** 6)]
    acc = defaultdict(lambda: ([], []))
    for r in D.race:
        g = D.gen.get((r.fo, r.c), 0)
        if g >= 1 and r.s in pops.get((r.fo, g - 1), ()):
            d = paired(r, D.ref[(r.fo, r.c)])
            b = next(i for i, (lo, hi) in enumerate(buckets) if lo <= g <= hi)
            for key in ((r.fo, b), ("all", b)):
                acc[key][0].append(d[0])
                acc[key][1].append(d[1])
    lines = ["## Has the search stopped improving?", "",
             "Genomes kept from the generation before, measured on the new generation's cases (cases they were "
             "not chosen on), against v2 on the same case.", ""]
    rows = []
    for who in list(range(len(D.folders))) + ["all"]:
        for b, (lo, hi) in enumerate(buckets):
            sc, nw = acc.get((who, b), ([], []))
            if len(sc) < 50:
                continue
            rows.append([D.labels[who] if who != "all" else "all", f"{lo} to {hi}" if hi < 10 ** 6 else f"{lo} and later",
                         f"{len(sc):,}", pm(*mean_se(sc)), pm(*mean_se(nw), pct=True)])
    lines += table(["machine", "generations", "matches", "score against v2", "net worth against v2"], rows)
    return lines


def sec_switches(D):
    fit = D.fits[("all", "all")]
    lines = ["## Every switch, against the v2 value", "",
             f"One regression over {fit.n:,} paired search matches. \"Best value\" is the bin with the largest "
             f"proven gain (2.5 standard errors or more, {MIN_BIN} matches or more); where none is proven the v2 "
             "value stays. Tags: sure = 4 standard errors and the same sign on the largest machine and on the "
             "rest; likely = 2.5 and no contradiction; weak = 1.5; flat = no effect larger than 0.03 either way. "
             "\"If-rule\" counts the situations where another value beats the best one by 3 standard errors "
             "and 0.04 (see the next table).", ""]
    rows = []
    for name, spec in SWITCHES.items():
        labels, ref = bins(name)
        best = choice(D, name)
        e, se, n = fit.effect(name, best)
        e1, s1, _ = fit.effect(name, best, 1)
        e2, s2, _ = fit.effect(name, best, 2)
        ex = exceptions(D, name)
        strong = sum(1 for x in ex if x[0] >= 4)
        verdict = "fixed setting" if not ex else f"if-rule candidate ({strong} strong, {len(ex) - strong} weak)"
        if best == ref:
            worst = min((fit.effect(name, b) + (b,) for b in range(len(labels)) if b != ref),
                        key=lambda x: x[0] / x[1] if x[1] else 0)
            note = (f"no proven gain; worst value {labels[worst[3]]}: {pm(worst[0], worst[1])} "
                    f"({worst[2]:,}; {tag(worst[0], worst[1], D.split, name, worst[3])})")
            rows.append([name, f"{spec[4]:g}" if spec[1] == "num" else spec[4], "keep v2's", note, "-", "-", verdict])
        else:
            rows.append([name, f"{spec[4]:g}" if spec[1] == "num" else spec[4], labels[best],
                         f"{pm(e, se)} ({n:,}; {tag(e, se, D.split, name, best)})", pm(e1, s1, pct=True),
                         f"{100 * e2:+.1f} points ± {200 * s2:.1f}", verdict])
    lines += table(["switch", "v2 value", "best value", "score effect (matches; tag)", "net worth effect",
                    "matches without an outpost", "fixed or if-rule"], rows)
    lines += ["### Where another value wins: if-rule candidates", "",
              "Each line: in this situation, this value beats the globally best value of the switch. "
              "About 6,000 such comparisons were made, so several 3-standard-error lines are expected by chance "
              "alone: weak = 3 to 4 standard errors, likely = 4 or more. None is \"sure\" before a targeted run.", ""]
    rows = []
    for name in SWITCHES:
        labels, _ = bins(name)
        for t, dim, level, label, gap, se, n, n0 in exceptions(D, name)[:6]:
            rows.append([name, labels[choice(D, name)], f"{dim}: {level}", label, pm(gap, se), f"{n:,} / {n0:,}",
                         "likely" if t >= 4 else "weak"])
    rows.sort(key=lambda r: (r[6] != "likely", r[0]))
    lines += table(["switch", "best value overall", "situation", "better value there", "gain there",
                    "matches (that value / best value)", "tag"], rows) if rows else ["None found.", ""]
    lines += ["### All values of all switches", "",
              "Effect against the v2 value's bin, whole data. Bins with fewer than 100 matches are left out.", ""]
    rows = []
    for name in SWITCHES:
        labels, ref = bins(name)
        for b, label in enumerate(labels):
            e, se, n = fit.effect(name, b)
            if b == ref:
                rows.append([name, label + " (v2)", f"{n:,}", "reference", "reference", "reference", "-"])
                continue
            if n < 100:
                continue
            e1, s1, _ = fit.effect(name, b, 1)
            e2, s2, _ = fit.effect(name, b, 2)
            rows.append([name, label, f"{n:,}", pm(e, se), pm(e1, s1, pct=True),
                         f"{100 * e2:+.1f} ± {200 * s2:.1f}", tag(e, se, D.split, name, b)])
    lines += table(["switch", "value", "matches", "score", "net worth", "no-outpost points", "tag"], rows)
    return lines


def matrix(D, name, dims, title=None):
    """One switch's values (rows) by the levels of some situations (columns): score effect against v2's value."""
    labels, ref = bins(name)
    cols = [("all", "all")] + [(d, lv) for d in dims for lv in D.dims.get(d, [])]
    head = [name] + ["all" if c[0] == "all" else c[1] for c in cols]
    rows = []
    for b, label in enumerate(labels):
        if b == ref:
            rows.append([label + " (v2)"] + ["0"] * len(cols))
            continue
        cells = []
        for c in cols:
            e, se, n = D.fits[c].effect(name, b)
            if n < MIN_CELL:
                cells.append("·")
            else:
                text = f"{e:+.3f}"
                cells.append(f"**{text}**" if se and abs(e) / se >= 3 else text)
        if any(c != "·" for c in cells):
            rows.append([label] + cells)
    rows.append(["matches"] + [f"{D.fits[c].n:,}" for c in cols])
    return ([title, ""] if title else []) + table(head, rows)


def best_group(D):
    """The 24 genomes with the best lower bound on 48 or more paired search cases, plus the published finalists."""
    diffs = defaultdict(list)
    for r in D.race:
        diffs[r.s].append(r.sc - D.ref[(r.fo, r.c)].sc)
    ranked = []
    for s, v in diffs.items():
        if len(v) >= 48:
            m, se = mean_se(v)
            ranked.append((m - 2 * se, s))
    ranked.sort(reverse=True)
    D.ranked = ranked
    group = {s for _, s in ranked[:24]} | {s for s in D.names if s != V2 and s in D.genes}
    D.group = group
    D.best = [r for r in D.rows if r.s in group and r.k in ("race", "final") and (r.fo, r.c) in D.ref]


def share(counter, keys):
    n = sum(counter.values()) or 1
    return " / ".join(f"{100 * counter.get(k, 0) / n:.0f}%" for k in keys)


def sec_auction(D):
    lines = ["## The auction", "",
             f"\"Best group\" = the 24 genomes with the best cautious score in the search plus the published "
             f"finalists ({len(D.group)} genomes, {len(D.best):,} matches paired with v2). "
             "Outpost counts are for Sunday-shaped cases (20 teams, 2 outposts at most).", "",
             "### How often we end with 0, 1 or 2 outposts", ""]
    dims = ["field", "map settings", "lot seconds", "auction heat met", "rivals' auction pressure (set)",
            "supply on the map", "starting cash"]
    acc = defaultdict(lambda: (Counter(), Counter()))
    for r in D.best:
        f = row_features(D, r)
        if f.get("slice") != "Sunday shape":
            continue
        ref = D.ref[(r.fo, r.c)]
        for key in [("all", "all")] + [(d, f[d]) for d in dims if d in f]:
            acc[key][0][min(2, r.o)] += 1
            acc[key][1][(r.fo, r.c, min(2, ref.o))] = 1
    rows = []
    for key in sorted(acc, key=lambda k: (k[0] != "all", dims.index(k[0]) if k[0] in dims else -1,
                                          LEVEL.index(k[1]) if k[1] in LEVEL else 9, k[1])):
        ours, cases = acc[key]
        v2 = Counter(o for (_, _, o) in cases)
        rows.append([key[0], key[1], f"{sum(ours.values()):,}", share(ours, (0, 1, 2)), f"{sum(v2.values()):,}",
                     share(v2, (0, 1, 2))])
    lines += table(["situation", "level", "best group: matches", "0 / 1 / 2 outposts", "v2: cases", "0 / 1 / 2 outposts"], rows)

    lines += ["### Where the best group's gain over v2 comes from", ""]
    acc = defaultdict(lambda: [[] for _ in range(6)])
    trans = defaultdict(lambda: [[], [], []])
    for r in D.best:
        f = row_features(D, r)
        ref = D.ref[(r.fo, r.c)]
        d = paired(r, ref)
        for key in ("all", f.get("field", "?")):
            a = acc[key]
            a[0].append(d[0]); a[1].append(d[1]); a[2].append(d[3]); a[3].append(r.sp - ref.sp)
            a[4].append(r.cu - ref.cu); a[5].append(d[2])
        if f.get("slice") == "Sunday shape":
            t = trans[(min(2, ref.o), min(2, r.o))]
            t[0].append(d[0]); t[1].append(d[1]); t[2].append(r.sp - ref.sp)
    rows = []
    for key in ["all"] + [t for t, _ in FIELD_TYPES]:
        a = acc.get(key)
        if a and a[0]:
            rows.append([key, f"{len(a[0]):,}", pm(*mean_se(a[0])), pm(*mean_se(a[1]), pct=True),
                         f"{mean_se(a[2])[0]:+.3f}", f"{mean_se(a[3])[0]:+,.0f}", f"{mean_se(a[4])[0]:+.1f}",
                         f"{100 * mean_se(a[5])[0]:+.2f}"])
    lines += table(["field", "matches", "score", "net worth", "outposts", "auction spend", "customers at our sites",
                    "no-outpost points"], rows)
    total = sum(len(t[0]) for t in trans.values()) or 1
    rows = [[f"{a} → {b}", f"{len(t[0]):,}", f"{100 * len(t[0]) / total:.1f}%", pm(*mean_se(t[0])),
             pm(*mean_se(t[1]), pct=True), f"{mean_se(t[2])[0]:+,.0f}"] for (a, b), t in sorted(trans.items())]
    lines += ["Outposts of v2 → outposts of the best group, same case:", ""]
    lines += table(["v2 → best group", "matches", "share", "score", "net worth", "auction spend"], rows)

    lines += ["### What the second outpost is worth", ""]
    fit = D.fits[("all", "all")]
    e, se, n = fit.effect("outposts", 0)
    e1, s1, _ = fit.effect("outposts", 0, 1)
    lines += [f"Asking for one outpost instead of two (switch `outposts` = 1): score {pm(e, se)}, net worth "
              f"{pm(e1, s1, pct=True)} ({n:,} matches; {tag(e, se, D.split, 'outposts', 0)}).", ""]
    per = defaultdict(lambda: ([], [], [], []))
    for r in D.rows:
        if r.k in ("race", "final") and r.s in D.genes and r.o in (1, 2):
            g = D.genes[r.s]
            if g["outposts"] == 2 and g["cap1"] >= 60000:
                per[(r.fo, r.c)][r.o - 1].append(r.nw)
                per[(r.fo, r.c)][r.o + 1].append(r.sp)
    acc = defaultdict(lambda: ([], [], []))
    for (fo, c), (one, two, sp1, sp2) in per.items():
        if one and two and (D.cases.get(c) or {}).get("slice") == "Sunday shape":
            a, b = sum(one) / len(one), sum(two) / len(two)
            if a > 0:
                for key in ("all", D.cases[c]["field"]):
                    acc[key][0].append(b / a)
                    acc[key][1].append(b - a)
                    acc[key][2].append(sum(sp2) / len(sp2) - sum(sp1) / len(sp1))
    rows = []
    for key in ["all"] + [t for t, _ in FIELD_TYPES]:
        ratio, diff, sp = acc.get(key, ([], [], []))
        if len(ratio) >= 20:
            ratio = sorted(ratio)
            rows.append([key, f"{len(ratio):,}", f"×{ratio[len(ratio) // 2]:.2f}", f"×{ratio[len(ratio) // 4]:.2f}",
                         f"{sum(diff) / len(diff):+,.0f}", f"{sum(sp) / len(sp):+,.0f}"])
    lines += ["Same case, genomes that wanted two and could pay (cap of 60,000 or more): those that ended with "
              "two against those that ended with one. Likely, not sure: which genome got two is not random.", ""]
    lines += table(["field", "cases with both", "net worth, median", "lower quarter", "net worth, mean difference",
                    "extra auction spend"], rows)

    lines += ["### The bid caps", ""]
    for name in ("cap1", "cap2"):
        lines += matrix(D, name, ["field", "auction heat met"],
                        f"`{name}` ({'first' if name == 'cap1' else 'second'} outpost): score effect against no cap "
                        f"(exactly 100,000). Bold = 3 standard errors; · = under {MIN_CELL} matches.")
    acc = defaultdict(lambda: [Counter(), []])
    edges_ = [0, 60000, 70000, 80000, 90000, 100000]
    for r in D.rows:
        if r.k in ("race", "final") and r.s in D.genes and (r.fo, r.c) in D.ref:
            f = D.cases.get(r.c) or {}
            g = D.genes[r.s]
            if f.get("field") != "mirror" or f.get("slice") != "Sunday shape" or g["outposts"] != 2:
                continue
            low = min(g["cap1"], g["cap2"])
            b = "no cap" if low >= 100000 else next(f"{a:,} to {c:,}" for a, c in zip(edges_, edges_[1:]) if low < c)
            acc[b][0][min(2, r.o)] += 1
            acc[b][1].append(r.sc - D.ref[(r.fo, r.c)].sc)
    order = [f"{a:,} to {c:,}" for a, c in zip(edges_, edges_[1:])] + ["no cap"]
    rows = [[b, f"{sum(acc[b][0].values()):,}", share(acc[b][0], (0, 1, 2)), pm(*mean_se(acc[b][1]))]
            for b in order if b in acc]
    lines += ["Mirror fields only (3 to 7 strong copies of our own family), plain counts by the lower of the two "
              "caps, v2 itself included as \"no cap\". Not a regression: the genomes differ in other switches too.", ""]
    lines += table(["lower cap", "matches", "0 / 1 / 2 outposts", "score against v2"], rows)
    lines += sec_lab(D)
    for name, title in (("opening_bid", "Opening bid"), ("bid_timing", "Bid timing"),
                        ("twin_discount", "Twin discount (bid less when an equal site comes later)"),
                        ("second_quantile", "How picky for the second outpost (`second_quantile`)"),
                        ("site_quantile", "How picky for the first outpost (`site_quantile`)"),
                        ("qualify_lots_per_seeker", "When to stop being picky (`qualify_lots_per_seeker`)")):
        lines += matrix(D, name, ["field", "lot seconds"], f"### {title}")
    return lines


def quantile(values, q):
    values = sorted(values)
    return values[min(len(values) - 1, int(q * len(values)))] if values else 0


def sec_lab(D):
    sweeps = defaultdict(dict)
    for fi, c, which, cap, o, sp, cu, heat in D.lab:
        sweeps[(fi, c, which)][cap] = (o, sp, cu, heat)
    need = defaultdict(lambda: defaultdict(list))
    full = defaultdict(Counter)
    saving = defaultdict(list)
    for (fi, c, which), pts in sweeps.items():
        if 100000 not in pts or len(pts) < 20:
            continue
        o_full, sp_full, cu_full, heat = pts[100000]
        f = D.cases.get(c) or {}
        heat_label = "lots under 1,000" if heat < 1000 else "1,000 to 10,000" if heat < 10000 else \
            "10,000 to 30,000" if heat < 30000 else "over 30,000"
        keys = [("all", "all"), ("field", f.get("field", "?")), ("lot seconds", f.get("lot seconds", "?")),
                ("auction heat met", heat_label)]
        target = 1 if which == "cap1" else 2
        if which == "cap1":
            for k in keys:
                full[k][min(2, o_full)] += 1
        if o_full >= target:
            caps = [cap for cap, v in pts.items() if v[0] >= target]
            for k in keys:
                need[(which, k[0])][k[1]].append(min(caps))
        same = [v[1] for cap, v in pts.items() if v[0] >= o_full and v[2] >= .95 * cu_full]
        if same and o_full:
            saving[which].append(sp_full - min(same))
    lines = ["### What the auction-only runs add", "",
             f"{len(D.lab):,} auction-only runs in {len(sweeps):,} sweeps: the search leader's bot with one cap "
             "moved from 0 to 100,000 (the other cap open), on its own Sunday-shaped cases. They show the cap "
             "needed, not the net worth. With every cap open the leader ended with:", ""]
    rows = [[k[0], k[1], f"{sum(c.values()):,}", share(c, (0, 1, 2))] for k, c in sorted(
        full.items(), key=lambda kv: (kv[0][0] != "all", kv[0]))]
    lines += table(["situation", "level", "sweeps", "0 / 1 / 2 outposts"], rows)
    for which, what in (("cap1", "the first outpost"), ("cap2", "the second outpost")):
        rows = []
        for dim in ("all", "field", "lot seconds", "auction heat met"):
            for level, v in sorted(need[(which, dim)].items()):
                if len(v) < 20:
                    continue
                rows.append([dim, level, f"{len(v):,}", f"{quantile(v, .5):,}", f"{quantile(v, .9):,}",
                             f"{quantile(v, .99):,}", f"{max(v):,}", f"{100 * sum(x > 60000 for x in v) / len(v):.1f}%",
                             f"{100 * sum(x > 75000 for x in v) / len(v):.1f}%",
                             f"{100 * sum(x > 95000 for x in v) / len(v):.1f}%"])
        lines += [f"Smallest `{which}` that still wins {what} (sweeps where the open cap wins it):", ""]
        lines += table(["situation", "level", "sweeps", "median", "9 in 10 below", "99 in 100 below", "largest",
                        "need over 60,000", "over 75,000", "over 95,000"], rows)
    rows = []
    for which in ("cap1", "cap2"):
        v = saving.get(which, [])
        if v:
            rows.append([which, f"{len(v):,}", f"{quantile(v, .5):,}", f"{sum(v) / len(v):,.0f}",
                         f"{100 * sum(x >= 5000 for x in v) / len(v):.0f}%"])
    lines += ["Credits saved by the best cap of the sweep that keeps the same number of outposts and at least 95% "
              "of the customers (the bot bids its own valuation, so a cap can lower the price paid). "
              "This is hindsight: it shows how much there is to save, not a cap known in advance.", ""]
    lines += table(["cap", "sweeps", "median saving", "mean saving", "sweeps saving 5,000 or more"], rows)
    return lines


def sec_contracts(D):
    lines = ["## Contracts, stock and selling", "",
             "Score effect of each value against the v2 value, by what the round length was and what we knew of "
             f"it. Bold = 3 standard errors; · = under {MIN_CELL} matches. \"told 500, false\" = we were told 500 "
             "and the round had another length.", ""]
    dims = ["round length", "what we know of the length", "longest contract"]
    for name in ("duration_goal", "opening_duration", "chunk_count", "horizon_prior", "end_stop", "buffer_ticks",
                 "ladder", "reserve_factor", "cash_reserve", "scarce_fraction", "flow_deadband"):
        lines += matrix(D, name, dims)
    lines += ["Selling price and rating switches, by field and supply:", ""]
    for name in ("price_mult", "build_discount", "build_horizon", "harvest_ticks", "dump_ratio", "rating_value_ticks"):
        lines += matrix(D, name, ["field", "supply on the map"])
    return lines


def sec_worst(D):
    rows_ = sorted(D.best, key=lambda r: r.sc)
    k = max(1, len(rows_) // 20)
    worst = rows_[:k]
    lines = ["## Where the best group still loses", "",
             f"The worst 5% of the best group's matches by score: {k:,} of {len(rows_):,}. "
             f"Their score is {worst[-1].sc:.2f} or lower (1.0 = level with the best rival).", ""]
    ref = [D.ref[(r.fo, r.c)] for r in worst]
    o = Counter(min(2, r.o) for r in worst)
    v2_better = sum(1 for r, v in zip(worst, ref) if v.sc > r.sc + .1)
    v2_bad = sum(1 for v in ref if v.sc <= worst[-1].sc)
    lines += [f"- outposts in these matches (0 / 1 / 2): {share(o, (0, 1, 2))}",
              f"- v2 on the same cases: mean score {mean_se([v.sc for v in ref])[0]:.2f}; v2 clearly better "
              f"(by 0.1 or more) in {100 * v2_better / k:.0f}%; v2 also in its own bottom range in {100 * v2_bad / k:.0f}% "
              "(the case is hard for everyone)",
              f"- mean rank {mean_se([r.rk for r in worst])[0]:.1f}; mean auction spend "
              f"{mean_se([r.sp for r in worst])[0]:,.0f} against {mean_se([r.sp for r in rows_])[0]:,.0f} overall", ""]
    all_c, bad_c = Counter(), Counter()
    for group, counter in ((rows_, all_c), (worst, bad_c)):
        for r in group:
            for item in row_features(D, r).items():
                counter[item] += 1
    out = []
    for item, n in all_c.items():
        b = bad_c.get(item, 0)
        lift = (b / k) / (n / len(rows_))
        if n >= 100 and (b >= 12 and lift >= 1.4 or lift <= .5):
            out.append((lift, item, b, n))
    out.sort(reverse=True)
    rows = [[d, lv, f"{100 * b / k:.0f}%", f"{100 * n / len(rows_):.0f}%", f"×{lift:.1f}", f"{b:,} / {n:,}"]
            for lift, (d, lv), b, n in out]
    lines += ["Situations that are over-represented (first) or nearly absent (last) among the worst 5%:", ""]
    lines += table(["situation", "level", "share of the worst 5%", "share of all", "how much more often",
                    "matches (worst / all)"], rows)
    return lines


def sec_final(D):
    final = [r for r in D.rows if r.k == "final"]
    lines = ["## The final stage so far", "",
             f"Early numbers: {len(final):,} final matches when this was written; the stage runs until Saturday "
             "morning and the order below can still change. Every strategy plays the same cases; the difference "
             "is to the v2 genome on the same case.", ""]
    per = defaultdict(lambda: ([], [], Counter(), []))
    for r in final:
        ref = D.ref.get((r.fo, r.c))
        a = per[r.s]
        a[1].append(r.sc)
        a[2][min(2, r.o)] += 1
        a[3].append(r.rk)
        if ref is not None:
            a[0].append(r.sc - ref.sc)
    rows = []
    for s, (d, sc, o, rk) in sorted(per.items(), key=lambda kv: -mean_se(kv[1][0])[0] if kv[1][0] else 9):
        m, se = mean_se(d)
        name = D.names.get(s) or (s[2:] + " (fixed policy)" if s.startswith("f:") else "?")
        rows.append([name, f"`{s}`", f"{len(sc):,}", f"{mean_se(sc)[0]:.3f}", pm(m, se) if s != V2 else "reference",
                     f"{m - 2 * se:+.3f}" if s != V2 else "-", share(o, (0, 1, 2)), f"{mean_se(rk)[0]:.1f}"])
    lines += table(["strategy", "id", "matches", "mean score", "against v2", "at least", "0 / 1 / 2 outposts",
                    "mean rank"], rows)
    ids = {n: s for s, n in D.names.items()}
    a, b = ids.get("consensus"), ids.get("consensus, no cap")
    if a and b:
        by = defaultdict(dict)
        for r in final:
            if r.s in (a, b):
                by[(r.fo, r.c)][r.s] = r
        acc = defaultdict(lambda: ([], Counter(), Counter()))
        for (fo, c), pair in by.items():
            if len(pair) == 2:
                for key in ("all", (D.cases.get(c) or {}).get("field", "?")):
                    acc[key][0].append(pair[a].sc - pair[b].sc)
                    acc[key][1][min(2, pair[a].o)] += 1
                    acc[key][2][min(2, pair[b].o)] += 1
        rows = [[key, f"{len(v[0]):,}", pm(*mean_se(v[0])), share(v[1], (0, 1, 2)), share(v[2], (0, 1, 2))]
                for key, v in sorted(acc.items(), key=lambda kv: (kv[0] != "all", kv[0])) if len(v[0]) >= 8]
        lines += ["The cap test: the consensus with its cap against the same genome without a cap, same cases.", ""]
        lines += table(["field", "cases", "capped minus uncapped (score)", "capped: 0 / 1 / 2", "uncapped: 0 / 1 / 2"], rows)
    inv = defaultdict(lambda: ([], Counter(), []))
    for r in D.rows:
        if r.k == "invade":
            a = inv[(r.s, r.h)]
            a[0].append(r.r)
            a[1][min(2, r.o)] += 1
            a[2].append(r.rk)
    if inv:
        label = lambda s: D.names.get(s) or (s[2:] if s.startswith("f:") else s)
        rows = [[label(s), label(h), f"{len(v[0]):,}", f"{mean_se(v[0])[0]:.2f}", share(v[1], (0, 1, 2)),
                 f"{mean_se(v[2])[0]:.1f}"] for (s, h), v in sorted(inv.items(), key=lambda kv: (label(kv[0][1]), label(kv[0][0])))]
        lines += [f"Invasion: one copy of a strategy among 19 copies of another ({sum(len(v[0]) for v in inv.values()):,} "
                  "matches so far, a handful per pair: weak). Ratio = its net worth over the best of the 19.", ""]
        lines += table(["the one", "the 19", "matches", "ratio", "0 / 1 / 2 outposts", "mean rank"], rows)
    return lines


def sec_gaps(D):
    games = [r for r in D.rows if r.k in ("race", "final")]
    lines = ["## What these matches cannot say", "",
             "Counted from the rows (the rest of this question is in the reading at the top):", ""]
    met_all, met_best = Counter(), Counter()
    for r in games:
        cell = met_cell(r.p) if r.p else None
        if cell:
            met_all[cell] += 1
            if r.s in D.group:
                met_best[cell] += 1
    thin = [c for c in ((a, d, o) for a in range(4) for d in range(4) for o in range(4)) if met_best[c] < 30]
    never = [c for c in thin if not met_all[c]]
    name = lambda c: f"auction {LEVEL[c[0]]}, drills {LEVEL[c[1]]}, prices {LEVEL[c[2]]}"
    lines += [f"- Pressure actually met, 64 combinations of auction, drill and price pressure: "
              f"{64 - len(never)} met by some strategy, {64 - len(thin)} met 30 times or more by the best group.",
              "- Never met by anyone: " + ("; ".join(name(c) for c in never) or "none") + ".",
              "- Met fewer than 30 times by the best group: " + ("; ".join(f"{name(c)} ({met_best[c]})" for c in thin if c not in never) or "none") + "."]
    for dim in ("field", "map settings", "slice", "round length", "what we know of the length", "lot seconds",
                "longest contract", "starting cash", "map type", "auction heat met", "free drill capacity met",
                "cheapest rival next door"):
        c = Counter()
        for r in games:
            if r.s in D.group:
                level = row_features(D, r).get(dim)
                if level:
                    c[level] += 1
        lines.append(f"- Best group's matches by {dim}: " + ", ".join(f"{k} {v:,}" for k, v in sorted(c.items(), key=lambda kv: -kv[1])) + ".")
    return lines + [""]


def build():
    D = load()
    analyse(D)
    best_group(D)
    stamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    lines = [MARK, "", f"Tables written {stamp} by `python3 tools/strategy_base.py`.", ""]
    for section in (sec_read, sec_plateau, sec_switches, sec_auction, sec_contracts, sec_worst, sec_final, sec_gaps):
        lines += section(D)
    return "\n".join(lines) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dry", action="store_true", help="print the tables, write nothing")
    ap.add_argument("--out", default=str(PAGE))
    opts = ap.parse_args()
    tables = build()
    if opts.dry:
        print(tables)
        return
    page = Path(opts.out)
    head = "# Strategy base\n\nThe reading of the tables has not been written yet.\n\n"
    if page.exists() and MARK in page.read_text(encoding="utf-8"):
        head = page.read_text(encoding="utf-8").split(MARK)[0]
    page.write_text(head + tables, encoding="utf-8")
    print(f"written: {page.relative_to(ROOT) if page.is_relative_to(ROOT) else page}", file=sys.stderr)


if __name__ == "__main__":
    main()
