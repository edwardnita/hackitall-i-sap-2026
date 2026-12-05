# Field study

As of 2026-12-05T09:42+02:00, plan 5 has 3,960 matches and 1,320 paired cases completed. Filled quotas account for 1,320 of 1,320 planned cases.

The plan uses 3 challengers, 2 rival mixes and 36 map types. All matches have twenty teams and forty outposts. Rounds span 300–800 ticks, with 500 sampled most often, and lots last 9–11 seconds.

The server's latest chunk admitted 15 team bots and rejected 1.

- **team_c12**. source check (import sys, name sys)

The highest-scoring lobby portfolio won in 35.2% of eligible cases on average. Location quality added 31.7% of the variation in final rank after outpost count.

## Overall results

| Slice | Challenger | Matches | Mean rank | First | Top 3 | Top 7 |
| --- | --- | --- | --- | --- | --- | --- |
| All | proven_2 | 1320 | 4.88 ± 0.27 | 31.5% [29.1%, 34.1%] | 59.2% [56.5%, 61.8%] | 78.3% [76.0%, 80.4%] |
| All | ours_v2 | 1320 | 4.66 ± 0.24 | 24.2% [21.9%, 26.5%] | 55.5% [52.8%, 58.1%] | 81.5% [79.3%, 83.5%] |
| All | ours_atlas | 1320 | 5.52 ± 0.30 | 27.7% [25.3%, 30.1%] | 55.2% [52.5%, 57.8%] | 73.0% [70.6%, 75.4%] |

## Results by rival mix

| Slice | Challenger | Matches | Mean rank | First | Top 3 | Top 7 |
| --- | --- | --- | --- | --- | --- | --- |
| distinct | proven_2 | 660 | 2.73 ± 0.21 | 41.8% [38.1%, 45.6%] | 77.1% [73.8%, 80.2%] | 95.5% [93.6%, 96.8%] |
| distinct | ours_v2 | 660 | 2.97 ± 0.18 | 30.3% [26.9%, 33.9%] | 71.7% [68.1%, 75.0%] | 95.3% [93.4%, 96.7%] |
| distinct | ours_atlas | 660 | 2.75 ± 0.18 | 38.2% [34.6%, 41.9%] | 75.8% [72.3%, 78.9%] | 94.5% [92.5%, 96.0%] |
| strongest | proven_2 | 660 | 7.03 ± 0.45 | 21.2% [18.3%, 24.5%] | 41.2% [37.5%, 45.0%] | 61.1% [57.3%, 64.7%] |
| strongest | ours_v2 | 660 | 6.36 ± 0.40 | 18.0% [15.3%, 21.1%] | 39.2% [35.6%, 43.0%] | 67.7% [64.1%, 71.2%] |
| strongest | ours_atlas | 660 | 8.29 ± 0.48 | 17.1% [14.4%, 20.2%] | 34.5% [31.0%, 38.3%] | 51.5% [47.7%, 55.3%] |

## Results by map type

| Slice | Challenger | Matches | Mean rank | First | Top 3 | Top 7 |
| --- | --- | --- | --- | --- | --- | --- |
| default_like | proven_2 | 60 | 4.15 ± 1.11 | 35.0% [24.2%, 47.6%] | 66.7% [54.1%, 77.3%] | 80.0% [68.2%, 88.2%] |
| default_like | ours_v2 | 60 | 4.37 ± 1.02 | 15.0% [8.1%, 26.1%] | 60.0% [47.4%, 71.4%] | 85.0% [73.9%, 91.9%] |
| default_like | ours_atlas | 60 | 4.45 ± 1.15 | 26.7% [17.1%, 39.0%] | 66.7% [54.1%, 77.3%] | 80.0% [68.2%, 88.2%] |
| scarce_supply | proven_2 | 60 | 3.62 ± 0.76 | 25.0% [15.8%, 37.2%] | 68.3% [55.8%, 78.7%] | 85.0% [73.9%, 91.9%] |
| scarce_supply | ours_v2 | 60 | 5.15 ± 1.15 | 11.7% [5.8%, 22.2%] | 56.7% [44.1%, 68.4%] | 73.3% [61.0%, 82.9%] |
| scarce_supply | ours_atlas | 60 | 4.43 ± 1.13 | 26.7% [17.1%, 39.0%] | 66.7% [54.1%, 77.3%] | 78.3% [66.4%, 86.9%] |
| abundant_supply | proven_2 | 60 | 4.42 ± 1.11 | 35.0% [24.2%, 47.6%] | 60.0% [47.4%, 71.4%] | 76.7% [64.6%, 85.6%] |
| abundant_supply | ours_v2 | 60 | 5.60 ± 1.32 | 25.0% [15.8%, 37.2%] | 48.3% [36.2%, 60.7%] | 75.0% [62.8%, 84.2%] |
| abundant_supply | ours_atlas | 60 | 4.63 ± 1.28 | 40.0% [28.6%, 52.6%] | 65.0% [52.4%, 75.8%] | 73.3% [61.0%, 82.9%] |
| few_big_zones | proven_2 | 60 | 3.07 ± 0.88 | 55.0% [42.5%, 66.9%] | 73.3% [61.0%, 82.9%] | 88.3% [77.8%, 94.2%] |
| few_big_zones | ours_v2 | 60 | 4.02 ± 1.02 | 28.3% [18.5%, 40.8%] | 63.3% [50.7%, 74.4%] | 85.0% [73.9%, 91.9%] |
| few_big_zones | ours_atlas | 60 | 3.00 ± 0.89 | 56.7% [44.1%, 68.4%] | 76.7% [64.6%, 85.6%] | 88.3% [77.8%, 94.2%] |
| many_small_zones | proven_2 | 60 | 4.52 ± 1.06 | 21.7% [13.1%, 33.6%] | 63.3% [50.7%, 74.4%] | 78.3% [66.4%, 86.9%] |
| many_small_zones | ours_v2 | 60 | 5.32 ± 0.96 | 8.3% [3.6%, 18.1%] | 40.0% [28.6%, 52.6%] | 78.3% [66.4%, 86.9%] |
| many_small_zones | ours_atlas | 60 | 6.38 ± 1.35 | 8.3% [3.6%, 18.1%] | 43.3% [31.6%, 55.9%] | 70.0% [57.5%, 80.1%] |
| high_overlap | proven_2 | 60 | 3.87 ± 1.26 | 43.3% [31.6%, 55.9%] | 76.7% [64.6%, 85.6%] | 86.7% [75.8%, 93.1%] |
| high_overlap | ours_v2 | 60 | 3.38 ± 1.10 | 45.0% [33.1%, 57.5%] | 75.0% [62.8%, 84.2%] | 88.3% [77.8%, 94.2%] |
| high_overlap | ours_atlas | 60 | 4.67 ± 1.50 | 30.0% [19.9%, 42.5%] | 78.3% [66.4%, 86.9%] | 81.7% [70.1%, 89.4%] |
| no_overlap | proven_2 | 60 | 7.05 ± 1.73 | 25.0% [15.8%, 37.2%] | 51.7% [39.3%, 63.8%] | 66.7% [54.1%, 77.3%] |
| no_overlap | ours_v2 | 60 | 3.55 ± 1.01 | 31.7% [21.3%, 44.2%] | 71.7% [59.2%, 81.5%] | 91.7% [81.9%, 96.4%] |
| no_overlap | ours_atlas | 60 | 7.83 ± 1.80 | 20.0% [11.8%, 31.8%] | 45.0% [33.1%, 57.5%] | 61.7% [49.0%, 72.9%] |
| cheap_vs_expensive_suppliers | proven_2 | 60 | 3.60 ± 0.95 | 35.0% [24.2%, 47.6%] | 66.7% [54.1%, 77.3%] | 85.0% [73.9%, 91.9%] |
| cheap_vs_expensive_suppliers | ours_v2 | 60 | 3.97 ± 0.80 | 23.3% [14.4%, 35.4%] | 58.3% [45.7%, 69.9%] | 88.3% [77.8%, 94.2%] |
| cheap_vs_expensive_suppliers | ours_atlas | 60 | 3.82 ± 1.01 | 35.0% [24.2%, 47.6%] | 68.3% [55.8%, 78.7%] | 85.0% [73.9%, 91.9%] |
| tiny_shelves | proven_2 | 60 | 5.62 ± 1.01 | 11.7% [5.8%, 22.2%] | 31.7% [21.3%, 44.2%] | 78.3% [66.4%, 86.9%] |
| tiny_shelves | ours_v2 | 60 | 4.13 ± 0.60 | 3.3% [0.9%, 11.4%] | 48.3% [36.2%, 60.7%] | 95.0% [86.3%, 98.3%] |
| tiny_shelves | ours_atlas | 60 | 5.97 ± 1.08 | 10.0% [4.7%, 20.1%] | 31.7% [21.3%, 44.2%] | 73.3% [61.0%, 82.9%] |
| huge_shelves | proven_2 | 60 | 3.62 ± 1.05 | 48.3% [36.2%, 60.7%] | 73.3% [61.0%, 82.9%] | 83.3% [72.0%, 90.7%] |
| huge_shelves | ours_v2 | 60 | 4.42 ± 0.98 | 30.0% [19.9%, 42.5%] | 50.0% [37.7%, 62.3%] | 81.7% [70.1%, 89.4%] |
| huge_shelves | ours_atlas | 60 | 4.42 ± 1.09 | 31.7% [21.3%, 44.2%] | 66.7% [54.1%, 77.3%] | 76.7% [64.6%, 85.6%] |
| few_outposts | proven_2 | 60 | 3.35 ± 0.87 | 38.3% [27.1%, 51.0%] | 73.3% [61.0%, 82.9%] | 88.3% [77.8%, 94.2%] |
| few_outposts | ours_v2 | 60 | 4.60 ± 1.07 | 26.7% [17.1%, 39.0%] | 55.0% [42.5%, 66.9%] | 80.0% [68.2%, 88.2%] |
| few_outposts | ours_atlas | 60 | 4.58 ± 1.16 | 35.0% [24.2%, 47.6%] | 63.3% [50.7%, 74.4%] | 75.0% [62.8%, 84.2%] |
| one_supplier | proven_2 | 60 | 3.72 ± 0.91 | 38.3% [27.1%, 51.0%] | 66.7% [54.1%, 77.3%] | 83.3% [72.0%, 90.7%] |
| one_supplier | ours_v2 | 60 | 4.52 ± 1.10 | 26.7% [17.1%, 39.0%] | 55.0% [42.5%, 66.9%] | 81.7% [70.1%, 89.4%] |
| one_supplier | ours_atlas | 60 | 4.87 ± 1.16 | 31.7% [21.3%, 44.2%] | 56.7% [44.1%, 68.4%] | 75.0% [62.8%, 84.2%] |
| dominant_zone | proven_2 | 30 | 10.30 ± 2.22 | 16.7% [7.3%, 33.6%] | 20.0% [9.5%, 37.3%] | 33.3% [19.2%, 51.2%] |
| dominant_zone | ours_v2 | 30 | 9.40 ± 1.54 | 0.0% [0.0%, 11.4%] | 10.0% [3.5%, 25.6%] | 33.3% [19.2%, 51.2%] |
| dominant_zone | ours_atlas | 30 | 11.00 ± 1.82 | 6.7% [1.8%, 21.3%] | 6.7% [1.8%, 21.3%] | 23.3% [11.8%, 40.9%] |
| rich_and_poor | proven_2 | 24 | 4.04 ± 1.04 | 8.3% [2.3%, 25.8%] | 58.3% [38.8%, 75.5%] | 91.7% [74.2%, 97.7%] |
| rich_and_poor | ours_v2 | 24 | 3.42 ± 1.19 | 45.8% [27.9%, 64.9%] | 58.3% [38.8%, 75.5%] | 83.3% [64.1%, 93.3%] |
| rich_and_poor | ours_atlas | 24 | 4.83 ± 1.80 | 12.5% [4.3%, 31.0%] | 58.3% [38.8%, 75.5%] | 83.3% [64.1%, 93.3%] |
| three_zones_per_site | proven_2 | 24 | 2.42 ± 0.82 | 41.7% [24.5%, 61.2%] | 79.2% [59.5%, 90.8%] | 95.8% [79.8%, 99.3%] |
| three_zones_per_site | ours_v2 | 24 | 2.33 ± 0.62 | 41.7% [24.5%, 61.2%] | 75.0% [55.1%, 88.0%] | 100.0% [86.2%, 100.0%] |
| three_zones_per_site | ours_atlas | 24 | 2.83 ± 1.12 | 50.0% [31.4%, 68.6%] | 75.0% [55.1%, 88.0%] | 87.5% [69.0%, 95.7%] |
| pure_monopolies | proven_2 | 24 | 3.08 ± 1.57 | 41.7% [24.5%, 61.2%] | 83.3% [64.1%, 93.3%] | 87.5% [69.0%, 95.7%] |
| pure_monopolies | ours_v2 | 24 | 3.75 ± 1.39 | 12.5% [4.3%, 31.0%] | 75.0% [55.1%, 88.0%] | 87.5% [69.0%, 95.7%] |
| pure_monopolies | ours_atlas | 24 | 4.79 ± 2.27 | 37.5% [21.2%, 57.3%] | 75.0% [55.1%, 88.0%] | 75.0% [55.1%, 88.0%] |
| twin_outposts | proven_2 | 24 | 4.25 ± 1.69 | 20.8% [9.2%, 40.5%] | 58.3% [38.8%, 75.5%] | 91.7% [74.2%, 97.7%] |
| twin_outposts | ours_v2 | 24 | 3.83 ± 1.35 | 25.0% [12.0%, 44.9%] | 62.5% [42.7%, 78.8%] | 87.5% [69.0%, 95.7%] |
| twin_outposts | ours_atlas | 24 | 6.88 ± 2.43 | 8.3% [2.3%, 25.8%] | 41.7% [24.5%, 61.2%] | 75.0% [55.1%, 88.0%] |
| crowded_centre | proven_2 | 30 | 8.43 ± 2.74 | 26.7% [14.2%, 44.4%] | 43.3% [27.4%, 60.8%] | 56.7% [39.2%, 72.6%] |
| crowded_centre | ours_v2 | 30 | 2.03 ± 0.65 | 63.3% [45.5%, 78.1%] | 86.7% [70.3%, 94.7%] | 96.7% [83.3%, 99.4%] |
| crowded_centre | ours_atlas | 30 | 7.47 ± 2.68 | 30.0% [16.7%, 47.9%] | 53.3% [36.1%, 69.8%] | 66.7% [48.8%, 80.8%] |
| uneven_shelves | proven_2 | 24 | 4.79 ± 2.15 | 20.8% [9.2%, 40.5%] | 58.3% [38.8%, 75.5%] | 83.3% [64.1%, 93.3%] |
| uneven_shelves | ours_v2 | 24 | 4.21 ± 2.22 | 41.7% [24.5%, 61.2%] | 70.8% [50.8%, 85.1%] | 87.5% [69.0%, 95.7%] |
| uneven_shelves | ours_atlas | 24 | 7.54 ± 3.08 | 25.0% [12.0%, 44.9%] | 50.0% [31.4%, 68.6%] | 66.7% [46.7%, 82.0%] |
| inverted_shelves | proven_2 | 30 | 7.17 ± 1.92 | 10.0% [3.5%, 25.6%] | 23.3% [11.8%, 40.9%] | 70.0% [52.1%, 83.3%] |
| inverted_shelves | ours_v2 | 30 | 7.00 ± 1.98 | 20.0% [9.5%, 37.3%] | 33.3% [19.2%, 51.2%] | 63.3% [45.5%, 78.1%] |
| inverted_shelves | ours_atlas | 30 | 7.73 ± 2.21 | 6.7% [1.8%, 21.3%] | 30.0% [16.7%, 47.9%] | 66.7% [48.8%, 80.8%] |
| equal_sites | proven_2 | 30 | 4.53 ± 0.90 | 16.7% [7.3%, 33.6%] | 33.3% [19.2%, 51.2%] | 86.7% [70.3%, 94.7%] |
| equal_sites | ours_v2 | 30 | 3.07 ± 0.89 | 40.0% [24.6%, 57.7%] | 63.3% [45.5%, 78.1%] | 93.3% [78.7%, 98.2%] |
| equal_sites | ours_atlas | 30 | 3.77 ± 0.97 | 16.7% [7.3%, 33.6%] | 60.0% [42.3%, 75.4%] | 90.0% [74.4%, 96.5%] |
| one_jewel | proven_2 | 24 | 4.33 ± 1.80 | 45.8% [27.9%, 64.9%] | 54.2% [35.1%, 72.1%] | 79.2% [59.5%, 90.8%] |
| one_jewel | ours_v2 | 24 | 4.21 ± 1.29 | 25.0% [12.0%, 44.9%] | 54.2% [35.1%, 72.1%] | 87.5% [69.0%, 95.7%] |
| one_jewel | ours_atlas | 24 | 2.75 ± 0.92 | 50.0% [31.4%, 68.6%] | 70.8% [50.8%, 85.1%] | 95.8% [79.8%, 99.3%] |
| two_jewels | proven_2 | 24 | 2.92 ± 0.76 | 33.3% [18.0%, 53.3%] | 62.5% [42.7%, 78.8%] | 100.0% [86.2%, 100.0%] |
| two_jewels | ours_v2 | 24 | 5.12 ± 1.20 | 12.5% [4.3%, 31.0%] | 29.2% [14.9%, 49.2%] | 83.3% [64.1%, 93.3%] |
| two_jewels | ours_atlas | 24 | 3.00 ± 0.84 | 25.0% [12.0%, 44.9%] | 66.7% [46.7%, 82.0%] | 95.8% [79.8%, 99.3%] |
| one_crowded_zone | proven_2 | 24 | 8.38 ± 3.15 | 41.7% [24.5%, 61.2%] | 50.0% [31.4%, 68.6%] | 54.2% [35.1%, 72.1%] |
| one_crowded_zone | ours_v2 | 24 | 1.33 ± 0.42 | 83.3% [64.1%, 93.3%] | 95.8% [79.8%, 99.3%] | 100.0% [86.2%, 100.0%] |
| one_crowded_zone | ours_atlas | 24 | 9.29 ± 3.10 | 25.0% [12.0%, 44.9%] | 45.8% [27.9%, 64.9%] | 45.8% [27.9%, 64.9%] |
| extreme_scarcity | proven_2 | 24 | 9.50 ± 3.43 | 37.5% [21.2%, 57.3%] | 50.0% [31.4%, 68.6%] | 50.0% [31.4%, 68.6%] |
| extreme_scarcity | ours_v2 | 24 | 12.71 ± 3.08 | 8.3% [2.3%, 25.8%] | 20.8% [9.2%, 40.5%] | 41.7% [24.5%, 61.2%] |
| extreme_scarcity | ours_atlas | 24 | 10.92 ± 3.32 | 12.5% [4.3%, 31.0%] | 33.3% [18.0%, 53.3%] | 50.0% [31.4%, 68.6%] |
| supply_glut | proven_2 | 24 | 3.12 ± 1.44 | 50.0% [31.4%, 68.6%] | 79.2% [59.5%, 90.8%] | 87.5% [69.0%, 95.7%] |
| supply_glut | ours_v2 | 24 | 4.54 ± 1.93 | 29.2% [14.9%, 49.2%] | 58.3% [38.8%, 75.5%] | 83.3% [64.1%, 93.3%] |
| supply_glut | ours_atlas | 24 | 4.21 ± 1.86 | 50.0% [31.4%, 68.6%] | 58.3% [38.8%, 75.5%] | 79.2% [59.5%, 90.8%] |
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
| hub_and_spokes | proven_2 | 24 | 6.38 ± 2.45 | 20.8% [9.2%, 40.5%] | 54.2% [35.1%, 72.1%] | 66.7% [46.7%, 82.0%] |
| hub_and_spokes | ours_v2 | 24 | 4.08 ± 1.58 | 8.3% [2.3%, 25.8%] | 66.7% [46.7%, 82.0%] | 83.3% [64.1%, 93.3%] |
| hub_and_spokes | ours_atlas | 24 | 8.00 ± 2.26 | 8.3% [2.3%, 25.8%] | 29.2% [14.9%, 49.2%] | 54.2% [35.1%, 72.1%] |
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
| proven_2 | ours_v2 | 1320 | -0.8% ± 2.4% | 0.22 ± 0.27 | 44.7% |
| proven_2 | ours_atlas | 1320 | -3.2% ± 1.9% | -0.64 ± 0.21 | 35.5% |
| ours_v2 | ours_atlas | 1320 | -2.9% ± 2.2% | -0.86 ± 0.28 | 41.3% |

### Paired against v2 by rival mix

| Slice | Challenger | Pairs | Net worth Δ | Ranks gained |
| --- | --- | --- | --- | --- |
| distinct | ours_atlas | 660 | 3.2% ± 2.8% | 0.22 ± 0.18 |
| strongest | ours_atlas | 660 | -8.9% ± 3.4% | -1.93 ± 0.52 |

### Paired against v2 by map type

| Slice | Challenger | Pairs | Net worth Δ | Ranks gained |
| --- | --- | --- | --- | --- |
| default_like | ours_atlas | 60 | 0.6% ± 8.3% | -0.08 ± 1.18 |
| scarce_supply | ours_atlas | 60 | 9.1% ± 8.6% | 0.72 ± 1.12 |
| abundant_supply | ours_atlas | 60 | 7.0% ± 6.8% | 0.97 ± 1.12 |
| few_big_zones | ours_atlas | 60 | 10.3% ± 7.9% | 1.02 ± 1.23 |
| many_small_zones | ours_atlas | 60 | -3.4% ± 6.4% | -1.07 ± 1.13 |
| high_overlap | ours_atlas | 60 | -6.1% ± 7.1% | -1.28 ± 1.73 |
| no_overlap | ours_atlas | 60 | -20.4% ± 7.4% | -4.28 ± 1.67 |
| cheap_vs_expensive_suppliers | ours_atlas | 60 | 2.0% ± 6.9% | 0.15 ± 0.89 |
| tiny_shelves | ours_atlas | 60 | -10.8% ± 5.8% | -1.83 ± 1.12 |
| huge_shelves | ours_atlas | 60 | 2.1% ± 8.0% | -0.00 ± 1.27 |
| few_outposts | ours_atlas | 60 | 3.8% ± 6.4% | 0.02 ± 0.88 |
| one_supplier | ours_atlas | 60 | 1.1% ± 7.0% | -0.35 ± 1.02 |
| dominant_zone | ours_atlas | 30 | -15.3% ± 27.9% | -1.60 ± 2.23 |
| rich_and_poor | ours_atlas | 24 | -25.0% ± 22.2% | -1.42 ± 1.95 |
| three_zones_per_site | ours_atlas | 24 | 0.9% ± 2.5% | -0.50 ± 1.17 |
| pure_monopolies | ours_atlas | 24 | -4.9% ± 7.9% | -1.04 ± 1.66 |
| twin_outposts | ours_atlas | 24 | -10.4% ± 12.8% | -3.04 ± 2.47 |
| crowded_centre | ours_atlas | 30 | -41.1% ± 16.3% | -5.43 ± 2.59 |
| uneven_shelves | ours_atlas | 24 | -16.0% ± 11.7% | -3.33 ± 2.63 |
| inverted_shelves | ours_atlas | 30 | -6.9% ± 8.0% | -0.73 ± 0.98 |
| equal_sites | ours_atlas | 30 | -2.8% ± 6.7% | -0.70 ± 1.34 |
| one_jewel | ours_atlas | 24 | 34.7% ± 25.0% | 1.46 ± 0.82 |
| two_jewels | ours_atlas | 24 | 43.3% ± 26.3% | 2.13 ± 1.20 |
| one_crowded_zone | ours_atlas | 24 | -34.6% ± 12.5% | -7.96 ± 3.07 |
| extreme_scarcity | ours_atlas | 24 | 35.5% ± 32.8% | 1.79 ± 1.80 |
| supply_glut | ours_atlas | 24 | 7.7% ± 13.0% | 0.33 ± 1.88 |
| cheap_scarce_supply | ours_atlas | 24 | 2.6% ± 10.8% | -0.21 ± 0.53 |
| one_tight_supplier | ours_atlas | 24 | -2.9% ± 44.4% | -1.08 ± 1.69 |
| five_zones | ours_atlas | 24 | -15.9% ± 14.4% | -2.96 ± 2.88 |
| thirty_zones | ours_atlas | 24 | -17.3% ± 12.3% | -3.33 ± 2.24 |
| one_shared_market | ours_atlas | 24 | 7.5% ± 1.7% | 1.67 ± 1.15 |
| two_shared_markets | ours_atlas | 24 | 4.6% ± 5.2% | 0.62 ± 1.76 |
| hub_and_spokes | ours_atlas | 24 | -69.0% ± 26.9% | -3.92 ± 1.85 |
| large_tiny_shelf | ours_atlas | 24 | 4.8% ± 0.8% | 1.75 ± 0.66 |
| bimodal_shelves | ours_atlas | 24 | -10.0% ± 11.2% | -2.00 ± 2.29 |
| fragmented_supply | ours_atlas | 24 | 2.0% ± 12.2% | -0.38 ± 1.79 |

## Team-bot league

Net-worth ranks are averaged within a match for repeated seats of the same bot. The league pools bot revisions and mixes. The strongest field uses only the distinct and half-reference matches for each currently admitted revision.

| Bot | Mean rank | Matches | Seats | Revisions | Callback errors |
| --- | --- | --- | --- | --- | --- |
| team_x3 | 5.51 | 3954 | 8184 | 1 | 0 |
| team_x2 | 5.96 | 3942 | 8193 | 1 | 0 |
| team_x4 | 8.45 | 3951 | 8205 | 1 | 0 |
| team_c10 | 8.61 | 3921 | 8169 | 1 | 0 |
| team_c11 | 8.84 | 3954 | 8202 | 1 | 0 |
| team_c07 | 9.37 | 2022 | 2109 | 1 | 0 |
| team_c06 | 9.63 | 1989 | 2010 | 1 | 0 |
| team_c08 | 9.69 | 1986 | 1998 | 1 | 0 |
| team_c04 | 9.70 | 2172 | 2604 | 1 | 0 |
| team_c09 | 10.76 | 1992 | 2016 | 1 | 0 |
| team_x1 | 11.52 | 3762 | 7662 | 1 | 0 |
| team_c05 | 12.35 | 1986 | 1998 | 1 | 0 |
| team_c03 | 15.71 | 1980 | 1980 | 1 | 0 |
| team_c01 | 17.09 | 1983 | 1989 | 1 | 0 |
| team_c02 | 18.11 | 1986 | 2001 | 1 | 0 |

## Where the challengers lose

A loss means a rival finished with more net worth. Tied leaders with different labels are both counted. A challenger label can appear as its own opponent in the three-copy field.

| Challenger | Most frequent winning rivals (matches) | Worst deficit | Mix | Map | Winning rival | Match seed |
| --- | --- | --- | --- | --- | --- | --- |
| proven_2 | team_x2 (289), team_x3 (193), team_c10 (114), team_x1 (110), team_x4 (80) | -23,273,477 | strongest | one_jewel | team_x1 | 10330202064450586175 |
| ours_v2 | team_x2 (358), team_x3 (203), team_c11 (110), team_c10 (105), team_x1 (89) | -22,832,111 | strongest | one_jewel | team_c11 | 17408658481931890748 |
| ours_atlas | team_x2 (319), team_x3 (219), team_c10 (124), team_x1 (92), team_x4 (78) | -23,125,419 | strongest | one_jewel | team_x1 | 10330202064450586175 |

| Challenger | Slice | Outright losses | Most frequent winning rivals |
| --- | --- | --- | --- |
| ours_atlas | abundant_supply | 36/60 | team_x2 (14), team_x3 (9), team_c11 (6) |
| ours_atlas | bimodal_shelves | 21/24 | team_x2 (10), team_c10 (3), team_c08 (3) |
| ours_atlas | cheap_scarce_supply | 24/24 | team_x4 (24) |
| ours_atlas | cheap_vs_expensive_suppliers | 39/60 | team_x3 (22), team_x2 (9), team_c11 (5) |
| ours_atlas | crowded_centre | 21/30 | team_x2 (14), team_c11 (2), team_x3 (2) |
| ours_atlas | default_like | 44/60 | team_x2 (23), team_x3 (15), team_c10 (3) |
| ours_atlas | dominant_zone | 28/30 | team_x2 (13), team_c11 (6), team_x1 (4) |
| ours_atlas | equal_sites | 25/30 | team_c10 (16), team_x2 (4), team_x3 (2) |
| ours_atlas | extreme_scarcity | 21/24 | team_x4 (14), team_c04 (5), team_c10 (2) |
| ours_atlas | few_big_zones | 26/60 | team_x2 (8), team_x3 (6), team_x1 (5) |
| ours_atlas | few_outposts | 39/60 | team_x2 (18), team_x3 (11), team_c10 (4) |
| ours_atlas | five_zones | 14/24 | team_x2 (7), team_c10 (4), team_x3 (3) |
| ours_atlas | fragmented_supply | 17/24 | team_x2 (9), team_x3 (6), team_c10 (2) |
| ours_atlas | high_overlap | 42/60 | team_x2 (19), team_c10 (8), team_x3 (8) |
| ours_atlas | hub_and_spokes | 22/24 | team_x2 (10), team_x1 (4), team_x3 (3) |
| ours_atlas | huge_shelves | 41/60 | team_x2 (19), team_x3 (12), team_c11 (4) |
| ours_atlas | inverted_shelves | 28/30 | team_x3 (12), team_x2 (6), team_x1 (3) |
| ours_atlas | large_tiny_shelf | 24/24 | team_c08 (11), team_x4 (9), team_x1 (4) |
| ours_atlas | many_small_zones | 55/60 | team_x3 (18), team_x2 (16), team_x1 (14) |
| ours_atlas | no_overlap | 48/60 | team_c10 (21), team_x3 (9), team_x2 (8) |
| ours_atlas | one_crowded_zone | 18/24 | team_x2 (9), team_c10 (7), team_c11 (1) |
| ours_atlas | one_jewel | 12/24 | team_x2 (4), team_c11 (3), blind_astra (1) |
| ours_atlas | one_shared_market | 5/24 | team_c10 (4), team_c06 (1) |
| ours_atlas | one_supplier | 41/60 | team_x2 (20), team_x3 (13), team_c10 (3) |
| ours_atlas | one_tight_supplier | 24/24 | team_x3 (14), team_c11 (6), team_x4 (2) |
| ours_atlas | pure_monopolies | 15/24 | team_x2 (6), team_x1 (4), team_x3 (4) |
| ours_atlas | rich_and_poor | 21/24 | team_x2 (12), team_x1 (4), team_x3 (3) |
| ours_atlas | scarce_supply | 44/60 | team_x2 (29), team_x3 (7), team_x4 (5) |
| ours_atlas | supply_glut | 12/24 | team_x1 (4), team_x2 (4), team_x3 (3) |
| ours_atlas | thirty_zones | 20/24 | team_x2 (10), team_x1 (6), team_x3 (3) |
| ours_atlas | three_zones_per_site | 12/24 | team_c10 (8), team_x3 (3), team_c11 (1) |
| ours_atlas | tiny_shelves | 54/60 | team_x1 (22), team_x3 (20), team_x4 (6) |
| ours_atlas | twin_outposts | 22/24 | team_x2 (7), team_x4 (4), team_x1 (4) |
| ours_atlas | two_jewels | 18/24 | team_x2 (7), team_c11 (7), team_x1 (2) |
| ours_atlas | two_shared_markets | 4/24 | team_c10 (3), team_c06 (1) |
| ours_atlas | uneven_shelves | 18/24 | team_x3 (6), team_c10 (5), team_c11 (3) |
| ours_atlas | distinct | 408/660 | team_x2 (161), team_x3 (71), team_c11 (44) |
| ours_atlas | strongest | 547/660 | team_x2 (158), team_x3 (148), team_c10 (98) |
| ours_v2 | abundant_supply | 45/60 | team_x2 (17), team_x3 (10), team_x1 (7) |
| ours_v2 | bimodal_shelves | 20/24 | team_x2 (7), team_x4 (4), team_c08 (4) |
| ours_v2 | cheap_scarce_supply | 24/24 | team_x4 (24) |
| ours_v2 | cheap_vs_expensive_suppliers | 46/60 | team_x3 (19), team_x2 (18), team_c11 (4) |
| ours_v2 | crowded_centre | 11/30 | team_x2 (6), team_c11 (2), team_c10 (2) |
| ours_v2 | default_like | 51/60 | team_x2 (29), team_x3 (11), team_c11 (5) |
| ours_v2 | dominant_zone | 30/30 | team_x2 (12), team_c11 (7), team_x1 (4) |
| ours_v2 | equal_sites | 18/30 | team_c10 (8), team_x2 (2), team_x4 (2) |
| ours_v2 | extreme_scarcity | 22/24 | team_x4 (12), team_c04 (7), team_x2 (1) |
| ours_v2 | few_big_zones | 43/60 | team_x2 (15), team_x3 (10), team_c11 (8) |
| ours_v2 | few_outposts | 44/60 | team_x2 (23), team_x3 (6), team_c11 (6) |
| ours_v2 | five_zones | 17/24 | team_x2 (10), team_c11 (3), team_x1 (2) |
| ours_v2 | fragmented_supply | 19/24 | team_x2 (11), team_x3 (3), team_c10 (2) |
| ours_v2 | high_overlap | 33/60 | team_x3 (13), team_x2 (8), team_x4 (3) |
| ours_v2 | hub_and_spokes | 22/24 | team_x2 (10), team_x3 (4), team_x1 (3) |
| ours_v2 | huge_shelves | 42/60 | team_x2 (20), team_c11 (8), team_c10 (5) |
| ours_v2 | inverted_shelves | 24/30 | team_x2 (11), team_x3 (8), team_c10 (2) |
| ours_v2 | large_tiny_shelf | 24/24 | team_c08 (11), team_x4 (9), team_x1 (4) |
| ours_v2 | many_small_zones | 55/60 | team_x3 (20), team_x2 (20), team_x1 (10) |
| ours_v2 | no_overlap | 41/60 | team_c10 (13), team_x2 (8), team_x3 (7) |
| ours_v2 | one_crowded_zone | 4/24 | team_x2 (2), team_c11 (1), team_c10 (1) |
| ours_v2 | one_jewel | 18/24 | team_x2 (6), team_c11 (6), team_x3 (2) |
| ours_v2 | one_shared_market | 17/24 | team_c10 (11), team_x3 (3), team_c11 (3) |
| ours_v2 | one_supplier | 44/60 | team_x2 (21), team_x3 (12), team_x1 (6) |
| ours_v2 | one_tight_supplier | 24/24 | team_c11 (9), team_x3 (6), team_x4 (4) |
| ours_v2 | pure_monopolies | 21/24 | team_x2 (13), team_x1 (4), team_x3 (3) |
| ours_v2 | rich_and_poor | 13/24 | team_x2 (7), team_c11 (2), team_x1 (2) |
| ours_v2 | scarce_supply | 53/60 | team_x2 (35), team_x3 (12), team_x4 (4) |
| ours_v2 | supply_glut | 17/24 | team_x3 (7), team_x2 (4), team_x1 (3) |
| ours_v2 | thirty_zones | 22/24 | team_x2 (11), team_x3 (6), team_x1 (3) |
| ours_v2 | three_zones_per_site | 14/24 | team_c10 (9), team_x3 (3), team_c11 (1) |
| ours_v2 | tiny_shelves | 58/60 | team_x1 (24), team_x3 (15), team_x2 (13) |
| ours_v2 | twin_outposts | 18/24 | team_x2 (8), team_x4 (3), team_c11 (3) |
| ours_v2 | two_jewels | 21/24 | team_c11 (11), team_x2 (5), team_x3 (2) |
| ours_v2 | two_shared_markets | 12/24 | team_c10 (9), team_c11 (2), team_x3 (1) |
| ours_v2 | uneven_shelves | 14/24 | team_x2 (5), team_c11 (4), team_x3 (3) |
| ours_v2 | distinct | 460/660 | team_x2 (187), team_c11 (66), team_x3 (59) |
| ours_v2 | strongest | 541/660 | team_x2 (171), team_x3 (144), team_c10 (79) |
| proven_2 | abundant_supply | 39/60 | team_x2 (15), team_x1 (10), team_c11 (7) |
| proven_2 | bimodal_shelves | 23/24 | team_x2 (9), team_c10 (5), team_x4 (3) |
| proven_2 | cheap_scarce_supply | 24/24 | team_x4 (24) |
| proven_2 | cheap_vs_expensive_suppliers | 39/60 | team_x3 (20), team_x2 (7), team_x1 (7) |
| proven_2 | crowded_centre | 22/30 | team_x2 (14), team_x3 (3), team_x1 (2) |
| proven_2 | default_like | 39/60 | team_x2 (23), team_x3 (12), team_x1 (3) |
| proven_2 | dominant_zone | 25/30 | team_x2 (12), team_x1 (5), team_c11 (4) |
| proven_2 | equal_sites | 25/30 | team_c10 (15), team_x2 (2), team_c04 (1) |
| proven_2 | extreme_scarcity | 15/24 | team_x4 (9), team_c10 (4), team_c04 (2) |
| proven_2 | few_big_zones | 27/60 | team_x2 (12), team_x3 (4), team_x1 (4) |
| proven_2 | few_outposts | 37/60 | team_x2 (17), team_x3 (10), team_x1 (4) |
| proven_2 | five_zones | 15/24 | team_x2 (5), team_c10 (5), team_x3 (3) |
| proven_2 | fragmented_supply | 16/24 | team_x2 (9), team_x3 (5), team_x4 (1) |
| proven_2 | high_overlap | 34/60 | team_x3 (14), team_x2 (8), team_c10 (5) |
| proven_2 | hub_and_spokes | 19/24 | team_x2 (10), team_x1 (4), team_c10 (2) |
| proven_2 | huge_shelves | 31/60 | team_x2 (11), team_x3 (10), team_x1 (4) |
| proven_2 | inverted_shelves | 27/30 | team_x3 (9), team_x2 (8), team_x1 (4) |
| proven_2 | large_tiny_shelf | 24/24 | team_c08 (11), team_x4 (9), team_x1 (4) |
| proven_2 | many_small_zones | 47/60 | team_x2 (18), team_x3 (16), team_x1 (9) |
| proven_2 | no_overlap | 45/60 | team_c10 (18), team_x3 (9), team_x2 (5) |
| proven_2 | one_crowded_zone | 14/24 | team_c10 (5), team_x2 (5), team_c11 (2) |
| proven_2 | one_jewel | 13/24 | team_x2 (4), team_c11 (2), team_x1 (2) |
| proven_2 | one_shared_market | 7/24 | team_c10 (6), team_c11 (1) |
| proven_2 | one_supplier | 37/60 | team_x2 (18), team_x3 (10), team_x1 (5) |
| proven_2 | one_tight_supplier | 24/24 | team_c11 (9), team_x3 (8), team_x4 (3) |
| proven_2 | pure_monopolies | 14/24 | team_x2 (7), team_x3 (6), team_x1 (1) |
| proven_2 | rich_and_poor | 22/24 | team_x2 (13), team_x1 (4), team_x3 (3) |
| proven_2 | scarce_supply | 45/60 | team_x2 (30), team_x3 (7), team_x4 (5) |
| proven_2 | supply_glut | 12/24 | team_x3 (4), team_x2 (3), team_c10 (2) |
| proven_2 | thirty_zones | 18/24 | team_x1 (7), team_x2 (5), team_x3 (3) |
| proven_2 | three_zones_per_site | 14/24 | team_c10 (11), team_x3 (2), team_c11 (1) |
| proven_2 | tiny_shelves | 53/60 | team_x1 (23), team_x3 (20), team_x4 (7) |
| proven_2 | twin_outposts | 19/24 | team_x2 (9), team_x4 (2), team_c10 (2) |
| proven_2 | two_jewels | 16/24 | team_c11 (7), team_x2 (6), team_x1 (2) |
| proven_2 | two_shared_markets | 4/24 | team_c10 (2), team_c11 (1), team_c06 (1) |
| proven_2 | uneven_shelves | 19/24 | team_c10 (6), team_x2 (4), team_x3 (4) |
| proven_2 | distinct | 384/660 | team_x2 (142), team_x3 (67), team_c11 (44) |
| proven_2 | strongest | 520/660 | team_x2 (147), team_x3 (126), team_c10 (89) |

## How much outpost choice matters

Outpost earnings are net trading profit before the auction payment, including contract debits and refunds and the end-of-round value of remaining stock. Site correlations are within-match Spearman correlations among sold outposts. Tied or constant inputs can leave a correlation undefined. Each estimate averages available results within a case before averaging cases. The result shards number outposts in map order, with zone indexes pointing to population and the number of outposts sharing each zone.

Holdings R² is the share of variation in team rank associated with ranked outpost count and total lobby value. Site quality adds the lobby value after accounting for count. Trading yield adds net trading profit per unit of shelf-capped demand after accounting for both holdings measures. These descriptive shares reflect how the bots bid and trade on each map.

Lot order is numbered from the first lot. The adjusted column controls for lobby score. Best-portfolio wins divides credit among seats tied for the highest total lobby value.

| Map | Cases | Lobby ρ | Shared population ρ | Shelf-capped demand ρ | Lot order ρ | Lot order adjusted ρ | Lot order vs price ρ | Holdings R² | Site quality ΔR² | Trading yield ΔR² | Best portfolio wins |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| All | 1320 | 0.57 ± 0.01 | 0.57 ± 0.01 | 0.56 ± 0.01 | -0.08 ± 0.01 | -0.15 ± 0.01 | -0.70 ± 0.01 | 46.9% ± 1.5% | 31.7% ± 1.2% | 42.6% ± 1.6% | 35.2% ± 1.9% |
| default_like | 60 | 0.67 ± 0.04 | 0.67 ± 0.04 | 0.67 ± 0.04 | -0.05 ± 0.04 | -0.16 ± 0.04 | -0.68 ± 0.04 | 60.6% ± 5.1% | 41.5% ± 3.7% | 32.1% ± 5.0% | 49.2% ± 8.9% |
| scarce_supply | 60 | 0.52 ± 0.05 | 0.52 ± 0.05 | 0.52 ± 0.05 | -0.14 ± 0.04 | -0.24 ± 0.03 | -0.66 ± 0.04 | 44.0% ± 6.8% | 27.9% ± 3.9% | 44.0% ± 6.2% | 46.7% ± 7.9% |
| abundant_supply | 60 | 0.72 ± 0.04 | 0.72 ± 0.04 | 0.72 ± 0.04 | -0.04 ± 0.05 | -0.13 ± 0.04 | -0.67 ± 0.05 | 69.4% ± 4.4% | 49.6% ± 3.5% | 23.3% ± 4.1% | 53.3% ± 9.1% |
| few_big_zones | 60 | 0.66 ± 0.04 | 0.66 ± 0.04 | 0.66 ± 0.04 | -0.10 ± 0.04 | -0.25 ± 0.04 | -0.70 ± 0.03 | 61.0% ± 5.5% | 42.5% ± 4.2% | 32.5% ± 5.5% | 46.1% ± 9.8% |
| many_small_zones | 60 | 0.69 ± 0.04 | 0.69 ± 0.04 | 0.68 ± 0.04 | -0.00 ± 0.05 | -0.08 ± 0.04 | -0.62 ± 0.05 | 60.3% ± 4.8% | 42.9% ± 3.4% | 32.2% ± 4.8% | 50.6% ± 8.1% |
| high_overlap | 60 | 0.64 ± 0.04 | 0.64 ± 0.04 | 0.64 ± 0.04 | -0.08 ± 0.03 | -0.17 ± 0.03 | -0.70 ± 0.04 | 56.2% ± 5.5% | 36.5% ± 4.0% | 36.4% ± 6.0% | 18.6% ± 6.6% |
| no_overlap | 60 | 0.41 ± 0.05 | 0.41 ± 0.05 | 0.41 ± 0.05 | -0.17 ± 0.04 | -0.20 ± 0.04 | -0.63 ± 0.05 | 40.0% ± 4.3% | 17.2% ± 3.5% | 49.0% ± 5.4% | 5.6% ± 3.7% |
| cheap_vs_expensive_suppliers | 60 | 0.62 ± 0.04 | 0.62 ± 0.04 | 0.62 ± 0.04 | -0.10 ± 0.04 | -0.18 ± 0.04 | -0.68 ± 0.04 | 56.5% ± 5.0% | 37.3% ± 3.9% | 36.3% ± 5.1% | 30.3% ± 8.3% |
| tiny_shelves | 60 | 0.67 ± 0.03 | 0.64 ± 0.03 | 0.65 ± 0.03 | 0.18 ± 0.06 | 0.21 ± 0.08 | -0.66 ± 0.05 | 50.4% ± 4.1% | 38.3% ± 3.4% | 37.7% ± 4.4% | 49.4% ± 9.5% |
| huge_shelves | 60 | 0.67 ± 0.04 | 0.67 ± 0.04 | 0.67 ± 0.04 | -0.07 ± 0.04 | -0.18 ± 0.04 | -0.69 ± 0.04 | 61.1% ± 5.9% | 44.2% ± 4.5% | 32.2% ± 5.8% | 47.5% ± 9.3% |
| few_outposts | 60 | 0.67 ± 0.04 | 0.67 ± 0.04 | 0.67 ± 0.04 | -0.08 ± 0.04 | -0.18 ± 0.03 | -0.67 ± 0.04 | 59.9% ± 5.6% | 42.4% ± 3.9% | 33.2% ± 5.5% | 47.8% ± 8.2% |
| one_supplier | 60 | 0.71 ± 0.04 | 0.71 ± 0.04 | 0.71 ± 0.04 | 0.04 ± 0.04 | -0.05 ± 0.05 | -0.65 ± 0.04 | 67.3% ± 5.0% | 48.7% ± 4.2% | 26.0% ± 4.5% | 53.1% ± 10.7% |
| dominant_zone | 30 | 0.44 ± 0.06 | 0.44 ± 0.06 | 0.44 ± 0.06 | -0.00 ± 0.07 | -0.07 ± 0.07 | -0.73 ± 0.03 | 46.2% ± 9.2% | 33.7% ± 7.4% | 31.1% ± 9.4% | 43.6% ± 9.4% |
| rich_and_poor | 24 | 0.68 ± 0.07 | 0.68 ± 0.07 | 0.68 ± 0.07 | 0.01 ± 0.07 | -0.10 ± 0.09 | -0.61 ± 0.06 | 62.5% ± 10.5% | 49.6% ± 9.1% | 26.2% ± 8.3% | 49.9% ± 13.4% |
| three_zones_per_site | 24 | — | — | — | -0.30 ± 0.04 | -0.30 ± 0.04 | -0.91 ± 0.03 | 3.4% ± 2.3% | 0.0% ± 0.0% | 95.5% ± 2.2% | 5.1% ± 0.1% |
| pure_monopolies | 24 | 0.82 ± 0.07 | 0.82 ± 0.07 | 0.82 ± 0.07 | 0.07 ± 0.07 | -0.07 ± 0.06 | -0.63 ± 0.07 | 72.2% ± 10.4% | 59.4% ± 8.2% | 19.0% ± 7.9% | 69.4% ± 13.3% |
| twin_outposts | 24 | 0.63 ± 0.06 | 0.63 ± 0.06 | 0.63 ± 0.06 | -0.12 ± 0.07 | -0.17 ± 0.05 | -0.64 ± 0.08 | 51.4% ± 7.9% | 32.1% ± 7.7% | 38.9% ± 8.6% | 21.8% ± 11.4% |
| crowded_centre | 30 | 0.67 ± 0.07 | 0.67 ± 0.07 | 0.67 ± 0.07 | -0.14 ± 0.06 | -0.25 ± 0.06 | -0.65 ± 0.07 | 54.0% ± 10.5% | 39.7% ± 7.7% | 38.3% ± 10.1% | 34.7% ± 7.1% |
| uneven_shelves | 24 | 0.23 ± 0.07 | 0.17 ± 0.06 | 0.26 ± 0.06 | -0.17 ± 0.07 | -0.16 ± 0.07 | -0.77 ± 0.07 | 27.2% ± 5.1% | 10.7% ± 3.4% | 32.8% ± 10.8% | 10.4% ± 3.5% |
| inverted_shelves | 30 | 0.54 ± 0.05 | 0.50 ± 0.05 | 0.26 ± 0.06 | -0.05 ± 0.06 | -0.09 ± 0.06 | -0.66 ± 0.07 | 47.4% ± 6.8% | 27.1% ± 5.4% | 29.7% ± 8.5% | 21.1% ± 9.6% |
| equal_sites | 30 | — | — | — | -0.27 ± 0.04 | -0.27 ± 0.04 | -0.89 ± 0.04 | 3.8% ± 2.4% | 0.0% ± 0.0% | 94.4% ± 2.7% | 5.1% ± 0.1% |
| one_jewel | 24 | 0.07 ± 0.06 | 0.07 ± 0.06 | 0.07 ± 0.06 | -0.23 ± 0.06 | -0.24 ± 0.06 | -0.75 ± 0.10 | 11.0% ± 4.6% | 4.7% ± 2.0% | 76.8% ± 6.4% | 62.5% ± 19.8% |
| two_jewels | 24 | 0.13 ± 0.06 | 0.13 ± 0.06 | 0.13 ± 0.06 | -0.16 ± 0.07 | -0.18 ± 0.07 | -0.75 ± 0.08 | 13.6% ± 4.9% | 9.0% ± 3.8% | 73.0% ± 6.7% | 50.7% ± 6.4% |
| one_crowded_zone | 24 | 0.51 ± 0.08 | 0.51 ± 0.08 | 0.51 ± 0.08 | -0.16 ± 0.07 | -0.27 ± 0.07 | -0.76 ± 0.06 | 35.6% ± 9.4% | 18.8% ± 4.8% | 55.7% ± 11.5% | 24.5% ± 7.7% |
| extreme_scarcity | 24 | 0.02 ± 0.08 | 0.02 ± 0.08 | 0.02 ± 0.08 | -0.28 ± 0.04 | -0.26 ± 0.04 | -0.68 ± 0.07 | 11.9% ± 2.8% | 8.9% ± 2.6% | 49.4% ± 4.8% | 6.9% ± 7.8% |
| supply_glut | 24 | 0.75 ± 0.05 | 0.75 ± 0.05 | 0.75 ± 0.05 | 0.03 ± 0.07 | -0.12 ± 0.05 | -0.66 ± 0.06 | 70.4% ± 7.7% | 53.9% ± 5.8% | 22.9% ± 6.9% | 48.6% ± 14.7% |
| cheap_scarce_supply | 24 | 0.23 ± 0.06 | 0.23 ± 0.06 | 0.23 ± 0.06 | 0.05 ± 0.11 | 0.05 ± 0.11 | -0.69 ± 0.05 | 19.2% ± 5.7% | 9.8% ± 3.6% | 70.6% ± 4.5% | 0.0% ± 0.0% |
| one_tight_supplier | 24 | 0.08 ± 0.06 | 0.08 ± 0.06 | 0.08 ± 0.06 | -0.28 ± 0.06 | -0.29 ± 0.06 | -0.67 ± 0.06 | 19.5% ± 4.6% | 6.5% ± 2.3% | 70.1% ± 5.6% | 8.3% ± 7.1% |
| five_zones | 24 | 0.69 ± 0.08 | 0.69 ± 0.08 | 0.69 ± 0.08 | -0.08 ± 0.07 | -0.24 ± 0.07 | -0.61 ± 0.08 | 55.3% ± 10.8% | 34.7% ± 7.4% | 36.4% ± 10.8% | 30.1% ± 9.6% |
| thirty_zones | 24 | 0.73 ± 0.06 | 0.73 ± 0.06 | 0.73 ± 0.06 | 0.00 ± 0.07 | -0.04 ± 0.06 | -0.63 ± 0.06 | 66.0% ± 8.6% | 46.6% ± 6.6% | 24.9% ± 8.0% | 59.4% ± 13.2% |
| one_shared_market | 24 | — | — | — | -0.25 ± 0.04 | -0.25 ± 0.04 | -0.96 ± 0.01 | 2.3% ± 1.7% | 0.0% ± 0.0% | 96.4% ± 1.7% | 5.1% ± 0.1% |
| two_shared_markets | 24 | — | — | — | -0.26 ± 0.03 | -0.26 ± 0.03 | -0.96 ± 0.01 | 4.7% ± 2.7% | 0.0% ± 0.0% | 94.1% ± 2.7% | 5.1% ± 0.1% |
| hub_and_spokes | 24 | 0.71 ± 0.09 | 0.71 ± 0.09 | 0.71 ± 0.09 | 0.03 ± 0.08 | -0.16 ± 0.11 | -0.63 ± 0.09 | 60.6% ± 12.1% | 47.3% ± 9.7% | 27.6% ± 9.5% | 48.8% ± 11.4% |
| large_tiny_shelf | 24 | — | — | — | 0.13 ± 0.08 | 0.13 ± 0.08 | -0.95 ± 0.01 | 2.2% ± 1.7% | 0.0% ± 0.0% | 94.7% ± 1.8% | 5.1% ± 0.1% |
| bimodal_shelves | 24 | 0.45 ± 0.05 | 0.44 ± 0.05 | 0.32 ± 0.05 | -0.06 ± 0.07 | -0.11 ± 0.06 | -0.69 ± 0.07 | 33.3% ± 6.8% | 18.3% ± 3.6% | 21.9% ± 8.2% | 2.8% ± 3.8% |
| fragmented_supply | 24 | 0.57 ± 0.08 | 0.57 ± 0.08 | 0.57 ± 0.08 | -0.04 ± 0.07 | -0.13 ± 0.07 | -0.67 ± 0.07 | 53.0% ± 9.7% | 35.7% ± 7.2% | 38.7% ± 9.2% | 45.1% ± 14.8% |

Of the maps with at least 20 eligible cases, site quality adds the most rank variation on **pure_monopolies** (59.4%) and the least on **three_zones_per_site** (0.0%).

### Return by auction price relative to lobby value

Return is net trading profit minus the auction payment, divided by the payment. The table uses sold outposts with positive lobby values, pools all matches, and reports medians.

| Paid / lobby value | Outposts | Median return on auction payment |
| --- | --- | --- |
| Below 0.25× | 148367 | 4411.9% |
| 0.25–0.50× | 160 | 214.4% |
| 0.50–1× | 23 | -100.0% |
| 1–2× | 0 | — |
| 2× and above | 0 | — |

## Coverage and limits

0 of 72 cells are empty. 48 cells have fewer than 20 complete paired cases. The overnight precision target applies to the pooled challenger comparison, and individual cells are exploratory.

The plan targets roughly a two-percentage-point 95% margin with a paired standard deviation near 0.365. Mean ranks and paired differences use 1.96 standard errors. Finish rates use Wilson 95% intervals. A single observation has no estimated standard error.

The simulator uses no network delay, publishes changed auction snapshots every 250 ms, and calls a trading policy once per tick when eligible. The sampled round length is announced to policies that accept it. Each round creates fresh policies with no memory between rounds. The field reference bot bids one credit.

Three copy seats use the featured challenger in each replay. Rival identities are fixed in the other mixes within a case. Team revisions and the adaptive strongest field can change between chunks. Measures here describe these fields and auction orders, with no causal assignment of sites to buyers.

| Map | Paired quota per mix | distinct | strongest |
| --- | --- | --- | --- |
| default_like | 30 | 30 | 30 |
| scarce_supply | 30 | 30 | 30 |
| abundant_supply | 30 | 30 | 30 |
| few_big_zones | 30 | 30 | 30 |
| many_small_zones | 30 | 30 | 30 |
| high_overlap | 30 | 30 | 30 |
| no_overlap | 30 | 30 | 30 |
| cheap_vs_expensive_suppliers | 30 | 30 | 30 |
| tiny_shelves | 30 | 30 | 30 |
| huge_shelves | 30 | 30 | 30 |
| few_outposts | 30 | 30 | 30 |
| one_supplier | 30 | 30 | 30 |
| dominant_zone | 15 | 15 | 15 |
| rich_and_poor | 12 | 12 | 12 |
| three_zones_per_site | 12 | 12 | 12 |
| pure_monopolies | 12 | 12 | 12 |
| twin_outposts | 12 | 12 | 12 |
| crowded_centre | 15 | 15 | 15 |
| uneven_shelves | 12 | 12 | 12 |
| inverted_shelves | 15 | 15 | 15 |
| equal_sites | 15 | 15 | 15 |
| one_jewel | 12 | 12 | 12 |
| two_jewels | 12 | 12 | 12 |
| one_crowded_zone | 12 | 12 | 12 |
| extreme_scarcity | 12 | 12 | 12 |
| supply_glut | 12 | 12 | 12 |
| cheap_scarce_supply | 12 | 12 | 12 |
| one_tight_supplier | 12 | 12 | 12 |
| five_zones | 12 | 12 | 12 |
| thirty_zones | 12 | 12 | 12 |
| one_shared_market | 12 | 12 | 12 |
| two_shared_markets | 12 | 12 | 12 |
| hub_and_spokes | 12 | 12 | 12 |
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
