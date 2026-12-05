# Laur God: 50-map evaluation

## Map set

Generated 50 distinct `default_like` maps with seeds 1001–1050. Each map has 20 teams, 40 outposts (two per team), 12 zones, 6,700 total population, and supplier capacity at 1.13× nominal demand. The zone, population, shelf, overlap, and supplier distributions follow the kit's initial map profile; outpost count is scaled to the current 20-team competition.

The map JSON files and their index are in [`data/maps/laur_god_default_like_50`](../../data/maps/laur_god_default_like_50/).

## Test setup

- 500 playing ticks, sequential auctions, two-outpost limit, 100,000 starting balance.
- One `team_laur_god` against 19 strong house bots: 3 each of `blind_astra`, `blind_sol`, and `deadline_sniper`; 2 each of `reputation_buyer`, `ours_v2`, `ours_atlas2`, `team_x3`, and `hybrid_pricing`.
- The before and after runs used identical map seeds, match seeds, rivals, settings, and seating rules.

## Results

| Measure | Before | Updated |
|---|---:|---:|
| Mean rank | 10.96 / 20 | **7.56 / 20** |
| Mean net worth | 1,379,135 | **1,970,425** |
| Top-three finishes | 0 / 50 | **5 / 50** |
| Mean units sold | 69,215 | **96,447** |
| Mean final rating | 3.52 | **3.56** |
| Mean auction spend | 80,351 | 84,768 |

The updated bot ranked higher in 42 matches, tied in 5, and ranked lower in 3. Mean net worth increased by 42.9%. Podium maps were seeds 1017, 1028, 1033, 1036, and 1044.

## Strategy change

The auction model now assumes the remaining outposts are likely to sell, so it estimates each candidate's share against the expected final competition in its zones. It ranks the known unowned lots and bids first for the top 5% when both slots are open, or the top 15% for the remaining slot. Those cutoffs widen as the auction progresses. The trading logic was left intact because the tested fixed-price and short-contract changes reduced results.
