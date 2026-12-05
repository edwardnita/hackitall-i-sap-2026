# Should we copy the winner on Sunday?

19 paired tournaments per rival field, 768 distinct simulated matches and 49.6 minutes of match wall time. The study target was 300 per field. The run is still in progress. The results exclude 1 block that timed out.

## Our decision

- Full winner copying changed our win chance by -27.4 [-38.6, -16.1] percentage points and our top-7 chance by -25.3 [-38.8, -11.7] points, weighting the five simulated fields equally. The win rate fell in 0% with a 95% interval below zero.
- Copying auction prices and timing changed our win chance by -18.9 [-32.4, -5.5] percentage points and our top-7 chance by -4.2 [-10.3, +1.9] points, weighting the five simulated fields equally. The individual field intervals for wins include zero.
- Starting with `proven_2` changed our win chance by +5.3 [-10.1, +20.6] percentage points and our top-7 chance by +0.0 [-3.2, +3.2] points, weighting the five simulated fields equally. The individual field intervals for wins include zero.

**Interim rule.** Keep the prepared starting setting through both breaks, even after a loss. Leave winner copying off. The owner selected Proven 2 as the base in the separate rematch. The copying arms both started with `ours_v2`. A count of ten actual code changes needs information beyond the auction log. [5 Dec strategy draft](strategy-draft.md)

Full copying produced a zero-outpost round in 8 of 95 field replays in which `ours_v2` qualified in all three rounds.

- Raising rival winner copying from 30% to 60% changed the value of our full-copy arm by +0.0 [-22.7, +22.7] percentage points of win chance.
- Raising rival top-three copying from 30% to 60% changed the value of our full-copy arm by +15.8 [-13.2, +44.8] percentage points of win chance.

## Three-round results

Rank is the final standing out of 20 after summing the three net-worth scores. A team with a round without an outpost is ranked behind teams that qualified in every round. A tie gets the same rank. Net worth is in millions of credits (M).

| Rival copying | Our rule | Mean rank | First | Top 7 | Mean net worth (M) | All rounds qualified |
|---|---|---:|---:|---:|---:|---:|
| 0% | Ours stays | 2.21 | 52.6% | 94.7% | 8.943 | 100.0% |
| 0% | Proven stays | 1.84 | 68.4% | 94.7% | 9.472 | 100.0% |
| 0% | Copy winner on loss | 4.32 | 5.3% | 84.2% | 7.594 | 100.0% |
| 0% | Copy visible bids on loss | 2.74 | 26.3% | 89.5% | 8.559 | 100.0% |
| 0% | Proven if 10 change | 2.21 | 52.6% | 94.7% | 8.943 | 100.0% |
| 30% winner | Ours stays | 2.47 | 31.6% | 94.7% | 7.837 | 100.0% |
| 30% winner | Proven stays | 2.26 | 52.6% | 94.7% | 8.402 | 100.0% |
| 30% winner | Copy winner on loss | 6.58 | 15.8% | 73.7% | 6.373 | 89.5% |
| 30% winner | Copy visible bids on loss | 3.11 | 10.5% | 94.7% | 7.348 | 100.0% |
| 30% winner | Proven if 10 change | 2.47 | 31.6% | 94.7% | 7.837 | 100.0% |
| 30% top three | Ours stays | 2.42 | 47.4% | 100.0% | 7.922 | 100.0% |
| 30% top three | Proven stays | 2.58 | 52.6% | 94.7% | 8.225 | 100.0% |
| 30% top three | Copy winner on loss | 5.42 | 10.5% | 68.4% | 6.730 | 100.0% |
| 30% top three | Copy visible bids on loss | 3.32 | 26.3% | 94.7% | 7.709 | 100.0% |
| 30% top three | Proven if 10 change | 2.42 | 47.4% | 100.0% | 7.922 | 100.0% |
| 60% winner | Ours stays | 3.26 | 26.3% | 94.7% | 7.116 | 100.0% |
| 60% winner | Proven stays | 2.84 | 31.6% | 94.7% | 7.552 | 100.0% |
| 60% winner | Copy winner on loss | 7.32 | 10.5% | 63.2% | 5.881 | 84.2% |
| 60% winner | Copy visible bids on loss | 3.32 | 21.1% | 89.5% | 7.125 | 100.0% |
| 60% winner | Proven if 10 change | 2.74 | 36.8% | 94.7% | 7.590 | 100.0% |
| 60% top three | Ours stays | 2.84 | 47.4% | 89.5% | 7.543 | 100.0% |
| 60% top three | Proven stays | 2.84 | 26.3% | 94.7% | 7.916 | 100.0% |
| 60% top three | Copy winner on loss | 7.00 | 26.3% | 57.9% | 6.541 | 84.2% |
| 60% top three | Copy visible bids on loss | 4.05 | 26.3% | 84.2% | 7.025 | 100.0% |
| 60% top three | Proven if 10 change | 2.42 | 57.9% | 100.0% | 7.882 | 100.0% |

### Paired changes versus keeping `ours_v2`

Each cell reports the change and its 95% interval. A negative rank change is a better finish. Win and top-7 changes are in percentage points (pp).

| Rival copying | Our rule | Rank | First (pp) | Top 7 (pp) | Net worth (M) |
|---|---|---:|---:|---:|---:|
| 0% | Proven stays | -0.37 [-1.11, +0.37] | +15.8 [-24.5, +49.5] | +0.0 [-20.9, +20.9] | +0.530 [+0.046, +1.014] |
| 0% | Copy winner on loss | +2.11 [+1.05, +3.16] | -47.4 [-70.8, -4.2] | -10.5 [-35.1, +18.4] | -1.348 [-1.973, -0.723] |
| 0% | Copy visible bids on loss | +0.53 [-0.39, +1.44] | -26.3 [-56.3, +14.6] | -5.3 [-28.5, +20.1] | -0.383 [-0.842, +0.076] |
| 0% | Proven if 10 change | +0.00 [+0.00, +0.00] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.000 [+0.000, +0.000] |
| 30% winner | Proven stays | -0.21 [-1.54, +1.12] | +21.1 [-17.9, +51.2] | +0.0 [-27.7, +27.7] | +0.564 [-0.440, +1.569] |
| 30% winner | Copy winner on loss | +4.11 [+1.40, +6.81] | -15.8 [-41.1, +16.1] | -21.1 [-46.7, +13.4] | -1.465 [-2.311, -0.618] |
| 30% winner | Copy visible bids on loss | +0.63 [-0.11, +1.37] | -21.1 [-46.7, +13.4] | +0.0 [-27.7, +27.7] | -0.489 [-0.757, -0.221] |
| 30% winner | Proven if 10 change | +0.00 [+0.00, +0.00] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.000 [+0.000, +0.000] |
| 30% top three | Proven stays | +0.16 [-0.95, +1.26] | +5.3 [-36.2, +44.5] | -5.3 [-28.5, +20.1] | +0.304 [-0.416, +1.023] |
| 30% top three | Copy winner on loss | +3.00 [+1.31, +4.69] | -36.8 [-61.8, +3.5] | -31.6 [-57.0, +7.1] | -1.191 [-2.012, -0.370] |
| 30% top three | Copy visible bids on loss | +0.89 [+0.18, +1.61] | -21.1 [-51.2, +17.9] | -5.3 [-28.5, +20.1] | -0.213 [-0.583, +0.158] |
| 30% top three | Proven if 10 change | +0.00 [+0.00, +0.00] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.000 [+0.000, +0.000] |
| 60% winner | Proven stays | -0.42 [-1.61, +0.76] | +5.3 [-30.3, +38.6] | +0.0 [-20.9, +20.9] | +0.436 [-0.239, +1.111] |
| 60% winner | Copy winner on loss | +4.05 [+1.38, +6.72] | -15.8 [-45.9, +21.0] | -31.6 [-57.0, +7.1] | -1.236 [-1.945, -0.526] |
| 60% winner | Copy visible bids on loss | +0.05 [-0.67, +0.78] | -5.3 [-34.3, +26.0] | -5.3 [-28.5, +20.1] | +0.008 [-0.453, +0.469] |
| 60% winner | Proven if 10 change | -0.53 [-1.35, +0.30] | +10.5 [-27.6, +44.2] | +0.0 [-20.9, +20.9] | +0.474 [-0.007, +0.955] |
| 60% top three | Proven stays | +0.00 [-1.62, +1.62] | -21.1 [-57.0, +23.7] | +5.3 [-26.0, +34.3] | +0.373 [-0.420, +1.166] |
| 60% top three | Copy winner on loss | +4.16 [+1.09, +7.23] | -21.1 [-46.7, +13.4] | -31.6 [-57.0, +7.1] | -1.003 [-1.898, -0.108] |
| 60% top three | Copy visible bids on loss | +1.21 [-0.46, +2.88] | -21.1 [-46.7, +13.4] | -5.3 [-38.6, +30.3] | -0.519 [-1.310, +0.272] |
| 60% top three | Proven if 10 change | -0.42 [-1.50, +0.66] | +10.5 [-18.4, +35.1] | +10.5 [-18.4, +35.1] | +0.339 [-0.137, +0.814] |

### After a round 1 loss

These pairs show the cases where the copying arms first had a chance to act. A round 1 tie for first counted as a win when deciding whether to switch.

| Rival copying | Round 1 losses | Full copy first (pp) | Visible copy first (pp) | Full copy top 7 (pp) | Visible copy top 7 (pp) |
|---|---:|---:|---:|---:|---:|
| 0% | 13 | -46.2 [-73.6, +7.0] | -30.8 [-66.4, +22.1] | -15.4 [-46.4, +24.2] | -7.7 [-37.8, +26.7] |
| 30% winner | 13 | -23.1 [-54.1, +20.8] | -23.1 [-54.1, +20.8] | -30.8 [-61.1, +16.7] | +0.0 [-36.7, +36.7] |
| 30% top three | 13 | -30.8 [-61.1, +16.7] | -15.4 [-52.9, +30.7] | -46.2 [-73.6, +7.0] | -7.7 [-37.8, +26.7] |
| 60% winner | 13 | -15.4 [-52.9, +30.7] | -7.7 [-37.8, +26.7] | -46.2 [-73.6, +7.0] | -7.7 [-37.8, +26.7] |
| 60% top three | 13 | -23.1 [-54.1, +20.8] | -15.4 [-46.4, +24.2] | -38.5 [-67.6, +12.1] | -7.7 [-50.4, +39.3] |

### What rivals copying costs us when we stay

Compared with the same tournament where the rivals stayed. The effect includes changes to the auction and to trading competition.

| Rivals | Rank | First (pp) | Top 7 (pp) | Net worth (M) |
|---|---:|---:|---:|---:|
| 30% winner | +0.26 [-0.49, +1.01] | -21.1 [-54.5, +21.2] | +0.0 [-20.9, +20.9] | -1.105 [-1.738, -0.472] |
| 30% top three | +0.21 [-0.59, +1.01] | -5.3 [-34.3, +26.0] | +5.3 [-20.1, +28.5] | -1.021 [-1.686, -0.356] |
| 60% winner | +1.05 [-0.24, +2.34] | -26.3 [-59.3, +17.7] | +0.0 [-20.9, +20.9] | -1.826 [-2.493, -1.159] |
| 60% top three | +0.63 [-0.94, +2.21] | -5.3 [-41.9, +33.6] | -5.3 [-34.3, +26.0] | -1.399 [-2.604, -0.194] |

In 6 paired tournaments we won round 1, making our policy the obvious model to copy. Here is what rival copying did to our chances in those cases.

| Rivals | First (pp) | Top 7 (pp) | Net worth (M) |
|---|---:|---:|---:|
| 30% winner | -33.3 [-73.6, +37.4] | +0.0 [-45.6, +45.6] | -2.164 [-3.143, -1.184] |
| 30% top three | +16.7 [-43.1, +61.2] | +0.0 [-45.6, +45.6] | -1.315 [-2.355, -0.274] |
| 60% winner | -33.3 [-73.6, +37.4] | +0.0 [-45.6, +45.6] | -2.787 [-3.724, -1.850] |
| 60% top three | +16.7 [-53.0, +71.2] | +0.0 [-45.6, +45.6] | -1.756 [-3.897, +0.386] |

## What happens when rivals copy

Rivals who copied the round 1 winner sometimes beat it immediately with the same policy. In round 2 their head-to-head win rate was 45.7% with 30% of rivals assigned to copy and 62.8% with 60% of rivals assigned to copy.

- **30% winner**. For rivals who changed policies, the round 2 score changed by +0.468 [+0.163, +0.772] M credits against their own seats in the no-copy replay. The round 1 winner won again 0.0% of the time, versus 10.5% in that replay.
- **30% top three**. For rivals who changed policies, the round 2 score changed by +0.570 [+0.335, +0.804] M credits against their own seats in the no-copy replay. The round 1 winner won again 5.3% of the time, versus 10.5% in that replay.
- **60% winner**. For rivals who changed policies, the round 2 score changed by +0.256 [-0.008, +0.519] M credits against their own seats in the no-copy replay. The round 1 winner won again 0.0% of the time, versus 10.5% in that replay.
- **60% top three**. For rivals who changed policies, the round 2 score changed by +0.456 [+0.315, +0.597] M credits against their own seats in the no-copy replay. The round 1 winner won again 15.8% of the time, versus 10.5% in that replay.

Holding the first six copying seats fixed separates the effect of adding more copies from the effect of measuring a different set of imitators. In round 2, adding five designated rivals had the following effects.

| Copying rule | First six designated rivals (M) | Round 1 winner (M) |
|---|---:|---:|
| Winner | -0.360 [-0.523, -0.198] | -0.625 [-1.079, -0.170] |
| Top three | -0.115 [-0.274, +0.045] | +0.187 [-0.296, +0.671] |

The copier and winner deltas below compare the same seat on the same second or third map with the 0% field. Copier deltas average the actual changers within each tournament before taking the interval. Round 3 includes the effects of both changes. The direct head-to-head counts only rivals who changed to the prior winner's policy and faced the winner still using that policy. Positive gaps mean copiers scored more than the winner in that round. Winner gaps compare the incumbent with its own no-copy replay.

| Rivals | Next round | Actual changes per tournament | Direct winner copies / same policy | Direct copies beating original | Direct copy score gap (M) | Outpost gap | Copier vs stay (M) | Winner vs stay (M) | Winner auction spend vs stay (k) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 30% winner | 2 | 5.53 | 105 / 105 | 45.7% | +0.075 | -0.01 | +0.468 [+0.163, +0.772] | -0.573 [-0.892, -0.254] | -12.1 [-22.4, -1.9] |
| 30% winner | 3 | 3.47 | 66 / 66 | 53.0% | +0.015 | -0.12 | +0.165 [-0.215, +0.545] | +0.072 [-0.639, +0.782] | +7.3 [-9.5, +24.1] |
| 30% top three | 2 | 5.53 | 26 / 22 | 18.2% | -0.510 | -0.09 | +0.570 [+0.335, +0.804] | -0.166 [-0.720, +0.388] | -4.6 [-14.6, +5.5] |
| 30% top three | 3 | 3.89 | 31 / 31 | 51.6% | +0.041 | +0.16 | +0.509 [+0.104, +0.915] | -0.417 [-1.208, +0.375] | +3.7 [-8.1, +15.4] |
| 60% winner | 2 | 10.32 | 196 / 196 | 62.8% | +0.430 | +0.18 | +0.256 [-0.008, +0.519] | -1.198 [-1.645, -0.750] | -19.5 [-29.9, -9.0] |
| 60% winner | 3 | 5.79 | 110 / 110 | 41.8% | +0.259 | +0.00 | +0.163 [-0.156, +0.482] | -0.127 [-0.902, +0.647] | -1.5 [-11.6, +8.7] |
| 60% top three | 2 | 10.32 | 51 / 38 | 28.9% | -0.238 | -0.08 | +0.456 [+0.315, +0.597] | +0.021 [-0.453, +0.495] | -5.3 [-16.0, +5.5] |
| 60% top three | 3 | 7.53 | 44 / 30 | 50.0% | +0.081 | +0.10 | +0.293 [+0.043, +0.543] | +0.321 [-0.384, +1.026] | +4.8 [-9.9, +19.5] |

### Do rivals gain over all three rounds?

Each comparison follows the same designated rival seats against the no-copy replay, including a seat whose assigned target already used the same policy.

| Rivals | Mean rank change | Top 7 change (pp) | Net worth change (M) |
|---|---:|---:|---:|
| 30% winner | -2.13 [-3.05, -1.21] | +9.6 [-1.5, +20.8] | +0.757 [+0.252, +1.263] |
| 30% top three | -2.54 [-3.45, -1.64] | +12.3 [+3.1, +21.5] | +1.195 [+0.723, +1.667] |
| 60% winner | -0.85 [-1.27, -0.42] | -1.4 [-5.1, +2.2] | +0.380 [+0.037, +0.722] |
| 60% top three | -1.06 [-1.57, -0.55] | +1.4 [-3.2, +6.1] | +0.696 [+0.430, +0.963] |

## How we ran it

- **Field.** 15 admitted policies filled 19 rival seats. Every admitted policy was eligible in every tournament, and randomly chosen admitted policies filled any spare seats. The rivals and the three maps and seeds were shared across all arms and fields. Six or eleven designated rivals tried to copy at each break. A top-three target was drawn uniformly per seat and break. A rival that already used the target policy counted as unchanged.
- **Maps and timing.** Every tournament used three distinct generated maps with 40 outposts each. The default-like family accounted for 61.4% of round draws. Other families followed the field plan weights. Ticks and lot lengths came from the field plan. The simulator used the public player feed and 100,000 opening credits, with round length hidden at the start.
- **Switches.** We evaluated both breaks. Full copying gave the imitator a fresh instance of the winner's policy, including any auction imitation settings. It had more information than an imitator would have live. The visible rule kept its own trading policy and picked the closest top-three purchase within a 1.5× traffic and 2× shelf-size ratio. It waited until the comparable winning bid's fraction of time remaining and could bid up to that price if its usual auction policy was silent. Added bids preserved 10% of starting cash. The timing and cap thresholds were design choices for this one imitation rule.
- **Prepared switch.** This simulated benchmark had access to the actual count of changed rival policies at each break. It stayed with `proven_2` once triggered. Round 2 / round 3 switches were 60% winner 17/1, 60% top three 15/0 among 19 tournaments per field. It could not trigger below 60%.
- **Intervals.** A paired tournament is the sampling unit. The rank and credit intervals use paired means, and the main table uses conservative paired bounds for win and top-7 chances. Intervals apply individually to each comparison. A narrow interval measures sampling precision for these simulated maps and bots.
- **Live translation.** The copy arms test policy imitation and auction imitation separately. The live auction log can support the price and timing rule. The study used simulated auction timing. The live log only gives clues about exact policy copying and when other teams intend to switch.

Regenerate with `python3 -m sim.rounds report`. The checkpointed paired rows and input manifest are in `data/rounds/`.
