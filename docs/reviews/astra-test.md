# Astra versus Proven 2

**Keep Proven 2.** Proven 2 wins the duel. Interim results.

As of 2026-12-05T11:55+02:00, 179 complete paired field sets and 179 complete seat-swapped duel sets from 179 attempted. Each set spans three rounds.

The minimum is 300 complete sets per comparison. The verdict is provisional.

Full Astra beat Proven 2 outright in **6.4%** of seat orders, lost **93.6%** and tied **0.0%**. Its win share with half credit for ties was **6.4%** (95% CI 3.4% to 10.1%). Mean cumulative duel margin was -4.715 [-5.209, -4.241] million credits.

## Three-round field results

| Policy | Mean worth (M) | First | Top 7 | Qualified | Rounds without an outpost |
| --- | ---: | ---: | ---: | ---: | ---: |
| Proven 2 | 9.063 | 46.4% | 84.4% | 100.0% (0 DNQ) | 0/537 |
| Astra pricing only | 7.340 | 14.5% | 69.3% | 100.0% (0 DNQ) | 0/537 |
| Full Astra | 3.887 | 2.8% | 31.8% | 92.2% (14 DNQ) | 14/537 |

Effects are paired and shown with 95% intervals. Rate changes are in percentage points.

| Change | Worth (M) | First (pp) | Top 7 (pp) | Qualified (pp) | No-outpost rounds per set |
| --- | ---: | ---: | ---: | ---: | ---: |
| Pricing only − Proven 2 | -1.723 [-1.887, -1.561] | -31.8 [-38.5, -25.7] | -15.1 [-20.1, -10.1] | +0.0 [+0.0, +0.0] | +0.000 [+0.000, +0.000] |
| Full − pricing only | -3.453 [-3.829, -3.084] | -11.7 [-17.3, -6.7] | -37.4 [-44.1, -30.7] | -7.8 [-11.7, -4.5] | +0.078 [+0.045, +0.117] |
| Full − Proven 2 | -5.176 [-5.647, -4.714] | -43.6 [-50.8, -36.3] | -52.5 [-59.8, -45.3] | -7.8 [-11.7, -4.5] | +0.078 [+0.045, +0.117] |

| Rival mix | Sets | Full − Proven 2 worth (M) | First (pp) | Astra duel share |
| --- | ---: | ---: | ---: | ---: |
| Distinct | 60 | -5.450 [-6.191, -4.720] | -60.0 [-73.3, -45.0] | 5.0% |
| Strongest | 60 | -3.419 [-3.866, -2.986] | -15.0 [-25.0, -6.7] | 8.3% |
| Copy-heavy | 59 | -6.684 [-7.845, -5.571] | -55.9 [-69.5, -42.4] | 5.9% |

| Map condition | Pricing − Proven 2 (M/round) | Full − Proven 2 (M/round) |
| --- | ---: | ---: |
| Crowded Supply | -0.460 [-0.526, -0.394] | -1.632 [-1.835, -1.436] |
| Shared Zones | -0.608 [-0.697, -0.527] | -1.758 [-2.025, -1.510] |
| Other Maps | -0.655 [-0.763, -0.561] | -1.786 [-2.071, -1.502] |

Full Astra averaged 0.87 fewer outposts and 21,713 less in auction credits per set versus Proven 2. The pricing contrast holds auction and supply rules fixed. The remaining contrast measures auction and procurement jointly, including their effect on pricing.

Duel qualification misses were 11/358 for Astra and 0/358 for Proven 2. Outpost-free rounds were 11 and 0 respectively. The replacement gate counts outpost-free rounds across both comparisons.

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
