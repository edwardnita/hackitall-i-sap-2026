# Field study

As of 2026-12-05T09:08+02:00, plan 5 has 373 matches and 123 paired cases completed. Filled quotas account for 123 of 1,320 planned cases.

The plan uses 3 challengers, 2 rival mixes and 36 map types. All matches have twenty teams and forty outposts. Rounds span 300–800 ticks, with 500 sampled most often, and lots last 9–11 seconds.

The server's latest chunk admitted 15 team bots and rejected 1.

- **team_c12**. source check (import sys, name sys)

The highest-scoring lobby portfolio won in 36.8% of eligible cases on average. Location quality added 35.8% of the variation in final rank after outpost count.

## Overall results

| Slice | Challenger | Matches | Mean rank | First | Top 3 | Top 7 |
| --- | --- | --- | --- | --- | --- | --- |
| All | proven_2 | 125 | 4.40 ± 0.86 | 37.6% [29.6%, 46.3%] | 62.4% [53.7%, 70.4%] | 81.6% [73.9%, 87.4%] |
| All | ours_v2 | 125 | 4.34 ± 0.76 | 28.8% [21.6%, 37.3%] | 60.8% [52.0%, 68.9%] | 82.4% [74.8%, 88.1%] |
| All | ours_atlas | 123 | 4.85 ± 0.92 | 36.6% [28.6%, 45.4%] | 61.0% [52.1%, 69.1%] | 78.0% [69.9%, 84.5%] |

## Results by rival mix

| Slice | Challenger | Matches | Mean rank | First | Top 3 | Top 7 |
| --- | --- | --- | --- | --- | --- | --- |
| distinct | proven_2 | 61 | 2.79 ± 0.72 | 42.6% [31.0%, 55.1%] | 75.4% [63.3%, 84.5%] | 91.8% [82.2%, 96.4%] |
| distinct | ours_v2 | 61 | 2.93 ± 0.65 | 31.1% [20.9%, 43.6%] | 75.4% [63.3%, 84.5%] | 95.1% [86.5%, 98.3%] |
| distinct | ours_atlas | 61 | 2.74 ± 0.64 | 44.3% [32.5%, 56.7%] | 77.0% [65.1%, 85.8%] | 93.4% [84.3%, 97.4%] |
| strongest | proven_2 | 64 | 5.94 ± 1.44 | 32.8% [22.6%, 45.0%] | 50.0% [38.1%, 61.9%] | 71.9% [59.9%, 81.4%] |
| strongest | ours_v2 | 64 | 5.67 ± 1.26 | 26.6% [17.3%, 38.5%] | 46.9% [35.2%, 58.9%] | 70.3% [58.2%, 80.1%] |
| strongest | ours_atlas | 62 | 6.94 ± 1.55 | 29.0% [19.2%, 41.3%] | 45.2% [33.4%, 57.5%] | 62.9% [50.5%, 73.8%] |

## Results by map type

| Slice | Challenger | Matches | Mean rank | First | Top 3 | Top 7 |
| --- | --- | --- | --- | --- | --- | --- |
| default_like | proven_2 | 6 | 4.33 ± 3.49 | 16.7% [3.0%, 56.4%] | 66.7% [30.0%, 90.3%] | 83.3% [43.6%, 97.0%] |
| default_like | ours_v2 | 6 | 6.33 ± 5.40 | 16.7% [3.0%, 56.4%] | 66.7% [30.0%, 90.3%] | 66.7% [30.0%, 90.3%] |
| default_like | ours_atlas | 6 | 5.00 ± 2.95 | 0.0% [0.0%, 39.0%] | 50.0% [18.8%, 81.2%] | 83.3% [43.6%, 97.0%] |
| scarce_supply | proven_2 | 6 | 3.00 ± 2.02 | 16.7% [3.0%, 56.4%] | 83.3% [43.6%, 97.0%] | 83.3% [43.6%, 97.0%] |
| scarce_supply | ours_v2 | 6 | 5.33 ± 2.98 | 0.0% [0.0%, 39.0%] | 50.0% [18.8%, 81.2%] | 66.7% [30.0%, 90.3%] |
| scarce_supply | ours_atlas | 6 | 2.33 ± 1.09 | 33.3% [9.7%, 70.0%] | 66.7% [30.0%, 90.3%] | 100.0% [61.0%, 100.0%] |
| abundant_supply | proven_2 | 6 | 3.83 ± 3.26 | 50.0% [18.8%, 81.2%] | 66.7% [30.0%, 90.3%] | 66.7% [30.0%, 90.3%] |
| abundant_supply | ours_v2 | 6 | 3.67 ± 3.11 | 50.0% [18.8%, 81.2%] | 66.7% [30.0%, 90.3%] | 83.3% [43.6%, 97.0%] |
| abundant_supply | ours_atlas | 6 | 2.83 ± 2.88 | 66.7% [30.0%, 90.3%] | 83.3% [43.6%, 97.0%] | 83.3% [43.6%, 97.0%] |
| few_big_zones | proven_2 | 6 | 1.17 ± 0.33 | 83.3% [43.6%, 97.0%] | 100.0% [61.0%, 100.0%] | 100.0% [61.0%, 100.0%] |
| few_big_zones | ours_v2 | 6 | 2.83 ± 1.18 | 16.7% [3.0%, 56.4%] | 66.7% [30.0%, 90.3%] | 100.0% [61.0%, 100.0%] |
| few_big_zones | ours_atlas | 6 | 3.33 ± 3.84 | 66.7% [30.0%, 90.3%] | 83.3% [43.6%, 97.0%] | 83.3% [43.6%, 97.0%] |
| many_small_zones | proven_2 | 5 | 6.00 ± 3.97 | 20.0% [3.6%, 62.4%] | 40.0% [11.8%, 76.9%] | 60.0% [23.1%, 88.2%] |
| many_small_zones | ours_v2 | 5 | 8.40 ± 5.67 | 20.0% [3.6%, 62.4%] | 20.0% [3.6%, 62.4%] | 60.0% [23.1%, 88.2%] |
| many_small_zones | ours_atlas | 5 | 8.40 ± 5.90 | 0.0% [0.0%, 43.4%] | 40.0% [11.8%, 76.9%] | 60.0% [23.1%, 88.2%] |
| high_overlap | proven_2 | 6 | 4.00 ± 4.75 | 50.0% [18.8%, 81.2%] | 83.3% [43.6%, 97.0%] | 83.3% [43.6%, 97.0%] |
| high_overlap | ours_v2 | 6 | 2.17 ± 0.94 | 33.3% [9.7%, 70.0%] | 83.3% [43.6%, 97.0%] | 100.0% [61.0%, 100.0%] |
| high_overlap | ours_atlas | 6 | 4.50 ± 4.93 | 16.7% [3.0%, 56.4%] | 83.3% [43.6%, 97.0%] | 83.3% [43.6%, 97.0%] |
| no_overlap | proven_2 | 5 | 11.00 ± 6.23 | 0.0% [0.0%, 43.4%] | 20.0% [3.6%, 62.4%] | 40.0% [11.8%, 76.9%] |
| no_overlap | ours_v2 | 5 | 6.00 ± 6.04 | 20.0% [3.6%, 62.4%] | 40.0% [11.8%, 76.9%] | 80.0% [37.6%, 96.4%] |
| no_overlap | ours_atlas | 5 | 11.20 ± 5.99 | 0.0% [0.0%, 43.4%] | 0.0% [0.0%, 43.4%] | 40.0% [11.8%, 76.9%] |
| cheap_vs_expensive_suppliers | proven_2 | 6 | 2.17 ± 1.18 | 50.0% [18.8%, 81.2%] | 66.7% [30.0%, 90.3%] | 100.0% [61.0%, 100.0%] |
| cheap_vs_expensive_suppliers | ours_v2 | 6 | 2.67 ± 1.40 | 16.7% [3.0%, 56.4%] | 83.3% [43.6%, 97.0%] | 100.0% [61.0%, 100.0%] |
| cheap_vs_expensive_suppliers | ours_atlas | 6 | 1.83 ± 0.94 | 50.0% [18.8%, 81.2%] | 83.3% [43.6%, 97.0%] | 100.0% [61.0%, 100.0%] |
| tiny_shelves | proven_2 | 6 | 4.17 ± 2.34 | 16.7% [3.0%, 56.4%] | 50.0% [18.8%, 81.2%] | 83.3% [43.6%, 97.0%] |
| tiny_shelves | ours_v2 | 6 | 5.33 ± 1.31 | 0.0% [0.0%, 39.0%] | 16.7% [3.0%, 56.4%] | 83.3% [43.6%, 97.0%] |
| tiny_shelves | ours_atlas | 6 | 5.17 ± 3.66 | 16.7% [3.0%, 56.4%] | 50.0% [18.8%, 81.2%] | 83.3% [43.6%, 97.0%] |
| huge_shelves | proven_2 | 6 | 1.50 ± 0.67 | 66.7% [30.0%, 90.3%] | 100.0% [61.0%, 100.0%] | 100.0% [61.0%, 100.0%] |
| huge_shelves | ours_v2 | 6 | 3.17 ± 2.05 | 50.0% [18.8%, 81.2%] | 50.0% [18.8%, 81.2%] | 100.0% [61.0%, 100.0%] |
| huge_shelves | ours_atlas | 5 | 4.40 ± 5.24 | 40.0% [11.8%, 76.9%] | 80.0% [37.6%, 96.4%] | 80.0% [37.6%, 96.4%] |
| few_outposts | proven_2 | 6 | 4.83 ± 5.25 | 33.3% [9.7%, 70.0%] | 66.7% [30.0%, 90.3%] | 83.3% [43.6%, 97.0%] |
| few_outposts | ours_v2 | 6 | 4.50 ± 2.90 | 33.3% [9.7%, 70.0%] | 50.0% [18.8%, 81.2%] | 66.7% [30.0%, 90.3%] |
| few_outposts | ours_atlas | 6 | 5.17 ± 4.59 | 50.0% [18.8%, 81.2%] | 50.0% [18.8%, 81.2%] | 66.7% [30.0%, 90.3%] |
| one_supplier | proven_2 | 6 | 2.50 ± 1.88 | 50.0% [18.8%, 81.2%] | 83.3% [43.6%, 97.0%] | 100.0% [61.0%, 100.0%] |
| one_supplier | ours_v2 | 6 | 4.50 ± 3.42 | 50.0% [18.8%, 81.2%] | 50.0% [18.8%, 81.2%] | 66.7% [30.0%, 90.3%] |
| one_supplier | ours_atlas | 6 | 4.50 ± 4.35 | 66.7% [30.0%, 90.3%] | 66.7% [30.0%, 90.3%] | 66.7% [30.0%, 90.3%] |
| dominant_zone | proven_2 | 4 | 13.50 ± 5.69 | 0.0% [0.0%, 49.0%] | 0.0% [0.0%, 49.0%] | 0.0% [0.0%, 49.0%] |
| dominant_zone | ours_v2 | 4 | 9.25 ± 5.51 | 0.0% [0.0%, 49.0%] | 25.0% [4.6%, 69.9%] | 25.0% [4.6%, 69.9%] |
| dominant_zone | ours_atlas | 3 | 11.67 ± 6.23 | 0.0% [0.0%, 56.2%] | 0.0% [0.0%, 56.2%] | 0.0% [0.0%, 56.2%] |
| rich_and_poor | proven_2 | 2 | 4.00 ± 3.92 | 0.0% [0.0%, 65.8%] | 50.0% [9.5%, 90.5%] | 100.0% [34.2%, 100.0%] |
| rich_and_poor | ours_v2 | 2 | 5.00 ± 7.84 | 50.0% [9.5%, 90.5%] | 50.0% [9.5%, 90.5%] | 50.0% [9.5%, 90.5%] |
| rich_and_poor | ours_atlas | 2 | 3.00 ± 3.92 | 50.0% [9.5%, 90.5%] | 50.0% [9.5%, 90.5%] | 100.0% [34.2%, 100.0%] |
| three_zones_per_site | proven_2 | 2 | 2.00 ± 0.00 | 0.0% [0.0%, 65.8%] | 100.0% [34.2%, 100.0%] | 100.0% [34.2%, 100.0%] |
| three_zones_per_site | ours_v2 | 2 | 2.50 ± 0.98 | 0.0% [0.0%, 65.8%] | 100.0% [34.2%, 100.0%] | 100.0% [34.2%, 100.0%] |
| three_zones_per_site | ours_atlas | 2 | 1.50 ± 0.98 | 50.0% [9.5%, 90.5%] | 100.0% [34.2%, 100.0%] | 100.0% [34.2%, 100.0%] |
| pure_monopolies | proven_2 | 2 | 2.50 ± 2.94 | 50.0% [9.5%, 90.5%] | 50.0% [9.5%, 90.5%] | 100.0% [34.2%, 100.0%] |
| pure_monopolies | ours_v2 | 2 | 2.50 ± 2.94 | 50.0% [9.5%, 90.5%] | 50.0% [9.5%, 90.5%] | 100.0% [34.2%, 100.0%] |
| pure_monopolies | ours_atlas | 2 | 1.00 ± 0.00 | 100.0% [34.2%, 100.0%] | 100.0% [34.2%, 100.0%] | 100.0% [34.2%, 100.0%] |
| twin_outposts | proven_2 | 2 | 1.50 ± 0.98 | 50.0% [9.5%, 90.5%] | 100.0% [34.2%, 100.0%] | 100.0% [34.2%, 100.0%] |
| twin_outposts | ours_v2 | 2 | 1.50 ± 0.98 | 50.0% [9.5%, 90.5%] | 100.0% [34.2%, 100.0%] | 100.0% [34.2%, 100.0%] |
| twin_outposts | ours_atlas | 2 | 2.00 ± 0.00 | 0.0% [0.0%, 65.8%] | 100.0% [34.2%, 100.0%] | 100.0% [34.2%, 100.0%] |
| crowded_centre | proven_2 | 4 | 6.75 ± 7.52 | 25.0% [4.6%, 69.9%] | 50.0% [15.0%, 85.0%] | 75.0% [30.1%, 95.4%] |
| crowded_centre | ours_v2 | 4 | 2.25 ± 0.94 | 25.0% [4.6%, 69.9%] | 100.0% [51.0%, 100.0%] | 100.0% [51.0%, 100.0%] |
| crowded_centre | ours_atlas | 4 | 5.75 ± 8.06 | 50.0% [15.0%, 85.0%] | 75.0% [30.1%, 95.4%] | 75.0% [30.1%, 95.4%] |
| uneven_shelves | proven_2 | 2 | 2.50 ± 2.94 | 50.0% [9.5%, 90.5%] | 50.0% [9.5%, 90.5%] | 100.0% [34.2%, 100.0%] |
| uneven_shelves | ours_v2 | 2 | 1.00 ± 0.00 | 100.0% [34.2%, 100.0%] | 100.0% [34.2%, 100.0%] | 100.0% [34.2%, 100.0%] |
| uneven_shelves | ours_atlas | 2 | 3.00 ± 3.92 | 50.0% [9.5%, 90.5%] | 50.0% [9.5%, 90.5%] | 100.0% [34.2%, 100.0%] |
| inverted_shelves | proven_2 | 4 | 4.50 ± 6.86 | 75.0% [30.1%, 95.4%] | 75.0% [30.1%, 95.4%] | 75.0% [30.1%, 95.4%] |
| inverted_shelves | ours_v2 | 4 | 5.00 ± 6.55 | 25.0% [4.6%, 69.9%] | 75.0% [30.1%, 95.4%] | 75.0% [30.1%, 95.4%] |
| inverted_shelves | ours_atlas | 4 | 5.50 ± 6.28 | 25.0% [4.6%, 69.9%] | 75.0% [30.1%, 95.4%] | 75.0% [30.1%, 95.4%] |
| equal_sites | proven_2 | 3 | 4.33 ± 3.27 | 33.3% [6.1%, 79.2%] | 33.3% [6.1%, 79.2%] | 100.0% [43.8%, 100.0%] |
| equal_sites | ours_v2 | 3 | 2.00 ± 1.96 | 66.7% [20.8%, 93.9%] | 66.7% [20.8%, 93.9%] | 100.0% [43.8%, 100.0%] |
| equal_sites | ours_atlas | 3 | 2.00 ± 1.13 | 33.3% [6.1%, 79.2%] | 100.0% [43.8%, 100.0%] | 100.0% [43.8%, 100.0%] |
| one_jewel | proven_2 | 2 | 6.00 ± 3.92 | 0.0% [0.0%, 65.8%] | 0.0% [0.0%, 65.8%] | 50.0% [9.5%, 90.5%] |
| one_jewel | ours_v2 | 2 | 4.50 ± 4.90 | 0.0% [0.0%, 65.8%] | 50.0% [9.5%, 90.5%] | 100.0% [34.2%, 100.0%] |
| one_jewel | ours_atlas | 2 | 5.00 ± 3.92 | 0.0% [0.0%, 65.8%] | 50.0% [9.5%, 90.5%] | 100.0% [34.2%, 100.0%] |
| two_jewels | proven_2 | 2 | 2.50 ± 2.94 | 50.0% [9.5%, 90.5%] | 50.0% [9.5%, 90.5%] | 100.0% [34.2%, 100.0%] |
| two_jewels | ours_v2 | 2 | 8.00 ± 7.84 | 0.0% [0.0%, 65.8%] | 0.0% [0.0%, 65.8%] | 50.0% [9.5%, 90.5%] |
| two_jewels | ours_atlas | 2 | 2.50 ± 2.94 | 50.0% [9.5%, 90.5%] | 50.0% [9.5%, 90.5%] | 100.0% [34.2%, 100.0%] |
| one_crowded_zone | proven_2 | 2 | 7.00 ± 11.76 | 50.0% [9.5%, 90.5%] | 50.0% [9.5%, 90.5%] | 50.0% [9.5%, 90.5%] |
| one_crowded_zone | ours_v2 | 2 | 1.50 ± 0.98 | 50.0% [9.5%, 90.5%] | 100.0% [34.2%, 100.0%] | 100.0% [34.2%, 100.0%] |
| one_crowded_zone | ours_atlas | 2 | 11.00 ± 3.92 | 0.0% [0.0%, 65.8%] | 0.0% [0.0%, 65.8%] | 0.0% [0.0%, 65.8%] |
| extreme_scarcity | proven_2 | 2 | 9.50 ± 16.66 | 50.0% [9.5%, 90.5%] | 50.0% [9.5%, 90.5%] | 50.0% [9.5%, 90.5%] |
| extreme_scarcity | ours_v2 | 2 | 11.00 ± 17.64 | 0.0% [0.0%, 65.8%] | 50.0% [9.5%, 90.5%] | 50.0% [9.5%, 90.5%] |
| extreme_scarcity | ours_atlas | 2 | 10.00 ± 17.64 | 50.0% [9.5%, 90.5%] | 50.0% [9.5%, 90.5%] | 50.0% [9.5%, 90.5%] |
| supply_glut | proven_2 | 2 | 1.00 ± 0.00 | 100.0% [34.2%, 100.0%] | 100.0% [34.2%, 100.0%] | 100.0% [34.2%, 100.0%] |
| supply_glut | ours_v2 | 2 | 1.00 ± 0.00 | 100.0% [34.2%, 100.0%] | 100.0% [34.2%, 100.0%] | 100.0% [34.2%, 100.0%] |
| supply_glut | ours_atlas | 2 | 1.00 ± 0.00 | 100.0% [34.2%, 100.0%] | 100.0% [34.2%, 100.0%] | 100.0% [34.2%, 100.0%] |
| cheap_scarce_supply | proven_2 | 2 | 4.00 ± 1.96 | 0.0% [0.0%, 65.8%] | 50.0% [9.5%, 90.5%] | 100.0% [34.2%, 100.0%] |
| cheap_scarce_supply | ours_v2 | 2 | 4.00 ± 3.92 | 0.0% [0.0%, 65.8%] | 50.0% [9.5%, 90.5%] | 100.0% [34.2%, 100.0%] |
| cheap_scarce_supply | ours_atlas | 2 | 4.00 ± 3.92 | 0.0% [0.0%, 65.8%] | 50.0% [9.5%, 90.5%] | 100.0% [34.2%, 100.0%] |
| one_tight_supplier | proven_2 | 2 | 16.00 ± 3.92 | 0.0% [0.0%, 65.8%] | 0.0% [0.0%, 65.8%] | 0.0% [0.0%, 65.8%] |
| one_tight_supplier | ours_v2 | 2 | 8.00 ± 9.80 | 0.0% [0.0%, 65.8%] | 50.0% [9.5%, 90.5%] | 50.0% [9.5%, 90.5%] |
| one_tight_supplier | ours_atlas | 2 | 14.00 ± 0.00 | 0.0% [0.0%, 65.8%] | 0.0% [0.0%, 65.8%] | 0.0% [0.0%, 65.8%] |
| five_zones | proven_2 | 2 | 1.00 ± 0.00 | 100.0% [34.2%, 100.0%] | 100.0% [34.2%, 100.0%] | 100.0% [34.2%, 100.0%] |
| five_zones | ours_v2 | 2 | 1.00 ± 0.00 | 100.0% [34.2%, 100.0%] | 100.0% [34.2%, 100.0%] | 100.0% [34.2%, 100.0%] |
| five_zones | ours_atlas | 2 | 1.00 ± 0.00 | 100.0% [34.2%, 100.0%] | 100.0% [34.2%, 100.0%] | 100.0% [34.2%, 100.0%] |
| thirty_zones | proven_2 | 2 | 3.00 ± 1.96 | 0.0% [0.0%, 65.8%] | 50.0% [9.5%, 90.5%] | 100.0% [34.2%, 100.0%] |
| thirty_zones | ours_v2 | 2 | 3.00 ± 0.00 | 0.0% [0.0%, 65.8%] | 100.0% [34.2%, 100.0%] | 100.0% [34.2%, 100.0%] |
| thirty_zones | ours_atlas | 2 | 8.50 ± 14.70 | 50.0% [9.5%, 90.5%] | 50.0% [9.5%, 90.5%] | 50.0% [9.5%, 90.5%] |
| one_shared_market | proven_2 | 2 | 1.00 ± 0.00 | 100.0% [34.2%, 100.0%] | 100.0% [34.2%, 100.0%] | 100.0% [34.2%, 100.0%] |
| one_shared_market | ours_v2 | 2 | 2.00 ± 0.00 | 0.0% [0.0%, 65.8%] | 100.0% [34.2%, 100.0%] | 100.0% [34.2%, 100.0%] |
| one_shared_market | ours_atlas | 2 | 1.00 ± 0.00 | 100.0% [34.2%, 100.0%] | 100.0% [34.2%, 100.0%] | 100.0% [34.2%, 100.0%] |
| two_shared_markets | proven_2 | 2 | 1.00 ± 0.00 | 100.0% [34.2%, 100.0%] | 100.0% [34.2%, 100.0%] | 100.0% [34.2%, 100.0%] |
| two_shared_markets | ours_v2 | 2 | 1.00 ± 0.00 | 100.0% [34.2%, 100.0%] | 100.0% [34.2%, 100.0%] | 100.0% [34.2%, 100.0%] |
| two_shared_markets | ours_atlas | 2 | 1.00 ± 0.00 | 100.0% [34.2%, 100.0%] | 100.0% [34.2%, 100.0%] | 100.0% [34.2%, 100.0%] |
| hub_and_spokes | proven_2 | 2 | 2.00 ± 0.00 | 0.0% [0.0%, 65.8%] | 100.0% [34.2%, 100.0%] | 100.0% [34.2%, 100.0%] |
| hub_and_spokes | ours_v2 | 2 | 1.50 ± 0.98 | 50.0% [9.5%, 90.5%] | 100.0% [34.2%, 100.0%] | 100.0% [34.2%, 100.0%] |
| hub_and_spokes | ours_atlas | 2 | 4.00 ± 3.92 | 0.0% [0.0%, 65.8%] | 50.0% [9.5%, 90.5%] | 100.0% [34.2%, 100.0%] |
| large_tiny_shelf | proven_2 | 2 | 6.00 ± 1.96 | 0.0% [0.0%, 65.8%] | 0.0% [0.0%, 65.8%] | 100.0% [34.2%, 100.0%] |
| large_tiny_shelf | ours_v2 | 2 | 6.50 ± 0.98 | 0.0% [0.0%, 65.8%] | 0.0% [0.0%, 65.8%] | 100.0% [34.2%, 100.0%] |
| large_tiny_shelf | ours_atlas | 2 | 6.00 ± 1.96 | 0.0% [0.0%, 65.8%] | 0.0% [0.0%, 65.8%] | 100.0% [34.2%, 100.0%] |
| bimodal_shelves | proven_2 | 2 | 5.50 ± 2.94 | 0.0% [0.0%, 65.8%] | 0.0% [0.0%, 65.8%] | 100.0% [34.2%, 100.0%] |
| bimodal_shelves | ours_v2 | 2 | 3.50 ± 2.94 | 0.0% [0.0%, 65.8%] | 50.0% [9.5%, 90.5%] | 100.0% [34.2%, 100.0%] |
| bimodal_shelves | ours_atlas | 2 | 4.50 ± 0.98 | 0.0% [0.0%, 65.8%] | 0.0% [0.0%, 65.8%] | 100.0% [34.2%, 100.0%] |
| fragmented_supply | proven_2 | 2 | 4.00 ± 5.88 | 50.0% [9.5%, 90.5%] | 50.0% [9.5%, 90.5%] | 100.0% [34.2%, 100.0%] |
| fragmented_supply | ours_v2 | 2 | 8.50 ± 14.70 | 50.0% [9.5%, 90.5%] | 50.0% [9.5%, 90.5%] | 50.0% [9.5%, 90.5%] |
| fragmented_supply | ours_atlas | 2 | 7.50 ± 12.74 | 50.0% [9.5%, 90.5%] | 50.0% [9.5%, 90.5%] | 50.0% [9.5%, 90.5%] |

## Differences on the same case

Positive values favor the challenger in the second column. Net-worth change uses twice the difference divided by the sum of absolute net worths. Rank change is the number of places gained.

| Compared with | Challenger | Pairs | Net worth Δ | Ranks gained | Net worth spread |
| --- | --- | --- | --- | --- | --- |
| proven_2 | ours_v2 | 125 | -2.0% ± 6.6% | 0.06 ± 0.78 | 37.4% |
| proven_2 | ours_atlas | 123 | -2.2% ± 5.3% | -0.55 ± 0.65 | 29.7% |
| ours_v2 | ours_atlas | 123 | -1.1% ± 6.3% | -0.60 ± 0.79 | 35.6% |

### Paired against v2 by rival mix

| Slice | Challenger | Pairs | Net worth Δ | Ranks gained |
| --- | --- | --- | --- | --- |
| distinct | ours_atlas | 61 | 2.4% ± 7.7% | 0.20 ± 0.66 |
| strongest | ours_atlas | 62 | -4.4% ± 9.9% | -1.39 ± 1.40 |

### Paired against v2 by map type

| Slice | Challenger | Pairs | Net worth Δ | Ranks gained |
| --- | --- | --- | --- | --- |
| default_like | ours_atlas | 6 | 6.7% ± 27.8% | 1.33 ± 4.19 |
| scarce_supply | ours_atlas | 6 | 18.2% ± 11.4% | 3.00 ± 2.02 |
| abundant_supply | ours_atlas | 6 | 8.1% ± 13.2% | 0.83 ± 1.28 |
| few_big_zones | ours_atlas | 6 | 13.2% ± 26.4% | -0.50 ± 3.53 |
| many_small_zones | ours_atlas | 5 | 1.1% ± 13.6% | 0.00 ± 1.75 |
| high_overlap | ours_atlas | 6 | -6.2% ± 22.0% | -2.33 ± 4.22 |
| no_overlap | ours_atlas | 5 | -23.4% ± 21.3% | -5.20 ± 6.72 |
| cheap_vs_expensive_suppliers | ours_atlas | 6 | 7.5% ± 9.8% | 0.83 ± 0.60 |
| tiny_shelves | ours_atlas | 6 | -5.2% ± 17.3% | 0.17 ± 3.77 |
| huge_shelves | ours_atlas | 5 | -9.1% ± 20.7% | -2.00 ± 4.51 |
| few_outposts | ours_atlas | 6 | 2.1% ± 21.5% | -0.67 ± 3.49 |
| one_supplier | ours_atlas | 6 | 2.9% ± 15.6% | 0.00 ± 2.02 |
| dominant_zone | ours_atlas | 3 | -48.7% ± 127.9% | -3.33 ± 13.21 |
| rich_and_poor | ours_atlas | 2 | 21.6% ± 25.8% | 2.00 ± 3.92 |
| three_zones_per_site | ours_atlas | 2 | 3.2% ± 2.3% | 1.00 ± 1.96 |
| pure_monopolies | ours_atlas | 2 | 6.7% ± 10.4% | 1.50 ± 2.94 |
| twin_outposts | ours_atlas | 2 | -4.8% ± 6.1% | -0.50 ± 0.98 |
| crowded_centre | ours_atlas | 4 | -17.4% ± 48.6% | -3.50 ± 7.61 |
| uneven_shelves | ours_atlas | 2 | -7.2% ± 32.7% | -2.00 ± 3.92 |
| inverted_shelves | ours_atlas | 4 | -7.8% ± 5.3% | -0.50 ± 0.57 |
| equal_sites | ours_atlas | 3 | -2.2% ± 22.5% | 0.00 ± 1.13 |
| one_jewel | ours_atlas | 2 | 2.9% ± 14.6% | -0.50 ± 0.98 |
| two_jewels | ours_atlas | 2 | 89.3% ± 114.6% | 5.50 ± 4.90 |
| one_crowded_zone | ours_atlas | 2 | -38.4% ± 35.5% | -9.50 ± 4.90 |
| extreme_scarcity | ours_atlas | 2 | 38.5% ± 64.2% | 1.00 ± 0.00 |
| supply_glut | ours_atlas | 2 | 11.5% ± 22.6% | 0.00 ± 0.00 |
| cheap_scarce_supply | ours_atlas | 2 | 4.0% ± 68.3% | 0.00 ± 0.00 |
| one_tight_supplier | ours_atlas | 2 | -68.3% ± 86.1% | -6.00 ± 9.80 |
| five_zones | ours_atlas | 2 | -1.3% ± 10.2% | 0.00 ± 0.00 |
| thirty_zones | ours_atlas | 2 | -20.4% ± 73.2% | -5.50 ± 14.70 |
| one_shared_market | ours_atlas | 2 | 5.8% ± 1.0% | 1.00 ± 0.00 |
| two_shared_markets | ours_atlas | 2 | 5.6% ± 1.5% | 0.00 ± 0.00 |
| hub_and_spokes | ours_atlas | 2 | -63.4% ± 129.8% | -2.50 ± 4.90 |
| large_tiny_shelf | ours_atlas | 2 | 3.6% ± 0.2% | 0.50 ± 0.98 |
| bimodal_shelves | ours_atlas | 2 | -6.0% ± 10.7% | -1.00 ± 1.96 |
| fragmented_supply | ours_atlas | 2 | 14.9% ± 54.6% | 1.00 ± 1.96 |

## Team-bot league

Net-worth ranks are averaged within a match for repeated seats of the same bot. The league pools bot revisions and mixes. The strongest field uses only the distinct and half-reference matches for each currently admitted revision.

| Bot | Mean rank | Matches | Seats | Revisions | Callback errors |
| --- | --- | --- | --- | --- | --- |
| team_x3 | 5.46 | 370 | 765 | 1 | 0 |
| team_x2 | 6.11 | 355 | 731 | 1 | 0 |
| team_x4 | 8.07 | 367 | 770 | 1 | 0 |
| team_c11 | 8.51 | 367 | 768 | 1 | 0 |
| team_c10 | 8.86 | 367 | 750 | 1 | 0 |
| team_c07 | 9.54 | 201 | 240 | 1 | 0 |
| team_c06 | 9.77 | 189 | 204 | 1 | 0 |
| team_c08 | 10.12 | 189 | 201 | 1 | 0 |
| team_x1 | 10.74 | 280 | 495 | 1 | 0 |
| team_c09 | 11.06 | 186 | 192 | 1 | 0 |
| team_c04 | 11.24 | 273 | 480 | 1 | 0 |
| team_c05 | 12.13 | 186 | 192 | 1 | 0 |
| team_c03 | 15.88 | 183 | 183 | 1 | 0 |
| team_c01 | 17.04 | 186 | 192 | 1 | 0 |
| team_c02 | 18.06 | 186 | 192 | 1 | 0 |

## Where the challengers lose

A loss means a rival finished with more net worth. Tied leaders with different labels are both counted. A challenger label can appear as its own opponent in the three-copy field.

| Challenger | Most frequent winning rivals (matches) | Worst deficit | Mix | Map | Winning rival | Match seed |
| --- | --- | --- | --- | --- | --- | --- |
| proven_2 | team_x2 (26), team_x3 (14), team_c10 (12), team_c11 (7), team_x1 (7) | -12,721,912 | strongest | one_jewel | team_c11 | 17792507960326442808 |
| ours_v2 | team_x2 (29), team_x3 (20), team_c11 (13), team_c10 (8), team_x4 (7) | -13,478,751 | strongest | one_jewel | team_x3 | 17792507960326442808 |
| ours_atlas | team_x2 (27), team_x3 (16), team_c11 (11), team_c10 (11), team_x1 (5) | -12,996,325 | strongest | one_jewel | team_c11 | 17792507960326442808 |

| Challenger | Slice | Outright losses | Most frequent winning rivals |
| --- | --- | --- | --- |
| ours_atlas | abundant_supply | 2/6 | team_x2 (2) |
| ours_atlas | bimodal_shelves | 2/2 | team_x3 (1), team_c07 (1) |
| ours_atlas | cheap_scarce_supply | 2/2 | team_x4 (2) |
| ours_atlas | cheap_vs_expensive_suppliers | 3/6 | team_x3 (1), team_c11 (1), team_x2 (1) |
| ours_atlas | crowded_centre | 2/4 | team_c11 (1), team_x2 (1) |
| ours_atlas | default_like | 6/6 | team_x2 (4), team_x3 (2) |
| ours_atlas | dominant_zone | 3/3 | team_x2 (1), team_c10 (1), team_c11 (1) |
| ours_atlas | equal_sites | 2/3 | team_c10 (2) |
| ours_atlas | extreme_scarcity | 1/2 | team_c04 (1) |
| ours_atlas | few_big_zones | 2/6 | team_x1 (1), team_x2 (1) |
| ours_atlas | few_outposts | 3/6 | team_c10 (1), team_x2 (1), team_x3 (1) |
| ours_atlas | fragmented_supply | 1/2 | team_x2 (1) |
| ours_atlas | high_overlap | 5/6 | team_x2 (2), team_c10 (1), team_x3 (1) |
| ours_atlas | hub_and_spokes | 2/2 | team_c11 (1), team_x2 (1) |
| ours_atlas | huge_shelves | 3/5 | team_x2 (1), team_c10 (1), team_c11 (1) |
| ours_atlas | inverted_shelves | 3/4 | team_x3 (3) |
| ours_atlas | large_tiny_shelf | 2/2 | team_c08 (1), team_x4 (1) |
| ours_atlas | many_small_zones | 5/5 | team_x1 (2), team_x3 (1), team_x2 (1) |
| ours_atlas | no_overlap | 5/5 | team_c10 (2), team_x3 (1), team_c11 (1) |
| ours_atlas | one_crowded_zone | 2/2 | team_c10 (1), team_x2 (1) |
| ours_atlas | one_jewel | 2/2 | team_c11 (1), blind_astra (1) |
| ours_atlas | one_supplier | 2/6 | team_x2 (1), team_x3 (1) |
| ours_atlas | one_tight_supplier | 2/2 | team_c11 (2) |
| ours_atlas | rich_and_poor | 1/2 | team_c11 (1) |
| ours_atlas | scarce_supply | 4/6 | team_x2 (4) |
| ours_atlas | thirty_zones | 1/2 | team_x2 (1) |
| ours_atlas | three_zones_per_site | 1/2 | team_x3 (1) |
| ours_atlas | tiny_shelves | 5/6 | team_x3 (3), team_x1 (2) |
| ours_atlas | twin_outposts | 2/2 | team_c11 (1), team_x2 (1) |
| ours_atlas | two_jewels | 1/2 | team_x2 (1) |
| ours_atlas | uneven_shelves | 1/2 | team_c10 (1) |
| ours_atlas | distinct | 34/61 | team_x2 (15), team_x3 (6), team_c11 (5) |
| ours_atlas | strongest | 44/62 | team_x2 (12), team_x3 (10), team_c10 (9) |
| ours_v2 | abundant_supply | 3/6 | team_x2 (3) |
| ours_v2 | bimodal_shelves | 2/2 | team_x3 (1), team_x4 (1) |
| ours_v2 | cheap_scarce_supply | 2/2 | team_x4 (2) |
| ours_v2 | cheap_vs_expensive_suppliers | 5/6 | team_x2 (2), team_c11 (1), team_x3 (1) |
| ours_v2 | crowded_centre | 3/4 | team_c11 (2), team_x2 (1) |
| ours_v2 | default_like | 5/6 | team_x2 (2), team_x3 (1), team_c11 (1) |
| ours_v2 | dominant_zone | 4/4 | team_x2 (1), team_c11 (1), team_x1 (1) |
| ours_v2 | equal_sites | 1/3 | team_x2 (1) |
| ours_v2 | extreme_scarcity | 2/2 | team_c04 (2) |
| ours_v2 | few_big_zones | 5/6 | team_c11 (3), team_x2 (1), team_c10 (1) |
| ours_v2 | few_outposts | 4/6 | team_x3 (2), team_x2 (1), team_x1 (1) |
| ours_v2 | fragmented_supply | 1/2 | team_x2 (1) |
| ours_v2 | high_overlap | 4/6 | team_x2 (2), team_x3 (1), team_c06 (1) |
| ours_v2 | hub_and_spokes | 1/2 | team_c11 (1) |
| ours_v2 | huge_shelves | 3/6 | team_x2 (1), team_x3 (1), team_c10 (1) |
| ours_v2 | inverted_shelves | 3/4 | team_x3 (1), team_x2 (1), team_x1 (1) |
| ours_v2 | large_tiny_shelf | 2/2 | team_c08 (1), team_x4 (1) |
| ours_v2 | many_small_zones | 4/5 | team_x3 (4) |
| ours_v2 | no_overlap | 4/5 | team_c10 (2), team_x3 (1), team_c11 (1) |
| ours_v2 | one_crowded_zone | 1/2 | team_x2 (1) |
| ours_v2 | one_jewel | 2/2 | team_x3 (1), team_x4 (1) |
| ours_v2 | one_shared_market | 2/2 | team_c10 (2) |
| ours_v2 | one_supplier | 3/6 | team_c11 (1), team_x2 (1), team_x3 (1) |
| ours_v2 | one_tight_supplier | 2/2 | team_c11 (1), team_x4 (1) |
| ours_v2 | pure_monopolies | 1/2 | team_x2 (1) |
| ours_v2 | rich_and_poor | 1/2 | team_c11 (1) |
| ours_v2 | scarce_supply | 6/6 | team_x2 (5), team_x3 (1) |
| ours_v2 | thirty_zones | 2/2 | team_x2 (2) |
| ours_v2 | three_zones_per_site | 2/2 | team_x3 (1), team_c10 (1) |
| ours_v2 | tiny_shelves | 6/6 | team_c08 (2), team_x1 (2), team_x3 (1) |
| ours_v2 | twin_outposts | 1/2 | team_x2 (1) |
| ours_v2 | two_jewels | 2/2 | team_x3 (1), team_x2 (1) |
| ours_v2 | distinct | 42/61 | team_x2 (17), team_c11 (7), team_x3 (5) |
| ours_v2 | strongest | 47/64 | team_x3 (15), team_x2 (12), team_c11 (6) |
| proven_2 | abundant_supply | 3/6 | team_x2 (2), team_c10 (1) |
| proven_2 | bimodal_shelves | 2/2 | team_x4 (1), team_c07 (1) |
| proven_2 | cheap_scarce_supply | 2/2 | team_x4 (2) |
| proven_2 | cheap_vs_expensive_suppliers | 3/6 | team_x3 (2), team_x2 (1) |
| proven_2 | crowded_centre | 3/4 | team_x2 (2), team_x1 (1) |
| proven_2 | default_like | 5/6 | team_x2 (4), team_x3 (1) |
| proven_2 | dominant_zone | 4/4 | team_x2 (2), team_c10 (1), team_c11 (1) |
| proven_2 | equal_sites | 2/3 | team_x2 (1), team_c10 (1) |
| proven_2 | extreme_scarcity | 1/2 | team_x4 (1) |
| proven_2 | few_big_zones | 1/6 | team_x3 (1) |
| proven_2 | few_outposts | 4/6 | team_x2 (3), team_x3 (1) |
| proven_2 | fragmented_supply | 1/2 | team_x4 (1) |
| proven_2 | high_overlap | 3/6 | team_x3 (1), team_c10 (1), team_c06 (1) |
| proven_2 | hub_and_spokes | 2/2 | team_c11 (1), team_c10 (1) |
| proven_2 | huge_shelves | 2/6 | team_x2 (1), team_c10 (1) |
| proven_2 | inverted_shelves | 1/4 | team_x3 (1) |
| proven_2 | large_tiny_shelf | 2/2 | team_c08 (1), team_x4 (1) |
| proven_2 | many_small_zones | 4/5 | team_x3 (2), team_c10 (1), team_x1 (1) |
| proven_2 | no_overlap | 5/5 | team_c10 (2), team_x3 (1), team_x1 (1) |
| proven_2 | one_crowded_zone | 1/2 | team_c10 (1) |
| proven_2 | one_jewel | 2/2 | team_c11 (1), blind_astra (1) |
| proven_2 | one_supplier | 3/6 | team_c11 (1), team_x2 (1), team_x3 (1) |
| proven_2 | one_tight_supplier | 2/2 | team_c11 (2) |
| proven_2 | pure_monopolies | 1/2 | team_x2 (1) |
| proven_2 | rich_and_poor | 2/2 | team_x1 (1), team_c11 (1) |
| proven_2 | scarce_supply | 5/6 | team_x2 (5) |
| proven_2 | thirty_zones | 2/2 | team_x4 (1), team_x1 (1) |
| proven_2 | three_zones_per_site | 2/2 | team_x3 (1), team_c10 (1) |
| proven_2 | tiny_shelves | 5/6 | team_x3 (2), team_x1 (2), team_c08 (1) |
| proven_2 | twin_outposts | 1/2 | team_x2 (1) |
| proven_2 | two_jewels | 1/2 | team_x2 (1) |
| proven_2 | uneven_shelves | 1/2 | team_c10 (1) |
| proven_2 | distinct | 35/61 | team_x2 (15), team_x3 (7), team_x1 (3) |
| proven_2 | strongest | 43/64 | team_x2 (11), team_c10 (9), team_x3 (7) |

## How much outpost choice matters

Outpost earnings are net trading profit before the auction payment, including contract debits and refunds and the end-of-round value of remaining stock. Site correlations are within-match Spearman correlations among sold outposts. Tied or constant inputs can leave a correlation undefined. Each estimate averages available results within a case before averaging cases. The result shards number outposts in map order, with zone indexes pointing to population and the number of outposts sharing each zone.

Holdings R² is the share of variation in team rank associated with ranked outpost count and total lobby value. Site quality adds the lobby value after accounting for count. Trading yield adds net trading profit per unit of shelf-capped demand after accounting for both holdings measures. These descriptive shares reflect how the bots bid and trade on each map.

Lot order is numbered from the first lot. The adjusted column controls for lobby score. Best-portfolio wins divides credit among seats tied for the highest total lobby value.

| Map | Cases | Lobby ρ | Shared population ρ | Shelf-capped demand ρ | Lot order ρ | Lot order adjusted ρ | Lot order vs price ρ | Holdings R² | Site quality ΔR² | Trading yield ΔR² | Best portfolio wins |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| All | 125 | 0.59 ± 0.05 | 0.58 ± 0.05 | 0.57 ± 0.05 | -0.07 ± 0.04 | -0.13 ± 0.03 | -0.66 ± 0.04 | 47.7% ± 5.2% | 35.8% ± 4.5% | 42.2% ± 5.2% | 36.8% ± 6.4% |
| default_like | 6 | 0.69 ± 0.15 | 0.69 ± 0.15 | 0.69 ± 0.15 | -0.14 ± 0.15 | -0.15 ± 0.13 | -0.65 ± 0.12 | 59.7% ± 18.5% | 44.1% ± 19.5% | 33.3% ± 18.0% | 50.0% ± 32.7% |
| scarce_supply | 6 | 0.54 ± 0.15 | 0.54 ± 0.15 | 0.54 ± 0.15 | -0.08 ± 0.16 | -0.16 ± 0.06 | -0.71 ± 0.11 | 41.7% ± 22.9% | 28.2% ± 11.1% | 47.0% ± 21.5% | 66.7% ± 23.9% |
| abundant_supply | 6 | 0.74 ± 0.13 | 0.74 ± 0.13 | 0.74 ± 0.13 | 0.08 ± 0.22 | -0.02 ± 0.11 | -0.64 ± 0.22 | 69.0% ± 12.8% | 51.1% ± 12.9% | 23.1% ± 12.4% | 61.1% ± 39.3% |
| few_big_zones | 6 | 0.68 ± 0.17 | 0.68 ± 0.17 | 0.68 ± 0.17 | -0.02 ± 0.15 | -0.25 ± 0.10 | -0.66 ± 0.16 | 60.9% ± 19.3% | 43.3% ± 14.3% | 32.8% ± 20.0% | 77.8% ± 21.8% |
| many_small_zones | 5 | 0.76 ± 0.14 | 0.76 ± 0.14 | 0.75 ± 0.15 | -0.03 ± 0.15 | -0.14 ± 0.11 | -0.50 ± 0.23 | 68.0% ± 19.3% | 54.8% ± 19.8% | 26.2% ± 19.2% | 40.0% ± 24.4% |
| high_overlap | 6 | 0.65 ± 0.09 | 0.65 ± 0.09 | 0.65 ± 0.09 | -0.01 ± 0.08 | -0.10 ± 0.06 | -0.60 ± 0.18 | 56.7% ± 18.8% | 38.1% ± 18.5% | 37.0% ± 20.5% | 22.2% ± 21.8% |
| no_overlap | 5 | 0.38 ± 0.18 | 0.38 ± 0.18 | 0.38 ± 0.18 | -0.06 ± 0.18 | -0.13 ± 0.19 | -0.61 ± 0.14 | 42.4% ± 14.6% | 16.5% ± 11.7% | 44.2% ± 20.8% | 6.7% ± 13.1% |
| cheap_vs_expensive_suppliers | 6 | 0.67 ± 0.15 | 0.67 ± 0.15 | 0.67 ± 0.15 | -0.07 ± 0.06 | -0.18 ± 0.09 | -0.54 ± 0.20 | 58.7% ± 19.9% | 43.1% ± 15.2% | 35.0% ± 20.4% | 27.8% ± 26.2% |
| tiny_shelves | 6 | 0.70 ± 0.11 | 0.67 ± 0.12 | 0.69 ± 0.09 | 0.22 ± 0.17 | 0.24 ± 0.25 | -0.58 ± 0.24 | 52.3% ± 18.3% | 47.5% ± 17.9% | 38.9% ± 18.0% | 22.2% ± 32.3% |
| huge_shelves | 6 | 0.70 ± 0.12 | 0.70 ± 0.12 | 0.70 ± 0.12 | -0.08 ± 0.07 | -0.19 ± 0.12 | -0.68 ± 0.13 | 57.4% ± 20.1% | 47.9% ± 16.2% | 35.1% ± 18.9% | 47.2% ± 32.0% |
| few_outposts | 6 | 0.75 ± 0.15 | 0.75 ± 0.15 | 0.75 ± 0.15 | -0.07 ± 0.12 | -0.16 ± 0.06 | -0.65 ± 0.14 | 61.3% ± 24.4% | 50.8% ± 20.0% | 33.3% ± 23.6% | 44.4% ± 21.8% |
| one_supplier | 6 | 0.73 ± 0.10 | 0.73 ± 0.10 | 0.73 ± 0.10 | -0.06 ± 0.10 | -0.15 ± 0.07 | -0.59 ± 0.16 | 69.8% ± 14.4% | 55.0% ± 14.8% | 24.2% ± 13.0% | 33.3% ± 41.3% |
| dominant_zone | 4 | 0.39 ± 0.19 | 0.39 ± 0.19 | 0.39 ± 0.19 | -0.05 ± 0.22 | -0.10 ± 0.20 | -0.76 ± 0.08 | 45.9% ± 30.6% | 36.0% ± 26.3% | 29.6% ± 31.3% | 39.2% ± 28.8% |
| rich_and_poor | 2 | 0.67 ± 0.30 | 0.67 ± 0.30 | 0.67 ± 0.30 | 0.07 ± 0.11 | 0.12 ± 0.14 | -0.62 ± 0.15 | 61.6% ± 42.8% | 55.9% ± 54.0% | 25.6% ± 31.7% | 66.7% ± 65.3% |
| three_zones_per_site | 2 | — | — | — | -0.36 ± 0.16 | -0.36 ± 0.16 | -0.96 ± 0.06 | 0.0% ± 0.0% | 0.0% ± 0.0% | 99.7% ± 0.0% | 5.0% ± 0.0% |
| pure_monopolies | 2 | 0.84 ± 0.20 | 0.84 ± 0.20 | 0.84 ± 0.20 | 0.17 ± 0.34 | 0.10 ± 0.08 | -0.65 ± 0.22 | 73.4% ± 9.8% | 52.3% ± 7.9% | 13.9% ± 8.3% | 83.3% ± 32.7% |
| twin_outposts | 2 | 0.67 ± 0.45 | 0.67 ± 0.45 | 0.67 ± 0.45 | -0.17 ± 0.58 | -0.21 ± 0.40 | -0.61 ± 0.54 | 53.5% ± 65.2% | 53.5% ± 65.2% | 41.0% ± 61.6% | 25.0% ± 49.0% |
| crowded_centre | 4 | 0.69 ± 0.28 | 0.69 ± 0.28 | 0.69 ± 0.28 | -0.23 ± 0.15 | -0.29 ± 0.24 | -0.69 ± 0.19 | 60.8% ± 39.2% | 48.5% ± 34.6% | 34.2% ± 37.7% | 40.3% ± 17.4% |
| uneven_shelves | 2 | 0.20 ± 0.22 | 0.18 ± 0.26 | 0.18 ± 0.23 | -0.30 ± 0.20 | -0.31 ± 0.20 | -0.84 ± 0.27 | 11.4% ± 9.8% | 9.6% ± 13.4% | 54.5% ± 61.1% | 13.6% ± 10.3% |
| inverted_shelves | 4 | 0.61 ± 0.10 | 0.57 ± 0.09 | 0.31 ± 0.15 | -0.11 ± 0.07 | -0.12 ± 0.04 | -0.59 ± 0.17 | 52.0% ± 18.6% | 39.8% ± 13.4% | 28.9% ± 21.7% | 33.3% ± 26.7% |
| equal_sites | 3 | — | — | — | -0.25 ± 0.09 | -0.25 ± 0.09 | -0.89 ± 0.16 | 5.5% ± 10.8% | 0.0% ± 0.0% | 89.6% ± 10.7% | 5.2% ± 0.4% |
| one_jewel | 2 | -0.07 ± 0.14 | -0.07 ± 0.14 | -0.07 ± 0.14 | -0.31 ± 0.24 | -0.33 ± 0.21 | -0.58 ± 0.62 | 15.4% ± 25.3% | 3.3% ± 1.6% | 72.9% ± 4.7% | 50.0% ± 98.0% |
| two_jewels | 2 | 0.03 ± 0.25 | 0.03 ± 0.25 | 0.03 ± 0.25 | -0.05 ± 0.32 | -0.06 ± 0.37 | -0.79 ± 0.41 | 9.4% ± 9.2% | 4.9% ± 0.4% | 80.2% ± 13.3% | 50.0% ± 0.0% |
| one_crowded_zone | 2 | 0.45 ± 0.41 | 0.45 ± 0.41 | 0.45 ± 0.41 | -0.22 ± 0.20 | -0.26 ± 0.24 | -0.77 ± 0.31 | 26.9% ± 33.9% | 26.0% ± 35.9% | 65.7% ± 45.4% | 19.4% ± 16.3% |
| extreme_scarcity | 2 | -0.02 ± 0.32 | -0.02 ± 0.32 | -0.02 ± 0.32 | -0.28 ± 0.09 | -0.28 ± 0.07 | -0.68 ± 0.43 | 13.3% ± 22.4% | 12.3% ± 24.0% | 43.0% ± 23.2% | 33.3% ± 65.3% |
| supply_glut | 2 | 0.75 ± 0.22 | 0.75 ± 0.22 | 0.75 ± 0.22 | 0.14 ± 0.10 | -0.05 ± 0.22 | -0.62 ± 0.36 | 71.6% ± 25.6% | 59.8% ± 23.5% | 22.5% ± 22.4% | 33.3% ± 65.3% |
| cheap_scarce_supply | 2 | 0.17 ± 0.04 | 0.17 ± 0.04 | 0.17 ± 0.04 | -0.00 ± 0.18 | 0.01 ± 0.20 | -0.67 ± 0.21 | 16.9% ± 7.2% | 3.9% ± 1.2% | 73.6% ± 6.1% | 0.0% ± 0.0% |
| one_tight_supplier | 2 | 0.09 ± 0.57 | 0.09 ± 0.57 | 0.09 ± 0.57 | -0.44 ± 0.33 | -0.39 ± 0.37 | -0.57 ± 0.49 | 31.2% ± 36.6% | 15.7% ± 6.2% | 59.3% ± 38.3% | 0.0% ± 0.0% |
| five_zones | 2 | 0.73 ± 0.42 | 0.73 ± 0.42 | 0.73 ± 0.42 | 0.03 ± 0.10 | -0.11 ± 0.14 | -0.63 ± 0.11 | 56.1% ± 64.7% | 51.0% ± 59.0% | 39.1% ± 61.7% | 22.2% ± 43.6% |
| thirty_zones | 2 | 0.64 ± 0.08 | 0.64 ± 0.08 | 0.64 ± 0.08 | 0.07 ± 0.42 | 0.11 ± 0.20 | -0.55 ± 0.23 | 58.1% ± 26.4% | 38.9% ± 6.5% | 30.0% ± 25.4% | 66.7% ± 0.0% |
| one_shared_market | 2 | — | — | — | -0.32 ± 0.03 | -0.32 ± 0.03 | -0.96 ± 0.01 | 0.0% ± 0.0% | 0.0% ± 0.0% | 99.2% ± 0.4% | 5.0% ± 0.0% |
| two_shared_markets | 2 | — | — | — | -0.30 ± 0.13 | -0.30 ± 0.13 | -0.96 ± 0.07 | 0.0% ± 0.0% | 0.0% ± 0.0% | 99.3% ± 0.7% | 5.0% ± 0.0% |
| hub_and_spokes | 2 | 0.60 ± 0.41 | 0.60 ± 0.41 | 0.60 ± 0.41 | 0.03 ± 0.16 | 0.08 ± 0.12 | -0.61 ± 0.18 | 46.4% ± 59.9% | 46.4% ± 59.9% | 38.2% ± 52.9% | 55.6% ± 87.1% |
| large_tiny_shelf | 2 | — | — | — | -0.08 ± 0.09 | -0.08 ± 0.09 | -0.93 ± 0.03 | 0.0% ± 0.0% | 0.0% ± 0.0% | 97.9% ± 2.8% | 5.0% ± 0.0% |
| bimodal_shelves | 2 | 0.40 ± 0.23 | 0.40 ± 0.23 | 0.40 ± 0.13 | 0.01 ± 0.06 | -0.02 ± 0.04 | -0.56 ± 0.38 | 28.6% ± 2.3% | 15.5% ± 10.4% | 25.8% ± 33.1% | 0.0% ± 0.0% |
| fragmented_supply | 2 | 0.42 ± 0.34 | 0.42 ± 0.34 | 0.42 ± 0.34 | -0.08 ± 0.58 | -0.17 ± 0.33 | -0.61 ± 0.58 | 45.7% ± 58.3% | 17.6% ± 3.4% | 40.7% ± 50.8% | 50.0% ± 98.0% |

At least 20 eligible cases per map are required for the most-versus-least comparison.

### Return by auction price relative to lobby value

Return is net trading profit minus the auction payment, divided by the payment. The table uses sold outposts with positive lobby values, pools all matches, and reports medians.

| Paid / lobby value | Outposts | Median return on auction payment |
| --- | --- | --- |
| Below 0.25× | 14186 | 4520.4% |
| 0.25–0.50× | 9 | 196.1% |
| 0.50–1× | 4 | -100.0% |
| 1–2× | 0 | — |
| 2× and above | 0 | — |

## Coverage and limits

0 of 72 cells are empty. 72 cells have fewer than 20 complete paired cases. The overnight precision target applies to the pooled challenger comparison, and individual cells are exploratory.

The plan targets roughly a two-percentage-point 95% margin with a paired standard deviation near 0.365. Mean ranks and paired differences use 1.96 standard errors. Finish rates use Wilson 95% intervals. A single observation has no estimated standard error.

The simulator uses no network delay, publishes changed auction snapshots every 250 ms, and calls a trading policy once per tick when eligible. The sampled round length is announced to policies that accept it. Each round creates fresh policies with no memory between rounds. The field reference bot bids one credit.

Three copy seats use the featured challenger in each replay. Rival identities are fixed in the other mixes within a case. Team revisions and the adaptive strongest field can change between chunks. Measures here describe these fields and auction orders, with no causal assignment of sites to buyers.

| Map | Paired quota per mix | distinct | strongest |
| --- | --- | --- | --- |
| default_like | 30 | 3 | 3 |
| scarce_supply | 30 | 3 | 3 |
| abundant_supply | 30 | 3 | 3 |
| few_big_zones | 30 | 3 | 3 |
| many_small_zones | 30 | 2 | 3 |
| high_overlap | 30 | 3 | 3 |
| no_overlap | 30 | 2 | 3 |
| cheap_vs_expensive_suppliers | 30 | 3 | 3 |
| tiny_shelves | 30 | 3 | 3 |
| huge_shelves | 30 | 3 | 2 |
| few_outposts | 30 | 3 | 3 |
| one_supplier | 30 | 3 | 3 |
| dominant_zone | 15 | 2 | 1 |
| rich_and_poor | 12 | 1 | 1 |
| three_zones_per_site | 12 | 1 | 1 |
| pure_monopolies | 12 | 1 | 1 |
| twin_outposts | 12 | 1 | 1 |
| crowded_centre | 15 | 2 | 2 |
| uneven_shelves | 12 | 1 | 1 |
| inverted_shelves | 15 | 2 | 2 |
| equal_sites | 15 | 1 | 2 |
| one_jewel | 12 | 1 | 1 |
| two_jewels | 12 | 1 | 1 |
| one_crowded_zone | 12 | 1 | 1 |
| extreme_scarcity | 12 | 1 | 1 |
| supply_glut | 12 | 1 | 1 |
| cheap_scarce_supply | 12 | 1 | 1 |
| one_tight_supplier | 12 | 1 | 1 |
| five_zones | 12 | 1 | 1 |
| thirty_zones | 12 | 1 | 1 |
| one_shared_market | 12 | 1 | 1 |
| two_shared_markets | 12 | 1 | 1 |
| hub_and_spokes | 12 | 1 | 1 |
| large_tiny_shelf | 12 | 1 | 1 |
| bimodal_shelves | 12 | 1 | 1 |
| fragmented_supply | 12 | 1 | 1 |

### Rival mixes

- **distinct**. Different admitted team bots with distinct fillers for spare seats.
- **strongest**. Copies of the six best-ranked admitted team bots, drawing on the distinct and half-reference fields.

### Map types

- **default_like**. The generator's normal population, shelves, overlap and supply.
- **scarce_supply**. Total drill capacity equals roughly a third of baseline demand.
- **abundant_supply**. Total drill capacity equals two and a half times baseline demand.
- **few_big_zones**. Larger zones group more outposts together.
- **many_small_zones**. Smaller zones put fewer outposts in direct competition.
- **high_overlap**. Most outposts serve two zones.
- **no_overlap**. Every outpost serves one zone.
- **cheap_vs_expensive_suppliers**. Drill prices vary widely.
- **tiny_shelves**. Shelves are one tenth of the family generator's normal scale.
- **huge_shelves**. Shelves are four times the family generator's normal scale.
- **few_outposts**. The family is held at forty outposts and acts as a second default-like sample.
- **one_supplier**. A single drill carries the normal total capacity.
- **dominant_zone**. One zone holds most of the population and competes through eight outposts.
- **rich_and_poor**. Three rich zones share the map with nine small, low-population zones.
- **three_zones_per_site**. Every outpost serves three zones in a balanced overlapping network.
- **pure_monopolies**. Each of the forty outposts has a private zone with uneven population.
- **twin_outposts**. Twenty zones each have two outposts with the same shelf and zone membership.
- **crowded_centre**. Twenty-eight outposts crowd into two overlapping central zones while twelve serve the rim.
- **uneven_shelves**. Similar catchments have shelves spanning an eightfold range.
- **inverted_shelves**. The sites with the highest shared demand have the smallest shelves.
- **equal_sites**. Every outpost has the same shelf and exactly the same population and number of rivals in its zone.
- **one_jewel**. One private outpost has access to a large share of the map population.
- **two_jewels**. Two private outposts each serve a large town while ordinary outposts share rural zones.
- **one_crowded_zone**. Twenty-five monopoly zones sit alongside a single fifteen-outpost zone.
- **extreme_scarcity**. Seven drills together supply just one eighth of baseline demand.
- **supply_glut**. Seven drills together can supply four times baseline demand.
- **cheap_scarce_supply**. Two cheap drills have little capacity while two expensive drills provide most supply.
- **one_tight_supplier**. A single cheap drill supplies only a quarter of baseline demand.
- **five_zones**. Five zones of different populations each contain eight outposts.
- **thirty_zones**. Twenty solo catchments and ten two-outpost catchments give thirty zones.
- **one_shared_market**. All forty outposts compete in one zone.
- **two_shared_markets**. Two equally populous independent zones have twenty outposts each.
- **hub_and_spokes**. Ten hub sites serve the whole map alongside three local outposts in each zone.
- **large_tiny_shelf**. A broad shared market has uniformly tiny shelves that constrain most sites.
- **bimodal_shelves**. Half the sites have shelves an order of magnitude larger than the other half.
- **fragmented_supply**. Twenty small drills split normal total capacity at similar prices.
