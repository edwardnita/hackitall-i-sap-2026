# Astra vs Opus · Defender round 1

Astra stays in `sim/policies/ours.py`. The Sunday mean and head-to-head differences were inside the noise, and Astra had the stronger Sunday lower tail. Opus led on robustness mean, P10 and win rate. Opus fell 0.1177 short of Astra’s Sunday P10 against an allowed drop of 0.01, and went without an outpost twice. Astra also missed an outpost once, so both versions fell short of the defender brief’s zero-DNQ requirement.

## Paired holdout

Each bot played the same 1,800 cells with identical game and map seeds, the checked-out rival field, and eight workers. Mean and P10 use final net worth divided by the best rival’s, capped at 2 per match. A qualified bot tied for the best net worth counts as a win. Opus completed its round and its imported policy matches the saved copy byte for byte. [Holdout spec](../../sim/experiments/gauntlet_holdout.json) · [Raw scores](../../data/tournaments/duel_round1)

| Bot | Sunday no outpost | Sunday mean | Sunday P10 | Sunday win rate | Robustness no outpost | Robustness mean | Robustness P10 | Robustness win rate |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| v0 | 0/1,260 | 1.1326 | 0.4372 | 43.1% | 2/540 | 0.9304 | 0.2327 | 33.5% |
| Astra | 0/1,260 | 1.4262 | 0.7084 | 73.7% | 1/540 | 1.0080 | 0.1152 | 42.0% |
| Opus | 0/1,260 | 1.4255 | 0.5907 | 73.2% | 2/540 | 1.3218 | 0.6202 | 65.7% |

- Sunday’s paired mean difference (Astra − Opus) was **+0.0007** with a per-match paired standard error of 0.0090 and a 95% map-cluster bootstrap interval of **[−0.0236, +0.0275]**.
- The robustness paired mean difference was **−0.3139** with a per-match paired standard error of 0.0262 and a 95% map-cluster bootstrap interval of **[−0.3666, −0.2608]**. Opus led the robustness mean in all five fields. All DNQs came from two scarce parallel mirror cells. Both bots missed cell 1173, and Opus also missed cell 1735.

The intervals resample paired match groups by map in each slice, with 10,000 draws over 24 Sunday maps and 72 robustness maps.

## Head-to-head

Astra finished above Opus **64–56**, with zero ties and zero DNQs for either bot. Astra’s average lead was **14,247 credits** per match (paired standard error 161,118) and the two-sided sign test gave **p = 0.523**. With Astra first in tick order it went 39–21. With Opus first, Astra went 25–35. Astra won the full field 64 times and Opus 55 times.

The 120 matches each used a distinct map, with ten maps per profile, 20 teams, 38 outposts, 500 ticks, and sequential auctions. Each bot took the first and last tick positions 60 times. The other seats used the usual mixed field with one rotating rival seat given to the second challenger. Lot lengths and horizon announcements were balanced across the two tick orders. [Head-to-head runner](../../sim/duel.py) · [Match rows](../../data/tournaments/duel_round1/head-to-head.jsonl)

## What changed

### Astra

- Reserved auction slots for productive remaining sites, split bids by expected earnings, and added a fallback when a storeless team was outbid in a scarce parallel batch.
- Repriced the second-site reserve using observed first-shop traffic, funded the shortest profitable opening orders, and used early sales to fund renewals. [Astra notebook](lab-notebook.md#experiment-1--reserve-auction-slots-for-productive-sites--kept-as-ours_v1)

### Opus

- Filtered lots by their value rank among the remaining sites, capped selective opening bids at half of cash, and exempted storeless teams when qualification was urgent.
- Refit the reservation price when unsold stock exposed overestimated demand and set a rating-building price floor 15% below the monopoly price. [Opus notebook](../../.arena/opus/docs/reviews/lab-notebook.md#opus-round-1)

## Reproduction

The full simulation took about 43 minutes with eight workers. All eight `sim.test_ours` checks passed on the retained Astra policy. The workspace’s scheduled autosaves captured intermediate match files during the run. The links above point to the completed results.

```sh
for challenger in ours_v0 ours ours_opus1; do
  python3 -m sim.gauntlet sim/experiments/gauntlet_holdout.json --workers 8 \
    --challenger "$challenger" --output "data/tournaments/duel_round1/$challenger.jsonl"
done
python3 -m sim.duel --workers 8 --output data/tournaments/duel_round1/head-to-head.jsonl
```

The exact Astra revision is frozen as `ours_v2` for replay after `ours` changes. [Saved Astra policy](../../sim/policies/versions/ours_v2.py)
