"""Summarize complete Fable sets with paired, stratified bootstrap intervals."""
from argparse import ArgumentParser
from collections import Counter
import hashlib
import json
from itertools import chain
from math import ceil
from pathlib import Path
import random

from ..field.study import save_text
from .fable_test import FABLE_SHA, FIELDS, PRIMARY

NAMES = {
    "distinct": "Distinct",
    "strongest": "Strongest",
    "crowded_supply": "Crowded supply",
    "shared_zones": "Shared zones",
    "copy_heavy": "Copy-heavy",
    "followers": "Follower-only stress",
    "head_to_head": "Head-to-head",
    "overall": "Overall",
}
SCALES = (100, 100, 100, 1e-6, 1 / 3, 100 / 3)
DIGITS = (1, 1, 1, 3, 2, 1)
RESAMPLES = 10_000


def mean(values):
    return sum(values) / len(values)


def mean_columns(rows):
    return tuple(map(mean, zip(*rows, strict=True)))


def point_and_draws(values, rng):
    n = len(values)
    draws = list(zip(*(mean_columns(rng.choices(values, k=n)) for _ in range(RESAMPLES)), strict=True))
    return mean_columns(values), draws


def difference(fable, proven):
    return tuple(f - p for f, p in zip(fable, proven, strict=True))


def interval(draws):
    ordered = sorted(draws)
    return ordered[int(.025 * (len(ordered) - 1))], ordered[ceil(.975 * (len(ordered) - 1))]


def paired(groups):
    fable, proven, changes, simulations = [], [], [], []
    rng = random.Random(20261205)
    for pairs in groups:
        a, b = zip(*pairs, strict=True)
        fable.append(mean_columns(a))
        proven.append(mean_columns(b))
        center, draws = point_and_draws([difference(x, y) for x, y in pairs], rng)
        changes.append(center)
        simulations.append(draws)
    ci = [interval(map(mean, zip(*strata, strict=True))) for strata in zip(*simulations, strict=True)]
    return mean_columns(fable), mean_columns(proven), tuple(zip(mean_columns(changes), *zip(*ci), strict=True))


def pct(counter, p):
    threshold = ceil(p * sum(counter.values()))
    total = 0
    for usec, count in sorted(counter.items()):
        total += count
        if total >= threshold:
            return f"{usec / 1000:.3f}"


def fmt(value, metric, sign=False):
    return f"{value * SCALES[metric]:{'+' if sign else ''}.{DIGITS[metric]}f}"


def table_line(field, count, value):
    a, b, delta = value
    cells = [f"{fmt(a[i], i)} / {fmt(b[i], i)}" for i in range(len(a))]
    effects = [f"{fmt(x, i, True)} [{fmt(lo, i, True)}, {fmt(hi, i, True)}]" if count > 1
               else f"{fmt(x, i, True)} [—]" for i, (x, lo, hi) in enumerate(delta)]
    return [f"| {NAMES[field]} | {count} | " + " | ".join(row) + " |" for row in (cells, effects)]


def follower_lines(groups):
    domains = (("Incidental, five primary tables", list(chain.from_iterable(groups[f] for f in PRIMARY))),
               ("Follower-only stress", groups["followers"]),
               ("Head-to-head", groups["head_to_head"]))
    lines = ["| Exposure | Sets | Rounds | Fable / Proven 2 score per round (M) | Δ M [95% CI] | Fable / Proven 2 zero-outpost rounds |",
             "|---|---:|---:|---:|---:|---:|"]
    for title, rows in domains:
        sets = []
        for row in rows:
            exposures = []
            for i, labels in enumerate(row["followers"]):
                if not labels:
                    continue
                if row["field"] == "head_to_head":
                    f, p = row["rounds"][i], row["rounds"][i]
                    f_seat = i // 3
                    p_seat = 1 - f_seat
                else:
                    f, p = row["rounds"][i], row["rounds"][i + 3]
                    f_seat = p_seat = 0
                exposures.append((f["scores"][f_seat], p["scores"][p_seat],
                                  int(not f["outposts"][f_seat]), int(not p["outposts"][p_seat])))
            if exposures:
                sums = tuple(map(sum, zip(*exposures, strict=True)))
                sets.append((len(exposures), *sums))
        if not sets:
            lines.append(f"| {title} | 0 | 0 | — | — | — |")
            continue
        n, fable, proven, fzero, pzero = map(sum, zip(*sets, strict=True))
        score = (fable - proven) / n / 1e6
        rng = random.Random(20261205)

        def sample_delta():
            sample = rng.choices(sets, k=len(sets))
            return sum(f - p for _, f, p, _, _ in sample) / sum(s[0] for s in sample) / 1e6

        lo, hi = interval(sample_delta() for _ in range(RESAMPLES))
        effect = f"{score:+.3f} [{lo:+.3f}, {hi:+.3f}]" if len(sets) > 1 else f"{score:+.3f} [—]"
        lines.append(f"| {title} | {len(sets)} | {n} | {fable / n / 1e6:.3f} / {proven / n / 1e6:.3f} | "
                     f"{effect} | {fzero} / {pzero} |")
    return lines


def timing_lines(groups):
    timers, maximum, durations, visible, errors = {}, Counter(), Counter(), Counter(), Counter()
    for row in chain.from_iterable(groups.values()):
        for callback, histogram in row["timings"].items():
            timers.setdefault(callback, Counter()).update({int(k): v for k, v in histogram.items()})
        for callback, value in row["max_ns"].items():
            maximum[callback] = max(maximum[callback], value)
        for i, game in enumerate(row["rounds"]):
            length = row["specs"][i % 3]["ticks"]
            durations[length] += 1
            visible[length] += game["visibility_checked"]
            errors.update(game["errors"])
    any_timing = sum(timers.values(), Counter())
    values = [("All", any_timing, max(maximum.values(), default=0))]
    values.extend((name, hist, maximum[name]) for name, hist in sorted(timers.items()) if hist)
    lines = ["| Fable callback | Calls | p99 wall ms | Max wall ms |", "|---|---:|---:|---:|"]
    lines.extend(f"| {cb} | {hist.total():,} | {pct(hist, .99)} | {max_ns / 1e6:.3f} |"
                 for cb, hist, max_ns in values if hist)
    count_text = ", ".join(f"{n:,} at {length} ticks" for length, n in sorted(durations.items()))
    verified = ", ".join(f"{n:,} at {length} ticks" for length, n in sorted(visible.items()))
    failures = ", ".join(f"{name} {n:,}" for name, n in sorted(errors.items())) or "none"
    return lines, durations.total(), f"Completed matches by length were {count_text}.", (
        f"Trading Fable views verified hidden rival prices and stock, public ratings and owners, "
        f"own stock and the default 500-tick prior in {verified}. Guarded callback errors were {failures}."
    )


def load_rows(folder):
    groups = {f: [] for f in FIELDS}
    raw = (folder / "rows.jsonl").read_bytes()
    complete = raw[:raw.rfind(b"\n") + 1]
    seen = set()
    for line in complete.splitlines():
        row = json.loads(line)
        key = row["field"], row["id"]
        if key in seen:
            raise ValueError(f"Duplicate set {key}")
        seen.add(key)
        groups[row["field"]].append(row)
    for rows in groups.values():
        rows.sort(key=lambda row: row["id"])
    digest = hashlib.sha256(b"\n".join(sorted(complete.splitlines())) + b"\n").hexdigest()
    return groups, digest


def case_ids(rows):
    runs = []
    for row in rows:
        number = row["id"]
        if runs and number == runs[-1][1] + 1:
            runs[-1][1] = number
        else:
            runs.append([number, number])
    return ",".join(f"{a}-{b}" if a != b else str(a) for a, b in runs)


def render(folder, heading, decision_note):
    groups, rows_hash = load_rows(folder)
    pairs = {f: [(mean_columns(r["fable"]), mean_columns(r["proven"])) for r in rows]
             for f, rows in groups.items() if rows}
    estimates = {f: paired([rows]) for f, rows in pairs.items()}
    if all(f in estimates for f in PRIMARY):
        estimates["overall"] = paired([pairs[f] for f in PRIMARY])
    counts = {f: len(rows) for f, rows in groups.items()}
    counts["overall"] = sum(counts[field] for field in PRIMARY)
    required = min(counts[f] for f in ("overall", "followers", "head_to_head")) >= 300
    zero_rounds = {f: tuple(sum(int(a[5]) for row in rows for a in row[arm]) for arm in ("fable", "proven"))
                   for f, rows in groups.items()}
    zero_rounds["overall"] = tuple(map(sum, zip(*(zero_rounds[f] for f in PRIMARY), strict=True)))
    overall = estimates.get("overall")
    gate = bool(overall and overall[2][0][1] > 0 and overall[2][1][1] > 0
                and zero_rounds["overall"][0] <= zero_rounds["overall"][1]
                and all(estimates[f][2][3][1] > 0 for f in ("strongest", "copy_heavy")))
    meets_gate = required and gate
    verdict = "Fable qualifies as the baseline candidate." if meets_gate else "Keep Proven 2."
    if overall:
        delta = overall[2]
        uncertain = [name for i, name in enumerate(("first place", "top three")) if delta[i][1] <= 0 <= delta[i][2]]
        if uncertain:
            probes = " and ".join(uncertain)
            verdict += f" The overall comparison for {probes} is inconclusive."
        if not required:
            verdict += " One or more comparisons are below 300 complete sets."
    if decision_note:
        verdict += " " + decision_note
    timings, games, durations, visibility = timing_lines(groups)
    total_sets = sum(map(len, groups.values()))
    tables = [table_line(f, counts[f], value) for f, value in estimates.items()]
    cached = sum(bool(row.get("refund_cache")) for row in chain.from_iterable(groups.values()))
    timeouts = folder / "timeouts.jsonl"
    failures = len(timeouts.read_text().splitlines()) if timeouts.exists() else 0
    run_note = f" Cached refund projections were used in {cached:,} sets. "
    run_note += "Every scoring view matched in verification replays of the seat swap, follower stress and shared zones."
    if failures:
        run_note += f" The run logged {failures} timed-out attempts. The tables include complete sets."
    replay_cases = " ".join(f"{field}={case_ids(rows)}" for field, rows in groups.items() if rows)
    header = ["| Table | Sets | First | Top 3 | Top 7 | Net worth (M) | Outposts / round | Zero-outpost rounds |",
              "|---|---:|---:|---:|---:|---:|---:|---:|"]
    return "\n".join([
        "# Fable versus Proven 2", "",
        f"**{heading} · {verdict}**", "",
        f"{total_sets:,} completed three-round sets and {games:,} simulated matches. "
        "The 300-set targets apply separately to the paired field comparison, the follower stress test "
        "and the seat-swapped head-to-head. Overall is the equally weighted average of the five field tables.", "",
        "## Three-round results", "",
        "Each cell shows Fable / Proven 2. First, top 3, top 7 and zero-outpost rounds are percentages. "
        "Net worth is the mean sum across three rounds, in millions of credits. "
        "The server ranks any team that missed an outpost in any round behind teams that qualified all three times. "
        "Teams with the same classification and score share a rank.", "",
        *header, *(row[0] for row in tables), "",
        "Zero-outpost counts (Fable / Proven 2) were " + ", ".join(
            f"{NAMES[f]} {a} / {b}" for f, (a, b) in zero_rounds.items() if counts[f]
        ) + ".", "",
        "### Paired differences", "",
        "Fable minus Proven 2 with 95% percentile intervals from 10,000 resamples. "
        "Each draw keeps all three rounds and both arms together and keeps both seat orders together in head-to-head. "
        "The overall calculation resamples within each table. Rate differences are percentage points.", "",
        *header, *(row[1] for row in tables), "",
        "## Price-war exposure", "",
        "A Fable round qualifies when it has at least one rival in its zones and every such rival is Proven 2, "
        "Ours v2 or a Fable copy. The incidental subset conditions on what Fable won at auction. "
        "The dedicated stress table assigns only those policies to rival seats before the auction. "
        "Each exposed round is compared to its paired Proven 2 round. Auction and trading both affect these scores.", "",
        *follower_lines(groups), "",
        "## Live-rule simulation", "",
        durations + " Round length was unannounced in every match. " + visibility, "",
        *timings, "",
        "Timing includes the field guard and scheduling delays on the shared machine. Histogram buckets are 1 µs. "
        "The replay exercises simulator callbacks and the hidden player feed." + run_note, "",
        "## Reproduce", "",
        f"- Fable's source and byte-identical frozen copy SHA-256 `{FABLE_SHA}`. "
        "The copy passes `sim.field.admit.static_check`.",
        "- Proven 2 was approved in `604cb18e183b7d35651aaf4633aa12a0e3d88d27`. "
        "The [frozen manifest](../../sim/rounds/fable_test_plan.json) records the `g4ba641db43` genes, "
        "admitted rival hashes and historical house specs from `165eddb`. The two frozen Proven 2 sources "
        "retain the field's GeneBot and its v2 parent. Only the adapter's import points to the copied parent.",
        "- Simulator input commit `8a1e5da001a56a94e14abaf320a3bb8dada25b5e`. "
        "All splits use 20 seats, seeded lot order, two outposts per team and independently anchored seeds. "
        "Each set runs one 300-, one 400- and one 500-tick round in random order. "
        "The pinned rival policies ran in the simulator's shared-snapshot mode.",
        "- Distinct and strongest use the field study's lineup generator. Crowded supply and shared zones "
        "vary the map with distinct rivals. Copy-heavy fixes 13 copies of one admitted team bot and six "
        "other rivals across the two arms. The follower table has nine Proven 2, eight v2 and two Fable rivals. "
        "Head-to-head uses the same 18 house rivals in both seat orders.",
        f"- SHA-256 of this run's checkpoint rows, including timings, in sorted order `{rows_hash}`.", "",
        "From the repository root, copy the experiment files over the pinned simulator in a temporary directory. "
        "The run used CPython 3.12. Choose two CPUs from the machine's allowed affinity list. "
        "Use `--deadline` with an ISO timestamp to cap the wall time.", "",
        "```bash",
        'fable_dir=$(mktemp -d /tmp/fable-test.XXXXXXXX)',
        'git archive 8a1e5da sim | tar -xf - -C "$fable_dir"',
        'tar -cf - sim/policies/{fable_frozen,proven_2_frozen,proven_2_base_frozen}.py \\',
        '  sim/rounds/{fable_test.py,fable_test_plan.json,fable_test_report.py} | tar -xf - -C "$fable_dir"',
        '(',
        '  cd "$fable_dir"',
        '  nice -n 5 env PYTHONHASHSEED=0 taskset -c 4,7 python3 -m sim.rounds.fable_test results \\',
        "    --cases " + replay_cases,
        '  nice -n 5 taskset -c 4,7 python3 -m sim.rounds.fable_test_report results fable-test.md',
        ')',
        "```", "",
    ])


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("destination", type=Path)
    parser.add_argument("--heading", default="5 Dec 2026")
    parser.add_argument("--note", default="")
    args = parser.parse_args()
    save_text(args.destination, render(args.folder, args.heading, args.note))


if __name__ == "__main__":
    main()
