"""Summarize paired tournament outcomes and write the owner's decision memo."""
from collections import Counter
from math import sqrt
from statistics import mean, stdev

from ..field.study import ROOT, load_json, save_text
from .runner import META, ROWS, STATUS, TARGET, row_stream
from .study import ARMS, FIELDS

DESTINATION = ROOT / "docs/reviews/copy-rounds.md"
FIELD_NAMES = {"stay": "0%", "winner_30": "30% winner", "top3_30": "30% top three",
               "winner_60": "60% winner", "top3_60": "60% top three"}
ARM_NAMES = {"ours_v2": "Ours stays", "proven_2": "Proven stays", "copy_winner": "Copy winner on loss",
             "copy_visible": "Copy visible bids on loss", "switch_proven_2": "Proven if 10 change"}
T_95 = (12.706, 4.303, 3.182, 2.776, 2.571, 2.447, 2.365, 2.306, 2.262, 2.228,
        2.201, 2.179, 2.160, 2.145, 2.131, 2.120, 2.110, 2.101, 2.093, 2.086,
        2.080, 2.074, 2.069, 2.064, 2.060, 2.056, 2.052, 2.048, 2.045, 2.042)


def interval(values):
    n = len(values)
    center = mean(values)
    if n < 2:
        return center, None, None
    df = n - 1
    critical = T_95[df - 1] if df <= len(T_95) else 1.96 + 2.45 / df + 2.82 / df**2
    width = critical * stdev(values) / sqrt(n)
    return center, center - width, center + width


def wilson(count, n):
    # 97.5% for each direction, giving at least approximately 95% joint coverage.
    z = 2.2414
    rate = count / n
    denominator = 1 + z**2 / n
    center = (rate + z**2 / (2 * n)) / denominator
    width = z * sqrt(rate * (1 - rate) / n + z**2 / (4 * n**2)) / denominator
    return max(0, center - width), min(1, center + width)


def rate_interval(differences, identical=False):
    n = len(differences)
    center = mean(differences)
    if identical:
        return center, center, center
    low_positive, high_positive = wilson(differences.count(1), n)
    low_negative, high_negative = wilson(differences.count(-1), n)
    return center, low_positive - high_negative, high_positive - low_negative


def fmt(ci, scale=1, digits=2):
    center, lower, upper = ci
    point = f"{center * scale:+.{digits}f}"
    if lower is None:
        return point + " [—]"
    return f"{point} [{lower * scale:+.{digits}f}, {upper * scale:+.{digits}f}]"


def performance(samples):
    return tuple(map(mean, zip(*(measures(sample) for sample in samples), strict=True)))


def measures(row):
    return row["rank"], int(row["rank"] == 1), int(row["rank"] <= 7), row["score"]


def paired(samples, control, identical=False):
    deltas = list(zip(*(tuple(x - y for x, y in zip(measures(a), measures(b), strict=True))
                        for a, b in zip(samples, control, strict=True)), strict=True))
    rank, win, top7, worth = deltas
    return (interval(rank), rate_interval(win, identical), rate_interval(top7, identical), interval(worth))


def paired_cells(effects):
    rank, win, top7, worth = effects
    return f"{fmt(rank)} | {fmt(win, 100, 1)} | {fmt(top7, 100, 1)} | {fmt(worth, .000001, 3)}"


def rate(value):
    return f"{value:.1%}"


def victory(row, field, arm):
    return int(row["fields"][field][arm]["rank"] == 1)


def interpretable(ci):
    return ci[1] is not None and ci[1] > 0


def our_conclusion(data, effects, running):
    lines = []
    pooled = {arm: [interval([mean(measures(row["fields"][field][arm])[metric]
                                    - measures(row["fields"][field]["ours_v2"])[metric]
                                    for field in FIELDS) for row in data]) for metric in range(4)]
              for arm in ARMS[1:]}
    for arm, description in (("copy_winner", "Full winner copying"),
                             ("copy_visible", "Copying auction prices and timing"),
                             ("proven_2", "Starting with `proven_2`")):
        gains = [FIELD_NAMES[f] for f in FIELDS if interpretable(effects[f, arm][1])]
        losses = [FIELD_NAMES[f] for f in FIELDS if effects[f, arm][1][2] < 0]
        detail = []
        if gains:
            detail.append(f"The 95% win-rate interval is above zero for the {', '.join(gains)} "
                          f"rival field{'s' if len(gains) > 1 else ''}.")
        if losses:
            detail.append(f"The 95% win-rate interval is below zero for the {', '.join(losses)} "
                          f"rival field{'s' if len(losses) > 1 else ''}.")
        if detail:
            certainty = " " + " ".join(detail)
        else:
            certainty = " The individual field intervals for wins include zero."
        _, win, top7, _ = pooled[arm]
        lines.append(f"- {description} changed our win chance by {fmt(win, 100, 1)} percentage points "
                     f"and our top-7 chance by {fmt(top7, 100, 1)} points, weighting the five simulated "
                     "fields equally." + certainty)
    viable = [arm for arm in ("proven_2", "copy_visible")
              if (interpretable(pooled[arm][1]) or (pooled[arm][1][0] >= 0 and interpretable(pooled[arm][2])))
              and all(effects[field, arm][1][2] >= 0 and effects[field, arm][2][2] >= 0 for field in FIELDS)]
    best = max(viable, key=lambda arm: pooled[arm][1][0], default=None)
    label = "Interim rule" if running else "Live rule"
    if best == "copy_visible":
        recommendation = ("With `ours_v2`, after a loss test the price and timing rule on the new map's "
                          "comparable outposts. Keep Proven 2 steady if that is the starting setting.")
    else:
        recommendation = ("Keep the prepared starting setting through both breaks, even after a loss. "
                          "Leave winner copying off. The owner selected Proven 2 as the base in the separate rematch.")
    lines.extend(["", f"**{label}.** {recommendation} The copying arms both started with `ours_v2`. "
                  "A count of ten actual code changes needs information beyond the auction log. "
                  "[5 Dec strategy draft](strategy-draft.md)"])
    kept = failed_after_copy = 0
    for row in data:
        for field in FIELDS:
            if row["fields"][field]["ours_v2"]["qualified"]:
                kept += 1
                failed_after_copy += not row["fields"][field]["copy_winner"]["qualified"]
    if kept:
        lines.extend(["", f"Full copying produced a zero-outpost round in {failed_after_copy} of {kept} "
                      "field replays in which `ours_v2` qualified in all three rounds."])
    winner_gaps = []
    for field in FIELDS:
        improvement = effects[field, "copy_winner"][1][0]
        winner_gaps.append((field, improvement))
    if all(v <= 0 for _, v in winner_gaps):
        lines.extend(["", "The full-copy win estimate was at or below the stay estimate in every rival field."])
    elif all(v >= 0 for _, v in winner_gaps):
        lines.extend(["", "The full-copy win estimate was at or above the stay estimate in every rival field."])
    else:
        gains = ", ".join(FIELD_NAMES[f] for f, v in winner_gaps if v > 0)
        losses = ", ".join(FIELD_NAMES[f] for f, v in winner_gaps if v < 0)
        lines.extend(["", f"The full-copy win estimate was positive in {gains} and negative in {losses}. "
                      "The paired field-by-field intervals below show the precision of those reversals."])
    if len(data) >= 2:
        lines.append("")
        for rule, name in (("winner", "winner"), ("top3", "top-three")):
            delta = interval([victory(r, f"{rule}_60", "copy_winner") - victory(r, f"{rule}_60", "ours_v2")
                              - victory(r, f"{rule}_30", "copy_winner") + victory(r, f"{rule}_30", "ours_v2")
                              for r in data])
            lines.append(f"- Raising rival {name} copying from 30% to 60% changed the value of our full-copy arm "
                         f"by {fmt(delta, 100, 1)} percentage points of win chance.")
    return lines


def game(row, field, round_index):
    return row["games"][row["fields"][field]["ours_v2"]["games"][round_index]]


def next_round(row, field, boundary):
    """Compare seats with that same game's former winner and their no-switch replay."""
    arm = row["fields"][field]["ours_v2"]
    initial = game(row, field, boundary)
    played = game(row, field, boundary + 1)
    control = game(row, "stay", boundary + 1)
    winner = initial["ranking"][0]
    copies = arm["copies"][boundary]
    direct = [seat for seat, target in copies if target == winner]
    still_same = [seat for seat in direct if played["bots"][seat] == played["bots"][winner]
                  and played["visible"].get(str(seat)) == played["visible"].get(str(winner))]
    spend = [0] * len(played["scores"])
    control_spend = spend.copy()
    for outcome, totals in ((played, spend), (control, control_spend)):
        for _, owner, price, _ in outcome["auction"]:
            if owner is not None:
                totals[owner] += price
    return dict(changes=len(copies), direct=len(direct), same=len(still_same),
                wins=sum(played["scores"][seat] > played["scores"][winner] for seat in still_same),
                gaps=sum(played["scores"][seat] - played["scores"][winner] for seat in still_same),
                award_gaps=sum(played["outposts"][seat] - played["outposts"][winner] for seat in still_same),
                winner_delta=played["scores"][winner] - control["scores"][winner],
                winner_spend_delta=spend[winner] - control_spend[winner],
                repeated=int(played["places"][winner] == 1),
                control_win=int(control["places"][winner] == 1),
                copier_delta=mean(played["scores"][seat] - control["scores"][seat] for seat, _ in copies)
                if copies else None)


def rivals_section(data):
    intro = ["## What happens when rivals copy", ""]
    rows = {field: [[next_round(row, field, boundary) for row in data] for boundary in range(2)]
            for field in FIELDS if field != "stay"}
    direct_comparison = []
    for field in ("winner_30", "winner_60"):
        part = rows[field][0]
        total = sum(r["same"] for r in part)
        if total:
            beat_original = rate(sum(r["wins"] for r in part) / total)
            direct_comparison.append(f"{beat_original} with {FIELD_NAMES[field].split()[0]} of rivals assigned to copy")
    if direct_comparison:
        intro += ["Rivals who copied the round 1 winner sometimes beat it immediately with the same policy. "
                  "In round 2 their head-to-head win rate was " + " and ".join(direct_comparison) + ".", ""]
    for field, summaries in rows.items():
        first = summaries[0]
        scores = [r["copier_delta"] for r in first if r["copier_delta"] is not None]
        repeat = rate(mean(r["repeated"] for r in first))
        repeat_stay = rate(mean(r["control_win"] for r in first))
        if scores:
            intro.append(f"- **{FIELD_NAMES[field]}**. For rivals who changed policies, the round 2 score changed by "
                         f"{fmt(interval(scores), .000001, 3)} M credits against their own seats in the no-copy replay. "
                         f"The round 1 winner won again {repeat} of the time, versus {repeat_stay} in that replay.")
    intro += ["", "Holding the first six copying seats fixed separates the effect of adding more copies "
              "from the effect of measuring a different set of imitators. In round 2, adding five designated rivals "
              "had the following effects.", "",
              "| Copying rule | First six designated rivals (M) | Round 1 winner (M) |",
              "|---|---:|---:|"]
    for key, name in (("winner", "Winner"), ("top3", "Top three")):
        seats, winners = [], []
        for row in data:
            high = game(row, f"{key}_60", 1)["scores"]
            low = game(row, f"{key}_30", 1)["scores"]
            winner = game(row, "stay", 0)["ranking"][0]
            seats.append(mean(high[s] - low[s] for s in row["switch_order"][:6]))
            winners.append(high[winner] - low[winner])
        intro.append(f"| {name} | {fmt(interval(seats), .000001, 3)} | {fmt(interval(winners), .000001, 3)} |")
    intro += ["", "The copier and winner deltas below compare the same seat on the same second or third map with the "
              "0% field. Copier deltas average the actual changers within each tournament before taking the "
              "interval. Round 3 includes the effects of both changes. The direct head-to-head counts only "
              "rivals who changed to the prior winner's policy and faced the winner still using that policy. "
              "Positive gaps mean copiers scored more than the winner in that round. Winner gaps compare "
              "the incumbent with its own no-copy replay.", "",
              "| Rivals | Next round | Actual changes per tournament | Direct winner copies / same policy | "
              "Direct copies beating original | Direct copy score gap (M) | Outpost gap | Copier vs stay (M) | "
              "Winner vs stay (M) | Winner auction spend vs stay (k) |",
              "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for field, summaries in rows.items():
        for i, part in enumerate(summaries, 2):
            n = sum(r["same"] for r in part)
            direct = sum(r["direct"] for r in part)
            wins = rate(sum(r["wins"] for r in part) / n) if n else "—"
            gap = f"{sum(r['gaps'] for r in part) / n / 1e6:+.3f}" if n else "—"
            posts = f"{sum(r['award_gaps'] for r in part) / n:+.2f}" if n else "—"
            copier = [r["copier_delta"] for r in part if r["copier_delta"] is not None]
            copier_cell = fmt(interval(copier), .000001, 3) if copier else "—"
            winner_delta = fmt(interval([r["winner_delta"] for r in part]), .000001, 3)
            winner_spend = fmt(interval([r["winner_spend_delta"] for r in part]), .001, 1)
            intro.append(f"| {FIELD_NAMES[field]} | {i} | {mean(r['changes'] for r in part):.2f} | {direct} / {n} | "
                         f"{wins} | {gap} | {posts} | {copier_cell} | {winner_delta} | {winner_spend} |")
    intro += ["", "### Do rivals gain over all three rounds?", "",
              "Each comparison follows the same designated rival seats against the no-copy replay, "
              "including a seat whose assigned target already used the same policy.", "",
              "| Rivals | Mean rank change | Top 7 change (pp) | Net worth change (M) |",
              "|---|---:|---:|---:|"]
    for field, (count, _) in list(FIELDS.items())[1:]:
        rank, top7, worth = [], [], []
        for row in data:
            treated, control = cumulative(row, field), cumulative(row, "stay")
            seats = row["switch_order"][:count]
            rank.append(mean(treated[s][0] - control[s][0] for s in seats))
            top7.append(mean(int(treated[s][0] <= 7) - int(control[s][0] <= 7) for s in seats))
            worth.append(mean(treated[s][1] - control[s][1] for s in seats))
        intro.append(f"| {FIELD_NAMES[field]} | {fmt(interval(rank))} | {fmt(interval(top7), 100, 1)} | "
                     f"{fmt(interval(worth), .000001, 3)} |")
    return intro


def cumulative(row, field):
    rounds = [game(row, field, r) for r in range(3)]
    worth = [sum(g["scores"][seat] for g in rounds) for seat in range(20)]
    order = [(not all(g["outposts"][seat] for g in rounds), -score) for seat, score in enumerate(worth)]
    return [(1 + sum(other < place for other in order), score) for place, score in zip(order, worth, strict=True)]


def render(data, metadata, status):
    n = len(data)
    samples = {(f, a): [row["fields"][f][a] for row in data] for f in FIELDS for a in ARMS}
    effects = {(f, a): paired(samples[f, a], samples[f, "ours_v2"],
                              identical=a == "ours_v2" or (a == "switch_proven_2" and FIELDS[f][0] < 10))
               for f in FIELDS for a in ARMS}
    duration = status.get("match_minutes", 0)
    games = sum(len(row["games"]) for row in data)
    line = (f"{n} paired tournaments per rival field, {games:,} distinct simulated matches and "
            f"{duration:.1f} minutes of match wall time.")
    if n < TARGET:
        line += f" The study target was {TARGET} per field."
    if status.get("state") == "running":
        line += " The run is still in progress."
    failures = len(status.get("failed", []))
    if failures:
        unit = "block" if failures == 1 else "blocks"
        line += f" The results exclude {failures} {unit} that timed out."
    lines = ["# Should we copy the winner on Sunday?", "", line, "", "## Our decision", ""]
    lines += our_conclusion(data, effects, status.get("state") == "running")
    _, _, _, own_loss = paired(samples["winner_60", "ours_v2"], samples["stay", "ours_v2"])
    rival_gain = [next_round(row, "top3_30", 0)["copier_delta"] for row in data]
    rival_gain = [gain for gain in rival_gain if gain is not None]
    lines += ["", f"When roughly 60% of rivals copied the winner, keeping `ours_v2` changed our three-round "
              f"score by {fmt(own_loss, .000001, 3)} million credits compared with the field where everyone stayed."]
    if rival_gain:
        lines += ["", f"Rivals who moved to a top-three policy in the 30% field changed their next-round scores "
                  f"by {fmt(interval(rival_gain), .000001, 3)} million credits versus staying. The next-round "
                  "comparisons below show what happens when more rivals copy the same policy."]
    _, switch_win, _, switch_score = effects["winner_60", "switch_proven_2"]
    lines += ["", "In the heavy winner-copy field, switching from v2 to Proven 2 when ten rivals actually changed "
              f"policies moved our three-round score by {fmt(switch_score, .000001, 3)} million credits and first "
              f"place by {fmt(switch_win, 100, 1)} percentage points. The trigger used the simulator's count, "
              "which the auction log only approximates."]
    lines += ["", "## Three-round results", "", "Rank is the final standing out of 20 after summing the three "
              "net-worth scores. A team with a round without an outpost is ranked behind teams that qualified "
              "in every round. A tie gets the same rank. Net worth is in millions of credits (M).", "",
              "| Rival copying | Our rule | Mean rank | First | Top 7 | Mean net worth (M) | All rounds qualified |",
              "|---|---|---:|---:|---:|---:|---:|"]
    for field in FIELDS:
        for arm in ARMS:
            rows = samples[field, arm]
            rank, win, top7, worth = performance(rows)
            qualified = mean(r["qualified"] for r in rows)
            lines.append(f"| {FIELD_NAMES[field]} | {ARM_NAMES[arm]} | {rank:.2f} | {rate(win)} | {rate(top7)} | "
                         f"{worth / 1e6:.3f} | {rate(qualified)} |")
    lines += ["", "### Paired changes versus keeping `ours_v2`", "",
              "Each cell reports the change and its 95% interval. A negative rank change is a better finish. "
              "Win and top-7 changes are in percentage points (pp).", "",
              "| Rival copying | Our rule | Rank | First (pp) | Top 7 (pp) | Net worth (M) |",
              "|---|---|---:|---:|---:|---:|"]
    for field in FIELDS:
        for arm in ARMS[1:]:
            lines.append(f"| {FIELD_NAMES[field]} | {ARM_NAMES[arm]} | {paired_cells(effects[field, arm])} |")
    lines += ["", "### After a round 1 loss", "",
              "These pairs show the cases where the copying arms first had a chance to act. A round 1 tie for "
              "first counted as a win when deciding whether to switch.", "",
              "| Rival copying | Round 1 losses | Full copy first (pp) | Visible copy first (pp) | "
              "Full copy top 7 (pp) | Visible copy top 7 (pp) |",
              "|---|---:|---:|---:|---:|---:|"]
    lost = {i for i, row in enumerate(data) if game(row, "stay", 0)["places"][0] != 1}
    if lost:
        for field in FIELDS:
            base = [samples[field, "ours_v2"][i] for i in lost]
            w, v = (paired([samples[field, arm][i] for i in lost], base)
                    for arm in ("copy_winner", "copy_visible"))
            lines.append(f"| {FIELD_NAMES[field]} | {len(lost)} | {fmt(w[1], 100, 1)} | {fmt(v[1], 100, 1)} | "
                         f"{fmt(w[2], 100, 1)} | {fmt(v[2], 100, 1)} |")
    else:
        lines.append("| All fields | 0 | — | — | — | — |")
    lines += ["", "### What rivals copying costs us when we stay", "",
              "Compared with the same tournament where the rivals stayed. The effect includes changes to the auction "
              "and to trading competition.", "", "| Rivals | Rank | First (pp) | Top 7 (pp) | Net worth (M) |",
              "|---|---:|---:|---:|---:|"]
    for field in list(FIELDS)[1:]:
        effect = paired(samples[field, "ours_v2"], samples["stay", "ours_v2"])
        lines.append(f"| {FIELD_NAMES[field]} | {paired_cells(effect)} |")
    won = [i for i in range(n) if i not in lost]
    if won:
        lines += ["", f"In {len(won)} paired tournaments we won round 1, making our policy the obvious model to "
                  "copy. Here is what rival copying did to our chances in those cases.", "",
                  "| Rivals | First (pp) | Top 7 (pp) | Net worth (M) |",
                  "|---|---:|---:|---:|"]
        base = [samples["stay", "ours_v2"][i] for i in won]
        for field in list(FIELDS)[1:]:
            _, win, top7, worth = paired([samples[field, "ours_v2"][i] for i in won], base)
            lines.append(f"| {FIELD_NAMES[field]} | {fmt(win, 100, 1)} | {fmt(top7, 100, 1)} | "
                         f"{fmt(worth, .000001, 3)} |")
    lines += [""] + rivals_section(data)
    lines += ["", "## How we ran it", ""]
    admitted = metadata.get("admitted", {})
    maps = Counter(spec["map"] for row in data for spec in row["rounds"])
    default_share = maps["default_like"] / (3 * n)
    threshold = []
    for field in ("winner_60", "top3_60"):
        switches = Counter("round 2" if len(result["copies"][0]) >= 10 else "round 3" if len(result["copies"][1]) >= 10
                           else "never" for result in samples[field, "switch_proven_2"])
        threshold.append(f"{FIELD_NAMES[field]} {switches['round 2']}/{switches['round 3']}")
    lines += [f"- **Field.** {len(admitted)} admitted policies filled 19 rival seats. Every admitted policy was "
              "eligible in every tournament, and randomly chosen admitted policies filled any spare seats. "
              "The rivals and the three maps and seeds were shared across all arms and fields. Six or eleven "
              "designated rivals tried to copy at each break. A top-three target was drawn uniformly per seat "
              "and break. A rival that already used the target policy counted as unchanged.",
              f"- **Maps and timing.** Every tournament used three distinct generated maps with 40 outposts each. "
              f"The default-like family accounted for {rate(default_share)} of round draws. Other families followed "
              "the field plan weights. Ticks and lot lengths came from the field plan. The simulator used the public "
              "player feed and 100,000 opening credits, with round length hidden at the start.",
              "- **Switches.** We evaluated both breaks. Full copying gave the imitator a fresh instance of the "
              "winner's policy, including any auction imitation settings. It had more information than an "
              "imitator would have live. The visible rule kept its own trading "
              "policy and picked the closest top-three purchase within a 1.5× traffic and 2× shelf-size ratio. "
              "It waited until the comparable winning bid's fraction of time remaining and could bid up to that "
              "price if its usual auction policy was silent. Added bids preserved 10% of starting cash. The timing "
              "and cap thresholds were design choices for this one imitation rule.",
              f"- **Prepared switch.** This simulated benchmark had access to the actual count of changed rival "
              f"policies at each break. It stayed with `proven_2` once triggered. Round 2 / round 3 switches were "
              f"{', '.join(threshold)} among {n} tournaments per field. It could not trigger below 60%.",
              "- **Intervals.** A paired tournament is the sampling unit. The rank and credit intervals use paired "
              "means, and the main table uses conservative paired bounds for win and top-7 chances. Intervals "
              "apply individually to each comparison. A narrow interval measures sampling "
              "precision for these simulated maps and bots.",
              "- **Live translation.** The copy arms test policy imitation and auction imitation separately. The "
              "live auction log can support the price and timing rule. The study used simulated auction timing. "
              "The live log only gives clues about exact policy copying and when other teams intend to switch.", "",
              "Regenerate with `python3 -m sim.rounds report`. The checkpointed paired rows and input manifest "
              "are in `data/rounds/`.", ""]
    return "\n".join(lines)


def report():
    if not ROWS.exists():
        raise ValueError("No paired rounds results. Run the study first.")
    with ROWS.open("rb") as stream:
        data = list(row_stream(stream))
    if not data:
        raise ValueError("No complete paired rounds blocks yet")
    save_text(DESTINATION, render(data, load_json(META, {}), load_json(STATUS, {})))
    print(f"{DESTINATION.relative_to(ROOT)} | {len(data)} paired tournaments per field")
    return 0
