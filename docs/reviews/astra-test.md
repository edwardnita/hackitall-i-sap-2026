# Astra versus Proven 2

**Keep Proven 2.** Proven 2 wins the duel.

As of 2026-12-05T13:19+02:00, 312 complete paired field sets and 312 complete seat-swapped duel sets from 312 attempted. Each set spans three rounds.

224 sets drew round lengths from the Sunday plan. A tranche of 88 fresh sets used its 300-tick setting to fit the remaining server time. Maps, rival draws, seats, seeds and policy files kept their frozen definitions.

Full Astra beat Proven 2 outright in **5.1%** of seat orders, lost **94.9%** and tied **0.0%**. Its win share with half credit for ties was **5.1%** (95% CI 2.9% to 7.5%). Mean cumulative duel margin was -4.015 [-4.321, -3.710] million credits.

Replacement gates missed were duel win, strongest-table net worth, copy-heavy net worth, field first-place rate, rounds without an outpost.

## Three-round field results

| Policy | Mean worth (M) | First | Top 7 | Qualified | Rounds without an outpost |
| --- | ---: | ---: | ---: | ---: | ---: |
| Proven 2 | 7.851 | 44.9% | 84.6% | 100.0% (0 DNQ) | 0/936 |
| Astra pricing only | 6.308 | 14.1% | 69.2% | 100.0% (0 DNQ) | 0/936 |
| Full Astra | 3.411 | 2.9% | 34.3% | 91.7% (26 DNQ) | 28/936 |

Effects are paired and shown with 95% intervals. Rate changes are in percentage points.

| Change | Worth (M) | First (pp) | Top 7 (pp) | Qualified (pp) | No-outpost rounds per set |
| --- | ---: | ---: | ---: | ---: | ---: |
| Pricing only − Proven 2 | -1.544 [-1.651, -1.438] | -30.8 [-35.9, -26.0] | -15.4 [-19.2, -11.9] | +0.0 [+0.0, +0.0] | +0.000 [+0.000, +0.000] |
| Full − pricing only | -2.896 [-3.138, -2.657] | -11.2 [-15.1, -7.7] | -34.9 [-39.7, -30.1] | -8.3 [-11.5, -5.4] | +0.090 [+0.058, +0.125] |
| Full − Proven 2 | -4.440 [-4.744, -4.147] | -42.0 [-47.1, -36.5] | -50.3 [-55.8, -44.9] | -8.3 [-11.2, -5.4] | +0.090 [+0.058, +0.125] |

| Rival mix | Sets | Full − Proven 2 worth (M) | First (pp) | Astra duel share |
| --- | ---: | ---: | ---: | ---: |
| Distinct | 104 | -4.758 [-5.239, -4.272] | -56.7 [-67.3, -46.2] | 4.3% |
| Strongest | 104 | -2.911 [-3.204, -2.619] | -12.5 [-19.2, -6.7] | 6.7% |
| Copy-heavy | 104 | -5.651 [-6.384, -4.951] | -56.7 [-66.3, -47.1] | 4.3% |

| Round lengths | Field sets | Full − Proven 2 worth (M) | First (pp) | Duel sets | Astra duel share (95% CI) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Sunday mix, 300–800 | 224 | -5.239 [-5.646, -4.832] | -42.9 [-49.1, -36.6] | 224 | 5.8% [3.1%, 8.7%] |
| 300 ticks | 88 | -2.406 [-2.652, -2.163] | -39.8 [-48.9, -30.7] | 88 | 3.4% [0.0%, 8.0%] |

| Map condition | Pricing − Proven 2 (M/round) | Full − Proven 2 (M/round) |
| --- | ---: | ---: |
| Crowded Supply | -0.459 [-0.510, -0.409] | -1.490 [-1.622, -1.359] |
| Shared Zones | -0.506 [-0.563, -0.452] | -1.429 [-1.596, -1.272] |
| Other Maps | -0.579 [-0.647, -0.517] | -1.521 [-1.704, -1.338] |

Full Astra averaged 0.88 fewer outposts and spent 21,696 fewer auction credits per set versus Proven 2. The pricing contrast holds auction and supply rules fixed. The remaining contrast measures auction and procurement jointly, including their effect on pricing.

**Single follow-up to pair against Proven 2.** Test ranking the two stores' opening orders by expected delivered margin on fresh seeds.

Duel qualification misses were 22/624 for Astra and 0/624 for Proven 2. Outpost-free rounds were 23 and 0 respectively. The replacement gate counts outpost-free rounds across both comparisons.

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

The field used the repository's distinct, strongest-six and thirteen-copy families. Each set drew one crowded-supply map, one shared-zone map and one other map, in randomized order. Lineups stayed fixed across all three field arms and the three rounds of a set. For the duel, Full Astra and Proven 2 swapped the same two seats while the same 18 rival seats stayed fixed. All arms replayed the same maps, lot durations, tick budgets and random seeds. Astra carried forward its observed high bids and admission delays. Its forecast aggregates rival trading and uses six auction samples per lot, with the simulator's immediate bid responses and a 150 ms deadline guard. A diagnostic replay from each rival mix matched the unmodified evaluator's auction outcomes, scores and ranks after enabling shared snapshots and caching same-tick asset values. The bootstrap resamples whole sets within each rival mix and duration group, using 10,000 draws. Field first and top-seven rates require three qualified rounds. Rival copying is fixed at table construction, and the simulator assumes timely API delivery.

```bash
work=$(mktemp -d /tmp/astra-code.XXXXXXXX)
git clone --quiet --shared --no-checkout . "$work"
git -C "$work" checkout --quiet --detach f0532d11229d04de8ea44f6dc8001877a8115d9c
cp sim/policies/astra_{frozen,proven_base,proven_frozen}.py "$work/sim/policies/"
cp sim/rounds/astra_{inputs.json,test.py,report.py} "$work/sim/rounds/"
cd "$work"
out=$(mktemp -d /tmp/astra-test.XXXXXXXX)
export PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0
nice -n 10 taskset -c 0,1 python3 -m sim.rounds.astra_test --out "$out" --smoke
nice -n 10 taskset -c 0,1 python3 -m sim.rounds.astra_test --out "$out" --sets 212 --workers 2
short=$(mktemp -d /tmp/astra-short.XXXXXXXX)
nice -n 10 taskset -c 0,1 python3 -m sim.rounds.astra_test --out "$short" --first-set 213 --sets 300 --short-rounds --workers 2
extra=$(mktemp -d /tmp/astra-extra.XXXXXXXX)
nice -n 10 taskset -c 0,1 python3 -m sim.rounds.astra_test --out "$extra" --first-set 301 --sets 312 --workers 2
nice -n 10 taskset -c 0,1 python3 -m sim.rounds.astra_report --out "$out" --supplement-out "$short" --extension-out "$extra" --report docs/reviews/astra-test.md
```
