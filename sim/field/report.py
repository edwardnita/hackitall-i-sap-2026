"""Summarize paired matches, opponent ranks, and site economics."""
from collections import Counter, defaultdict
from datetime import datetime
from itertools import combinations
import math
from statistics import median
import time

from .maps import DESCRIPTIONS
from .study import (MIXES, SITE_COLUMNS, Coverage, end_time, load_json, match_rows, read_plan, save_json,
                    save_text)

Z = 1.96
THIN = 20
BASELINE = "ours_v2"
ROI_BANDS = ("Below 0.25×", "0.25–0.50×", "0.50–1×", "1–2×", "2× and above")
BUILTIN_MAPS = {
    "default_like": "The generator's normal population, shelves, overlap and supply.",
    "scarce_supply": "Total drill capacity equals roughly a third of baseline demand.",
    "abundant_supply": "Total drill capacity equals two and a half times baseline demand.",
    "few_big_zones": "Larger zones group more outposts together.",
    "many_small_zones": "Smaller zones put fewer outposts in direct competition.",
    "high_overlap": "Most outposts serve two zones.",
    "no_overlap": "Every outpost serves one zone.",
    "cheap_vs_expensive_suppliers": "Drill prices vary widely.",
    "tiny_shelves": "Shelves are one tenth of the family generator's normal scale.",
    "huge_shelves": "Shelves are four times the family generator's normal scale.",
    "few_outposts": "The family is held at forty outposts and acts as a second default-like sample.",
    "one_supplier": "A single drill carries the normal total capacity.",
}


class Sample:
    def __init__(self):
        self.n = 0
        self.mean = 0.
        self.squares = 0.

    def add(self, value):
        if value is not None:
            self.n += 1
            delta = value - self.mean
            self.mean += delta / self.n
            self.squares += delta * (value - self.mean)

    def format(self, digits=2, scale=1, suffix=""):
        if not self.n:
            return "—"
        m = f"{self.mean * scale:.{digits}f}{suffix}"
        if self.n == 1:
            return m
        error = Z * math.sqrt(max(0., self.squares) / (self.n * (self.n - 1)))
        return f"{m} ± {error * scale:.{digits}f}{suffix}"

    def spread(self):
        return math.sqrt(max(0., self.squares) / (self.n - 1)) if self.n > 1 else None


class Places:
    def __init__(self):
        self.rank = Sample()
        self.top = Counter()

    def add(self, rank):
        self.rank.add(rank)
        for k in (1, 3, 7):
            self.top[k] += rank <= k

    def rate(self, k):
        n = self.rank.n
        p = self.top[k] / n
        center = (p + Z * Z / (2 * n)) / (1 + Z * Z / n)
        spread = Z * math.sqrt(p * (1 - p) / n + Z * Z / (4 * n * n)) / (1 + Z * Z / n)
        return f"{p:.1%} [{max(0., center-spread):.1%}, {min(1., center+spread):.1%}]"


def ranks(values):
    order = sorted(range(len(values)), key=values.__getitem__)
    result = [0.] * len(values)
    i = 0
    while i < len(order):
        j = i + 1
        while j < len(order) and values[order[i]] == values[order[j]]:
            j += 1
        for k in order[i:j]:
            result[k] = (i + j + 1) / 2
        i = j
    return result


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def residual(values, basis):
    average = sum(values) / len(values)
    vector = [v - average for v in values]
    for axis in basis:
        factor = dot(vector, axis)
        vector = [v - factor * b for v, b in zip(vector, axis, strict=True)]
    return vector


def unit(vector):
    length = math.sqrt(dot(vector, vector))
    return [v / length for v in vector] if length > 1e-9 else None


def correlation(x, y, control=None):
    if len(x) < 3:
        return None
    covariate = unit(residual(ranks(control), ())) if control is not None else None
    basis = (covariate,) if covariate else ()
    u = unit(residual(ranks(x), basis))
    v = unit(residual(ranks(y), basis))
    return max(-1., min(1., dot(u, v))) if u and v else None


def holdings_fit(row, portfolios):
    seats = row["seats"]
    target = unit(residual(ranks([seat[1] for seat in seats]), ()))
    if target is None:
        return (None,) * 3

    counts = [seat[3] for seat in seats]
    holdings = [portfolio[0] for portfolio in portfolios]
    trading_yield = [p[2] / max(1, p[1]) for p in portfolios]
    basis, effects = [], []
    for metric in (counts, holdings, trading_yield):
        axis = unit(residual(ranks(metric), basis))
        effects.append(dot(target, axis) ** 2 if axis else 0.)
        if axis:
            basis.append(axis)
    return sum(effects[:2]), effects[1], effects[2]


SITE_METRICS = (
    "Lobby ρ", "Shared population ρ", "Shelf-capped demand ρ", "Lot order ρ",
    "Lot order adjusted ρ", "Lot order vs price ρ", "Holdings R²", "Site quality ΔR²",
    "Trading yield ΔR²", "Best portfolio wins",
)


def site_observations(row, roi):
    sites = row["sites"]
    paid = [site for site in sites if site[7]]
    profits = [s[11] for s in paid]
    scores = [s[4] for s in paid]
    lots = [s[3] for s in paid]
    prices = [s[8] for s in paid]
    portfolios = [[0., 0., 0] for _ in row["seats"]]
    for s in paid:
        portfolio = portfolios[s[7] - 1]
        portfolio[0] += s[4]
        portfolio[1] += s[6]
        portfolio[2] += s[11]
        if s[8] > 0 and s[4] > 0:
            multiple = s[8] / s[4]
            band = sum(multiple >= boundary for boundary in (.25, .5, 1, 2))
            roi[band].append((s[11] - s[8]) / s[8])

    value = max(p[0] for p in portfolios)
    top = [seat for seat, p in zip(row["seats"], portfolios, strict=True) if p[0] == value]
    best_portfolio_wins = sum(seat[1] == 1 for seat in top) / len(top) if value > 0 else None
    return (
        correlation(scores, profits), correlation([s[5] for s in paid], profits),
        correlation([s[6] for s in paid], profits), correlation(lots, profits),
        correlation(lots, profits, scores), correlation(lots, prices),
        *holdings_fit(row, portfolios), best_portfolio_wins,
    )


class Results:
    def __init__(self, plan):
        self.coverage = Coverage(plan)
        self.places = defaultdict(Places)
        self.cases = defaultdict(dict)
        self.pair_metrics = defaultdict(lambda: (Sample(), Sample()))
        self.sites = defaultdict(lambda: [Sample() for _ in SITE_METRICS])
        self.site_cases = {}
        self.roi = [[] for _ in ROI_BANDS]
        self.league = defaultdict(Sample)
        self.revisions = defaultdict(set)
        self.appearances = Counter()
        self.errors = Counter()
        self.losses = defaultdict(Counter)
        self.worst = {}
        self.best_seats = Counter()
        self.challengers = list(plan["challengers"])

    def add(self, row):
        self.coverage.add(row)
        name, mix, family, case = (row[k] for k in ("challenger", "mix", "map", "id"))
        _, rank, net, *_ = row["seats"][0]
        self.cases[case][name] = (mix, family, rank, net)
        for axis, key in (("all", "All"), ("mix", mix), ("map", family)):
            self.places[axis, key, name].add(rank)
        self.errors.update(row["errors"])
        league_ranks = defaultdict(list)
        for label, place, *_ in row["seats"][1:]:
            if label in row["hashes"]:
                league_ranks[label].append(place)
                self.revisions[label].add(row["hashes"][label])
        for label, ranks_in_match in league_ranks.items():
            self.league[label].add(sum(ranks_in_match) / len(ranks_in_match))
            self.appearances[label] += len(ranks_in_match)
        if rank > 1:
            best = max(seat[2] for seat in row["seats"][1:])
            winners = {seat[0] for seat in row["seats"][1:] if seat[2] == best}
            for winner in winners:
                self.best_seats[name, winner] += 1
                self.losses[name, "mix", mix][winner] += 1
                self.losses[name, "map", family][winner] += 1
            gap = net - best
            if name not in self.worst or gap < self.worst[name][0]:
                self.worst[name] = gap, mix, family, row["seed"], sorted(winners)
        if "sites" in row:
            observations = site_observations(row, self.roi)
            sums, counts, _ = self.site_cases.setdefault(case, ([0.] * len(SITE_METRICS), [0] * len(SITE_METRICS), family))
            for i, observation in enumerate(observations):
                if observation is not None:
                    sums[i] += observation
                    counts[i] += 1

    def finish(self):
        for entries in self.cases.values():
            for a, b in combinations(self.challengers, 2):
                if a not in entries or b not in entries:
                    continue
                mix, family, rank_a, net_a = entries[a]
                _, _, rank_b, net_b = entries[b]
                scale = abs(net_a) + abs(net_b)
                ratio = 2 * (net_b - net_a) / scale if scale else 0.
                for axis, key in (("all", "All"), ("mix", mix), ("map", family)):
                    worth, rank = self.pair_metrics[axis, key, a, b]
                    worth.add(ratio)
                    rank.add(rank_a - rank_b)
        for sums, counts, family in self.site_cases.values():
            for i, (total, count) in enumerate(zip(sums, counts, strict=True)):
                if count:
                    for key in ("All", family):
                        self.sites[key][i].add(total / count)


def table(headers):
    return ["| " + " | ".join(headers) + " |", "| " + " | ".join(["---"] * len(headers)) + " |"]


def line(*values):
    return "| " + " | ".join(str(value) for value in values) + " |"


def outcome_tables(lines, plan, results):
    for axis, heading, labels in (("all", "Overall results", ["All"]),
                                  ("mix", "Results by rival mix", plan["mixes"]),
                                  ("map", "Results by map type", plan["maps"])):
        lines.extend(["", f"## {heading}", "",
                      *table(["Slice", "Challenger", "Matches", "Mean rank", "First", "Top 3", "Top 7"])])
        for key in labels:
            for candidate in results.challengers:
                places = results.places.get((axis, key, candidate))
                if places is not None:
                    lines.append(line(key, candidate, places.rank.n, places.rank.format(),
                                      *(places.rate(k) for k in (1, 3, 7))))
        if not any((axis, key, name) in results.places for key in labels for name in results.challengers):
            lines.append(line("No matches yet", "—", 0, "—", "—", "—", "—"))

    lines.extend(["", "## Differences on the same case", "",
                  "Positive values favor the challenger in the second column. Net-worth change uses twice the "
                  "difference divided by the sum of absolute net worths. Rank change is the number of places gained.",
                  "", *table(["Compared with", "Challenger", "Pairs", "Net worth Δ", "Ranks gained", "Net worth spread"])])
    for a, b in combinations(results.challengers, 2):
        worth, rank = results.pair_metrics["all", "All", a, b]
        spread = worth.spread()
        lines.append(line(a, b, worth.n, worth.format(1, 100, "%"), rank.format(),
                          f"{spread:.1%}" if spread is not None else "—"))

    for axis, heading, labels in (("mix", "Paired against v2 by rival mix", plan["mixes"]),
                                  ("map", "Paired against v2 by map type", plan["maps"])):
        lines.extend(["", f"### {heading}", "",
                      *table(["Slice", "Challenger", "Pairs", "Net worth Δ", "Ranks gained"])])
        for key in labels:
            for candidate in results.challengers[1:]:
                stats = results.pair_metrics.get((axis, key, BASELINE, candidate))
                if stats is not None:
                    worth, rank = stats
                    lines.append(line(key, candidate, worth.n, worth.format(1, 100, "%"), rank.format()))


def opponent_tables(lines, results):
    lines.extend(["", "## Team-bot league", "",
                  "Net-worth ranks are averaged within a match for repeated seats of the same bot. The league "
                  "pools bot revisions and mixes. The strongest field uses only the distinct and half-reference matches "
                  "for each currently admitted revision.", "",
                  *table(["Bot", "Mean rank", "Matches", "Seats", "Revisions", "Callback errors"])])
    for label, sample in sorted(results.league.items(), key=lambda item: (item[1].mean, item[0])):
        lines.append(line(label, f"{sample.mean:.2f}", sample.n, results.appearances[label],
                          len(results.revisions[label]), results.errors[label]))

    lines.extend(["", "## Where the challengers lose", "",
                  "A loss means a rival finished with more net worth. Tied leaders with different labels are both counted. "
                  "A challenger label can appear as its own opponent in the three-copy field.", "",
                  *table(["Challenger", "Most frequent winning rivals (matches)", "Worst deficit", "Mix", "Map", "Winning rival", "Match seed"])])
    for name in results.challengers:
        opponents = Counter({label: n for (candidate, label), n in results.best_seats.items() if candidate == name})
        worst = results.worst.get(name)
        if worst:
            gap, mix, family, seed, winners = worst
            lines.append(line(name, ", ".join(f"{label} ({n})" for label, n in opponents.most_common(5)),
                              f"{gap:,}", mix, family, ", ".join(winners), seed))
    lines.extend(["", *table(["Challenger", "Slice", "Outright losses", "Most frequent winning rivals"])])
    for (name, axis, key), opponents in sorted(results.losses.items()):
        total = sum(opponents.values())
        places = results.places[axis, key, name]
        losses = places.rank.n - places.top[1]
        lines.append(line(name, key, f"{losses}/{places.rank.n}",
                          ", ".join(f"{label} ({n})" for label, n in opponents.most_common(3)) if total else "—"))


def site_tables(lines, results, plan):
    lines.extend(["", "## How much outpost choice matters", "",
                  "Outpost earnings are net trading profit before the auction payment, including contract debits and "
                  "refunds and the end-of-round value of remaining stock. Site correlations are within-match Spearman "
                  "correlations among sold outposts. Tied or constant inputs can leave a correlation undefined. "
                  "Each estimate averages available results within a case before averaging cases. The result "
                  "shards number outposts in map order, with zone indexes pointing to population and the number "
                  "of outposts sharing each zone.", "",
                  "Holdings R² is the share of variation in team rank associated with ranked outpost count and total "
                  "lobby value. Site quality adds the lobby value after accounting for count. Trading yield adds net "
                  "trading profit per unit of shelf-capped demand after accounting for both holdings measures. "
                  "These descriptive shares reflect how the bots bid and trade on each map.", "",
                  "Lot order is numbered from the first lot. The adjusted column controls for lobby score. "
                  "Best-portfolio wins divides credit among seats tied for the highest total lobby value.", "",
                  *table(["Map", "Cases", *SITE_METRICS])])
    for family in ["All", *plan["maps"]]:
        samples = results.sites.get(family)
        if samples:
            n = max(sample.n for sample in samples)
            lines.append(line(family, n, *(sample.format(2) for sample in samples[:6]),
                              *(sample.format(1, 100, "%") for sample in samples[6:])))
    adequately_sampled = sorted((family for family in plan["maps"]
                                if family in results.sites and results.sites[family][7].n >= THIN),
                               key=lambda family: results.sites[family][7].mean)
    if len(adequately_sampled) >= 2:
        low, high = adequately_sampled[0], adequately_sampled[-1]
        lines.extend(["",
                      f"Of the maps with at least {THIN} eligible cases, site quality adds the most rank variation "
                      f"on **{high}** ({results.sites[high][7].mean:.1%}) and the least on "
                      f"**{low}** ({results.sites[low][7].mean:.1%})."])
    else:
        lines.extend(["", f"At least {THIN} eligible cases per map are required for the most-versus-least comparison."])
    lines.extend(["", "### Return by auction price relative to lobby value", "",
                  "Return is net trading profit minus the auction payment, divided by the payment. The table uses "
                  "sold outposts with positive lobby values, pools all matches, and reports medians.", "",
                  *table(["Paid / lobby value", "Outposts", "Median return on auction payment"])])
    for band, returns in zip(ROI_BANDS, results.roi, strict=True):
        lines.append(line(band, len(returns), f"{median(returns):.1%}" if returns else "—"))


def coverage_tables(lines, plan, results):
    coverage = results.coverage
    thin = sum(coverage.counts[cell] < THIN for cell in coverage.required)
    empty = sum(coverage.counts[cell] == 0 for cell in coverage.required)
    lines.extend(["", "## Coverage and limits", "",
                  f"{empty} of {len(coverage.required)} cells are empty. {thin} cells have fewer than {THIN} "
                  "complete paired cases. The overnight precision target applies to the pooled challenger "
                  "comparison, and individual cells are exploratory.", "",
                  "The plan targets roughly a two-percentage-point 95% margin with a paired standard deviation "
                  "near 0.365. Mean ranks and paired differences use 1.96 standard errors. Finish rates use Wilson "
                  "95% intervals. A single observation has no estimated standard error.", "",
                  "The simulator uses no network delay, publishes changed auction snapshots every 250 ms, "
                  "and calls a trading policy once per tick when eligible. The sampled round length is announced "
                  "to policies that accept it. Each round creates fresh policies "
                  "with no memory between rounds. The field reference bot bids one credit.", "",
                  "Three copy seats use the featured challenger in each replay. Rival identities are fixed in the "
                  "other mixes within a case. Team revisions and the adaptive strongest field can change between "
                  "chunks. Measures here describe these fields and auction orders, with no causal assignment "
                  "of sites to buyers.", "",
                  *table(["Map", "Paired quota per mix", *plan["mixes"]])])
    for family, quota in plan["maps"].items():
        lines.append(line(family, quota, *(coverage.counts[mix, family] for mix in plan["mixes"])))
    lines.extend(["", "### Rival mixes", ""])
    lines.extend(f"- **{mix}**. {MIXES[mix]}" for mix in plan["mixes"])
    lines.extend(["", "### Map types", ""])
    descriptions = BUILTIN_MAPS | DESCRIPTIONS
    lines.extend(f"- **{family}**. {descriptions[family]}" for family in plan["maps"])


def write_report(data, incoming, output):
    plan = read_plan()
    results = Results(plan)
    for row in match_rows(data, incoming, plan):
        results.add(row)
    results.finish()
    coverage = results.coverage
    local = load_json(data / "run.json", {})
    if local.get("version") != plan["version"]:
        local = {}
    remaining = coverage.remaining()
    state = "quota_met" if not remaining else "ended" if time.time() >= end_time(plan) else local.get("state", "waiting")
    status = dict(
        plan_version=plan["version"], state=state, matches=sum(coverage.matches.values()),
        per_machine=dict(sorted(coverage.matches.items())), last_case_ids=dict(coverage.max_case),
        completed_pairs=coverage.total - remaining,
        target_pairs=coverage.total, target_matches=coverage.total * len(results.challengers),
        quota_percent=round(100 * (1 - remaining / coverage.total), 2),
        cells={mix: {family: {"pairs": coverage.counts[mix, family], "quota": quota,
                              "machines": {machine: counts[mix, family] for machine, counts in coverage.by_machine.items()
                                           if counts[mix, family]}}
                     for family, quota in plan["maps"].items()} for mix in plan["mixes"]},
        admitted=local.get("admitted", {}), rejected=local.get("rejected", {}),
        admission_pending=local.get("admission_pending", []),
        decision_errors=dict(results.errors), matches_per_second=local.get("matches_per_second", 0),
        last_chunk_matches=local.get("chunk_matches", 0), last_chunk_failures=local.get("chunk_failures", 0),
        site_columns=SITE_COLUMNS, end=plan["end"],
    )
    stamp = datetime.now().astimezone().isoformat(timespec="minutes")
    lines = ["# Field study", "",
             f"As of {stamp}, plan {plan['version']} has {status['matches']:,} matches and "
             f"{sum(coverage.counts.values()):,} paired cases completed. "
             f"Filled quotas account for {status['completed_pairs']:,} of {coverage.total:,} planned cases.",
             "",
             f"The plan uses {len(results.challengers)} challengers, {len(plan['mixes'])} rival mixes and "
             f"{len(plan['maps'])} map types. All matches have twenty teams and forty outposts. "
             "Rounds span 300–800 ticks, with 500 sampled most often, and lots last 9–11 seconds.",
             "",
             f"The server's latest chunk admitted {len(status['admitted'])} team bots and rejected "
             f"{len(status['rejected'])}."]
    for name, spec in plan["challengers"].items():
        if "champion" in spec:
            lines.extend(["", f"`{name}` is pinned to `{spec['champion']['strategy_id']}` for this plan."])
    if status["rejected"]:
        lines.extend(["", *[f"- **{label}**. {reason}" for label, reason in sorted(status["rejected"].items())]])
    if status["admission_pending"]:
        lines.extend(["", ", ".join(status["admission_pending"]) + " will be checked in the next chunk."])
    if results.sites.get("All") and results.sites["All"][9].n >= THIN:
        winning_portfolio = results.sites["All"][9]
        location_fit = results.sites["All"][7]
        lines.extend(["", f"The highest-scoring lobby portfolio won in {winning_portfolio.mean:.1%} of "
                      f"eligible cases on average. Location quality added {location_fit.mean:.1%} "
                      "of the variation in final rank after outpost count."])
    outcome_tables(lines, plan, results)
    opponent_tables(lines, results)
    site_tables(lines, results, plan)
    coverage_tables(lines, plan, results)
    save_text(output, "\n".join(lines) + "\n")
    save_json(data / "status.json", status)
    return 0
