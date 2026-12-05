"""Resample complete paired Astra sets and render the decision memo."""
import argparse
from collections import Counter
from datetime import datetime
from pathlib import Path
import random
from statistics import mean

from ..field import admit
from ..field.study import load_json, save_text, seed_for
from . import runner
from .astra_test import FULL, INPUTS, MAP_GROUPS, MIXES, PRICING, PROVEN


NAMES = {PROVEN: "Proven 2", PRICING: "Astra pricing only", FULL: "Full Astra"}
MIX_NAMES = dict(zip(MIXES, ("Distinct", "Strongest", "Copy-heavy"), strict=True))
TARGET = 300
RESAMPLES = 10_000


def intervals(values, title):
    """Bootstrap vectors together, stratified by the prespecified rival mix."""
    if not values:
        return ()
    rng = random.Random(seed_for(INPUTS["study"]["seed"], title, "bootstrap"))
    groups = {}
    for mix, vector in values:
        groups.setdefault(mix, []).append(vector)
    vectors = [tuple(zip(*group, strict=True)) for group in groups.values()]
    n = len(values)
    samples = [[] for _ in values[0][1]]
    for _ in range(RESAMPLES):
        totals = [0.] * len(samples)
        for group in vectors:
            size = len(group[0])
            indices = rng.choices(range(size), k=size)
            for i, column in enumerate(group):
                totals[i] += sum(column[j] for j in indices)
        for series, total in zip(samples, totals, strict=True):
            series.append(total / n)
    result = []
    for mean_in, series in zip(zip(*(v for _, v in values), strict=True), samples, strict=True):
        series.sort()
        result.append((mean(mean_in), series[RESAMPLES // 40], series[RESAMPLES * 39 // 40 - 1]))
    return tuple(result)


def fmt(interval, scale=1, digits=1):
    center, lower, upper = interval
    return f"{center * scale:+.{digits}f} [{lower * scale:+.{digits}f}, {upper * scale:+.{digits}f}]"


def metrics(row):
    qualified = row["qualified"]
    return (row["score"], int(qualified and row["rank"] == 1), int(qualified and row["rank"] <= 7),
            int(qualified), row["outposts"].count(0))


def stratum(row):
    return row["mix"], bool(row.get("short_rounds"))


def comparison(rows, arm, base, title):
    return intervals([(stratum(r), tuple(x - y for x, y in zip(metrics(r["field"][arm]),
                                                           metrics(r["field"][base]), strict=True)))
                      for r in rows], title)


def duel_metrics(row):
    margins = [order["full"]["score"] - order["proven"]["score"] for order in row["duel"]]
    return (mean((m > 0) + .5 * (m == 0) for m in margins), mean(margins),
            mean(m > 0 for m in margins), mean(m < 0 for m in margins))


def outpost_summary(rows, select):
    samples = [s for row in rows for s in select(row)]
    excluded = [s for s in samples if not s["qualified"]]
    return len(excluded), sum(s["outposts"].count(0) for s in excluded)


def smoke_table(folder):
    smoke = load_json(folder / "smoke.json")
    if smoke is None:
        return []
    lines = ["", "## Hidden-feed callback timing", "",
             "Three 300-tick diagnostic replays used a separate seed namespace. "
             "The audit inspected actual callback views for hidden rival prices, stocks and supplier "
             "links and verified that the runner did not pass the round length. Both Astra variants "
             "made executable retail quotes and sold units. The public duration-limit rejection "
             "still allows a round-length estimate under the kit rules.", "",
             "| Policy | Worst smoke p99 | Slowest callback | Errors | Matches with sales |",
             "| --- | ---: | ---: | ---: | ---: |"]
    for arm, trials in smoke.items():
        p99 = max(t["p99_ms"] for t in trials)
        worst = max(t["max_ms"] for t in trials)
        errs = sum(t["callback_errors"] for t in trials)
        sold = sum(t["sales"] > 0 for t in trials)
        lines.append(f"| {NAMES[arm]} | {p99:.2f} ms | {worst:.2f} ms | {errs} | {sold}/{len(trials)} |")
    lines.extend(["", f"Admission limits are p99 ≤ {admit.P99_MS:g} ms, maximum ≤ {admit.MAX_MS:g} ms, "
                       f"smoke wall ≤ {admit.SMOKE_WALL_S:g} s and callback error share below "
                       f"{admit.ERROR_SHARE:.0%}. Timings are wall clock and include the audit."])
    return lines


def report(folder, destination, interim, supplement=None, extension=None):
    attempted = []
    for source in (folder, supplement, extension):
        if source is None:
            continue
        with (source / "rows.jsonl").open("rb") as stream:
            attempted.extend(runner.row_stream(stream))
    attempted.sort(key=lambda r: r["id"])
    if len({r["id"] for r in attempted}) != len(attempted):
        raise ValueError("The scheduled case ID ranges overlap")
    short_count = sum(bool(r.get("short_rounds")) for r in attempted)
    field = [r for r in attempted if len(r["field"]) == 3]
    duels = [r for r in attempted if len(r["duel"]) == 2]
    pooled = comparison(field, FULL, PROVEN, "field full")
    pricing = comparison(field, PRICING, PROVEN, "field price")
    combined = comparison(field, FULL, PRICING, "field auction and supply")
    by_mix = {mix: [r for r in field if r["mix"] == mix] for mix in MIXES}
    slices = {mix: comparison(subset, FULL, PROVEN, mix) for mix, subset in by_mix.items()}
    head = intervals([(stratum(r), duel_metrics(r)) for r in duels], "duel")
    headline = "Keep Proven 2"
    verdict = "Inconclusive"
    if head and head[0][1] > .5:
        verdict = "Full Astra wins the duel"
    elif head and head[0][2] < .5:
        verdict = "Proven 2 wins the duel"
    enough = min(len(field), len(duels)) >= TARGET
    full_duel_dnq, full_duel_zero = outpost_summary(duels, lambda r: [o["full"] for o in r["duel"]])
    proven_duel_dnq, proven_duel_zero = outpost_summary(duels, lambda r: [o["proven"] for o in r["duel"]])
    extra_field_zero = sum(r["field"][FULL]["outposts"].count(0) -
                           r["field"][PROVEN]["outposts"].count(0) for r in field)
    gates = (head and head[0][1] > .5,
             slices["strongest"] and slices["strongest"][0][1] > 0,
             slices["one_team_copied"] and slices["one_team_copied"][0][1] > 0,
             pooled and pooled[1][0] >= 0,
             pooled and extra_field_zero + full_duel_zero - proven_duel_zero <= 0)
    if enough and not interim and all(gates):
        headline = "Full Astra meets the replacement criteria"
    stamped = datetime.now().astimezone().isoformat(timespec="minutes")
    lines = ["# Astra versus Proven 2", "", f"**{headline}.** {verdict}."
             + (" Interim results." if interim else ""), "",
             f"As of {stamped}, {len(field)} complete paired field sets and {len(duels)} complete "
             f"seat-swapped duel sets from {len(attempted)} attempted. Each set spans three rounds."]
    if not enough:
        lines.extend(["", f"The minimum is {TARGET} complete sets per comparison. The verdict is provisional."])
    if short_count:
        lines.extend(["", f"{len(attempted) - short_count} sets drew round lengths from the Sunday "
                           f"plan. A tranche of {short_count} fresh sets used its 300-tick setting to "
                           "fit the remaining server time. Maps, rival draws, seats, seeds and policy "
                           "files kept their frozen definitions."])
    if head:
        share, margin, wins, losses = head
        lines.extend(["", f"Full Astra beat Proven 2 outright in **{wins[0]:.1%}** of seat orders, lost "
                          f"**{losses[0]:.1%}** and tied **{1 - wins[0] - losses[0]:.1%}**. Its win share "
                          f"with half credit for ties was **{share[0]:.1%}** "
                          f"(95% CI {share[1]:.1%} to {share[2]:.1%}). Mean cumulative duel margin was "
                          f"{fmt(margin, 1e-6, 3)} million credits."])
    if enough:
        labels = ("duel win", "strongest-table net worth", "copy-heavy net worth",
                  "field first-place rate", "rounds without an outpost")
        missed = [label for label, gate in zip(labels, gates, strict=True) if not gate]
        if missed:
            lines.extend(["", f"Replacement gates missed were {', '.join(missed)}."])
    if field:
        lines.extend(["", "## Three-round field results", "",
                      "| Policy | Mean worth (M) | First | Top 7 | Qualified | Rounds without an outpost |",
                      "| --- | ---: | ---: | ---: | ---: | ---: |"])
        for arm, name in NAMES.items():
            worth, first, top, qualified, _ = map(mean, zip(*(metrics(r["field"][arm]) for r in field), strict=True))
            misses, zero = outpost_summary(field, lambda r: [r["field"][arm]])
            lines.append(f"| {name} | {worth / 1e6:.3f} | {first:.1%} | {top:.1%} | "
                         f"{qualified:.1%} ({misses} DNQ) | {zero}/{3 * len(field)} |")
        lines.extend(["", "Effects are paired and shown with 95% intervals. Rate changes are in percentage points.", "",
                      "| Change | Worth (M) | First (pp) | Top 7 (pp) | Qualified (pp) | No-outpost rounds per set |",
                      "| --- | ---: | ---: | ---: | ---: | ---: |"])
        for label, effects in (("Pricing only − Proven 2", pricing), ("Full − pricing only", combined),
                               ("Full − Proven 2", pooled)):
            worth, first, top, qualification, zero = effects
            lines.append(f"| {label} | {fmt(worth, 1e-6, 3)} | {fmt(first, 100)} | {fmt(top, 100)} | "
                         f"{fmt(qualification, 100)} | {fmt(zero, digits=3)} |")
        lines.extend(["", "| Rival mix | Sets | Full − Proven 2 worth (M) | First (pp) | Astra duel share |",
                      "| --- | ---: | ---: | ---: | ---: |"])
        for mix, label in MIX_NAMES.items():
            if slices[mix]:
                worth, first, *_ = slices[mix]
                subduels = [duel_metrics(r)[0] for r in duels if r["mix"] == mix]
                lines.append(f"| {label} | {len(by_mix[mix])} | {fmt(worth, 1e-6, 3)} | {fmt(first, 100)} | "
                             + (f"{mean(subduels):.1%} |" if subduels else "— |"))
        if short_count:
            lines.extend(["", "| Round lengths | Field sets | Full − Proven 2 worth (M) | First (pp) | "
                          "Duel sets | Astra duel share (95% CI) |",
                          "| --- | ---: | ---: | ---: | ---: | ---: |"])
            for short, label in ((False, "Sunday mix, 300–800"), (True, "300 ticks")):
                paired = [r for r in field if stratum(r)[1] == short]
                duels_here = [r for r in duels if stratum(r)[1] == short]
                if paired and duels_here:
                    worth, first, *_ = comparison(paired, FULL, PROVEN, label)
                    share, *_ = intervals([(stratum(r), duel_metrics(r)) for r in duels_here], label + " duel")
                    a, lo, hi = share
                    lines.append(f"| {label} | {len(paired)} | {fmt(worth, 1e-6, 3)} | {fmt(first, 100)} | "
                                 f"{len(duels_here)} | {a:.1%} [{lo:.1%}, {hi:.1%}] |")
        direction = (head[0][0] > .5) - (head[0][0] < .5) if head else 0
        disagreement = [metric for metric, effect in (("mean field worth", pooled[0]),
                                                        ("field first place", pooled[1]))
                        if direction * effect[0] < 0]
        if disagreement:
            lines.extend(["", f"Duel and field results disagree on {', '.join(disagreement)} "
                               "by point estimate."])
        lines.extend(["", "| Map condition | Pricing − Proven 2 (M/round) | Full − Proven 2 (M/round) |",
                      "| --- | ---: | ---: |"])
        for label, families in (*MAP_GROUPS.items(), ("other maps", ())):
            vectors = []
            for r in field:
                inds = [i for i, spec in enumerate(r["rounds"]) if
                        (spec["map"] in families if families else
                         all(spec["map"] not in group for group in MAP_GROUPS.values()))]
                base = r["field"][PROVEN]["scores"]
                vectors.append((stratum(r), tuple(mean(r["field"][a]["scores"][i] - base[i] for i in inds)
                                                for a in (PRICING, FULL))))
            prices, full = intervals(vectors, label)
            lines.append(f"| {label.title()} | {fmt(prices, 1e-6, 3)} | {fmt(full, 1e-6, 3)} |")
        auction = [sum(r["field"][FULL]["paid"]) - sum(r["field"][PROVEN]["paid"]) for r in field]
        posts = [sum(r["field"][FULL]["outposts"]) - sum(r["field"][PROVEN]["outposts"]) for r in field]
        post_diff, bid_diff = mean(posts), mean(auction)
        lines.extend(["", f"Full Astra averaged {abs(post_diff):.2f} "
                           f"{'fewer' if post_diff < 0 else 'more'} outposts and spent "
                           f"{abs(bid_diff):,.0f} {'fewer' if bid_diff < 0 else 'more'} auction "
                           "credits per set versus Proven 2. "
                           "The pricing contrast holds auction and supply rules fixed. The remaining "
                           "contrast measures auction and procurement jointly, including their effect on pricing."])
        if not interim and (not enough or not all(gates)):
            next_test = (
                "the ten-tick delivery forecast as a pricing rule on Proven 2"
                if pricing[0][1] > 0 else
                "ranking the two stores' opening orders by expected delivered margin")
            lines.extend(["", f"**Single follow-up to pair against Proven 2.** Test {next_test} on fresh seeds."])
    if duels:
        lines.extend(["", f"Duel qualification misses were {full_duel_dnq}/{2 * len(duels)} for Astra "
                           f"and {proven_duel_dnq}/{2 * len(duels)} for Proven 2. Outpost-free rounds were "
                           f"{full_duel_zero} and {proven_duel_zero} respectively. The replacement "
                           "gate counts outpost-free rounds across both comparisons."])
    failures = [(r["id"], arm, error) for r in attempted for arm, error in r["failures"].items()]
    errors = Counter()
    for r in attempted:
        for replay in r["errors"].values():
            for err in replay:
                errors.update(err)
    lines.extend(["", f"There were {len(failures)} run failures and {sum(errors.values())} guarded callback errors."
                       + (f" Policy counts were {', '.join(f'{name} {n}' for name, n in errors.most_common())}."
                          if errors else "")])
    if failures:
        lines.append("")
        lines.extend(f"- Set {number}, {arm}, {error}" for number, arm, error in failures)
    lines.extend(smoke_table(folder))
    lines.extend(["", "## Freeze and reproduction", "",
                  f"Source draft SHA-256 `{INPUTS['source_sha256']['docs/reviews/astra-strategy-second-opinion.md']}`. "
                  f"Proven 2 is `{INPUTS['proven_2']['genome']}` from field-plan revision "
                  f"`{INPUTS['plan_revision']}`, evaluated with the code present at "
                  f"`{INPUTS['revision']}`. The [input manifest](../../sim/rounds/astra_inputs.json) "
                  "records all genes, source hashes and rival revisions. `team_c12` retained its "
                  "existing source-check exclusion.", "",
                  "The field used the repository's distinct, strongest-six and thirteen-copy families. "
                  "Each set drew one crowded-supply map, one shared-zone map and one other map, "
                  "in randomized order. Lineups stayed fixed across all three field arms and the three rounds of a set. "
                  "For the duel, Full Astra and Proven 2 swapped the same two seats while the same "
                  "18 rival seats stayed fixed. All arms replayed the same maps, lot durations, tick budgets "
                  "and random seeds. Astra carried forward its observed high bids and admission delays. "
                  "Its forecast aggregates rival trading and uses six auction samples per lot, "
                  "with the simulator's immediate bid responses and a 150 ms deadline guard. "
                  "A diagnostic replay from each rival mix matched the unmodified evaluator's "
                  "auction outcomes, scores and ranks after enabling shared snapshots and caching "
                  "same-tick asset values. "
                  "The bootstrap resamples whole sets within each rival mix and duration group, "
                  "using 10,000 draws. "
                  "Field first and top-seven rates require three qualified rounds. Rival copying is fixed at table "
                  "construction, and the simulator assumes timely API delivery.", "",
                  "```bash", 'work=$(mktemp -d /tmp/astra-code.XXXXXXXX)',
                  'git clone --quiet --shared --no-checkout . "$work"',
                  f'git -C "$work" checkout --quiet --detach {INPUTS["revision"]}',
                  'cp sim/policies/astra_{frozen,proven_base,proven_frozen}.py "$work/sim/policies/"',
                  'cp sim/rounds/astra_{inputs.json,test.py,report.py} "$work/sim/rounds/"',
                  'cd "$work"',
                  'out=$(mktemp -d /tmp/astra-test.XXXXXXXX)',
                  'export PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0',
                  'nice -n 10 taskset -c 0,1 python3 -m sim.rounds.astra_test --out "$out" --smoke',
                  ])
    command = 'nice -n 10 taskset -c 0,1 python3 -m sim.rounds.astra_test'
    report_command = 'nice -n 10 taskset -c 0,1 python3 -m sim.rounds.astra_report --out "$out"'
    if short_count:
        first_short = min(r["id"] for r in attempted if r.get("short_rounds"))
        last_short = max(r["id"] for r in attempted if r.get("short_rounds"))
        lines.extend([f'{command} --out "$out" --sets {first_short - 1} --workers 2',
                      'short=$(mktemp -d /tmp/astra-short.XXXXXXXX)',
                      f'{command} --out "$short" --first-set {first_short} --sets {last_short} --short-rounds --workers 2'])
        report_command += ' --supplement-out "$short"'
        if extension:
            start = last_short + 1
            end = max(r["id"] for r in attempted)
            lines.extend(['extra=$(mktemp -d /tmp/astra-extra.XXXXXXXX)',
                          f'{command} --out "$extra" --first-set {start} --sets {end} --workers 2'])
            report_command += ' --extension-out "$extra"'
    else:
        lines.append(f'{command} --out "$out" --sets {max(TARGET, len(attempted))} --workers 2')
    lines.extend([report_command + " --report docs/reviews/astra-test.md", "```", ""])
    save_text(destination, "\n".join(lines))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--report", type=Path, default=runner.ROOT / "docs/reviews/astra-test.md")
    parser.add_argument("--interim", action="store_true")
    parser.add_argument("--supplement-out", type=Path)
    parser.add_argument("--extension-out", type=Path)
    args = parser.parse_args()
    report(args.out, args.report, args.interim, args.supplement_out, args.extension_out)


if __name__ == "__main__":
    main()
