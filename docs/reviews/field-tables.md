# Field study

As of 2026-12-05T09:38+02:00, plan 5 has 3,779 matches and 1,259 paired cases completed. Filled quotas account for 1,259 of 1,320 planned cases.

The plan uses 3 challengers, 2 rival mixes and 36 map types. All matches have twenty teams and forty outposts. Rounds span 300–800 ticks, with 500 sampled most often, and lots last 9–11 seconds.

The server's latest chunk admitted 15 team bots and rejected 1.

- **team_c12**. source check (import sys, name sys)

The highest-scoring lobby portfolio won in 35.3% of eligible cases on average. Location quality added 31.5% of the variation in final rank after outpost count.

## Overall results

| Slice | Challenger | Matches | Mean rank | First | Top 3 | Top 7 |
| --- | --- | --- | --- | --- | --- | --- |
| All | proven_2 | 1260 | 4.85 ± 0.28 | 31.7% [29.2%, 34.4%] | 59.4% [56.7%, 62.1%] | 78.3% [75.9%, 80.4%] |
| All | ours_v2 | 1260 | 4.69 ± 0.25 | 24.4% [22.1%, 26.8%] | 55.3% [52.6%, 58.0%] | 81.3% [79.1%, 83.4%] |
| All | ours_atlas | 1259 | 5.56 ± 0.30 | 27.8% [25.4%, 30.3%] | 54.6% [51.8%, 57.3%] | 72.5% [70.0%, 74.9%] |

## Results by rival mix

| Slice | Challenger | Matches | Mean rank | First | Top 3 | Top 7 |
| --- | --- | --- | --- | --- | --- | --- |
| distinct | proven_2 | 630 | 2.72 ± 0.22 | 42.4% [38.6%, 46.3%] | 77.1% [73.7%, 80.3%] | 95.4% [93.5%, 96.8%] |
| distinct | ours_v2 | 630 | 2.96 ± 0.19 | 31.0% [27.5%, 34.7%] | 71.7% [68.1%, 75.1%] | 95.2% [93.3%, 96.6%] |
| distinct | ours_atlas | 629 | 2.74 ± 0.18 | 38.6% [34.9%, 42.5%] | 75.5% [72.0%, 78.7%] | 94.6% [92.5%, 96.1%] |
| strongest | proven_2 | 630 | 6.97 ± 0.46 | 21.1% [18.1%, 24.5%] | 41.7% [38.0%, 45.6%] | 61.1% [57.2%, 64.8%] |
| strongest | ours_v2 | 630 | 6.43 ± 0.41 | 17.8% [15.0%, 21.0%] | 38.9% [35.2%, 42.8%] | 67.5% [63.7%, 71.0%] |
| strongest | ours_atlas | 630 | 8.37 ± 0.49 | 17.0% [14.3%, 20.1%] | 33.7% [30.1%, 37.4%] | 50.5% [46.6%, 54.4%] |

## Results by map type

| Slice | Challenger | Matches | Mean rank | First | Top 3 | Top 7 |
| --- | --- | --- | --- | --- | --- | --- |
| default_like | proven_2 | 56 | 4.25 ± 1.18 | 35.7% [24.5%, 48.8%] | 66.1% [53.0%, 77.1%] | 78.6% [66.2%, 87.3%] |
| default_like | ours_v2 | 56 | 4.52 ± 1.08 | 12.5% [6.2%, 23.6%] | 58.9% [45.9%, 70.8%] | 83.9% [72.2%, 91.3%] |
| default_like | ours_atlas | 56 | 4.64 ± 1.22 | 26.8% [17.0%, 39.6%] | 64.3% [51.2%, 75.5%] | 78.6% [66.2%, 87.3%] |
| scarce_supply | proven_2 | 56 | 3.68 ± 0.81 | 25.0% [15.5%, 37.7%] | 69.6% [56.7%, 80.1%] | 83.9% [72.2%, 91.3%] |
| scarce_supply | ours_v2 | 56 | 5.07 ± 1.14 | 10.7% [5.0%, 21.5%] | 57.1% [44.1%, 69.2%] | 73.2% [60.4%, 83.0%] |
| scarce_supply | ours_atlas | 56 | 4.54 ± 1.19 | 25.0% [15.5%, 37.7%] | 66.1% [53.0%, 77.1%] | 76.8% [64.2%, 85.9%] |
| abundant_supply | proven_2 | 56 | 4.43 ± 1.16 | 35.7% [24.5%, 48.8%] | 58.9% [45.9%, 70.8%] | 76.8% [64.2%, 85.9%] |
| abundant_supply | ours_v2 | 56 | 5.75 ± 1.40 | 25.0% [15.5%, 37.7%] | 48.2% [35.7%, 61.0%] | 73.2% [60.4%, 83.0%] |
| abundant_supply | ours_atlas | 56 | 4.82 ± 1.35 | 41.1% [29.2%, 54.1%] | 62.5% [49.4%, 74.0%] | 71.4% [58.5%, 81.6%] |
| few_big_zones | proven_2 | 56 | 2.91 ± 0.91 | 57.1% [44.1%, 69.2%] | 76.8% [64.2%, 85.9%] | 89.3% [78.5%, 95.0%] |
| few_big_zones | ours_v2 | 56 | 4.02 ± 1.08 | 30.4% [19.9%, 43.3%] | 64.3% [51.2%, 75.5%] | 85.7% [74.3%, 92.6%] |
| few_big_zones | ours_atlas | 56 | 3.05 ± 0.95 | 57.1% [44.1%, 69.2%] | 76.8% [64.2%, 85.9%] | 87.5% [76.4%, 93.8%] |
| many_small_zones | proven_2 | 56 | 4.50 ± 1.13 | 23.2% [14.1%, 35.8%] | 64.3% [51.2%, 75.5%] | 76.8% [64.2%, 85.9%] |
| many_small_zones | ours_v2 | 56 | 5.34 ± 1.01 | 8.9% [3.9%, 19.3%] | 39.3% [27.6%, 52.4%] | 80.4% [68.2%, 88.7%] |
| many_small_zones | ours_atlas | 56 | 6.52 ± 1.42 | 7.1% [2.8%, 17.0%] | 42.9% [30.8%, 55.9%] | 69.6% [56.7%, 80.1%] |
| high_overlap | proven_2 | 56 | 3.73 ± 1.26 | 42.9% [30.8%, 55.9%] | 78.6% [66.2%, 87.3%] | 87.5% [76.4%, 93.8%] |
| high_overlap | ours_v2 | 56 | 3.48 ± 1.17 | 46.4% [34.0%, 59.3%] | 73.2% [60.4%, 83.0%] | 87.5% [76.4%, 93.8%] |
| high_overlap | ours_atlas | 56 | 4.80 ± 1.60 | 32.1% [21.4%, 45.2%] | 76.8% [64.2%, 85.9%] | 80.4% [68.2%, 88.7%] |
| no_overlap | proven_2 | 56 | 6.91 ± 1.78 | 25.0% [15.5%, 37.7%] | 51.8% [39.0%, 64.3%] | 67.9% [54.8%, 78.6%] |
| no_overlap | ours_v2 | 56 | 3.38 ± 1.00 | 33.9% [22.9%, 47.0%] | 73.2% [60.4%, 83.0%] | 92.9% [83.0%, 97.2%] |
| no_overlap | ours_atlas | 56 | 7.80 ± 1.87 | 19.6% [11.3%, 31.8%] | 44.6% [32.4%, 57.6%] | 62.5% [49.4%, 74.0%] |
| cheap_vs_expensive_suppliers | proven_2 | 56 | 3.50 ± 0.93 | 33.9% [22.9%, 47.0%] | 66.1% [53.0%, 77.1%] | 85.7% [74.3%, 92.6%] |
| cheap_vs_expensive_suppliers | ours_v2 | 56 | 3.86 ± 0.83 | 25.0% [15.5%, 37.7%] | 60.7% [47.6%, 72.4%] | 89.3% [78.5%, 95.0%] |
| cheap_vs_expensive_suppliers | ours_atlas | 56 | 3.71 ± 0.98 | 35.7% [24.5%, 48.8%] | 67.9% [54.8%, 78.6%] | 85.7% [74.3%, 92.6%] |
| tiny_shelves | proven_2 | 56 | 5.48 ± 0.97 | 10.7% [5.0%, 21.5%] | 32.1% [21.4%, 45.2%] | 78.6% [66.2%, 87.3%] |
| tiny_shelves | ours_v2 | 56 | 4.07 ± 0.60 | 3.6% [1.0%, 12.1%] | 48.2% [35.7%, 61.0%] | 96.4% [87.9%, 99.0%] |
| tiny_shelves | ours_atlas | 56 | 6.11 ± 1.13 | 8.9% [3.9%, 19.3%] | 30.4% [19.9%, 43.3%] | 71.4% [58.5%, 81.6%] |
| huge_shelves | proven_2 | 56 | 3.45 ± 1.03 | 50.0% [37.3%, 62.7%] | 75.0% [62.3%, 84.5%] | 83.9% [72.2%, 91.3%] |
| huge_shelves | ours_v2 | 56 | 4.46 ± 1.05 | 30.4% [19.9%, 43.3%] | 50.0% [37.3%, 62.7%] | 80.4% [68.2%, 88.7%] |
| huge_shelves | ours_atlas | 56 | 4.59 ± 1.16 | 30.4% [19.9%, 43.3%] | 64.3% [51.2%, 75.5%] | 75.0% [62.3%, 84.5%] |
| few_outposts | proven_2 | 56 | 3.34 ± 0.92 | 39.3% [27.6%, 52.4%] | 73.2% [60.4%, 83.0%] | 87.5% [76.4%, 93.8%] |
| few_outposts | ours_v2 | 56 | 4.71 ± 1.13 | 26.8% [17.0%, 39.6%] | 53.6% [40.7%, 66.0%] | 78.6% [66.2%, 87.3%] |
| few_outposts | ours_atlas | 56 | 4.71 ± 1.23 | 33.9% [22.9%, 47.0%] | 62.5% [49.4%, 74.0%] | 73.2% [60.4%, 83.0%] |
| one_supplier | proven_2 | 56 | 3.89 ± 0.96 | 35.7% [24.5%, 48.8%] | 64.3% [51.2%, 75.5%] | 82.1% [70.2%, 90.0%] |
| one_supplier | ours_v2 | 56 | 4.59 ± 1.17 | 28.6% [18.4%, 41.5%] | 55.4% [42.4%, 67.6%] | 80.4% [68.2%, 88.7%] |
| one_supplier | ours_atlas | 56 | 4.66 ± 1.14 | 33.9% [22.9%, 47.0%] | 57.1% [44.1%, 69.2%] | 76.8% [64.2%, 85.9%] |
| dominant_zone | proven_2 | 28 | 10.39 ± 2.24 | 14.3% [5.7%, 31.5%] | 17.9% [7.9%, 35.6%] | 32.1% [17.9%, 50.7%] |
| dominant_zone | ours_v2 | 28 | 9.54 ± 1.62 | 0.0% [0.0%, 12.1%] | 10.7% [3.7%, 27.2%] | 32.1% [17.9%, 50.7%] |
| dominant_zone | ours_atlas | 28 | 10.79 ± 1.83 | 7.1% [2.0%, 22.6%] | 7.1% [2.0%, 22.6%] | 25.0% [12.7%, 43.4%] |
| rich_and_poor | proven_2 | 24 | 4.04 ± 1.04 | 8.3% [2.3%, 25.8%] | 58.3% [38.8%, 75.5%] | 91.7% [74.2%, 97.7%] |
| rich_and_poor | ours_v2 | 24 | 3.42 ± 1.19 | 45.8% [27.9%, 64.9%] | 58.3% [38.8%, 75.5%] | 83.3% [64.1%, 93.3%] |
| rich_and_poor | ours_atlas | 24 | 4.83 ± 1.80 | 12.5% [4.3%, 31.0%] | 58.3% [38.8%, 75.5%] | 83.3% [64.1%, 93.3%] |
| three_zones_per_site | proven_2 | 23 | 2.26 ± 0.79 | 43.5% [25.6%, 63.2%] | 82.6% [62.9%, 93.0%] | 95.7% [79.0%, 99.2%] |
| three_zones_per_site | ours_v2 | 23 | 2.30 ± 0.65 | 43.5% [25.6%, 63.2%] | 73.9% [53.5%, 87.5%] | 100.0% [85.7%, 100.0%] |
| three_zones_per_site | ours_atlas | 23 | 2.70 ± 1.14 | 52.2% [33.0%, 70.8%] | 78.3% [58.1%, 90.3%] | 87.0% [67.9%, 95.5%] |
| pure_monopolies | proven_2 | 23 | 3.13 ± 1.64 | 43.5% [25.6%, 63.2%] | 82.6% [62.9%, 93.0%] | 87.0% [67.9%, 95.5%] |
| pure_monopolies | ours_v2 | 23 | 3.78 ± 1.45 | 13.0% [4.5%, 32.1%] | 73.9% [53.5%, 87.5%] | 87.0% [67.9%, 95.5%] |
| pure_monopolies | ours_atlas | 23 | 4.91 ± 2.36 | 39.1% [22.2%, 59.2%] | 73.9% [53.5%, 87.5%] | 73.9% [53.5%, 87.5%] |
| twin_outposts | proven_2 | 24 | 4.25 ± 1.69 | 20.8% [9.2%, 40.5%] | 58.3% [38.8%, 75.5%] | 91.7% [74.2%, 97.7%] |
| twin_outposts | ours_v2 | 24 | 3.83 ± 1.35 | 25.0% [12.0%, 44.9%] | 62.5% [42.7%, 78.8%] | 87.5% [69.0%, 95.7%] |
| twin_outposts | ours_atlas | 24 | 6.88 ± 2.43 | 8.3% [2.3%, 25.8%] | 41.7% [24.5%, 61.2%] | 75.0% [55.1%, 88.0%] |
| crowded_centre | proven_2 | 28 | 8.36 ± 2.87 | 28.6% [15.3%, 47.1%] | 42.9% [26.5%, 60.9%] | 57.1% [39.1%, 73.5%] |
| crowded_centre | ours_v2 | 28 | 2.11 ± 0.69 | 60.7% [42.4%, 76.4%] | 85.7% [68.5%, 94.3%] | 96.4% [82.3%, 99.4%] |
| crowded_centre | ours_atlas | 28 | 7.68 ± 2.86 | 32.1% [17.9%, 50.7%] | 53.6% [35.8%, 70.5%] | 64.3% [45.8%, 79.3%] |
| uneven_shelves | proven_2 | 24 | 4.79 ± 2.15 | 20.8% [9.2%, 40.5%] | 58.3% [38.8%, 75.5%] | 83.3% [64.1%, 93.3%] |
| uneven_shelves | ours_v2 | 24 | 4.21 ± 2.22 | 41.7% [24.5%, 61.2%] | 70.8% [50.8%, 85.1%] | 87.5% [69.0%, 95.7%] |
| uneven_shelves | ours_atlas | 24 | 7.54 ± 3.08 | 25.0% [12.0%, 44.9%] | 50.0% [31.4%, 68.6%] | 66.7% [46.7%, 82.0%] |
| inverted_shelves | proven_2 | 28 | 6.96 ± 1.99 | 10.7% [3.7%, 27.2%] | 25.0% [12.7%, 43.4%] | 71.4% [52.9%, 84.7%] |
| inverted_shelves | ours_v2 | 28 | 7.11 ± 2.07 | 17.9% [7.9%, 35.6%] | 32.1% [17.9%, 50.7%] | 64.3% [45.8%, 79.3%] |
| inverted_shelves | ours_atlas | 28 | 7.46 ± 2.22 | 7.1% [2.0%, 22.6%] | 32.1% [17.9%, 50.7%] | 67.9% [49.3%, 82.1%] |
| equal_sites | proven_2 | 28 | 4.54 ± 0.95 | 17.9% [7.9%, 35.6%] | 32.1% [17.9%, 50.7%] | 85.7% [68.5%, 94.3%] |
| equal_sites | ours_v2 | 28 | 3.11 ± 0.94 | 39.3% [23.6%, 57.6%] | 64.3% [45.8%, 79.3%] | 92.9% [77.4%, 98.0%] |
| equal_sites | ours_atlas | 28 | 3.82 ± 1.03 | 17.9% [7.9%, 35.6%] | 57.1% [39.1%, 73.5%] | 89.3% [72.8%, 96.3%] |
| one_jewel | proven_2 | 24 | 4.33 ± 1.80 | 45.8% [27.9%, 64.9%] | 54.2% [35.1%, 72.1%] | 79.2% [59.5%, 90.8%] |
| one_jewel | ours_v2 | 24 | 4.21 ± 1.29 | 25.0% [12.0%, 44.9%] | 54.2% [35.1%, 72.1%] | 87.5% [69.0%, 95.7%] |
| one_jewel | ours_atlas | 24 | 2.75 ± 0.92 | 50.0% [31.4%, 68.6%] | 70.8% [50.8%, 85.1%] | 95.8% [79.8%, 99.3%] |
| two_jewels | proven_2 | 24 | 2.92 ± 0.76 | 33.3% [18.0%, 53.3%] | 62.5% [42.7%, 78.8%] | 100.0% [86.2%, 100.0%] |
| two_jewels | ours_v2 | 24 | 5.12 ± 1.20 | 12.5% [4.3%, 31.0%] | 29.2% [14.9%, 49.2%] | 83.3% [64.1%, 93.3%] |
| two_jewels | ours_atlas | 24 | 3.00 ± 0.84 | 25.0% [12.0%, 44.9%] | 66.7% [46.7%, 82.0%] | 95.8% [79.8%, 99.3%] |
| one_crowded_zone | proven_2 | 23 | 7.91 ± 3.15 | 43.5% [25.6%, 63.2%] | 52.2% [33.0%, 70.8%] | 56.5% [36.8%, 74.4%] |
| one_crowded_zone | ours_v2 | 23 | 1.35 ± 0.44 | 82.6% [62.9%, 93.0%] | 95.7% [79.0%, 99.2%] | 100.0% [85.7%, 100.0%] |
| one_crowded_zone | ours_atlas | 23 | 8.87 ± 3.12 | 26.1% [12.5%, 46.5%] | 47.8% [29.2%, 67.0%] | 47.8% [29.2%, 67.0%] |
| extreme_scarcity | proven_2 | 24 | 9.50 ± 3.43 | 37.5% [21.2%, 57.3%] | 50.0% [31.4%, 68.6%] | 50.0% [31.4%, 68.6%] |
| extreme_scarcity | ours_v2 | 24 | 12.71 ± 3.08 | 8.3% [2.3%, 25.8%] | 20.8% [9.2%, 40.5%] | 41.7% [24.5%, 61.2%] |
| extreme_scarcity | ours_atlas | 24 | 10.92 ± 3.32 | 12.5% [4.3%, 31.0%] | 33.3% [18.0%, 53.3%] | 50.0% [31.4%, 68.6%] |
| supply_glut | proven_2 | 24 | 3.12 ± 1.44 | 50.0% [31.4%, 68.6%] | 79.2% [59.5%, 90.8%] | 87.5% [69.0%, 95.7%] |
| supply_glut | ours_v2 | 24 | 4.54 ± 1.93 | 29.2% [14.9%, 49.2%] | 58.3% [38.8%, 75.5%] | 83.3% [64.1%, 93.3%] |
| supply_glut | ours_atlas | 23 | 4.35 ± 1.92 | 47.8% [29.2%, 67.0%] | 56.5% [36.8%, 74.4%] | 78.3% [58.1%, 90.3%] |
| cheap_scarce_supply | proven_2 | 24 | 3.58 ± 0.74 | 0.0% [0.0%, 13.8%] | 58.3% [38.8%, 75.5%] | 95.8% [79.8%, 99.3%] |
| cheap_scarce_supply | ours_v2 | 24 | 3.79 ± 0.89 | 0.0% [0.0%, 13.8%] | 58.3% [38.8%, 75.5%] | 91.7% [74.2%, 97.7%] |
| cheap_scarce_supply | ours_atlas | 24 | 4.00 ± 0.95 | 0.0% [0.0%, 13.8%] | 54.2% [35.1%, 72.1%] | 91.7% [74.2%, 97.7%] |
| one_tight_supplier | proven_2 | 24 | 16.71 ± 0.89 | 0.0% [0.0%, 13.8%] | 0.0% [0.0%, 13.8%] | 0.0% [0.0%, 13.8%] |
| one_tight_supplier | ours_v2 | 24 | 12.17 ± 1.85 | 0.0% [0.0%, 13.8%] | 4.2% [0.7%, 20.2%] | 12.5% [4.3%, 31.0%] |
| one_tight_supplier | ours_atlas | 24 | 13.25 ± 0.97 | 0.0% [0.0%, 13.8%] | 0.0% [0.0%, 13.8%] | 0.0% [0.0%, 13.8%] |
| five_zones | proven_2 | 24 | 6.58 ± 2.78 | 37.5% [21.2%, 57.3%] | 62.5% [42.7%, 78.8%] | 62.5% [42.7%, 78.8%] |
| five_zones | ours_v2 | 24 | 4.17 ± 2.03 | 29.2% [14.9%, 49.2%] | 70.8% [50.8%, 85.1%] | 87.5% [69.0%, 95.7%] |
| five_zones | ours_atlas | 24 | 7.12 ± 2.88 | 41.7% [24.5%, 61.2%] | 54.2% [35.1%, 72.1%] | 58.3% [38.8%, 75.5%] |
| thirty_zones | proven_2 | 24 | 4.96 ± 1.90 | 25.0% [12.0%, 44.9%] | 58.3% [38.8%, 75.5%] | 75.0% [55.1%, 88.0%] |
| thirty_zones | ours_v2 | 24 | 3.37 ± 0.87 | 8.3% [2.3%, 25.8%] | 66.7% [46.7%, 82.0%] | 91.7% [74.2%, 97.7%] |
| thirty_zones | ours_atlas | 24 | 6.71 ± 2.20 | 16.7% [6.7%, 35.9%] | 45.8% [27.9%, 64.9%] | 58.3% [38.8%, 75.5%] |
| one_shared_market | proven_2 | 24 | 1.42 ± 0.29 | 70.8% [50.8%, 85.1%] | 100.0% [86.2%, 100.0%] | 100.0% [86.2%, 100.0%] |
| one_shared_market | ours_v2 | 24 | 2.96 ± 1.18 | 29.2% [14.9%, 49.2%] | 75.0% [55.1%, 88.0%] | 95.8% [79.8%, 99.3%] |
| one_shared_market | ours_atlas | 24 | 1.29 ± 0.28 | 79.2% [59.5%, 90.8%] | 95.8% [79.8%, 99.3%] | 100.0% [86.2%, 100.0%] |
| two_shared_markets | proven_2 | 24 | 1.25 ± 0.27 | 83.3% [64.1%, 93.3%] | 95.8% [79.8%, 99.3%] | 100.0% [86.2%, 100.0%] |
| two_shared_markets | ours_v2 | 24 | 2.71 ± 1.06 | 50.0% [31.4%, 68.6%] | 70.8% [50.8%, 85.1%] | 95.8% [79.8%, 99.3%] |
| two_shared_markets | ours_atlas | 24 | 2.08 ± 1.56 | 83.3% [64.1%, 93.3%] | 87.5% [69.0%, 95.7%] | 95.8% [79.8%, 99.3%] |
| hub_and_spokes | proven_2 | 23 | 6.13 ± 2.51 | 21.7% [9.7%, 41.9%] | 56.5% [36.8%, 74.4%] | 69.6% [49.1%, 84.4%] |
| hub_and_spokes | ours_v2 | 23 | 4.17 ± 1.64 | 8.7% [2.4%, 26.8%] | 65.2% [44.9%, 81.2%] | 82.6% [62.9%, 93.0%] |
| hub_and_spokes | ours_atlas | 23 | 8.04 ± 2.36 | 8.7% [2.4%, 26.8%] | 30.4% [15.6%, 50.9%] | 52.2% [33.0%, 70.8%] |
| large_tiny_shelf | proven_2 | 24 | 6.33 ± 1.06 | 0.0% [0.0%, 13.8%] | 12.5% [4.3%, 31.0%] | 62.5% [42.7%, 78.8%] |
| large_tiny_shelf | ours_v2 | 24 | 8.58 ± 1.16 | 0.0% [0.0%, 13.8%] | 0.0% [0.0%, 13.8%] | 54.2% [35.1%, 72.1%] |
| large_tiny_shelf | ours_atlas | 24 | 6.83 ± 1.21 | 0.0% [0.0%, 13.8%] | 4.2% [0.7%, 20.2%] | 62.5% [42.7%, 78.8%] |
| bimodal_shelves | proven_2 | 24 | 6.54 ± 1.98 | 4.2% [0.7%, 20.2%] | 33.3% [18.0%, 53.3%] | 66.7% [46.7%, 82.0%] |
| bimodal_shelves | ours_v2 | 24 | 5.04 ± 1.51 | 16.7% [6.7%, 35.9%] | 33.3% [18.0%, 53.3%] | 79.2% [59.5%, 90.8%] |
| bimodal_shelves | ours_atlas | 24 | 7.04 ± 2.35 | 12.5% [4.3%, 31.0%] | 33.3% [18.0%, 53.3%] | 66.7% [46.7%, 82.0%] |
| fragmented_supply | proven_2 | 24 | 3.33 ± 1.02 | 33.3% [18.0%, 53.3%] | 66.7% [46.7%, 82.0%] | 95.8% [79.8%, 99.3%] |
| fragmented_supply | ours_v2 | 24 | 4.71 ± 1.80 | 20.8% [9.2%, 40.5%] | 58.3% [38.8%, 75.5%] | 83.3% [64.1%, 93.3%] |
| fragmented_supply | ours_atlas | 24 | 5.08 ± 1.64 | 29.2% [14.9%, 49.2%] | 45.8% [27.9%, 64.9%] | 70.8% [50.8%, 85.1%] |

## Differences on the same case

Positive values favor the challenger in the second column. Net-worth change uses twice the difference divided by the sum of absolute net worths. Rank change is the number of places gained.

| Compared with | Challenger | Pairs | Net worth Δ | Ranks gained | Net worth spread |
| --- | --- | --- | --- | --- | --- |
| proven_2 | ours_v2 | 1260 | -1.3% ± 2.5% | 0.15 ± 0.28 | 44.4% |
| proven_2 | ours_atlas | 1259 | -3.6% ± 1.9% | -0.71 ± 0.21 | 35.3% |
| ours_v2 | ours_atlas | 1259 | -2.7% ± 2.3% | -0.86 ± 0.29 | 41.4% |

### Paired against v2 by rival mix

| Slice | Challenger | Pairs | Net worth Δ | Ranks gained |
| --- | --- | --- | --- | --- |
| distinct | ours_atlas | 629 | 3.4% ± 2.8% | 0.22 ± 0.18 |
| strongest | ours_atlas | 630 | -8.7% ± 3.5% | -1.94 ± 0.53 |

### Paired against v2 by map type

| Slice | Challenger | Pairs | Net worth Δ | Ranks gained |
| --- | --- | --- | --- | --- |
| default_like | ours_atlas | 56 | 0.8% ± 8.9% | -0.13 ± 1.26 |
| scarce_supply | ours_atlas | 56 | 7.0% ± 8.7% | 0.54 ± 1.16 |
| abundant_supply | ours_atlas | 56 | 6.6% ± 7.1% | 0.93 ± 1.19 |
| few_big_zones | ours_atlas | 56 | 10.2% ± 8.2% | 0.96 ± 1.29 |
| many_small_zones | ours_atlas | 56 | -4.1% ± 6.8% | -1.18 ± 1.20 |
| high_overlap | ours_atlas | 56 | -5.9% ± 7.6% | -1.32 ± 1.85 |
| no_overlap | ours_atlas | 56 | -21.3% ± 7.8% | -4.43 ± 1.76 |
| cheap_vs_expensive_suppliers | ours_atlas | 56 | 2.0% ± 6.9% | 0.14 ± 0.91 |
| tiny_shelves | ours_atlas | 56 | -11.8% ± 6.2% | -2.04 ± 1.18 |
| huge_shelves | ours_atlas | 56 | 1.2% ± 8.0% | -0.13 ± 1.35 |
| few_outposts | ours_atlas | 56 | 4.1% ± 6.8% | 0.00 ± 0.94 |
| one_supplier | ours_atlas | 56 | 2.9% ± 7.0% | -0.07 ± 0.98 |
| dominant_zone | ours_atlas | 28 | -11.8% ± 28.0% | -1.25 ± 2.17 |
| rich_and_poor | ours_atlas | 24 | -25.0% ± 22.2% | -1.42 ± 1.95 |
| three_zones_per_site | ours_atlas | 23 | 1.0% ± 2.6% | -0.39 ± 1.20 |
| pure_monopolies | ours_atlas | 23 | -4.9% ± 8.3% | -1.13 ± 1.72 |
| twin_outposts | ours_atlas | 24 | -10.4% ± 12.8% | -3.04 ± 2.47 |
| crowded_centre | ours_atlas | 28 | -41.1% ± 17.5% | -5.57 ± 2.77 |
| uneven_shelves | ours_atlas | 24 | -16.0% ± 11.7% | -3.33 ± 2.63 |
| inverted_shelves | ours_atlas | 28 | -3.4% ± 6.5% | -0.36 ± 0.84 |
| equal_sites | ours_atlas | 28 | -1.7% ± 6.8% | -0.71 ± 1.43 |
| one_jewel | ours_atlas | 24 | 34.7% ± 25.0% | 1.46 ± 0.82 |
| two_jewels | ours_atlas | 24 | 43.3% ± 26.3% | 2.13 ± 1.20 |
| one_crowded_zone | ours_atlas | 23 | -32.6% ± 12.3% | -7.52 ± 3.08 |
| extreme_scarcity | ours_atlas | 24 | 35.5% ± 32.8% | 1.79 ± 1.80 |
| supply_glut | ours_atlas | 23 | 7.6% ± 13.5% | 0.30 ± 1.97 |
| cheap_scarce_supply | ours_atlas | 24 | 2.6% ± 10.8% | -0.21 ± 0.53 |
| one_tight_supplier | ours_atlas | 24 | -2.9% ± 44.4% | -1.08 ± 1.69 |
| five_zones | ours_atlas | 24 | -15.9% ± 14.4% | -2.96 ± 2.88 |
| thirty_zones | ours_atlas | 24 | -17.3% ± 12.3% | -3.33 ± 2.24 |
| one_shared_market | ours_atlas | 24 | 7.5% ± 1.7% | 1.67 ± 1.15 |
| two_shared_markets | ours_atlas | 24 | 4.6% ± 5.2% | 0.62 ± 1.76 |
| hub_and_spokes | ours_atlas | 23 | -66.2% ± 27.5% | -3.87 ± 1.93 |
| large_tiny_shelf | ours_atlas | 24 | 4.8% ± 0.8% | 1.75 ± 0.66 |
| bimodal_shelves | ours_atlas | 24 | -10.0% ± 11.2% | -2.00 ± 2.29 |
| fragmented_supply | ours_atlas | 24 | 2.0% ± 12.2% | -0.38 ± 1.79 |

## Team-bot league

Net-worth ranks are averaged within a match for repeated seats of the same bot. The league pools bot revisions and mixes. The strongest field uses only the distinct and half-reference matches for each currently admitted revision.

| Bot | Mean rank | Matches | Seats | Revisions | Callback errors |
| --- | --- | --- | --- | --- | --- |
| team_x3 | 5.53 | 3773 | 7808 | 1 | 0 |
| team_x2 | 5.98 | 3761 | 7823 | 1 | 0 |
| team_x4 | 8.45 | 3770 | 7829 | 1 | 0 |
| team_c10 | 8.60 | 3740 | 7790 | 1 | 0 |
| team_c11 | 8.84 | 3773 | 7829 | 1 | 0 |
| team_c07 | 9.37 | 1931 | 2018 | 1 | 0 |
| team_c06 | 9.63 | 1898 | 1919 | 1 | 0 |
| team_c08 | 9.70 | 1895 | 1907 | 1 | 0 |
| team_c04 | 9.70 | 2081 | 2513 | 1 | 0 |
| team_c09 | 10.75 | 1901 | 1925 | 1 | 0 |
| team_x1 | 11.54 | 3581 | 7280 | 1 | 0 |
| team_c05 | 12.35 | 1895 | 1907 | 1 | 0 |
| team_c03 | 15.72 | 1889 | 1889 | 1 | 0 |
| team_c01 | 17.08 | 1892 | 1898 | 1 | 0 |
| team_c02 | 18.10 | 1895 | 1910 | 1 | 0 |

## Where the challengers lose

A loss means a rival finished with more net worth. Tied leaders with different labels are both counted. A challenger label can appear as its own opponent in the three-copy field.

| Challenger | Most frequent winning rivals (matches) | Worst deficit | Mix | Map | Winning rival | Match seed |
| --- | --- | --- | --- | --- | --- | --- |
| proven_2 | team_x2 (278), team_x3 (186), team_c10 (108), team_x1 (101), team_x4 (78) | -23,273,477 | strongest | one_jewel | team_x1 | 10330202064450586175 |
| ours_v2 | team_x2 (344), team_x3 (191), team_c11 (102), team_c10 (101), team_x1 (85) | -22,832,111 | strongest | one_jewel | team_c11 | 17408658481931890748 |
| ours_atlas | team_x2 (306), team_x3 (208), team_c10 (119), team_x1 (87), team_x4 (77) | -23,125,419 | strongest | one_jewel | team_x1 | 10330202064450586175 |

| Challenger | Slice | Outright losses | Most frequent winning rivals |
| --- | --- | --- | --- |
| ours_atlas | abundant_supply | 33/56 | team_x2 (13), team_x3 (9), team_c11 (5) |
| ours_atlas | bimodal_shelves | 21/24 | team_x2 (10), team_c10 (3), team_c08 (3) |
| ours_atlas | cheap_scarce_supply | 24/24 | team_x4 (24) |
| ours_atlas | cheap_vs_expensive_suppliers | 36/56 | team_x3 (21), team_x2 (9), team_c11 (3) |
| ours_atlas | crowded_centre | 19/28 | team_x2 (13), team_x3 (2), team_c10 (2) |
| ours_atlas | default_like | 41/56 | team_x2 (22), team_x3 (14), team_c10 (3) |
| ours_atlas | dominant_zone | 26/28 | team_x2 (12), team_c11 (6), team_c10 (3) |
| ours_atlas | equal_sites | 23/28 | team_c10 (15), team_x2 (3), team_x3 (2) |
| ours_atlas | extreme_scarcity | 21/24 | team_x4 (14), team_c04 (5), team_c10 (2) |
| ours_atlas | few_big_zones | 24/56 | team_x2 (8), team_x3 (6), team_x1 (5) |
| ours_atlas | few_outposts | 37/56 | team_x2 (18), team_x3 (11), team_c10 (3) |
| ours_atlas | five_zones | 14/24 | team_x2 (7), team_c10 (4), team_x3 (3) |
| ours_atlas | fragmented_supply | 17/24 | team_x2 (9), team_x3 (6), team_c10 (2) |
| ours_atlas | high_overlap | 38/56 | team_x2 (17), team_c10 (8), team_x3 (7) |
| ours_atlas | hub_and_spokes | 21/23 | team_x2 (9), team_x1 (4), team_x3 (3) |
| ours_atlas | huge_shelves | 39/56 | team_x2 (18), team_x3 (12), team_c11 (4) |
| ours_atlas | inverted_shelves | 26/28 | team_x3 (12), team_x2 (6), team_x1 (2) |
| ours_atlas | large_tiny_shelf | 24/24 | team_c08 (11), team_x4 (9), team_x1 (4) |
| ours_atlas | many_small_zones | 52/56 | team_x3 (17), team_x2 (15), team_x1 (13) |
| ours_atlas | no_overlap | 45/56 | team_c10 (20), team_x3 (9), team_x2 (7) |
| ours_atlas | one_crowded_zone | 17/23 | team_x2 (8), team_c10 (7), team_c11 (1) |
| ours_atlas | one_jewel | 12/24 | team_x2 (4), team_c11 (3), blind_astra (1) |
| ours_atlas | one_shared_market | 5/24 | team_c10 (4), team_c06 (1) |
| ours_atlas | one_supplier | 37/56 | team_x2 (19), team_x3 (10), team_c10 (3) |
| ours_atlas | one_tight_supplier | 24/24 | team_x3 (14), team_c11 (6), team_x4 (2) |
| ours_atlas | pure_monopolies | 14/23 | team_x2 (6), team_x1 (4), team_x3 (3) |
| ours_atlas | rich_and_poor | 21/24 | team_x2 (12), team_x1 (4), team_x3 (3) |
| ours_atlas | scarce_supply | 42/56 | team_x2 (29), team_x3 (7), team_x4 (4) |
| ours_atlas | supply_glut | 12/23 | team_x1 (4), team_x2 (4), team_x3 (3) |
| ours_atlas | thirty_zones | 20/24 | team_x2 (10), team_x1 (6), team_x3 (3) |
| ours_atlas | three_zones_per_site | 11/23 | team_c10 (8), team_x3 (2), team_c11 (1) |
| ours_atlas | tiny_shelves | 51/56 | team_x1 (21), team_x3 (18), team_x4 (6) |
| ours_atlas | twin_outposts | 22/24 | team_x2 (7), team_x4 (4), team_x1 (4) |
| ours_atlas | two_jewels | 18/24 | team_x2 (7), team_c11 (7), team_x1 (2) |
| ours_atlas | two_shared_markets | 4/24 | team_c10 (3), team_c06 (1) |
| ours_atlas | uneven_shelves | 18/24 | team_x3 (6), team_c10 (5), team_c11 (3) |
| ours_atlas | distinct | 386/629 | team_x2 (154), team_x3 (67), team_c11 (38) |
| ours_atlas | strongest | 523/630 | team_x2 (152), team_x3 (141), team_c10 (93) |
| ours_v2 | abundant_supply | 42/56 | team_x2 (16), team_x3 (10), team_c10 (6) |
| ours_v2 | bimodal_shelves | 20/24 | team_x2 (7), team_x4 (4), team_c08 (4) |
| ours_v2 | cheap_scarce_supply | 24/24 | team_x4 (24) |
| ours_v2 | cheap_vs_expensive_suppliers | 42/56 | team_x3 (18), team_x2 (17), team_c11 (3) |
| ours_v2 | crowded_centre | 11/28 | team_x2 (6), team_c11 (2), team_c10 (2) |
| ours_v2 | default_like | 49/56 | team_x2 (28), team_x3 (10), team_c11 (5) |
| ours_v2 | dominant_zone | 28/28 | team_x2 (12), team_c11 (6), team_x1 (3) |
| ours_v2 | equal_sites | 17/28 | team_c10 (7), team_x2 (2), team_x4 (2) |
| ours_v2 | extreme_scarcity | 22/24 | team_x4 (12), team_c04 (7), team_x2 (1) |
| ours_v2 | few_big_zones | 39/56 | team_x2 (14), team_x3 (9), team_c11 (7) |
| ours_v2 | few_outposts | 41/56 | team_x2 (23), team_x3 (6), team_x1 (4) |
| ours_v2 | five_zones | 17/24 | team_x2 (10), team_c11 (3), team_x1 (2) |
| ours_v2 | fragmented_supply | 19/24 | team_x2 (11), team_x3 (3), team_c10 (2) |
| ours_v2 | high_overlap | 30/56 | team_x3 (12), team_x2 (7), team_c11 (3) |
| ours_v2 | hub_and_spokes | 21/23 | team_x2 (9), team_x3 (4), team_x1 (3) |
| ours_v2 | huge_shelves | 39/56 | team_x2 (19), team_c11 (7), team_x3 (4) |
| ours_v2 | inverted_shelves | 23/28 | team_x2 (10), team_x3 (8), team_c10 (2) |
| ours_v2 | large_tiny_shelf | 24/24 | team_c08 (11), team_x4 (9), team_x1 (4) |
| ours_v2 | many_small_zones | 51/56 | team_x3 (19), team_x2 (19), team_x1 (9) |
| ours_v2 | no_overlap | 37/56 | team_c10 (13), team_x3 (7), team_x2 (7) |
| ours_v2 | one_crowded_zone | 4/23 | team_x2 (2), team_c11 (1), team_c10 (1) |
| ours_v2 | one_jewel | 18/24 | team_x2 (6), team_c11 (6), team_x3 (2) |
| ours_v2 | one_shared_market | 17/24 | team_c10 (11), team_x3 (3), team_c11 (3) |
| ours_v2 | one_supplier | 40/56 | team_x2 (21), team_x3 (10), team_x1 (6) |
| ours_v2 | one_tight_supplier | 24/24 | team_c11 (9), team_x3 (6), team_x4 (4) |
| ours_v2 | pure_monopolies | 20/23 | team_x2 (12), team_x1 (4), team_x3 (3) |
| ours_v2 | rich_and_poor | 13/24 | team_x2 (7), team_c11 (2), team_x1 (2) |
| ours_v2 | scarce_supply | 50/56 | team_x2 (33), team_x3 (11), team_x4 (4) |
| ours_v2 | supply_glut | 17/24 | team_x3 (7), team_x2 (4), team_x1 (3) |
| ours_v2 | thirty_zones | 22/24 | team_x2 (11), team_x3 (6), team_x1 (3) |
| ours_v2 | three_zones_per_site | 13/23 | team_c10 (9), team_x3 (2), team_c11 (1) |
| ours_v2 | tiny_shelves | 54/56 | team_x1 (24), team_x3 (12), team_x2 (12) |
| ours_v2 | twin_outposts | 18/24 | team_x2 (8), team_x4 (3), team_c11 (3) |
| ours_v2 | two_jewels | 21/24 | team_c11 (11), team_x2 (5), team_x3 (2) |
| ours_v2 | two_shared_markets | 12/24 | team_c10 (9), team_c11 (2), team_x3 (1) |
| ours_v2 | uneven_shelves | 14/24 | team_x2 (5), team_c11 (4), team_x3 (3) |
| ours_v2 | distinct | 435/630 | team_x2 (178), team_c11 (62), team_x3 (55) |
| ours_v2 | strongest | 518/630 | team_x2 (166), team_x3 (136), team_c10 (75) |
| proven_2 | abundant_supply | 36/56 | team_x2 (15), team_x1 (8), team_c11 (6) |
| proven_2 | bimodal_shelves | 23/24 | team_x2 (9), team_c10 (5), team_x4 (3) |
| proven_2 | cheap_scarce_supply | 24/24 | team_x4 (24) |
| proven_2 | cheap_vs_expensive_suppliers | 37/56 | team_x3 (19), team_x2 (7), team_x1 (7) |
| proven_2 | crowded_centre | 20/28 | team_x2 (14), team_x1 (2), team_x3 (2) |
| proven_2 | default_like | 36/56 | team_x2 (21), team_x3 (12), team_x1 (3) |
| proven_2 | dominant_zone | 24/28 | team_x2 (12), team_x1 (5), team_c10 (3) |
| proven_2 | equal_sites | 23/28 | team_c10 (14), team_x2 (2), team_c04 (1) |
| proven_2 | extreme_scarcity | 15/24 | team_x4 (9), team_c10 (4), team_c04 (2) |
| proven_2 | few_big_zones | 24/56 | team_x2 (12), team_x3 (4), team_c10 (3) |
| proven_2 | few_outposts | 34/56 | team_x2 (16), team_x3 (9), team_x1 (4) |
| proven_2 | five_zones | 15/24 | team_x2 (5), team_c10 (5), team_x3 (3) |
| proven_2 | fragmented_supply | 16/24 | team_x2 (9), team_x3 (5), team_x4 (1) |
| proven_2 | high_overlap | 32/56 | team_x3 (13), team_x2 (7), team_c10 (5) |
| proven_2 | hub_and_spokes | 18/23 | team_x2 (9), team_x1 (4), team_c10 (2) |
| proven_2 | huge_shelves | 28/56 | team_x2 (11), team_x3 (10), team_x1 (4) |
| proven_2 | inverted_shelves | 25/28 | team_x3 (9), team_x2 (8), team_x1 (3) |
| proven_2 | large_tiny_shelf | 24/24 | team_c08 (11), team_x4 (9), team_x1 (4) |
| proven_2 | many_small_zones | 43/56 | team_x3 (16), team_x2 (16), team_x1 (8) |
| proven_2 | no_overlap | 42/56 | team_c10 (17), team_x3 (9), team_x2 (4) |
| proven_2 | one_crowded_zone | 13/23 | team_c10 (5), team_x2 (4), team_c11 (2) |
| proven_2 | one_jewel | 13/24 | team_x2 (4), team_c11 (2), team_x1 (2) |
| proven_2 | one_shared_market | 7/24 | team_c10 (6), team_c11 (1) |
| proven_2 | one_supplier | 36/56 | team_x2 (18), team_x3 (10), team_x1 (4) |
| proven_2 | one_tight_supplier | 24/24 | team_c11 (9), team_x3 (8), team_x4 (3) |
| proven_2 | pure_monopolies | 13/23 | team_x2 (7), team_x3 (5), team_x1 (1) |
| proven_2 | rich_and_poor | 22/24 | team_x2 (13), team_x1 (4), team_x3 (3) |
| proven_2 | scarce_supply | 42/56 | team_x2 (28), team_x3 (7), team_x4 (5) |
| proven_2 | supply_glut | 12/24 | team_x3 (4), team_x2 (3), team_c10 (2) |
| proven_2 | thirty_zones | 18/24 | team_x1 (7), team_x2 (5), team_x3 (3) |
| proven_2 | three_zones_per_site | 13/23 | team_c10 (10), team_x3 (2), team_c11 (1) |
| proven_2 | tiny_shelves | 50/56 | team_x1 (22), team_x3 (18), team_x4 (7) |
| proven_2 | twin_outposts | 19/24 | team_x2 (9), team_x4 (2), team_c10 (2) |
| proven_2 | two_jewels | 16/24 | team_c11 (7), team_x2 (6), team_x1 (2) |
| proven_2 | two_shared_markets | 4/24 | team_c10 (2), team_c11 (1), team_c06 (1) |
| proven_2 | uneven_shelves | 19/24 | team_c10 (6), team_x2 (4), team_x3 (4) |
| proven_2 | distinct | 363/630 | team_x2 (134), team_x3 (65), team_c11 (38) |
| proven_2 | strongest | 497/630 | team_x2 (144), team_x3 (121), team_c10 (83) |

## How much outpost choice matters

Outpost earnings are net trading profit before the auction payment, including contract debits and refunds and the end-of-round value of remaining stock. Site correlations are within-match Spearman correlations among sold outposts. Tied or constant inputs can leave a correlation undefined. Each estimate averages available results within a case before averaging cases. The result shards number outposts in map order, with zone indexes pointing to population and the number of outposts sharing each zone.

Holdings R² is the share of variation in team rank associated with ranked outpost count and total lobby value. Site quality adds the lobby value after accounting for count. Trading yield adds net trading profit per unit of shelf-capped demand after accounting for both holdings measures. These descriptive shares reflect how the bots bid and trade on each map.

Lot order is numbered from the first lot. The adjusted column controls for lobby score. Best-portfolio wins divides credit among seats tied for the highest total lobby value.

| Map | Cases | Lobby ρ | Shared population ρ | Shelf-capped demand ρ | Lot order ρ | Lot order adjusted ρ | Lot order vs price ρ | Holdings R² | Site quality ΔR² | Trading yield ΔR² | Best portfolio wins |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| All | 1260 | 0.57 ± 0.01 | 0.57 ± 0.01 | 0.56 ± 0.01 | -0.08 ± 0.01 | -0.15 ± 0.01 | -0.70 ± 0.01 | 46.6% ± 1.6% | 31.5% ± 1.2% | 42.9% ± 1.6% | 35.3% ± 1.9% |
| default_like | 56 | 0.67 ± 0.04 | 0.67 ± 0.04 | 0.67 ± 0.04 | -0.05 ± 0.04 | -0.16 ± 0.04 | -0.68 ± 0.04 | 60.5% ± 5.3% | 41.4% ± 4.0% | 32.2% ± 5.2% | 49.1% ± 9.2% |
| scarce_supply | 56 | 0.52 ± 0.05 | 0.52 ± 0.05 | 0.52 ± 0.05 | -0.14 ± 0.04 | -0.24 ± 0.03 | -0.67 ± 0.04 | 44.1% ± 7.1% | 28.2% ± 4.1% | 44.0% ± 6.5% | 47.6% ± 8.5% |
| abundant_supply | 56 | 0.72 ± 0.04 | 0.72 ± 0.04 | 0.72 ± 0.04 | -0.03 ± 0.05 | -0.13 ± 0.04 | -0.68 ± 0.05 | 69.5% ± 4.7% | 50.1% ± 3.7% | 23.2% ± 4.3% | 53.0% ± 9.2% |
| few_big_zones | 56 | 0.66 ± 0.04 | 0.66 ± 0.04 | 0.66 ± 0.04 | -0.09 ± 0.04 | -0.24 ± 0.04 | -0.70 ± 0.03 | 60.5% ± 5.8% | 42.1% ± 4.4% | 33.1% ± 5.8% | 47.6% ± 10.2% |
| many_small_zones | 56 | 0.68 ± 0.04 | 0.68 ± 0.04 | 0.68 ± 0.04 | -0.01 ± 0.05 | -0.09 ± 0.04 | -0.62 ± 0.05 | 59.7% ± 5.0% | 42.2% ± 3.4% | 32.7% ± 5.0% | 51.2% ± 8.4% |
| high_overlap | 56 | 0.64 ± 0.04 | 0.64 ± 0.04 | 0.64 ± 0.04 | -0.07 ± 0.04 | -0.17 ± 0.03 | -0.69 ± 0.04 | 56.2% ± 5.6% | 36.6% ± 4.1% | 36.3% ± 6.2% | 19.3% ± 7.0% |
| no_overlap | 56 | 0.41 ± 0.05 | 0.41 ± 0.05 | 0.41 ± 0.05 | -0.17 ± 0.04 | -0.21 ± 0.04 | -0.63 ± 0.05 | 39.0% ± 4.4% | 16.6% ± 3.3% | 50.1% ± 5.6% | 4.8% ± 3.3% |
| cheap_vs_expensive_suppliers | 56 | 0.62 ± 0.04 | 0.62 ± 0.04 | 0.62 ± 0.04 | -0.09 ± 0.04 | -0.17 ± 0.04 | -0.67 ± 0.04 | 56.3% ± 5.1% | 37.0% ± 4.2% | 36.4% ± 5.2% | 32.4% ± 8.6% |
| tiny_shelves | 56 | 0.66 ± 0.03 | 0.64 ± 0.03 | 0.65 ± 0.03 | 0.17 ± 0.06 | 0.20 ± 0.08 | -0.67 ± 0.05 | 50.7% ± 4.3% | 38.6% ± 3.5% | 37.4% ± 4.6% | 48.8% ± 9.7% |
| huge_shelves | 56 | 0.68 ± 0.04 | 0.68 ± 0.04 | 0.68 ± 0.04 | -0.06 ± 0.04 | -0.18 ± 0.04 | -0.68 ± 0.04 | 61.8% ± 5.8% | 45.2% ± 4.4% | 31.6% ± 5.7% | 47.6% ± 9.7% |
| few_outposts | 56 | 0.67 ± 0.04 | 0.67 ± 0.04 | 0.67 ± 0.04 | -0.08 ± 0.04 | -0.18 ± 0.04 | -0.67 ± 0.04 | 60.4% ± 5.8% | 42.6% ± 4.0% | 32.8% ± 5.7% | 48.8% ± 8.3% |
| one_supplier | 56 | 0.71 ± 0.04 | 0.71 ± 0.04 | 0.71 ± 0.04 | 0.04 ± 0.05 | -0.06 ± 0.05 | -0.64 ± 0.04 | 67.2% ± 5.1% | 48.7% ± 4.4% | 26.0% ± 4.6% | 52.1% ± 11.1% |
| dominant_zone | 28 | 0.44 ± 0.07 | 0.44 ± 0.07 | 0.44 ± 0.07 | 0.01 ± 0.08 | -0.06 ± 0.07 | -0.73 ± 0.03 | 46.7% ± 9.7% | 33.2% ± 7.7% | 31.2% ± 9.7% | 43.8% ± 10.1% |
| rich_and_poor | 24 | 0.68 ± 0.07 | 0.68 ± 0.07 | 0.68 ± 0.07 | 0.01 ± 0.07 | -0.10 ± 0.09 | -0.61 ± 0.06 | 62.5% ± 10.5% | 49.6% ± 9.1% | 26.2% ± 8.3% | 49.9% ± 13.4% |
| three_zones_per_site | 23 | — | — | — | -0.30 ± 0.04 | -0.30 ± 0.04 | -0.91 ± 0.03 | 3.5% ± 2.4% | 0.0% ± 0.0% | 95.4% ± 2.3% | 5.1% ± 0.1% |
| pure_monopolies | 23 | 0.84 ± 0.07 | 0.84 ± 0.07 | 0.84 ± 0.07 | 0.07 ± 0.07 | -0.07 ± 0.06 | -0.63 ± 0.07 | 73.8% ± 10.3% | 61.1% ± 7.9% | 17.6% ± 7.8% | 71.0% ± 13.5% |
| twin_outposts | 24 | 0.63 ± 0.06 | 0.63 ± 0.06 | 0.63 ± 0.06 | -0.12 ± 0.07 | -0.17 ± 0.05 | -0.64 ± 0.08 | 51.4% ± 7.9% | 32.1% ± 7.7% | 38.9% ± 8.6% | 21.8% ± 11.4% |
| crowded_centre | 28 | 0.66 ± 0.07 | 0.66 ± 0.07 | 0.66 ± 0.07 | -0.16 ± 0.06 | -0.25 ± 0.07 | -0.66 ± 0.06 | 53.6% ± 10.8% | 39.8% ± 8.2% | 38.5% ± 10.4% | 35.0% ± 7.6% |
| uneven_shelves | 24 | 0.23 ± 0.07 | 0.17 ± 0.06 | 0.26 ± 0.06 | -0.17 ± 0.07 | -0.16 ± 0.07 | -0.77 ± 0.07 | 27.2% ± 5.1% | 10.7% ± 3.4% | 32.8% ± 10.8% | 10.4% ± 3.5% |
| inverted_shelves | 28 | 0.54 ± 0.05 | 0.50 ± 0.05 | 0.26 ± 0.06 | -0.05 ± 0.06 | -0.10 ± 0.06 | -0.67 ± 0.07 | 48.0% ± 6.9% | 27.9% ± 5.7% | 29.1% ± 8.6% | 21.4% ± 10.2% |
| equal_sites | 28 | — | — | — | -0.27 ± 0.04 | -0.27 ± 0.04 | -0.89 ± 0.04 | 4.1% ± 2.6% | 0.0% ± 0.0% | 94.1% ± 2.8% | 5.1% ± 0.1% |
| one_jewel | 24 | 0.07 ± 0.06 | 0.07 ± 0.06 | 0.07 ± 0.06 | -0.23 ± 0.06 | -0.24 ± 0.06 | -0.75 ± 0.10 | 11.0% ± 4.6% | 4.7% ± 2.0% | 76.8% ± 6.4% | 62.5% ± 19.8% |
| two_jewels | 24 | 0.13 ± 0.06 | 0.13 ± 0.06 | 0.13 ± 0.06 | -0.16 ± 0.07 | -0.18 ± 0.07 | -0.75 ± 0.08 | 13.6% ± 4.9% | 9.0% ± 3.8% | 73.0% ± 6.7% | 50.7% ± 6.4% |
| one_crowded_zone | 23 | 0.50 ± 0.09 | 0.50 ± 0.09 | 0.50 ± 0.09 | -0.17 ± 0.07 | -0.27 ± 0.08 | -0.77 ± 0.06 | 34.1% ± 9.3% | 18.0% ± 4.8% | 57.5% ± 11.5% | 24.5% ± 8.1% |
| extreme_scarcity | 24 | 0.02 ± 0.08 | 0.02 ± 0.08 | 0.02 ± 0.08 | -0.28 ± 0.04 | -0.26 ± 0.04 | -0.68 ± 0.07 | 11.9% ± 2.8% | 8.9% ± 2.6% | 49.4% ± 4.8% | 6.9% ± 7.8% |
| supply_glut | 24 | 0.75 ± 0.05 | 0.75 ± 0.05 | 0.75 ± 0.05 | 0.03 ± 0.07 | -0.12 ± 0.05 | -0.66 ± 0.06 | 70.0% ± 7.9% | 53.6% ± 6.0% | 23.2% ± 7.0% | 49.3% ± 14.6% |
| cheap_scarce_supply | 24 | 0.23 ± 0.06 | 0.23 ± 0.06 | 0.23 ± 0.06 | 0.05 ± 0.11 | 0.05 ± 0.11 | -0.69 ± 0.05 | 19.2% ± 5.7% | 9.8% ± 3.6% | 70.6% ± 4.5% | 0.0% ± 0.0% |
| one_tight_supplier | 24 | 0.08 ± 0.06 | 0.08 ± 0.06 | 0.08 ± 0.06 | -0.28 ± 0.06 | -0.29 ± 0.06 | -0.67 ± 0.06 | 19.5% ± 4.6% | 6.5% ± 2.3% | 70.1% ± 5.6% | 8.3% ± 7.1% |
| five_zones | 24 | 0.69 ± 0.08 | 0.69 ± 0.08 | 0.69 ± 0.08 | -0.08 ± 0.07 | -0.24 ± 0.07 | -0.61 ± 0.08 | 55.3% ± 10.8% | 34.7% ± 7.4% | 36.4% ± 10.8% | 30.1% ± 9.6% |
| thirty_zones | 24 | 0.73 ± 0.06 | 0.73 ± 0.06 | 0.73 ± 0.06 | 0.00 ± 0.07 | -0.04 ± 0.06 | -0.63 ± 0.06 | 66.0% ± 8.6% | 46.6% ± 6.6% | 24.9% ± 8.0% | 59.4% ± 13.2% |
| one_shared_market | 24 | — | — | — | -0.25 ± 0.04 | -0.25 ± 0.04 | -0.96 ± 0.01 | 2.3% ± 1.7% | 0.0% ± 0.0% | 96.4% ± 1.7% | 5.1% ± 0.1% |
| two_shared_markets | 24 | — | — | — | -0.26 ± 0.03 | -0.26 ± 0.03 | -0.96 ± 0.01 | 4.7% ± 2.7% | 0.0% ± 0.0% | 94.1% ± 2.7% | 5.1% ± 0.1% |
| hub_and_spokes | 23 | 0.72 ± 0.10 | 0.72 ± 0.10 | 0.72 ± 0.10 | 0.02 ± 0.08 | -0.17 ± 0.12 | -0.62 ± 0.09 | 61.7% ± 12.5% | 47.7% ± 10.1% | 26.9% ± 9.8% | 49.3% ± 11.9% |
| large_tiny_shelf | 24 | — | — | — | 0.13 ± 0.08 | 0.13 ± 0.08 | -0.95 ± 0.01 | 2.2% ± 1.7% | 0.0% ± 0.0% | 94.7% ± 1.8% | 5.1% ± 0.1% |
| bimodal_shelves | 24 | 0.45 ± 0.05 | 0.44 ± 0.05 | 0.32 ± 0.05 | -0.06 ± 0.07 | -0.11 ± 0.06 | -0.69 ± 0.07 | 33.3% ± 6.8% | 18.3% ± 3.6% | 21.9% ± 8.2% | 2.8% ± 3.8% |
| fragmented_supply | 24 | 0.57 ± 0.08 | 0.57 ± 0.08 | 0.57 ± 0.08 | -0.04 ± 0.07 | -0.13 ± 0.07 | -0.67 ± 0.07 | 53.0% ± 9.7% | 35.7% ± 7.2% | 38.7% ± 9.2% | 45.1% ± 14.8% |

Of the maps with at least 20 eligible cases, site quality adds the most rank variation on **pure_monopolies** (61.1%) and the least on **three_zones_per_site** (0.0%).

### Return by auction price relative to lobby value

Return is net trading profit minus the auction payment, divided by the payment. The table uses sold outposts with positive lobby values, pools all matches, and reports medians.

| Paid / lobby value | Outposts | Median return on auction payment |
| --- | --- | --- |
| Below 0.25× | 141625 | 4408.9% |
| 0.25–0.50× | 140 | 195.1% |
| 0.50–1× | 22 | -100.0% |
| 1–2× | 0 | — |
| 2× and above | 0 | — |

## Coverage and limits

0 of 72 cells are empty. 48 cells have fewer than 20 complete paired cases. The overnight precision target applies to the pooled challenger comparison, and individual cells are exploratory.

The plan targets roughly a two-percentage-point 95% margin with a paired standard deviation near 0.365. Mean ranks and paired differences use 1.96 standard errors. Finish rates use Wilson 95% intervals. A single observation has no estimated standard error.

The simulator uses no network delay, publishes changed auction snapshots every 250 ms, and calls a trading policy once per tick when eligible. The sampled round length is announced to policies that accept it. Each round creates fresh policies with no memory between rounds. The field reference bot bids one credit.

Three copy seats use the featured challenger in each replay. Rival identities are fixed in the other mixes within a case. Team revisions and the adaptive strongest field can change between chunks. Measures here describe these fields and auction orders, with no causal assignment of sites to buyers.

| Map | Paired quota per mix | distinct | strongest |
| --- | --- | --- | --- |
| default_like | 30 | 28 | 28 |
| scarce_supply | 30 | 28 | 28 |
| abundant_supply | 30 | 28 | 28 |
| few_big_zones | 30 | 28 | 28 |
| many_small_zones | 30 | 28 | 28 |
| high_overlap | 30 | 28 | 28 |
| no_overlap | 30 | 28 | 28 |
| cheap_vs_expensive_suppliers | 30 | 28 | 28 |
| tiny_shelves | 30 | 28 | 28 |
| huge_shelves | 30 | 28 | 28 |
| few_outposts | 30 | 28 | 28 |
| one_supplier | 30 | 28 | 28 |
| dominant_zone | 15 | 14 | 14 |
| rich_and_poor | 12 | 12 | 12 |
| three_zones_per_site | 12 | 12 | 11 |
| pure_monopolies | 12 | 11 | 12 |
| twin_outposts | 12 | 12 | 12 |
| crowded_centre | 15 | 14 | 14 |
| uneven_shelves | 12 | 12 | 12 |
| inverted_shelves | 15 | 14 | 14 |
| equal_sites | 15 | 14 | 14 |
| one_jewel | 12 | 12 | 12 |
| two_jewels | 12 | 12 | 12 |
| one_crowded_zone | 12 | 12 | 11 |
| extreme_scarcity | 12 | 12 | 12 |
| supply_glut | 12 | 11 | 12 |
| cheap_scarce_supply | 12 | 12 | 12 |
| one_tight_supplier | 12 | 12 | 12 |
| five_zones | 12 | 12 | 12 |
| thirty_zones | 12 | 12 | 12 |
| one_shared_market | 12 | 12 | 12 |
| two_shared_markets | 12 | 12 | 12 |
| hub_and_spokes | 12 | 11 | 12 |
| large_tiny_shelf | 12 | 12 | 12 |
| bimodal_shelves | 12 | 12 | 12 |
| fragmented_supply | 12 | 12 | 12 |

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
