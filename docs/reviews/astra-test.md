# Astra versus Proven 2

**Keep Proven 2.** Proven 2 wins the duel.

As of 2026-12-05T13:08+02:00, 300 complete paired field sets and 300 complete seat-swapped duel sets from 300 attempted. Each set spans three rounds.

212 sets drew round lengths from the Sunday plan. The final 88 fresh sets used its 300-tick setting to fit the remaining server time. Maps, rival draws, seats, seeds and policy files kept their frozen definitions.

Full Astra beat Proven 2 outright in **5.3%** of seat orders, lost **94.7%** and tied **0.0%**. Its win share with half credit for ties was **5.3%** (95% CI 3.0% to 7.8%). Mean cumulative duel margin was -3.953 [-4.266, -3.641] million credits.

Replacement gates missed were duel win, strongest-table net worth, copy-heavy net worth, field first-place rate, rounds without an outpost.

## Three-round field results

| Policy | Mean worth (M) | First | Top 7 | Qualified | Rounds without an outpost |
| --- | ---: | ---: | ---: | ---: | ---: |
| Proven 2 | 7.775 | 45.0% | 84.7% | 100.0% (0 DNQ) | 0/900 |
| Astra pricing only | 6.261 | 14.3% | 69.0% | 100.0% (0 DNQ) | 0/900 |
| Full Astra | 3.381 | 3.0% | 33.3% | 91.7% (25 DNQ) | 27/900 |

Effects are paired and shown with 95% intervals. Rate changes are in percentage points.

| Change | Worth (M) | First (pp) | Top 7 (pp) | Qualified (pp) | No-outpost rounds per set |
| --- | ---: | ---: | ---: | ---: | ---: |
| Pricing only − Proven 2 | -1.514 [-1.624, -1.408] | -30.7 [-35.7, -25.7] | -15.7 [-19.3, -12.0] | +0.0 [+0.0, +0.0] | +0.000 [+0.000, +0.000] |
| Full − pricing only | -2.880 [-3.128, -2.636] | -11.3 [-15.3, -7.3] | -35.7 [-40.7, -30.7] | -8.3 [-11.3, -5.3] | +0.090 [+0.057, +0.123] |
| Full − Proven 2 | -4.394 [-4.709, -4.096] | -42.0 [-47.3, -36.7] | -51.3 [-56.7, -46.0] | -8.3 [-11.3, -5.3] | +0.090 [+0.057, +0.127] |

| Rival mix | Sets | Full − Proven 2 worth (M) | First (pp) | Astra duel share |
| --- | ---: | ---: | ---: | ---: |
| Distinct | 100 | -4.694 [-5.177, -4.212] | -57.0 [-68.0, -46.0] | 4.5% |
| Strongest | 100 | -2.871 [-3.178, -2.574] | -12.0 [-19.0, -6.0] | 7.0% |
| Copy-heavy | 100 | -5.618 [-6.364, -4.905] | -57.0 [-67.0, -47.0] | 4.5% |

| Round lengths | Field sets | Full − Proven 2 worth (M) | First (pp) | Duel sets | Astra duel share (95% CI) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Sunday mix, 300–800 | 212 | -5.219 [-5.648, -4.798] | -42.9 [-49.5, -36.3] | 212 | 6.1% [3.3%, 9.4%] |
| 300 ticks | 88 | -2.406 [-2.652, -2.163] | -39.8 [-48.9, -30.7] | 88 | 3.4% [0.0%, 8.0%] |

| Map condition | Pricing − Proven 2 (M/round) | Full − Proven 2 (M/round) |
| --- | ---: | ---: |
| Crowded Supply | -0.443 [-0.495, -0.393] | -1.457 [-1.593, -1.323] |
| Shared Zones | -0.510 [-0.568, -0.455] | -1.441 [-1.616, -1.282] |
| Other Maps | -0.561 [-0.628, -0.500] | -1.497 [-1.686, -1.308] |

Full Astra averaged 0.89 fewer outposts and 21,634 less in auction credits per set versus Proven 2. The pricing contrast holds auction and supply rules fixed. The remaining contrast measures auction and procurement jointly, including their effect on pricing.

**Single follow-up to pair against Proven 2.** Test ranking the two stores' opening orders by expected delivered margin on fresh seeds.

Duel qualification misses were 22/600 for Astra and 0/600 for Proven 2. Outpost-free rounds were 23 and 0 respectively. The replacement gate counts outpost-free rounds across both comparisons.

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
nice -n 10 taskset -c 0,1 python3 -m sim.rounds.astra_report --out "$out" --supplement-out "$short" --report docs/reviews/astra-test.md
```
