# Should we copy the winner on Sunday?

10 paired tournaments per rival field, 392 distinct simulated matches and 22.5 minutes of match wall time. The study target was 300 per field. The run is still in progress.

## Our decision

- Full winner copying changed our win chance by -22.0 [-36.2, -7.8] percentage points and our top-7 chance by -32.0 [-52.5, -11.5] points, weighting the five simulated fields equally. The individual field intervals for wins include zero.
- Copying auction prices and timing changed our win chance by -8.0 [-23.4, +7.4] percentage points and our top-7 chance by -2.0 [-10.1, +6.1] points, weighting the five simulated fields equally. The individual field intervals for wins include zero.
- Starting with `proven_2` changed our win chance by -2.0 [-25.8, +21.8] percentage points and our top-7 chance by -2.0 [-6.5, +2.5] points, weighting the five simulated fields equally. The individual field intervals for wins include zero.

**Interim rule.** Start with `ours_v2` and keep it through all three rounds. Leave winner copying off. Use the auction log to track prices and timing. A count of ten actual code changes needs information beyond that log.

- Raising rival winner copying from 30% to 60% changed the value of our full-copy arm by -10.0 [-32.6, +12.6] percentage points of win chance.
- Raising rival top-three copying from 30% to 60% changed the value of our full-copy arm by +0.0 [-47.7, +47.7] percentage points of win chance.

## Three-round results

Rank is the final standing out of 20 after summing the three net-worth scores. A team with a round without an outpost is ranked behind teams that qualified in every round. A tie gets the same rank. Net worth is in millions of credits (M).

| Rival copying | Our rule | Mean rank | First | Top 7 | Mean net worth (M) | All rounds qualified |
|---|---|---:|---:|---:|---:|---:|
| 0% | Ours stays | 2.70 | 40.0% | 90.0% | 9.131 | 100.0% |
| 0% | Proven stays | 2.20 | 60.0% | 90.0% | 9.627 | 100.0% |
| 0% | Copy winner on loss | 4.50 | 0.0% | 80.0% | 7.822 | 100.0% |
| 0% | Copy visible bids on loss | 2.70 | 30.0% | 90.0% | 8.895 | 100.0% |
| 0% | Proven if 10 change | 2.70 | 40.0% | 90.0% | 9.131 | 100.0% |
| 30% winner | Ours stays | 3.20 | 10.0% | 90.0% | 7.833 | 100.0% |
| 30% winner | Proven stays | 3.30 | 20.0% | 90.0% | 8.520 | 100.0% |
| 30% winner | Copy winner on loss | 8.10 | 10.0% | 60.0% | 6.287 | 80.0% |
| 30% winner | Copy visible bids on loss | 3.50 | 10.0% | 90.0% | 7.454 | 100.0% |
| 30% winner | Proven if 10 change | 3.20 | 10.0% | 90.0% | 7.833 | 100.0% |
| 30% top three | Ours stays | 3.00 | 40.0% | 100.0% | 8.095 | 100.0% |
| 30% top three | Proven stays | 3.20 | 30.0% | 90.0% | 8.393 | 100.0% |
| 30% top three | Copy winner on loss | 5.50 | 10.0% | 70.0% | 6.832 | 100.0% |
| 30% top three | Copy visible bids on loss | 3.80 | 20.0% | 90.0% | 7.932 | 100.0% |
| 30% top three | Proven if 10 change | 3.00 | 40.0% | 100.0% | 8.095 | 100.0% |
| 60% winner | Ours stays | 3.40 | 20.0% | 90.0% | 7.236 | 100.0% |
| 60% winner | Proven stays | 3.70 | 20.0% | 90.0% | 7.176 | 100.0% |
| 60% winner | Copy winner on loss | 8.40 | 10.0% | 50.0% | 6.069 | 80.0% |
| 60% winner | Copy visible bids on loss | 3.20 | 30.0% | 90.0% | 7.241 | 100.0% |
| 60% winner | Proven if 10 change | 2.90 | 40.0% | 90.0% | 7.630 | 100.0% |
| 60% top three | Ours stays | 2.80 | 60.0% | 90.0% | 8.200 | 100.0% |
| 60% top three | Proven stays | 2.90 | 30.0% | 90.0% | 8.543 | 100.0% |
| 60% top three | Copy winner on loss | 9.40 | 30.0% | 40.0% | 6.639 | 70.0% |
| 60% top three | Copy visible bids on loss | 3.70 | 40.0% | 90.0% | 7.620 | 100.0% |
| 60% top three | Proven if 10 change | 1.80 | 80.0% | 100.0% | 8.743 | 100.0% |

### Paired changes versus keeping `ours_v2`

Each cell reports the change and its 95% interval. A negative rank change is a better finish. Win and top-7 changes are in percentage points (pp).

| Rival copying | Our rule | Rank | First (pp) | Top 7 (pp) | Net worth (M) |
|---|---|---:|---:|---:|---:|
| 0% | Proven stays | -0.50 [-1.47, +0.47] | +20.0 [-35.9, +62.5] | +0.0 [-33.4, +33.4] | +0.496 [-0.201, +1.192] |
| 0% | Copy winner on loss | +1.80 [+0.05, +3.55] | -40.0 [-71.9, +18.6] | -10.0 [-45.3, +32.0] | -1.309 [-2.143, -0.475] |
| 0% | Copy visible bids on loss | +0.00 [-0.95, +0.95] | -10.0 [-53.8, +40.5] | +0.0 [-33.4, +33.4] | -0.236 [-1.078, +0.606] |
| 0% | Proven if 10 change | +0.00 [+0.00, +0.00] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.000 [+0.000, +0.000] |
| 30% winner | Proven stays | +0.10 [-2.63, +2.83] | +10.0 [-40.5, +53.8] | +0.0 [-43.8, +43.8] | +0.687 [-1.308, +2.682] |
| 30% winner | Copy winner on loss | +4.90 [+0.22, +9.58] | +0.0 [-33.4, +33.4] | -30.0 [-64.0, +24.1] | -1.546 [-2.812, -0.280] |
| 30% winner | Copy visible bids on loss | +0.30 [-0.96, +1.56] | +0.0 [-33.4, +33.4] | +0.0 [-43.8, +43.8] | -0.379 [-0.788, +0.029] |
| 30% winner | Proven if 10 change | +0.00 [+0.00, +0.00] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.000 [+0.000, +0.000] |
| 30% top three | Proven stays | +0.20 [-1.70, +2.10] | -10.0 [-59.2, +45.9] | -10.0 [-45.3, +32.0] | +0.298 [-1.104, +1.699] |
| 30% top three | Copy winner on loss | +2.50 [-0.14, +5.14] | -30.0 [-64.0, +24.1] | -30.0 [-64.0, +24.1] | -1.263 [-2.606, +0.080] |
| 30% top three | Copy visible bids on loss | +0.80 [-0.08, +1.68] | -20.0 [-55.2, +28.6] | -10.0 [-45.3, +32.0] | -0.163 [-0.661, +0.334] |
| 30% top three | Proven if 10 change | +0.00 [+0.00, +0.00] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.000 [+0.000, +0.000] |
| 60% winner | Proven stays | +0.30 [-1.09, +1.69] | +0.0 [-43.8, +43.8] | +0.0 [-33.4, +33.4] | -0.060 [-0.875, +0.756] |
| 60% winner | Copy winner on loss | +5.00 [+0.45, +9.55] | -10.0 [-45.3, +32.0] | -40.0 [-71.9, +18.6] | -1.167 [-2.251, -0.084] |
| 60% winner | Copy visible bids on loss | -0.20 [-1.31, +0.91] | +10.0 [-32.0, +45.3] | +0.0 [-33.4, +33.4] | +0.005 [-0.606, +0.616] |
| 60% winner | Proven if 10 change | -0.50 [-1.73, +0.73] | +20.0 [-28.6, +55.2] | +0.0 [-33.4, +33.4] | +0.394 [-0.331, +1.119] |
| 60% top three | Proven stays | +0.10 [-2.32, +2.52] | -30.0 [-70.4, +30.5] | +0.0 [-43.8, +43.8] | +0.343 [-1.027, +1.714] |
| 60% top three | Copy winner on loss | +6.60 [+1.11, +12.09] | -30.0 [-64.0, +24.1] | -50.0 [-78.9, +12.4] | -1.560 [-3.150, +0.029] |
| 60% top three | Copy visible bids on loss | +0.90 [-2.14, +3.94] | -20.0 [-55.2, +28.6] | +0.0 [-43.8, +43.8] | -0.579 [-2.121, +0.962] |
| 60% top three | Proven if 10 change | -1.00 [-3.05, +1.05] | +20.0 [-28.6, +55.2] | +10.0 [-32.0, +45.3] | +0.543 [-0.356, +1.442] |

### After a round 1 loss

These pairs show the cases where the copying arms first had a chance to act. A round 1 tie for first counted as a win when deciding whether to switch.

| Rival copying | Round 1 losses | Full copy first (pp) | Visible copy first (pp) | Full copy top 7 (pp) | Visible copy top 7 (pp) |
|---|---:|---:|---:|---:|---:|
| 0% | 6 | -33.3 [-73.6, +37.4] | +0.0 [-58.8, +58.8] | -16.7 [-61.2, +43.1] | +0.0 [-45.6, +45.6] |
| 30% winner | 6 | +0.0 [-45.6, +45.6] | +0.0 [-45.6, +45.6] | -50.0 [-83.8, +29.3] | +0.0 [-58.8, +58.8] |
| 30% top three | 6 | -16.7 [-61.2, +43.1] | +0.0 [-45.6, +45.6] | -50.0 [-83.8, +29.3] | -16.7 [-61.2, +43.1] |
| 60% winner | 6 | -16.7 [-61.2, +43.1] | +0.0 [-45.6, +45.6] | -66.7 [-91.8, +19.2] | +0.0 [-45.6, +45.6] |
| 60% top three | 6 | -33.3 [-73.6, +37.4] | -16.7 [-61.2, +43.1] | -66.7 [-91.8, +19.2] | +0.0 [-58.8, +58.8] |

### What rivals copying costs us when we stay

Compared with the same tournament where the rivals stayed. The effect includes changes to the auction and to trading competition.

| Rivals | Rank | First (pp) | Top 7 (pp) | Net worth (M) |
|---|---:|---:|---:|---:|
| 30% winner | +0.50 [-0.53, +1.53] | -30.0 [-64.0, +24.1] | +0.0 [-33.4, +33.4] | -1.298 [-2.228, -0.369] |
| 30% top three | +0.30 [-1.01, +1.61] | +0.0 [-43.8, +43.8] | +10.0 [-32.0, +45.3] | -1.036 [-2.119, +0.047] |
| 60% winner | +0.70 [-0.95, +2.35] | -20.0 [-55.2, +28.6] | +0.0 [-33.4, +33.4] | -1.895 [-2.942, -0.848] |
| 60% top three | +0.10 [-2.67, +2.87] | +20.0 [-35.9, +62.5] | +0.0 [-43.8, +43.8] | -0.932 [-3.152, +1.289] |

In 4 paired tournaments we won round 1, making our policy the obvious model to copy. Here is what rival copying did to our chances in those cases.

| Rivals | First (pp) | Top 7 (pp) | Net worth (M) |
|---|---:|---:|---:|
| 30% winner | -25.0 [-74.1, +51.9] | +0.0 [-55.7, +55.7] | -2.045 [-3.266, -0.823] |
| 30% top three | +25.0 [-51.9, +74.1] | +0.0 [-55.7, +55.7] | -0.971 [-2.035, +0.094] |
| 60% winner | -25.0 [-74.1, +51.9] | +0.0 [-55.7, +55.7] | -2.541 [-4.066, -1.016] |
| 60% top three | +50.0 [-43.0, +87.3] | +0.0 [-55.7, +55.7] | -0.605 [-2.269, +1.059] |

## What happens when rivals copy

Rivals who copied the round 1 winner sometimes beat it immediately with the same policy. In round 2 their head-to-head win rate was 53.6% with 30% of rivals assigned to copy and 63.5% with 60% of rivals assigned to copy.

- **30% winner**. For rivals who changed policies, the round 2 score changed by +0.257 [-0.110, +0.624] M credits against their own seats in the no-copy replay. The round 1 winner won again 0.0% of the time, versus 10.0% in that replay.
- **30% top three**. For rivals who changed policies, the round 2 score changed by +0.368 [+0.132, +0.603] M credits against their own seats in the no-copy replay. The round 1 winner won again 0.0% of the time, versus 10.0% in that replay.
- **60% winner**. For rivals who changed policies, the round 2 score changed by +0.092 [-0.281, +0.465] M credits against their own seats in the no-copy replay. The round 1 winner won again 0.0% of the time, versus 10.0% in that replay.
- **60% top three**. For rivals who changed policies, the round 2 score changed by +0.352 [+0.173, +0.531] M credits against their own seats in the no-copy replay. The round 1 winner won again 30.0% of the time, versus 10.0% in that replay.

Holding the first six copying seats fixed separates the effect of adding more copies from the effect of measuring a different set of imitators. In round 2, adding five designated rivals had the following effects.

| Copying rule | First six designated rivals (M) | Round 1 winner (M) |
|---|---:|---:|
| Winner | -0.319 [-0.538, -0.100] | -0.720 [-1.624, +0.184] |
| Top three | -0.004 [-0.208, +0.200] | +0.440 [-0.135, +1.015] |

The copier and winner deltas below compare the same seat on the same second or third map with the 0% field. Copier deltas average the actual changers within each tournament before taking the interval. Round 3 includes the effects of both changes. The direct head-to-head counts only rivals who changed to the prior winner's policy and faced the winner still using that policy. Positive gaps mean copiers scored more than the winner in that round. Winner gaps compare the incumbent with its own no-copy replay.

| Rivals | Next round | Actual changes per tournament | Direct winner copies / same policy | Direct copies beating original | Direct copy score gap (M) | Outpost gap | Copier vs stay (M) | Winner vs stay (M) | Winner auction spend vs stay (k) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 30% winner | 2 | 5.60 | 56 / 56 | 53.6% | +0.162 | +0.07 | +0.257 [-0.110, +0.624] | -0.617 [-1.208, -0.027] | -11.8 [-27.6, +4.0] |
| 30% winner | 3 | 3.00 | 30 / 30 | 43.3% | +0.019 | +0.00 | +0.261 [-0.467, +0.989] | +0.272 [-1.008, +1.551] | +3.6 [-22.8, +29.9] |
| 30% top three | 2 | 5.50 | 12 / 8 | 37.5% | -0.375 | -0.12 | +0.368 [+0.132, +0.603] | -0.132 [-1.223, +0.959] | +0.2 [-11.7, +12.0] |
| 30% top three | 3 | 3.90 | 13 / 13 | 53.8% | +0.086 | +0.08 | +0.631 [+0.207, +1.054] | -0.338 [-1.177, +0.502] | +0.1 [-19.7, +19.8] |
| 60% winner | 2 | 10.40 | 104 / 104 | 63.5% | +0.603 | +0.35 | +0.092 [-0.281, +0.465] | -1.337 [-2.227, -0.447] | -17.0 [-34.1, +0.2] |
| 60% winner | 3 | 6.60 | 66 / 66 | 48.5% | +0.443 | +0.11 | +0.239 [-0.273, +0.750] | -0.237 [-1.749, +1.275] | -4.8 [-20.9, +11.2] |
| 60% top three | 2 | 10.20 | 25 / 16 | 12.5% | -0.509 | -0.25 | +0.352 [+0.173, +0.531] | +0.308 [-0.362, +0.978] | -0.5 [-14.5, +13.6] |
| 60% top three | 3 | 8.10 | 22 / 13 | 30.8% | -0.267 | -0.23 | +0.456 [+0.197, +0.714] | +0.510 [-0.827, +1.846] | +6.1 [-17.7, +30.0] |

### Do rivals gain over all three rounds?

Each comparison follows the same designated rival seats against the no-copy replay, including a seat whose assigned target already used the same policy.

| Rivals | Mean rank change | Top 7 change (pp) | Net worth change (M) |
|---|---:|---:|---:|
| 30% winner | -1.98 [-3.00, -0.97] | +8.3 [-4.5, +21.2] | +0.562 [-0.015, +1.139] |
| 30% top three | -2.35 [-3.37, -1.33] | +10.0 [+3.8, +16.2] | +1.070 [+0.582, +1.559] |
| 60% winner | -0.75 [-1.26, -0.24] | -0.9 [-6.6, +4.8] | +0.256 [-0.211, +0.723] |
| 60% top three | -0.96 [-1.83, -0.09] | -0.9 [-8.1, +6.2] | +0.676 [+0.311, +1.040] |

## How we ran it

- **Field.** 15 admitted policies filled 19 rival seats. Every admitted policy was eligible in every tournament, and randomly chosen admitted policies filled any spare seats. The rivals and the three maps and seeds were shared across all arms and fields. Six or eleven designated rivals tried to copy at each break. A top-three target was drawn uniformly per seat and break. A rival that already used the target policy counted as unchanged.
- **Maps and timing.** Every tournament used three distinct generated maps with 40 outposts each. The default-like family accounted for 53.3% of round draws. Other families followed the field plan weights. Ticks and lot lengths came from the field plan. The simulator used the public player feed and 100,000 opening credits, with round length hidden at the start.
- **Switches.** We evaluated both breaks. Full copying gave the imitator a fresh instance of the winner's policy, including any auction imitation settings. It had more information than an imitator would have live. The visible rule kept its own trading policy and picked the closest top-three purchase within a 1.5× traffic and 2× shelf-size ratio. It waited until the comparable winning bid's fraction of time remaining and could bid up to that price if its usual auction policy was silent. Added bids preserved 10% of starting cash. The timing and cap thresholds were design choices for this one imitation rule.
- **Prepared switch.** This simulated benchmark had access to the actual count of changed rival policies at each break. It stayed with `proven_2` once triggered. Round 2 / round 3 switches were 60% winner 10/0, 60% top three 8/0 among 10 tournaments per field. It could not trigger below 60%.
- **Intervals.** A paired tournament is the sampling unit. The rank and credit intervals use paired means, and the main table uses conservative paired bounds for win and top-7 chances. Intervals apply individually to each comparison. A narrow interval measures sampling precision for these simulated maps and bots.
- **Live translation.** The copy arms test policy imitation and auction imitation separately. The live auction log can support the price and timing rule. It only gives clues about exact policy copying and when other teams intend to switch.

Regenerate with `python3 -m sim.rounds report`. The checkpointed paired rows and input manifest are in `data/rounds/`.
