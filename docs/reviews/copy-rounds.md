# Should we copy the winner on Sunday?

32 paired tournaments per rival field, 1,259 distinct simulated matches and 90.0 minutes of match wall time. The study target was 300 per field. The results exclude 1 block that timed out.

## Our decision

- Full winner copying changed our win chance by -24.4 [-33.9, -14.9] percentage points and our top-7 chance by -17.5 [-26.6, -8.4] points, weighting the five simulated fields equally. The 95% win-rate interval is below zero for the 0%, 30% top three rival fields.
- Copying auction prices and timing changed our win chance by -15.0 [-24.4, -5.6] percentage points and our top-7 chance by -4.4 [-8.8, +0.0] points, weighting the five simulated fields equally. The individual field intervals for wins include zero.
- Starting with `proven_2` changed our win chance by -0.6 [-13.4, +12.1] percentage points and our top-7 chance by +0.0 [-1.8, +1.8] points, weighting the five simulated fields equally. The individual field intervals for wins include zero.

**Live rule.** Keep the prepared starting setting through both breaks, even after a loss. Leave winner copying off. The owner selected Proven 2 as the base in the separate rematch. The copying arms both started with `ours_v2`. A count of ten actual code changes needs information beyond the auction log. [5 Dec strategy draft](strategy-draft.md)

Full copying produced a zero-outpost round in 9 of 160 field replays in which `ours_v2` qualified in all three rounds.

The full-copy win estimate was at or below the stay estimate in every rival field.

- Raising rival winner copying from 30% to 60% changed the value of our full-copy arm by +3.1 [-16.3, +22.5] percentage points of win chance.
- Raising rival top-three copying from 30% to 60% changed the value of our full-copy arm by +18.8 [-0.6, +38.1] percentage points of win chance.

When roughly 60% of rivals copied the winner, keeping `ours_v2` changed our three-round score by -1.828 [-2.468, -1.188] million credits compared with the field where everyone stayed.

Rivals who moved to a top-three policy in the 30% field changed their next-round scores by +0.532 [+0.361, +0.703] million credits versus staying. The next-round comparisons below show what happens when more rivals copy the same policy.

In the heavy winner-copy field, switching from v2 to Proven 2 when ten rivals actually changed policies moved our three-round score by +0.454 [+0.094, +0.814] million credits and first place by +9.4 [-20.8, +37.0] percentage points. The trigger used the simulator's count, which the auction log only approximates.

## Three-round results

Rank is the final standing out of 20 after summing the three net-worth scores. A team with a round without an outpost is ranked behind teams that qualified in every round. A tie gets the same rank. Net worth is in millions of credits (M).

| Rival copying | Our rule | Mean rank | First | Top 7 | Mean net worth (M) | All rounds qualified |
|---|---|---:|---:|---:|---:|---:|
| 0% | Ours stays | 1.88 | 62.5% | 96.9% | 9.093 | 100.0% |
| 0% | Proven stays | 1.78 | 68.8% | 96.9% | 9.515 | 100.0% |
| 0% | Copy winner on loss | 3.75 | 18.8% | 87.5% | 7.874 | 100.0% |
| 0% | Copy visible bids on loss | 2.31 | 40.6% | 93.8% | 8.865 | 100.0% |
| 0% | Proven if 10 change | 1.88 | 62.5% | 96.9% | 9.093 | 100.0% |
| 30% winner | Ours stays | 2.28 | 43.8% | 96.9% | 7.965 | 100.0% |
| 30% winner | Proven stays | 2.09 | 53.1% | 96.9% | 8.382 | 100.0% |
| 30% winner | Copy winner on loss | 5.50 | 25.0% | 81.2% | 6.718 | 90.6% |
| 30% winner | Copy visible bids on loss | 3.06 | 21.9% | 93.8% | 7.409 | 100.0% |
| 30% winner | Proven if 10 change | 2.28 | 43.8% | 96.9% | 7.965 | 100.0% |
| 30% top three | Ours stays | 2.03 | 56.2% | 100.0% | 8.204 | 100.0% |
| 30% top three | Proven stays | 2.41 | 50.0% | 96.9% | 8.372 | 100.0% |
| 30% top three | Copy winner on loss | 4.25 | 25.0% | 78.1% | 7.262 | 100.0% |
| 30% top three | Copy visible bids on loss | 3.12 | 37.5% | 93.8% | 7.802 | 100.0% |
| 30% top three | Proven if 10 change | 2.03 | 56.2% | 100.0% | 8.204 | 100.0% |
| 60% winner | Ours stays | 2.78 | 34.4% | 96.9% | 7.265 | 100.0% |
| 60% winner | Proven stays | 2.66 | 37.5% | 96.9% | 7.778 | 100.0% |
| 60% winner | Copy winner on loss | 5.50 | 18.8% | 78.1% | 6.240 | 90.6% |
| 60% winner | Copy visible bids on loss | 3.00 | 31.2% | 93.8% | 7.103 | 100.0% |
| 60% winner | Proven if 10 change | 2.31 | 43.8% | 96.9% | 7.719 | 100.0% |
| 60% top three | Ours stays | 2.75 | 46.9% | 93.8% | 7.602 | 100.0% |
| 60% top three | Proven stays | 2.78 | 31.2% | 96.9% | 7.809 | 100.0% |
| 60% top three | Copy winner on loss | 5.34 | 34.4% | 71.9% | 6.835 | 90.6% |
| 60% top three | Copy visible bids on loss | 3.53 | 37.5% | 87.5% | 7.222 | 100.0% |
| 60% top three | Proven if 10 change | 2.44 | 53.1% | 100.0% | 7.710 | 100.0% |

### Paired changes versus keeping `ours_v2`

Each cell reports the change and its 95% interval. A negative rank change is a better finish. Win and top-7 changes are in percentage points (pp).

| Rival copying | Our rule | Rank | First (pp) | Top 7 (pp) | Net worth (M) |
|---|---|---:|---:|---:|---:|
| 0% | Proven stays | -0.09 [-0.61, +0.42] | +6.2 [-22.8, +33.6] | +0.0 [-13.6, +13.6] | +0.422 [+0.064, +0.779] |
| 0% | Copy winner on loss | +1.88 [+1.11, +2.64] | -43.8 [-62.9, -12.7] | -9.4 [-27.0, +10.8] | -1.219 [-1.734, -0.704] |
| 0% | Copy visible bids on loss | +0.44 [-0.13, +1.00] | -21.9 [-46.4, +8.6] | -3.1 [-18.5, +13.1] | -0.228 [-0.590, +0.135] |
| 0% | Proven if 10 change | +0.00 [+0.00, +0.00] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.000 [+0.000, +0.000] |
| 30% winner | Proven stays | -0.19 [-1.09, +0.71] | +9.4 [-22.4, +38.6] | +0.0 [-18.1, +18.1] | +0.417 [-0.257, +1.090] |
| 30% winner | Copy winner on loss | +3.22 [+1.29, +5.15] | -18.8 [-40.9, +8.5] | -15.6 [-34.5, +7.4] | -1.247 [-1.898, -0.596] |
| 30% winner | Copy visible bids on loss | +0.78 [+0.21, +1.35] | -21.9 [-41.4, +3.6] | -3.1 [-22.4, +17.0] | -0.556 [-0.819, -0.293] |
| 30% winner | Proven if 10 change | +0.00 [+0.00, +0.00] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.000 [+0.000, +0.000] |
| 30% top three | Proven stays | +0.38 [-0.32, +1.07] | -6.2 [-36.7, +25.9] | -3.1 [-18.5, +13.1] | +0.167 [-0.368, +0.703] |
| 30% top three | Copy winner on loss | +2.22 [+1.09, +3.35] | -31.2 [-51.1, -3.0] | -21.9 [-41.4, +3.6] | -0.942 [-1.534, -0.349] |
| 30% top three | Copy visible bids on loss | +1.09 [+0.36, +1.83] | -18.8 [-43.2, +10.8] | -6.2 [-22.9, +12.1] | -0.402 [-0.767, -0.038] |
| 30% top three | Proven if 10 change | +0.00 [+0.00, +0.00] | +0.0 [+0.0, +0.0] | +0.0 [+0.0, +0.0] | +0.000 [+0.000, +0.000] |
| 60% winner | Proven stays | -0.12 [-1.03, +0.78] | +3.1 [-28.0, +33.4] | +0.0 [-13.6, +13.6] | +0.514 [-0.068, +1.095] |
| 60% winner | Copy winner on loss | +2.72 [+1.05, +4.39] | -15.6 [-39.9, +12.9] | -18.8 [-38.0, +5.6] | -1.025 [-1.564, -0.486] |
| 60% winner | Copy visible bids on loss | +0.22 [-0.34, +0.77] | -3.1 [-25.5, +20.1] | -3.1 [-18.5, +13.1] | -0.162 [-0.555, +0.231] |
| 60% winner | Proven if 10 change | -0.47 [-0.99, +0.05] | +9.4 [-20.8, +37.0] | +0.0 [-13.6, +13.6] | +0.454 [+0.094, +0.814] |
| 60% top three | Proven stays | +0.03 [-1.15, +1.21] | -15.6 [-44.9, +17.9] | +3.1 [-17.0, +22.4] | +0.207 [-0.365, +0.779] |
| 60% top three | Copy winner on loss | +2.59 [+0.59, +4.60] | -12.5 [-34.0, +12.4] | -21.9 [-41.4, +3.6] | -0.767 [-1.399, -0.135] |
| 60% top three | Copy visible bids on loss | +0.78 [-0.43, +2.00] | -9.4 [-33.0, +16.8] | -6.2 [-29.3, +18.5] | -0.380 [-0.892, +0.132] |
| 60% top three | Proven if 10 change | -0.31 [-1.19, +0.57] | +6.2 [-20.8, +31.6] | +6.2 [-12.1, +22.9] | +0.108 [-0.322, +0.538] |

### After a round 1 loss

These pairs show the cases where the copying arms first had a chance to act. A round 1 tie for first counted as a win when deciding whether to switch.

| Rival copying | Round 1 losses | Full copy first (pp) | Visible copy first (pp) | Full copy top 7 (pp) | Visible copy top 7 (pp) |
|---|---:|---:|---:|---:|---:|
| 0% | 20 | -55.0 [-76.3, -11.6] | -30.0 [-61.7, +13.7] | -15.0 [-39.5, +15.5] | -5.0 [-27.3, +19.3] |
| 30% winner | 20 | -25.0 [-54.2, +14.2] | -25.0 [-50.1, +10.1] | -25.0 [-50.1, +10.1] | -5.0 [-33.0, +25.0] |
| 30% top three | 20 | -30.0 [-54.9, +7.0] | -20.0 [-52.6, +20.6] | -35.0 [-59.6, +3.6] | -10.0 [-33.7, +17.7] |
| 60% winner | 20 | -20.0 [-52.6, +20.6] | -5.0 [-33.0, +25.0] | -30.0 [-54.9, +7.0] | -5.0 [-27.3, +19.3] |
| 60% top three | 20 | -15.0 [-44.2, +20.2] | -5.0 [-37.1, +29.1] | -30.0 [-54.9, +7.0] | -10.0 [-42.6, +26.6] |

### What rivals copying costs us when we stay

Compared with the same tournament where the rivals stayed. The effect includes changes to the auction and to trading competition.

| Rivals | Rank | First (pp) | Top 7 (pp) | Net worth (M) |
|---|---:|---:|---:|---:|
| 30% winner | +0.41 [-0.18, +0.99] | -18.8 [-46.7, +14.3] | +0.0 [-13.6, +13.6] | -1.128 [-1.672, -0.584] |
| 30% top three | +0.16 [-0.38, +0.69] | -6.2 [-31.6, +20.8] | +3.1 [-13.1, +18.5] | -0.889 [-1.443, -0.335] |
| 60% winner | +0.91 [+0.08, +1.73] | -28.1 [-54.3, +5.7] | +0.0 [-13.6, +13.6] | -1.828 [-2.468, -1.188] |
| 60% top three | +0.88 [-0.20, +1.95] | -15.6 [-44.9, +17.9] | -3.1 [-22.4, +17.0] | -1.491 [-2.343, -0.639] |

In 12 paired tournaments we won round 1, making our policy the obvious model to copy. Here is what rival copying did to our chances in those cases.

| Rivals | First (pp) | Top 7 (pp) | Net worth (M) |
|---|---:|---:|---:|
| 30% winner | -25.0 [-63.1, +27.9] | +0.0 [-29.5, +29.5] | -1.800 [-2.913, -0.687] |
| 30% top three | +16.7 [-25.5, +49.0] | +0.0 [-29.5, +29.5] | -0.844 [-2.023, +0.335] |
| 60% winner | -41.7 [-71.0, +12.3] | +0.0 [-29.5, +29.5] | -2.734 [-3.945, -1.523] |
| 60% top three | +0.0 [-49.3, +49.3] | +0.0 [-29.5, +29.5] | -1.546 [-3.152, +0.060] |

## What happens when rivals copy

Rivals who copied the round 1 winner sometimes beat it immediately with the same policy. In round 2 their head-to-head win rate was 48.3% with 30% of rivals assigned to copy and 57.2% with 60% of rivals assigned to copy.

- **30% winner**. For rivals who changed policies, the round 2 score changed by +0.382 [+0.159, +0.606] M credits against their own seats in the no-copy replay. The round 1 winner won again 0.0% of the time, versus 18.8% in that replay.
- **30% top three**. For rivals who changed policies, the round 2 score changed by +0.532 [+0.361, +0.703] M credits against their own seats in the no-copy replay. The round 1 winner won again 18.8% of the time, versus 18.8% in that replay.
- **60% winner**. For rivals who changed policies, the round 2 score changed by +0.246 [+0.054, +0.438] M credits against their own seats in the no-copy replay. The round 1 winner won again 0.0% of the time, versus 18.8% in that replay.
- **60% top three**. For rivals who changed policies, the round 2 score changed by +0.465 [+0.353, +0.578] M credits against their own seats in the no-copy replay. The round 1 winner won again 18.8% of the time, versus 18.8% in that replay.

Holding the first six copying seats fixed separates the effect of adding more copies from the effect of measuring a different set of imitators. In round 2, adding five designated rivals had the following effects.

| Copying rule | First six designated rivals (M) | Round 1 winner (M) |
|---|---:|---:|
| Winner | -0.406 [-0.552, -0.260] | -0.520 [-0.828, -0.212] |
| Top three | -0.164 [-0.292, -0.036] | +0.012 [-0.387, +0.411] |

The copier and winner deltas below compare the same seat on the same second or third map with the 0% field. Copier deltas average the actual changers within each tournament before taking the interval. Round 3 includes the effects of both changes. The direct head-to-head counts only rivals who changed to the prior winner's policy and faced the winner still using that policy. Positive gaps mean copiers scored more than the winner in that round. Winner gaps compare the incumbent with its own no-copy replay.

| Rivals | Next round | Actual changes per tournament | Direct winner copies / same policy | Direct copies beating original | Direct copy score gap (M) | Outpost gap | Copier vs stay (M) | Winner vs stay (M) | Winner auction spend vs stay (k) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 30% winner | 2 | 5.56 | 178 / 178 | 48.3% | -0.006 | -0.03 | +0.382 [+0.159, +0.606] | -0.658 [-1.003, -0.313] | -10.9 [-17.5, -4.3] |
| 30% winner | 3 | 3.56 | 114 / 114 | 46.5% | -0.120 | -0.19 | +0.189 [-0.127, +0.505] | -0.106 [-0.538, +0.326] | +5.9 [-5.1, +16.9] |
| 30% top three | 2 | 5.56 | 50 / 36 | 27.8% | -0.435 | -0.06 | +0.532 [+0.361, +0.703] | -0.099 [-0.591, +0.392] | -2.2 [-10.5, +6.1] |
| 30% top three | 3 | 4.16 | 51 / 47 | 46.8% | -0.074 | +0.09 | +0.545 [+0.290, +0.800] | -0.453 [-0.989, +0.083] | -0.1 [-9.9, +9.8] |
| 60% winner | 2 | 10.38 | 332 / 332 | 57.2% | +0.253 | +0.15 | +0.246 [+0.054, +0.438] | -1.178 [-1.605, -0.751] | -16.7 [-24.8, -8.7] |
| 60% winner | 3 | 5.16 | 165 / 165 | 52.1% | +0.194 | +0.01 | +0.057 [-0.184, +0.297] | -0.171 [-0.678, +0.336] | +1.5 [-7.4, +10.4] |
| 60% top three | 2 | 10.25 | 94 / 65 | 27.7% | -0.405 | -0.12 | +0.465 [+0.353, +0.578] | -0.087 [-0.473, +0.299] | -5.4 [-13.9, +3.1] |
| 60% top three | 3 | 7.31 | 72 / 55 | 50.9% | +0.232 | +0.20 | +0.313 [+0.141, +0.486] | +0.063 [-0.436, +0.562] | -1.0 [-12.4, +10.4] |

### Do rivals gain over all three rounds?

Each comparison follows the same designated rival seats against the no-copy replay, including a seat whose assigned target already used the same policy.

| Rivals | Mean rank change | Top 7 change (pp) | Net worth change (M) |
|---|---:|---:|---:|
| 30% winner | -1.85 [-2.62, -1.09] | +9.9 [+2.9, +16.9] | +0.659 [+0.292, +1.025] |
| 30% top three | -2.33 [-2.94, -1.72] | +13.5 [+7.5, +19.5] | +1.070 [+0.756, +1.384] |
| 60% winner | -0.78 [-1.19, -0.37] | +1.4 [-2.5, +5.3] | +0.305 [+0.029, +0.580] |
| 60% top three | -0.94 [-1.33, -0.54] | +2.6 [-0.7, +5.8] | +0.693 [+0.494, +0.891] |

## How we ran it

- **Field.** 15 admitted policies filled 19 rival seats. Every admitted policy was eligible in every tournament, and randomly chosen admitted policies filled any spare seats. The rivals and the three maps and seeds were shared across all arms and fields. Six or eleven designated rivals tried to copy at each break. A top-three target was drawn uniformly per seat and break. A rival that already used the target policy counted as unchanged.
- **Maps and timing.** Every tournament used three distinct generated maps with 40 outposts each. The default-like family accounted for 64.6% of round draws. Other families followed the field plan weights. Ticks and lot lengths came from the field plan. The simulator used the public player feed and 100,000 opening credits, with round length hidden at the start.
- **Switches.** We evaluated both breaks. Full copying gave the imitator a fresh instance of the winner's policy, including any auction imitation settings. It had more information than an imitator would have live. The visible rule kept its own trading policy and picked the closest top-three purchase within a 1.5× traffic and 2× shelf-size ratio. It waited until the comparable winning bid's fraction of time remaining and could bid up to that price if its usual auction policy was silent. Added bids preserved 10% of starting cash. The timing and cap thresholds were design choices for this one imitation rule.
- **Prepared switch.** This simulated benchmark had access to the actual count of changed rival policies at each break. It stayed with `proven_2` once triggered. Round 2 / round 3 switches were 60% winner 29/1, 60% top three 27/1 among 32 tournaments per field. It could not trigger below 60%.
- **Intervals.** A paired tournament is the sampling unit. The rank and credit intervals use paired means, and the main table uses conservative paired bounds for win and top-7 chances. Intervals apply individually to each comparison. A narrow interval measures sampling precision for these simulated maps and bots.
- **Live translation.** The copy arms test policy imitation and auction imitation separately. The live auction log can support the price and timing rule. The study used simulated auction timing. The live log only gives clues about exact policy copying and when other teams intend to switch.

Regenerate with `python3 -m sim.rounds report`. The checkpointed paired rows and input manifest are in `data/rounds/`.
