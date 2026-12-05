# Should we copy the winner on Sunday?

27 paired tournaments per rival field, 1,085 distinct simulated matches and 74.6 minutes of match wall time. The study target was 300 per field. The run is still in progress. The results exclude 1 block that timed out.

## Our decision

- Full winner copying changed our win chance by -25.9 [-36.6, -15.2] percentage points and our top-7 chance by -19.3 [-29.7, -8.9] points, weighting the five simulated fields equally. The 95% win-rate interval is below zero for the 0% rival field.
- Copying auction prices and timing changed our win chance by -15.6 [-26.4, -4.7] percentage points and our top-7 chance by -5.2 [-10.4, +0.0] points, weighting the five simulated fields equally. The individual field intervals for wins include zero.
- Starting with `proven_2` changed our win chance by +3.0 [-10.0, +15.9] percentage points and our top-7 chance by +0.0 [-2.2, +2.2] points, weighting the five simulated fields equally. The individual field intervals for wins include zero.

**Interim rule.** Keep the prepared starting setting through both breaks, even after a loss. Leave winner copying off. The owner selected Proven 2 as the base in the separate rematch. The copying arms both started with `ours_v2`. A count of ten actual code changes needs information beyond the auction log. [5 Dec strategy draft](strategy-draft.md)

Full copying produced a zero-outpost round in 9 of 135 field replays in which `ours_v2` qualified in all three rounds.

The full-copy win estimate was at or below the stay estimate in every rival field.

- Raising rival winner copying from 30% to 60% changed the value of our full-copy arm by +0.0 [-21.9, +21.9] percentage points of win chance.
- Raising rival top-three copying from 30% to 60% changed the value of our full-copy arm by +14.8 [-6.3, +35.9] percentage points of win chance.

When roughly 60% of rivals copied the winner, keeping `ours_v2` changed our three-round score by -1.721 [-2.405, -1.037] million credits compared with the field where everyone stayed.

Rivals who moved to a top-three policy in the 30% field changed their next-round scores by +0.566 [+0.385, +0.747] million credits versus staying. The next-round comparisons below show what happens when more rivals copy the same policy.

## Three-round results

Rank is the final standing out of 20 after summing the three net-worth scores. A team with a round without an outpost is ranked behind teams that qualified in every round. A tie gets the same rank. Net worth is in millions of credits (M).

| Rival copying | Our rule | Mean rank | First | Top 7 | Mean net worth (M) | All rounds qualified |
|---|---|---:|---:|---:|---:|---:|
| 0% | Ours stays | 1.96 | 59.3% | 96.3% | 8.920 | 100.0% |
| 0% | Proven stays | 1.70 | 70.4% | 96.3% | 9.375 | 100.0% |
| 0% | Copy winner on loss | 3.85 | 11.1% | 88.9% | 7.749 | 100.0% |
| 0% | Copy visible bids on loss | 2.44 | 37.0% | 92.6% | 8.678 | 100.0% |
| 0% | Proven if 10 change | 1.96 | 59.3% | 96.3% | 8.920 | 100.0% |
| 30% winner | Ours stays | 2.48 | 37.0% | 96.3% | 7.695 | 100.0% |
| 30% winner | Proven stays | 2.04 | 51.9% | 96.3% | 8.248 | 100.0% |
| 30% winner | Copy winner on loss | 6.07 | 18.5% | 77.8% | 6.445 | 88.9% |
| 30% winner | Copy visible bids on loss | 3.22 | 14.8% | 92.6% | 7.209 | 100.0% |
| 30% winner | Proven if 10 change | 2.48 | 37.0% | 96.3% | 7.695 | 100.0% |
| 30% top three | Ours stays | 2.22 | 48.1% | 100.0% | 7.812 | 100.0% |
| 30% top three | Proven stays | 2.41 | 51.9% | 96.3% | 8.220 | 100.0% |
| 30% top three | Copy winner on loss | 4.63 | 18.5% | 74.1% | 6.880 | 100.0% |
| 30% top three | Copy visible bids on loss | 3.41 | 29.6% | 92.6% | 7.466 | 100.0% |
| 30% top three | Proven if 10 change | 2.22 | 48.1% | 100.0% | 7.812 | 100.0% |
| 60% winner | Ours stays | 2.85 | 33.3% | 96.3% | 7.199 | 100.0% |
| 60% winner | Proven stays | 2.70 | 33.3% | 96.3% | 7.635 | 100.0% |
| 60% winner | Copy winner on loss | 6.00 | 14.8% | 74.1% | 6.067 | 88.9% |
| 60% winner | Copy visible bids on loss | 3.19 | 29.6% | 92.6% | 6.992 | 100.0% |
| 60% winner | Proven if 10 change | 2.48 | 37.0% | 96.3% | 7.528 | 100.0% |
| 60% top three | Ours stays | 3.04 | 40.7% | 92.6% | 7.277 | 100.0% |
| 60% top three | Proven stays | 2.93 | 25.9% | 96.3% | 7.618 | 100.0% |
| 60% top three | Copy winner on loss | 5.85 | 25.9% | 70.4% | 6.645 | 88.9% |
| 60% top three | Copy visible bids on loss | 3.93 | 29.6% | 85.2% | 6.936 | 100.0% |
| 60% top three | Proven if 10 change | 2.56 | 51.9% | 100.0% | 7.533 | 100.0% |

### Paired changes versus keeping `ours_v2`

Each cell reports the change and its 95% interval. A negative rank change is a better finish. Win and top-7 changes are in percentage points (pp).

| Rival copying | Our rule | Rank | First (pp) | Top 7 (pp) | Net worth (M) |
|---|---|---:|---:|---:|---:|
| 0% | Proven stays | -0.26 [-0.81, +0.30] | +11.1 [-21.5, +40.3] | +0.0 [-15.7, +15.7] | +0.455 [+0.081, +0.829] |
| 0% | Copy winner on loss | +1.89 [+1.10, +2.68] | -48.1 [-68.2, -13.0] | -7.4 [-26.4, +13.9] | -1.171 [-1.646, -0.697] |
| 0% | Copy visible bids on loss | +0.48 [-0.19, +1.15] | -22.2 [-49.4, +12.0] | -3.7 [-21.4, +15.1] | -0.242 [-0.667, +0.184] |
| 0% | Proven if 10 change | +0.00 [+0.00, +0.00] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.000 [+0.000, +0.000] |
| 30% winner | Proven stays | -0.44 [-1.43, +0.55] | +14.8 [-19.1, +44.1] | +0.0 [-20.9, +20.9] | +0.554 [-0.194, +1.301] |
| 30% winner | Copy winner on loss | +3.59 [+1.33, +5.85] | -18.5 [-43.1, +11.8] | -18.5 [-39.6, +8.4] | -1.250 [-1.976, -0.524] |
| 30% winner | Copy visible bids on loss | +0.74 [+0.11, +1.37] | -22.2 [-43.6, +6.1] | -3.7 [-25.9, +19.6] | -0.486 [-0.692, -0.280] |
| 30% winner | Proven if 10 change | +0.00 [+0.00, +0.00] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.000 [+0.000, +0.000] |
| 30% top three | Proven stays | +0.19 [-0.58, +0.95] | +3.7 [-30.1, +36.3] | -3.7 [-21.4, +15.1] | +0.408 [-0.125, +0.941] |
| 30% top three | Copy winner on loss | +2.41 [+1.09, +3.72] | -29.6 [-51.2, +1.2] | -25.9 [-47.5, +3.7] | -0.931 [-1.563, -0.299] |
| 30% top three | Copy visible bids on loss | +1.19 [+0.33, +2.04] | -18.5 [-45.7, +14.5] | -7.4 [-26.4, +13.9] | -0.346 [-0.671, -0.021] |
| 30% top three | Proven if 10 change | +0.00 [+0.00, +0.00] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.000 [+0.000, +0.000] |
| 60% winner | Proven stays | -0.15 [-1.13, +0.84] | +0.0 [-32.3, +32.3] | +0.0 [-15.7, +15.7] | +0.436 [-0.224, +1.097] |
| 60% winner | Copy winner on loss | +3.15 [+1.20, +5.09] | -18.5 [-45.7, +14.5] | -22.2 [-43.6, +6.1] | -1.132 [-1.757, -0.506] |
| 60% winner | Copy visible bids on loss | +0.33 [-0.31, +0.97] | -3.7 [-29.3, +23.1] | -3.7 [-21.4, +15.1] | -0.207 [-0.660, +0.247] |
| 60% winner | Proven if 10 change | -0.37 [-0.96, +0.22] | +3.7 [-28.2, +34.4] | +0.0 [-15.7, +15.7] | +0.329 [-0.064, +0.723] |
| 60% top three | Proven stays | -0.11 [-1.50, +1.28] | -14.8 [-47.5, +22.5] | +3.7 [-19.6, +25.9] | +0.341 [-0.301, +0.983] |
| 60% top three | Copy winner on loss | +2.81 [+0.47, +5.16] | -14.8 [-39.1, +14.1] | -22.2 [-43.6, +6.1] | -0.632 [-1.317, +0.053] |
| 60% top three | Copy visible bids on loss | +0.89 [-0.56, +2.34] | -11.1 [-37.9, +19.1] | -7.4 [-33.7, +21.2] | -0.341 [-0.941, +0.259] |
| 60% top three | Proven if 10 change | -0.48 [-1.50, +0.53] | +11.1 [-16.2, +34.9] | +7.4 [-13.9, +26.4] | +0.257 [-0.200, +0.713] |

### After a round 1 loss

These pairs show the cases where the copying arms first had a chance to act. A round 1 tie for first counted as a win when deciding whether to switch.

| Rival copying | Round 1 losses | Full copy first (pp) | Visible copy first (pp) | Full copy top 7 (pp) | Visible copy top 7 (pp) |
|---|---:|---:|---:|---:|---:|
| 0% | 19 | -52.6 [-74.9, -8.3] | -26.3 [-59.3, +17.7] | -10.5 [-35.1, +18.4] | -5.3 [-28.5, +20.1] |
| 30% winner | 19 | -26.3 [-56.3, +14.6] | -26.3 [-52.0, +10.4] | -26.3 [-52.0, +10.4] | -5.3 [-34.3, +26.0] |
| 30% top three | 19 | -26.3 [-52.0, +10.4] | -15.8 [-49.5, +24.5] | -36.8 [-61.8, +3.5] | -10.5 [-35.1, +18.4] |
| 60% winner | 19 | -21.1 [-54.5, +21.2] | -5.3 [-34.3, +26.0] | -31.6 [-57.0, +7.1] | -5.3 [-28.5, +20.1] |
| 60% top three | 19 | -15.8 [-45.9, +21.0] | -5.3 [-38.6, +30.3] | -26.3 [-52.0, +10.4] | -10.5 [-44.2, +27.6] |

### What rivals copying costs us when we stay

Compared with the same tournament where the rivals stayed. The effect includes changes to the auction and to trading competition.

| Rivals | Rank | First (pp) | Top 7 (pp) | Net worth (M) |
|---|---:|---:|---:|---:|
| 30% winner | +0.52 [-0.15, +1.19] | -22.2 [-51.5, +14.0] | +0.0 [-15.7, +15.7] | -1.225 [-1.823, -0.627] |
| 30% top three | +0.26 [-0.36, +0.88] | -11.1 [-37.9, +19.1] | +3.7 [-15.1, +21.4] | -1.108 [-1.636, -0.581] |
| 60% winner | +0.89 [-0.04, +1.82] | -25.9 [-55.0, +11.2] | +0.0 [-15.7, +15.7] | -1.721 [-2.405, -1.037] |
| 60% top three | +1.07 [-0.19, +2.33] | -18.5 [-49.6, +18.4] | -3.7 [-25.9, +19.6] | -1.643 [-2.602, -0.684] |

In 8 paired tournaments we won round 1, making our policy the obvious model to copy. Here is what rival copying did to our chances in those cases.

| Rivals | First (pp) | Top 7 (pp) | Net worth (M) |
|---|---:|---:|---:|
| 30% winner | -50.0 [-81.1, +19.6] | +0.0 [-38.6, +38.6] | -2.548 [-3.672, -1.423] |
| 30% top three | +12.5 [-36.7, +52.1] | +0.0 [-38.6, +38.6] | -1.535 [-2.489, -0.581] |
| 60% winner | -50.0 [-81.1, +19.6] | +0.0 [-38.6, +38.6] | -3.146 [-4.660, -1.633] |
| 60% top three | -12.5 [-66.7, +51.3] | +0.0 [-38.6, +38.6] | -2.301 [-4.509, -0.094] |

## What happens when rivals copy

Rivals who copied the round 1 winner sometimes beat it immediately with the same policy. In round 2 their head-to-head win rate was 45.6% with 30% of rivals assigned to copy and 59.0% with 60% of rivals assigned to copy.

- **30% winner**. For rivals who changed policies, the round 2 score changed by +0.409 [+0.153, +0.665] M credits against their own seats in the no-copy replay. The round 1 winner won again 0.0% of the time, versus 18.5% in that replay.
- **30% top three**. For rivals who changed policies, the round 2 score changed by +0.566 [+0.385, +0.747] M credits against their own seats in the no-copy replay. The round 1 winner won again 18.5% of the time, versus 18.5% in that replay.
- **60% winner**. For rivals who changed policies, the round 2 score changed by +0.273 [+0.070, +0.475] M credits against their own seats in the no-copy replay. The round 1 winner won again 0.0% of the time, versus 18.5% in that replay.
- **60% top three**. For rivals who changed policies, the round 2 score changed by +0.490 [+0.367, +0.612] M credits against their own seats in the no-copy replay. The round 1 winner won again 18.5% of the time, versus 18.5% in that replay.

Holding the first six copying seats fixed separates the effect of adding more copies from the effect of measuring a different set of imitators. In round 2, adding five designated rivals had the following effects.

| Copying rule | First six designated rivals (M) | Round 1 winner (M) |
|---|---:|---:|
| Winner | -0.367 [-0.521, -0.213] | -0.561 [-0.920, -0.203] |
| Top three | -0.158 [-0.280, -0.036] | +0.003 [-0.398, +0.404] |

The copier and winner deltas below compare the same seat on the same second or third map with the 0% field. Copier deltas average the actual changers within each tournament before taking the interval. Round 3 includes the effects of both changes. The direct head-to-head counts only rivals who changed to the prior winner's policy and faced the winner still using that policy. Positive gaps mean copiers scored more than the winner in that round. Winner gaps compare the incumbent with its own no-copy replay.

| Rivals | Next round | Actual changes per tournament | Direct winner copies / same policy | Direct copies beating original | Direct copy score gap (M) | Outpost gap | Copier vs stay (M) | Winner vs stay (M) | Winner auction spend vs stay (k) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 30% winner | 2 | 5.52 | 149 / 149 | 45.6% | -0.006 | +0.01 | +0.409 [+0.153, +0.665] | -0.604 [-0.853, -0.356] | -11.3 [-19.1, -3.6] |
| 30% winner | 3 | 3.33 | 90 / 90 | 46.7% | -0.147 | -0.17 | +0.263 [-0.057, +0.582] | -0.092 [-0.602, +0.418] | +7.4 [-4.7, +19.5] |
| 30% top three | 2 | 5.56 | 43 / 30 | 20.0% | -0.446 | -0.07 | +0.566 [+0.385, +0.747] | -0.113 [-0.524, +0.298] | -0.5 [-10.0, +9.0] |
| 30% top three | 3 | 4.04 | 44 / 42 | 47.6% | -0.059 | +0.10 | +0.547 [+0.246, +0.847] | -0.522 [-1.156, +0.113] | +1.7 [-9.0, +12.5] |
| 60% winner | 2 | 10.30 | 278 / 278 | 59.0% | +0.329 | +0.18 | +0.273 [+0.070, +0.475] | -1.165 [-1.535, -0.796] | -17.6 [-26.3, -9.0] |
| 60% winner | 3 | 5.30 | 143 / 143 | 45.5% | +0.159 | -0.01 | +0.074 [-0.205, +0.352] | -0.030 [-0.606, +0.545] | +0.3 [-10.0, +10.7] |
| 60% top three | 2 | 10.33 | 82 / 55 | 27.3% | -0.303 | -0.13 | +0.490 [+0.367, +0.612] | -0.110 [-0.474, +0.254] | -3.4 [-12.6, +5.8] |
| 60% top three | 3 | 7.15 | 59 / 42 | 52.4% | +0.285 | +0.26 | +0.330 [+0.126, +0.534] | +0.193 [-0.365, +0.751] | +2.4 [-10.5, +15.3] |

### Do rivals gain over all three rounds?

Each comparison follows the same designated rival seats against the no-copy replay, including a seat whose assigned target already used the same policy.

| Rivals | Mean rank change | Top 7 change (pp) | Net worth change (M) |
|---|---:|---:|---:|
| 30% winner | -2.04 [-2.85, -1.23] | +9.9 [+1.8, +17.9] | +0.743 [+0.361, +1.125] |
| 30% top three | -2.44 [-3.12, -1.75] | +13.0 [+6.3, +19.6] | +1.127 [+0.772, +1.481] |
| 60% winner | -0.73 [-1.20, -0.26] | +0.3 [-4.0, +4.6] | +0.370 [+0.064, +0.675] |
| 60% top three | -1.03 [-1.46, -0.60] | +2.7 [-1.0, +6.4] | +0.750 [+0.539, +0.960] |

## How we ran it

- **Field.** 15 admitted policies filled 19 rival seats. Every admitted policy was eligible in every tournament, and randomly chosen admitted policies filled any spare seats. The rivals and the three maps and seeds were shared across all arms and fields. Six or eleven designated rivals tried to copy at each break. A top-three target was drawn uniformly per seat and break. A rival that already used the target policy counted as unchanged.
- **Maps and timing.** Every tournament used three distinct generated maps with 40 outposts each. The default-like family accounted for 64.2% of round draws. Other families followed the field plan weights. Ticks and lot lengths came from the field plan. The simulator used the public player feed and 100,000 opening credits, with round length hidden at the start.
- **Switches.** We evaluated both breaks. Full copying gave the imitator a fresh instance of the winner's policy, including any auction imitation settings. It had more information than an imitator would have live. The visible rule kept its own trading policy and picked the closest top-three purchase within a 1.5× traffic and 2× shelf-size ratio. It waited until the comparable winning bid's fraction of time remaining and could bid up to that price if its usual auction policy was silent. Added bids preserved 10% of starting cash. The timing and cap thresholds were design choices for this one imitation rule.
- **Prepared switch.** This simulated benchmark had access to the actual count of changed rival policies at each break. It stayed with `proven_2` once triggered. Round 2 / round 3 switches were 60% winner 24/1, 60% top three 23/0 among 27 tournaments per field. It could not trigger below 60%.
- **Intervals.** A paired tournament is the sampling unit. The rank and credit intervals use paired means, and the main table uses conservative paired bounds for win and top-7 chances. Intervals apply individually to each comparison. A narrow interval measures sampling precision for these simulated maps and bots.
- **Live translation.** The copy arms test policy imitation and auction imitation separately. The live auction log can support the price and timing rule. The study used simulated auction timing. The live log only gives clues about exact policy copying and when other teams intend to switch.

Regenerate with `python3 -m sim.rounds report`. The checkpointed paired rows and input manifest are in `data/rounds/`.
