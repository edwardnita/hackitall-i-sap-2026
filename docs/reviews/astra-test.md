# Astra versus Proven 2

**Keep Proven 2.** Proven 2 wins the duel. Interim results.

As of 2026-12-05T10:10+02:00, 31 complete paired field sets and 31 complete seat-swapped duel sets from 31 attempted. Each set spans three rounds.

The minimum is 300 complete sets per comparison. The verdict is provisional.

Full Astra beat Proven 2 outright in **3.2%** of seat orders, lost **96.8%** and tied **0.0%**. Its win share with half credit for ties was **3.2%** (95% CI 0.0% to 8.1%). Mean cumulative duel margin was -4.359 [-5.481, -3.355] million credits.

## Three-round field results

| Policy | Mean worth (M) | First | Top 7 | Qualified | Rounds without an outpost |
| --- | ---: | ---: | ---: | ---: | ---: |
| Proven 2 | 8.066 | 48.4% | 87.1% | 100.0% (0 DNQ) | 0/93 |
| Astra pricing only | 6.538 | 12.9% | 64.5% | 100.0% (0 DNQ) | 0/93 |
| Full Astra | 3.400 | 0.0% | 32.3% | 90.3% (3 DNQ) | 3/93 |

Effects are paired and shown with 95% intervals. Rate changes are in percentage points.

| Change | Worth (M) | First (pp) | Top 7 (pp) | Qualified (pp) | No-outpost rounds per set |
| --- | ---: | ---: | ---: | ---: | ---: |
| Pricing only − Proven 2 | -1.527 [-1.774, -1.281] | -35.5 [-51.6, -19.4] | -22.6 [-38.7, -9.7] | +0.0 [+0.0, +0.0] | +0.000 [+0.000, +0.000] |
| Full − pricing only | -3.138 [-3.955, -2.386] | -12.9 [-25.8, -3.2] | -32.3 [-45.2, -19.4] | -9.7 [-19.4, +0.0] | +0.097 [+0.000, +0.194] |
| Full − Proven 2 | -4.666 [-5.614, -3.730] | -48.4 [-64.5, -32.3] | -54.8 [-71.0, -38.7] | -9.7 [-19.4, +0.0] | +0.097 [+0.000, +0.194] |

| Rival mix | Sets | Full − Proven 2 worth (M) | First (pp) | Astra duel share |
| --- | ---: | ---: | ---: | ---: |
| Distinct | 11 | -4.019 [-5.016, -3.076] | -45.5 [-72.7, -18.2] | 0.0% |
| Strongest | 10 | -3.476 [-4.539, -2.278] | -30.0 [-60.0, +0.0] | 5.0% |
| Copy-heavy | 10 | -6.567 [-9.120, -4.155] | -70.0 [-100.0, -40.0] | 5.0% |

| Map condition | Pricing − Proven 2 (M/round) | Full − Proven 2 (M/round) |
| --- | ---: | ---: |
| Crowded Supply | -0.428 [-0.542, -0.309] | -1.281 [-1.591, -0.965] |
| Shared Zones | -0.511 [-0.658, -0.378] | -1.407 [-1.912, -0.914] |
| Other Maps | -0.589 [-0.705, -0.478] | -1.977 [-2.570, -1.513] |

Full Astra averaged 0.65 fewer outposts and 22,593 less in auction credits per set versus Proven 2. The pricing contrast holds auction and supply rules fixed. The remaining contrast measures auction and procurement jointly, including their effect on pricing.

Duel qualification misses were 2/62 for Astra and 0/62 for Proven 2. Outpost-free rounds were 2 and 0 respectively. The replacement gate counts outpost-free rounds across both comparisons.

There were 0 run failures and 0 guarded callback errors.

## Hidden-feed callback timing

Three 300-tick diagnostic replays used a separate seed namespace. The audit inspected actual callback views for hidden rival prices, stocks and supplier links and verified that the runner did not pass the round length. Both Astra variants made executable retail quotes and sold units. The public duration-limit rejection still allows a round-length estimate under the kit rules.

| Policy | Worst smoke p99 | Slowest callback | Errors | Matches with sales |
| --- | ---: | ---: | ---: | ---: |
| Proven 2 | 0.40 ms | 3.66 ms | 0 | 3/3 |
| Astra pricing only | 11.88 ms | 15.90 ms | 0 | 3/3 |
| Full Astra | 7.79 ms | 19.23 ms | 0 | 3/3 |

Admission limits are p99 ≤ 150 ms, maximum ≤ 2000 ms, smoke wall ≤ 30 s and callback error share below 20%. Timings are wall clock and include the audit.

## Freeze and reproduction

Source draft SHA-256 `4bad777e5af981a5dc7e7a80fd15bcd77ac8586b3fc815c3eaf44a6e22522113`. Proven 2 is `g4ba641db43` from field-plan revision `54923e17c0f669229270fe532c346700c8f44d7d`, evaluated with the code present at `f0532d11229d04de8ea44f6dc8001877a8115d9c`. The [input manifest](../../sim/rounds/astra_inputs.json) records all genes, source hashes and rival revisions. `team_c12` retained its existing source-check exclusion.

The field used the repository's distinct, strongest-six and thirteen-copy families. Each set drew one crowded-supply map, one shared-zone map and one other map, in randomized order. Lineups stayed fixed across all three field arms and the three rounds of a set. For the duel, Full Astra and Proven 2 swapped the same two seats while the same 18 rival seats stayed fixed. All arms replayed the same maps, lot durations, tick budgets and random seeds. Astra carried forward its observed high bids and admission delays. Its forecast aggregates rival trading and uses six auction samples per lot, with the simulator's immediate bid responses and a 150 ms deadline guard. A diagnostic replay from each rival mix matched the unmodified evaluator's auction outcomes, scores and ranks after enabling shared snapshots and caching same-tick asset values. The bootstrap resamples whole sets within rival mix with 10,000 draws. Field first and top-seven rates require three qualified rounds. Rival copying is fixed at table construction, and the simulator assumes timely API delivery.

```bash
out=$(mktemp -d /tmp/astra-test.XXXXXXXX)
export PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0
nice -n 10 taskset -c 0,1 python3 -m sim.rounds.astra_test --out "$out" --smoke
nice -n 10 taskset -c 0,1 python3 -m sim.rounds.astra_test --out "$out" --sets 300 --workers 2
nice -n 10 taskset -c 0,1 python3 -m sim.rounds.astra_report --out "$out" --report docs/reviews/astra-test.md
```
