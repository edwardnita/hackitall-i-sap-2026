# Field study

As of 2026-12-04T23:40+02:00, plan 2 has 85 matches and 12 paired cases completed. Filled quotas account for 12 of 1,320 planned cases.

The plan uses 7 challengers, 6 rival mixes and 36 map types. All matches have twenty teams and forty outposts. Rounds span 300–800 ticks, with 500 sampled most often, and lots last 9–11 seconds.

The server's latest chunk admitted 15 team bots and rejected 1.

The Atlas 2 champion is pinned to `gdf4842fe51` for this plan.

- **team_c12**. source check (import sys, name sys)

## Overall results

| Slice | Challenger | Matches | Mean rank | First | Top 3 | Top 7 |
| --- | --- | --- | --- | --- | --- | --- |
| All | ours_v2 | 13 | 5.23 ± 3.14 | 30.8% [12.7%, 57.6%] | 53.8% [29.1%, 76.8%] | 76.9% [49.7%, 91.8%] |
| All | ours_atlas2 | 12 | 3.75 ± 2.67 | 58.3% [32.0%, 80.7%] | 66.7% [39.1%, 86.2%] | 83.3% [55.2%, 95.3%] |
| All | v2_three_changes | 12 | 4.25 ± 2.44 | 41.7% [19.3%, 68.0%] | 50.0% [25.4%, 74.6%] | 91.7% [64.6%, 98.5%] |
| All | consensus | 12 | 3.50 ± 2.33 | 50.0% [25.4%, 74.6%] | 66.7% [39.1%, 86.2%] | 91.7% [64.6%, 98.5%] |
| All | proven_1 | 12 | 4.17 ± 2.47 | 41.7% [19.3%, 68.0%] | 50.0% [25.4%, 74.6%] | 83.3% [55.2%, 95.3%] |
| All | proven_2 | 12 | 3.58 ± 2.23 | 41.7% [19.3%, 68.0%] | 66.7% [39.1%, 86.2%] | 91.7% [64.6%, 98.5%] |
| All | proven_3 | 12 | 5.25 ± 3.29 | 41.7% [19.3%, 68.0%] | 41.7% [19.3%, 68.0%] | 83.3% [55.2%, 95.3%] |

## Results by rival mix

| Slice | Challenger | Matches | Mean rank | First | Top 3 | Top 7 |
| --- | --- | --- | --- | --- | --- | --- |
| distinct | ours_v2 | 2 | 1.50 ± 0.98 | 50.0% [9.5%, 90.5%] | 100.0% [34.2%, 100.0%] | 100.0% [34.2%, 100.0%] |
| distinct | ours_atlas2 | 1 | 1.00 | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] |
| distinct | v2_three_changes | 1 | 3.00 | 0.0% [0.0%, 79.3%] | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] |
| distinct | consensus | 1 | 2.00 | 0.0% [0.0%, 79.3%] | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] |
| distinct | proven_1 | 1 | 4.00 | 0.0% [0.0%, 79.3%] | 0.0% [0.0%, 79.3%] | 100.0% [20.7%, 100.0%] |
| distinct | proven_2 | 1 | 4.00 | 0.0% [0.0%, 79.3%] | 0.0% [0.0%, 79.3%] | 100.0% [20.7%, 100.0%] |
| distinct | proven_3 | 1 | 5.00 | 0.0% [0.0%, 79.3%] | 0.0% [0.0%, 79.3%] | 100.0% [20.7%, 100.0%] |
| half_reference | ours_v2 | 3 | 4.33 ± 2.85 | 0.0% [0.0%, 56.2%] | 33.3% [6.1%, 79.2%] | 100.0% [43.8%, 100.0%] |
| half_reference | ours_atlas2 | 3 | 3.33 ± 2.36 | 33.3% [6.1%, 79.2%] | 33.3% [6.1%, 79.2%] | 100.0% [43.8%, 100.0%] |
| half_reference | v2_three_changes | 3 | 3.67 ± 2.85 | 33.3% [6.1%, 79.2%] | 33.3% [6.1%, 79.2%] | 100.0% [43.8%, 100.0%] |
| half_reference | consensus | 3 | 4.00 ± 3.39 | 33.3% [6.1%, 79.2%] | 33.3% [6.1%, 79.2%] | 100.0% [43.8%, 100.0%] |
| half_reference | proven_1 | 3 | 3.67 ± 2.85 | 33.3% [6.1%, 79.2%] | 33.3% [6.1%, 79.2%] | 100.0% [43.8%, 100.0%] |
| half_reference | proven_2 | 3 | 2.67 ± 1.73 | 33.3% [6.1%, 79.2%] | 66.7% [20.8%, 93.9%] | 100.0% [43.8%, 100.0%] |
| half_reference | proven_3 | 3 | 3.67 ± 2.85 | 33.3% [6.1%, 79.2%] | 33.3% [6.1%, 79.2%] | 100.0% [43.8%, 100.0%] |
| one_team_copied | ours_v2 | 2 | 10.00 ± 9.80 | 0.0% [0.0%, 65.8%] | 0.0% [0.0%, 65.8%] | 50.0% [9.5%, 90.5%] |
| one_team_copied | ours_atlas2 | 2 | 9.50 ± 12.74 | 0.0% [0.0%, 65.8%] | 50.0% [9.5%, 90.5%] | 50.0% [9.5%, 90.5%] |
| one_team_copied | v2_three_changes | 2 | 11.50 ± 8.82 | 0.0% [0.0%, 65.8%] | 0.0% [0.0%, 65.8%] | 50.0% [9.5%, 90.5%] |
| one_team_copied | consensus | 2 | 9.00 ± 11.76 | 0.0% [0.0%, 65.8%] | 50.0% [9.5%, 90.5%] | 50.0% [9.5%, 90.5%] |
| one_team_copied | proven_1 | 2 | 9.50 ± 12.74 | 0.0% [0.0%, 65.8%] | 50.0% [9.5%, 90.5%] | 50.0% [9.5%, 90.5%] |
| one_team_copied | proven_2 | 2 | 9.00 ± 11.76 | 0.0% [0.0%, 65.8%] | 50.0% [9.5%, 90.5%] | 50.0% [9.5%, 90.5%] |
| one_team_copied | proven_3 | 2 | 10.00 ± 11.76 | 0.0% [0.0%, 65.8%] | 0.0% [0.0%, 65.8%] | 50.0% [9.5%, 90.5%] |
| strongest | ours_v2 | 2 | 13.50 ± 10.78 | 0.0% [0.0%, 65.8%] | 0.0% [0.0%, 65.8%] | 0.0% [0.0%, 65.8%] |
| strongest | ours_atlas2 | 2 | 5.50 ± 8.82 | 50.0% [9.5%, 90.5%] | 50.0% [9.5%, 90.5%] | 50.0% [9.5%, 90.5%] |
| strongest | v2_three_changes | 2 | 5.00 ± 0.00 | 0.0% [0.0%, 65.8%] | 0.0% [0.0%, 65.8%] | 100.0% [34.2%, 100.0%] |
| strongest | consensus | 2 | 3.00 ± 3.92 | 50.0% [9.5%, 90.5%] | 50.0% [9.5%, 90.5%] | 100.0% [34.2%, 100.0%] |
| strongest | proven_1 | 2 | 6.00 ± 3.92 | 0.0% [0.0%, 65.8%] | 0.0% [0.0%, 65.8%] | 50.0% [9.5%, 90.5%] |
| strongest | proven_2 | 2 | 4.50 ± 2.94 | 0.0% [0.0%, 65.8%] | 50.0% [9.5%, 90.5%] | 100.0% [34.2%, 100.0%] |
| strongest | proven_3 | 2 | 11.50 ± 12.74 | 0.0% [0.0%, 65.8%] | 0.0% [0.0%, 65.8%] | 50.0% [9.5%, 90.5%] |
| weak | ours_v2 | 4 | 1.25 ± 0.49 | 75.0% [30.1%, 95.4%] | 100.0% [51.0%, 100.0%] | 100.0% [51.0%, 100.0%] |
| weak | ours_atlas2 | 4 | 1.00 ± 0.00 | 100.0% [51.0%, 100.0%] | 100.0% [51.0%, 100.0%] | 100.0% [51.0%, 100.0%] |
| weak | v2_three_changes | 4 | 1.00 ± 0.00 | 100.0% [51.0%, 100.0%] | 100.0% [51.0%, 100.0%] | 100.0% [51.0%, 100.0%] |
| weak | consensus | 4 | 1.00 ± 0.00 | 100.0% [51.0%, 100.0%] | 100.0% [51.0%, 100.0%] | 100.0% [51.0%, 100.0%] |
| weak | proven_1 | 4 | 1.00 ± 0.00 | 100.0% [51.0%, 100.0%] | 100.0% [51.0%, 100.0%] | 100.0% [51.0%, 100.0%] |
| weak | proven_2 | 4 | 1.00 ± 0.00 | 100.0% [51.0%, 100.0%] | 100.0% [51.0%, 100.0%] | 100.0% [51.0%, 100.0%] |
| weak | proven_3 | 4 | 1.00 ± 0.00 | 100.0% [51.0%, 100.0%] | 100.0% [51.0%, 100.0%] | 100.0% [51.0%, 100.0%] |

## Results by map type

| Slice | Challenger | Matches | Mean rank | First | Top 3 | Top 7 |
| --- | --- | --- | --- | --- | --- | --- |
| few_big_zones | ours_v2 | 1 | 1.00 | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] |
| few_outposts | ours_v2 | 1 | 19.00 | 0.0% [0.0%, 79.3%] | 0.0% [0.0%, 79.3%] | 0.0% [0.0%, 79.3%] |
| few_outposts | ours_atlas2 | 1 | 10.00 | 0.0% [0.0%, 79.3%] | 0.0% [0.0%, 79.3%] | 0.0% [0.0%, 79.3%] |
| few_outposts | v2_three_changes | 1 | 5.00 | 0.0% [0.0%, 79.3%] | 0.0% [0.0%, 79.3%] | 100.0% [20.7%, 100.0%] |
| few_outposts | consensus | 1 | 5.00 | 0.0% [0.0%, 79.3%] | 0.0% [0.0%, 79.3%] | 100.0% [20.7%, 100.0%] |
| few_outposts | proven_1 | 1 | 4.00 | 0.0% [0.0%, 79.3%] | 0.0% [0.0%, 79.3%] | 100.0% [20.7%, 100.0%] |
| few_outposts | proven_2 | 1 | 3.00 | 0.0% [0.0%, 79.3%] | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] |
| few_outposts | proven_3 | 1 | 18.00 | 0.0% [0.0%, 79.3%] | 0.0% [0.0%, 79.3%] | 0.0% [0.0%, 79.3%] |
| rich_and_poor | ours_v2 | 1 | 2.00 | 0.0% [0.0%, 79.3%] | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] |
| rich_and_poor | ours_atlas2 | 1 | 1.00 | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] |
| rich_and_poor | v2_three_changes | 1 | 1.00 | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] |
| rich_and_poor | consensus | 1 | 1.00 | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] |
| rich_and_poor | proven_1 | 1 | 1.00 | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] |
| rich_and_poor | proven_2 | 1 | 1.00 | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] |
| rich_and_poor | proven_3 | 1 | 1.00 | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] |
| twin_outposts | ours_v2 | 1 | 5.00 | 0.0% [0.0%, 79.3%] | 0.0% [0.0%, 79.3%] | 100.0% [20.7%, 100.0%] |
| twin_outposts | ours_atlas2 | 1 | 3.00 | 0.0% [0.0%, 79.3%] | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] |
| twin_outposts | v2_three_changes | 1 | 7.00 | 0.0% [0.0%, 79.3%] | 0.0% [0.0%, 79.3%] | 100.0% [20.7%, 100.0%] |
| twin_outposts | consensus | 1 | 3.00 | 0.0% [0.0%, 79.3%] | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] |
| twin_outposts | proven_1 | 1 | 3.00 | 0.0% [0.0%, 79.3%] | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] |
| twin_outposts | proven_2 | 1 | 3.00 | 0.0% [0.0%, 79.3%] | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] |
| twin_outposts | proven_3 | 1 | 4.00 | 0.0% [0.0%, 79.3%] | 0.0% [0.0%, 79.3%] | 100.0% [20.7%, 100.0%] |
| inverted_shelves | ours_v2 | 1 | 15.00 | 0.0% [0.0%, 79.3%] | 0.0% [0.0%, 79.3%] | 0.0% [0.0%, 79.3%] |
| inverted_shelves | ours_atlas2 | 1 | 16.00 | 0.0% [0.0%, 79.3%] | 0.0% [0.0%, 79.3%] | 0.0% [0.0%, 79.3%] |
| inverted_shelves | v2_three_changes | 1 | 16.00 | 0.0% [0.0%, 79.3%] | 0.0% [0.0%, 79.3%] | 0.0% [0.0%, 79.3%] |
| inverted_shelves | consensus | 1 | 15.00 | 0.0% [0.0%, 79.3%] | 0.0% [0.0%, 79.3%] | 0.0% [0.0%, 79.3%] |
| inverted_shelves | proven_1 | 1 | 16.00 | 0.0% [0.0%, 79.3%] | 0.0% [0.0%, 79.3%] | 0.0% [0.0%, 79.3%] |
| inverted_shelves | proven_2 | 1 | 15.00 | 0.0% [0.0%, 79.3%] | 0.0% [0.0%, 79.3%] | 0.0% [0.0%, 79.3%] |
| inverted_shelves | proven_3 | 1 | 16.00 | 0.0% [0.0%, 79.3%] | 0.0% [0.0%, 79.3%] | 0.0% [0.0%, 79.3%] |
| equal_sites | ours_v2 | 1 | 2.00 | 0.0% [0.0%, 79.3%] | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] |
| equal_sites | ours_atlas2 | 1 | 1.00 | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] |
| equal_sites | v2_three_changes | 1 | 3.00 | 0.0% [0.0%, 79.3%] | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] |
| equal_sites | consensus | 1 | 2.00 | 0.0% [0.0%, 79.3%] | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] |
| equal_sites | proven_1 | 1 | 4.00 | 0.0% [0.0%, 79.3%] | 0.0% [0.0%, 79.3%] | 100.0% [20.7%, 100.0%] |
| equal_sites | proven_2 | 1 | 4.00 | 0.0% [0.0%, 79.3%] | 0.0% [0.0%, 79.3%] | 100.0% [20.7%, 100.0%] |
| equal_sites | proven_3 | 1 | 5.00 | 0.0% [0.0%, 79.3%] | 0.0% [0.0%, 79.3%] | 100.0% [20.7%, 100.0%] |
| two_jewels | ours_v2 | 1 | 4.00 | 0.0% [0.0%, 79.3%] | 0.0% [0.0%, 79.3%] | 100.0% [20.7%, 100.0%] |
| two_jewels | ours_atlas2 | 1 | 5.00 | 0.0% [0.0%, 79.3%] | 0.0% [0.0%, 79.3%] | 100.0% [20.7%, 100.0%] |
| two_jewels | v2_three_changes | 1 | 6.00 | 0.0% [0.0%, 79.3%] | 0.0% [0.0%, 79.3%] | 100.0% [20.7%, 100.0%] |
| two_jewels | consensus | 1 | 7.00 | 0.0% [0.0%, 79.3%] | 0.0% [0.0%, 79.3%] | 100.0% [20.7%, 100.0%] |
| two_jewels | proven_1 | 1 | 6.00 | 0.0% [0.0%, 79.3%] | 0.0% [0.0%, 79.3%] | 100.0% [20.7%, 100.0%] |
| two_jewels | proven_2 | 1 | 3.00 | 0.0% [0.0%, 79.3%] | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] |
| two_jewels | proven_3 | 1 | 6.00 | 0.0% [0.0%, 79.3%] | 0.0% [0.0%, 79.3%] | 100.0% [20.7%, 100.0%] |
| one_crowded_zone | ours_v2 | 1 | 1.00 | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] |
| one_crowded_zone | ours_atlas2 | 1 | 1.00 | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] |
| one_crowded_zone | v2_three_changes | 1 | 1.00 | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] |
| one_crowded_zone | consensus | 1 | 1.00 | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] |
| one_crowded_zone | proven_1 | 1 | 1.00 | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] |
| one_crowded_zone | proven_2 | 1 | 1.00 | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] |
| one_crowded_zone | proven_3 | 1 | 1.00 | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] |
| cheap_scarce_supply | ours_v2 | 1 | 2.00 | 0.0% [0.0%, 79.3%] | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] |
| cheap_scarce_supply | ours_atlas2 | 1 | 1.00 | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] |
| cheap_scarce_supply | v2_three_changes | 1 | 1.00 | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] |
| cheap_scarce_supply | consensus | 1 | 1.00 | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] |
| cheap_scarce_supply | proven_1 | 1 | 1.00 | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] |
| cheap_scarce_supply | proven_2 | 1 | 1.00 | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] |
| cheap_scarce_supply | proven_3 | 1 | 1.00 | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] |
| one_tight_supplier | ours_v2 | 1 | 1.00 | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] |
| one_tight_supplier | ours_atlas2 | 1 | 1.00 | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] |
| one_tight_supplier | v2_three_changes | 1 | 1.00 | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] |
| one_tight_supplier | consensus | 1 | 1.00 | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] |
| one_tight_supplier | proven_1 | 1 | 1.00 | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] |
| one_tight_supplier | proven_2 | 1 | 1.00 | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] |
| one_tight_supplier | proven_3 | 1 | 1.00 | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] |
| one_shared_market | ours_v2 | 1 | 1.00 | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] |
| one_shared_market | ours_atlas2 | 1 | 1.00 | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] |
| one_shared_market | v2_three_changes | 1 | 1.00 | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] |
| one_shared_market | consensus | 1 | 1.00 | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] |
| one_shared_market | proven_1 | 1 | 1.00 | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] |
| one_shared_market | proven_2 | 1 | 1.00 | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] |
| one_shared_market | proven_3 | 1 | 1.00 | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] | 100.0% [20.7%, 100.0%] |
| large_tiny_shelf | ours_v2 | 2 | 7.50 ± 0.98 | 0.0% [0.0%, 65.8%] | 0.0% [0.0%, 65.8%] | 50.0% [9.5%, 90.5%] |
| large_tiny_shelf | ours_atlas2 | 2 | 2.50 ± 2.94 | 50.0% [9.5%, 90.5%] | 50.0% [9.5%, 90.5%] | 100.0% [34.2%, 100.0%] |
| large_tiny_shelf | v2_three_changes | 2 | 4.50 ± 0.98 | 0.0% [0.0%, 65.8%] | 0.0% [0.0%, 65.8%] | 100.0% [34.2%, 100.0%] |
| large_tiny_shelf | consensus | 2 | 2.50 ± 2.94 | 50.0% [9.5%, 90.5%] | 50.0% [9.5%, 90.5%] | 100.0% [34.2%, 100.0%] |
| large_tiny_shelf | proven_1 | 2 | 6.00 ± 3.92 | 0.0% [0.0%, 65.8%] | 0.0% [0.0%, 65.8%] | 50.0% [9.5%, 90.5%] |
| large_tiny_shelf | proven_2 | 2 | 5.00 ± 1.96 | 0.0% [0.0%, 65.8%] | 0.0% [0.0%, 65.8%] | 100.0% [34.2%, 100.0%] |
| large_tiny_shelf | proven_3 | 2 | 4.50 ± 0.98 | 0.0% [0.0%, 65.8%] | 0.0% [0.0%, 65.8%] | 100.0% [34.2%, 100.0%] |

## Differences on the same case

Positive values favor the challenger in the second column. Net-worth change uses twice the difference divided by the sum of absolute net worths. Rank change is the number of places gained.

| Compared with | Challenger | Pairs | Net worth Δ | Ranks gained | Net worth spread |
| --- | --- | --- | --- | --- | --- |
| ours_v2 | ours_atlas2 | 12 | 7.4% ± 10.8% | 1.83 ± 1.77 | 19.1% |
| ours_v2 | v2_three_changes | 12 | 7.2% ± 17.0% | 1.33 ± 2.44 | 30.0% |
| ours_v2 | consensus | 12 | 8.3% ± 15.6% | 2.08 ± 2.51 | 27.6% |
| ours_v2 | proven_1 | 12 | 5.5% ± 15.7% | 1.42 ± 2.56 | 27.8% |
| ours_v2 | proven_2 | 12 | 10.9% ± 14.9% | 2.00 ± 2.60 | 26.4% |
| ours_v2 | proven_3 | 12 | 0.3% ± 10.1% | 0.33 ± 1.00 | 17.9% |
| ours_atlas2 | v2_three_changes | 12 | -0.0% ± 12.0% | -0.50 ± 1.31 | 21.2% |
| ours_atlas2 | consensus | 12 | 1.1% ± 9.2% | 0.25 ± 0.94 | 16.2% |
| ours_atlas2 | proven_1 | 12 | -1.7% ± 9.8% | -0.42 ± 1.64 | 17.4% |
| ours_atlas2 | proven_2 | 12 | 3.7% ± 11.5% | 0.17 ± 1.60 | 20.3% |
| ours_atlas2 | proven_3 | 12 | -7.2% ± 9.1% | -1.50 ± 1.44 | 16.1% |
| v2_three_changes | consensus | 12 | 1.1% ± 8.3% | 0.75 ± 0.91 | 14.6% |
| v2_three_changes | proven_1 | 12 | -1.6% ± 7.7% | 0.08 ± 0.89 | 13.7% |
| v2_three_changes | proven_2 | 12 | 3.6% ± 8.9% | 0.67 ± 0.88 | 15.8% |
| v2_three_changes | proven_3 | 12 | -6.9% ± 12.3% | -1.00 ± 2.22 | 21.7% |
| consensus | proven_1 | 12 | -2.7% ± 2.6% | -0.67 ± 1.21 | 4.6% |
| consensus | proven_2 | 12 | 2.6% ± 10.2% | -0.08 ± 1.19 | 18.1% |
| consensus | proven_3 | 12 | -8.1% ± 13.4% | -1.75 ± 2.16 | 23.7% |
| proven_1 | proven_2 | 12 | 5.3% ± 8.6% | 0.58 ± 0.56 | 15.2% |
| proven_1 | proven_3 | 12 | -5.3% ± 13.3% | -1.08 ± 2.37 | 23.6% |
| proven_2 | proven_3 | 12 | -10.6% ± 12.4% | -1.67 ± 2.44 | 22.0% |

### Paired against v2 by rival mix

| Slice | Challenger | Pairs | Net worth Δ | Ranks gained |
| --- | --- | --- | --- | --- |
| distinct | ours_atlas2 | 1 | 2.2% | 1.00 |
| distinct | v2_three_changes | 1 | -7.4% | -1.00 |
| distinct | consensus | 1 | -0.3% | 0.00 |
| distinct | proven_1 | 1 | -15.3% | -2.00 |
| distinct | proven_2 | 1 | -26.7% | -2.00 |
| distinct | proven_3 | 1 | -17.4% | -3.00 |
| half_reference | ours_atlas2 | 3 | 11.6% ± 36.4% | 1.00 ± 2.26 |
| half_reference | v2_three_changes | 3 | 6.3% ± 41.4% | 0.67 ± 2.85 |
| half_reference | consensus | 3 | 6.7% ± 43.3% | 0.33 ± 3.46 |
| half_reference | proven_1 | 3 | 6.0% ± 39.3% | 0.67 ± 2.85 |
| half_reference | proven_2 | 3 | 19.9% ± 23.7% | 1.67 ± 1.31 |
| half_reference | proven_3 | 3 | 2.3% ± 36.2% | 0.67 ± 2.85 |
| one_team_copied | ours_atlas2 | 2 | -0.4% ± 22.9% | 0.50 ± 2.94 |
| one_team_copied | v2_three_changes | 2 | -11.9% ± 19.9% | -1.50 ± 0.98 |
| one_team_copied | consensus | 2 | 6.6% ± 11.2% | 1.00 ± 1.96 |
| one_team_copied | proven_1 | 2 | 2.6% ± 8.5% | 0.50 ± 2.94 |
| one_team_copied | proven_2 | 2 | 2.2% ± 7.5% | 1.00 ± 1.96 |
| one_team_copied | proven_3 | 2 | -7.5% ± 2.0% | 0.00 ± 1.96 |
| strongest | ours_atlas2 | 2 | 21.3% ± 30.5% | 8.00 ± 1.96 |
| strongest | v2_three_changes | 2 | 41.7% ± 72.1% | 8.50 ± 10.78 |
| strongest | consensus | 2 | 41.0% ± 69.2% | 10.50 ± 6.86 |
| strongest | proven_1 | 2 | 40.0% ± 72.0% | 7.50 ± 14.70 |
| strongest | proven_2 | 2 | 37.9% ± 68.9% | 9.00 ± 13.72 |
| strongest | proven_3 | 2 | 6.2% ± 2.4% | 2.00 ± 1.96 |
| weak | ours_atlas2 | 4 | 2.7% ± 12.5% | 0.25 ± 0.49 |
| weak | v2_three_changes | 4 | 3.6% ± 17.4% | 0.25 ± 0.49 |
| weak | consensus | 4 | -4.0% ± 3.8% | 0.25 ± 0.49 |
| weak | proven_1 | 4 | -5.3% ± 3.5% | 0.25 ± 0.49 |
| weak | proven_2 | 4 | 4.5% ± 16.7% | 0.25 ± 0.49 |
| weak | proven_3 | 4 | 4.3% ± 16.9% | 0.25 ± 0.49 |

### Paired against v2 by map type

| Slice | Challenger | Pairs | Net worth Δ | Ranks gained |
| --- | --- | --- | --- | --- |
| few_outposts | ours_atlas2 | 1 | 36.9% | 9.00 |
| few_outposts | v2_three_changes | 1 | 78.5% | 14.00 |
| few_outposts | consensus | 1 | 76.4% | 14.00 |
| few_outposts | proven_1 | 1 | 76.7% | 15.00 |
| few_outposts | proven_2 | 1 | 73.0% | 16.00 |
| few_outposts | proven_3 | 1 | 7.4% | 1.00 |
| rich_and_poor | ours_atlas2 | 1 | 47.0% | 1.00 |
| rich_and_poor | v2_three_changes | 1 | 44.5% | 1.00 |
| rich_and_poor | consensus | 1 | 46.6% | 1.00 |
| rich_and_poor | proven_1 | 1 | 42.3% | 1.00 |
| rich_and_poor | proven_2 | 1 | 43.3% | 1.00 |
| rich_and_poor | proven_3 | 1 | 33.7% | 1.00 |
| twin_outposts | ours_atlas2 | 1 | 11.2% | 2.00 |
| twin_outposts | v2_three_changes | 1 | -22.0% | -2.00 |
| twin_outposts | consensus | 1 | 12.3% | 2.00 |
| twin_outposts | proven_1 | 1 | 6.9% | 2.00 |
| twin_outposts | proven_2 | 1 | 6.1% | 2.00 |
| twin_outposts | proven_3 | 1 | -6.5% | 1.00 |
| inverted_shelves | ours_atlas2 | 1 | -12.1% | -1.00 |
| inverted_shelves | v2_three_changes | 1 | -1.7% | -1.00 |
| inverted_shelves | consensus | 1 | 0.9% | 0.00 |
| inverted_shelves | proven_1 | 1 | -1.8% | -1.00 |
| inverted_shelves | proven_2 | 1 | -1.6% | 0.00 |
| inverted_shelves | proven_3 | 1 | -8.6% | -1.00 |
| equal_sites | ours_atlas2 | 1 | 2.2% | 1.00 |
| equal_sites | v2_three_changes | 1 | -7.4% | -1.00 |
| equal_sites | consensus | 1 | -0.3% | 0.00 |
| equal_sites | proven_1 | 1 | -15.3% | -2.00 |
| equal_sites | proven_2 | 1 | -26.7% | -2.00 |
| equal_sites | proven_3 | 1 | -17.4% | -3.00 |
| two_jewels | ours_atlas2 | 1 | -15.8% | -1.00 |
| two_jewels | v2_three_changes | 1 | -28.5% | -2.00 |
| two_jewels | consensus | 1 | -29.7% | -3.00 |
| two_jewels | proven_1 | 1 | -27.0% | -2.00 |
| two_jewels | proven_2 | 1 | 13.0% | 1.00 |
| two_jewels | proven_3 | 1 | -30.3% | -2.00 |
| one_crowded_zone | ours_atlas2 | 1 | -8.5% | 0.00 |
| one_crowded_zone | v2_three_changes | 1 | -11.9% | 0.00 |
| one_crowded_zone | consensus | 1 | -8.1% | 0.00 |
| one_crowded_zone | proven_1 | 1 | -7.0% | 0.00 |
| one_crowded_zone | proven_2 | 1 | -10.5% | 0.00 |
| one_crowded_zone | proven_3 | 1 | -9.5% | 0.00 |
| cheap_scarce_supply | ours_atlas2 | 1 | -1.8% | 1.00 |
| cheap_scarce_supply | v2_three_changes | 1 | 29.2% | 1.00 |
| cheap_scarce_supply | consensus | 1 | -3.5% | 1.00 |
| cheap_scarce_supply | proven_1 | 1 | -3.6% | 1.00 |
| cheap_scarce_supply | proven_2 | 1 | 29.1% | 1.00 |
| cheap_scarce_supply | proven_3 | 1 | 29.5% | 1.00 |
| one_tight_supplier | ours_atlas2 | 1 | 21.0% | 0.00 |
| one_tight_supplier | v2_three_changes | 1 | -0.4% | 0.00 |
| one_tight_supplier | consensus | 1 | -5.7% | 0.00 |
| one_tight_supplier | proven_1 | 1 | -9.3% | 0.00 |
| one_tight_supplier | proven_2 | 1 | 0.1% | 0.00 |
| one_tight_supplier | proven_3 | 1 | -0.6% | 0.00 |
| one_shared_market | ours_atlas2 | 1 | -0.1% | 0.00 |
| one_shared_market | v2_three_changes | 1 | -2.4% | 0.00 |
| one_shared_market | consensus | 1 | 1.1% | 0.00 |
| one_shared_market | proven_1 | 1 | -1.4% | 0.00 |
| one_shared_market | proven_2 | 1 | -0.9% | 0.00 |
| one_shared_market | proven_3 | 1 | -2.2% | 0.00 |
| large_tiny_shelf | ours_atlas2 | 2 | 4.6% ± 2.2% | 5.00 ± 3.92 |
| large_tiny_shelf | v2_three_changes | 2 | 4.0% ± 1.9% | 3.00 ± 0.00 |
| large_tiny_shelf | consensus | 2 | 4.5% ± 2.4% | 5.00 ± 3.92 |
| large_tiny_shelf | proven_1 | 2 | 3.0% ± 0.5% | 1.50 ± 2.94 |
| large_tiny_shelf | proven_2 | 2 | 3.0% ± 0.5% | 2.50 ± 0.98 |
| large_tiny_shelf | proven_3 | 2 | 4.2% ± 1.4% | 3.00 ± 0.00 |

## Team-bot league

Net-worth ranks are averaged within a match for repeated seats of the same bot. The league pools bot revisions and mixes. The strongest field uses only the distinct and half-reference matches for each currently admitted revision.

| Bot | Mean rank | Matches | Seats | Revisions | Callback errors |
| --- | --- | --- | --- | --- | --- |
| team_c11 | 2.93 | 15 | 15 | 1 | 0 |
| team_x2 | 5.02 | 43 | 71 | 1 | 0 |
| team_c12 | 5.14 | 7 | 7 | 1 | 0 |
| team_x4 | 5.48 | 43 | 78 | 1 | 0 |
| team_x3 | 5.70 | 50 | 169 | 1 | 0 |
| team_x1 | 5.98 | 43 | 127 | 1 | 0 |
| team_c08 | 6.45 | 29 | 29 | 1 | 0 |
| team_c05 | 7.34 | 29 | 29 | 1 | 0 |
| team_c09 | 7.72 | 36 | 36 | 1 | 0 |
| team_c07 | 8.45 | 43 | 71 | 1 | 0 |
| team_c10 | 8.79 | 43 | 71 | 1 | 0 |
| team_c06 | 9.41 | 29 | 29 | 1 | 0 |
| team_c03 | 10.40 | 43 | 43 | 1 | 0 |
| team_c04 | 11.72 | 43 | 71 | 1 | 0 |
| team_c01 | 12.28 | 36 | 36 | 1 | 0 |
| team_c02 | 16.31 | 29 | 29 | 1 | 0 |

## Where the challengers lose

A loss means a rival finished with more net worth. Tied leaders with different labels are both counted. A challenger label can appear as its own opponent in the three-copy field.

| Challenger | Most frequent winning rivals (matches) | Worst deficit | Mix | Map | Winning rival | Match seed |
| --- | --- | --- | --- | --- | --- | --- |
| ours_v2 | team_x4 (2), team_x1 (2), team_c09 (1), team_c04 (1), team_x3 (1) | -10,207,565 | half_reference | rich_and_poor | team_c08 | 4772517627174651685 |
| ours_atlas2 | team_c09 (1), team_x3 (1), team_x4 (1), team_c10 (1), team_x2 (1) | -5,060,551 | half_reference | two_jewels | team_x2 | 16836104030695330823 |
| v2_three_changes | team_x3 (2), team_x4 (2), team_c09 (1), team_c10 (1), team_x2 (1) | -5,203,417 | half_reference | two_jewels | team_x2 | 16836104030695330823 |
| consensus | team_x3 (2), team_c09 (1), team_c07 (1), team_x4 (1), team_x2 (1) | -5,229,633 | half_reference | two_jewels | team_x2 | 16836104030695330823 |
| proven_1 | team_x2 (2), team_x3 (2), team_x4 (2), team_c09 (1) | -5,179,438 | half_reference | two_jewels | team_x2 | 16836104030695330823 |
| proven_2 | team_x3 (2), team_x4 (2), team_c09 (1), team_c07 (1), team_x2 (1) | -4,761,036 | half_reference | two_jewels | team_x2 | 16836104030695330823 |
| proven_3 | team_x4 (2), team_x2 (2), team_c09 (1), team_c07 (1), team_x3 (1) | -5,254,848 | half_reference | two_jewels | team_x2 | 16836104030695330823 |

| Challenger | Slice | Outright losses | Most frequent winning rivals |
| --- | --- | --- | --- |
| consensus | equal_sites | 1/1 | team_c07 (1) |
| consensus | few_outposts | 1/1 | team_x3 (1) |
| consensus | inverted_shelves | 1/1 | team_x3 (1) |
| consensus | large_tiny_shelf | 1/2 | team_x4 (1) |
| consensus | twin_outposts | 1/1 | team_c09 (1) |
| consensus | two_jewels | 1/1 | team_x2 (1) |
| consensus | distinct | 1/1 | team_c07 (1) |
| consensus | half_reference | 2/3 | team_x4 (1), team_x2 (1) |
| consensus | one_team_copied | 2/2 | team_c09 (1), team_x3 (1) |
| consensus | strongest | 1/2 | team_x3 (1) |
| ours_atlas2 | few_outposts | 1/1 | team_c10 (1) |
| ours_atlas2 | inverted_shelves | 1/1 | team_x3 (1) |
| ours_atlas2 | large_tiny_shelf | 1/2 | team_x4 (1) |
| ours_atlas2 | twin_outposts | 1/1 | team_c09 (1) |
| ours_atlas2 | two_jewels | 1/1 | team_x2 (1) |
| ours_atlas2 | half_reference | 2/3 | team_x4 (1), team_x2 (1) |
| ours_atlas2 | one_team_copied | 2/2 | team_c09 (1), team_x3 (1) |
| ours_atlas2 | strongest | 1/2 | team_c10 (1) |
| ours_v2 | cheap_scarce_supply | 1/1 | team_x1 (1) |
| ours_v2 | equal_sites | 1/1 | team_c04 (1) |
| ours_v2 | few_outposts | 1/1 | team_c10 (1) |
| ours_v2 | inverted_shelves | 1/1 | team_x3 (1) |
| ours_v2 | large_tiny_shelf | 2/2 | team_x4 (2) |
| ours_v2 | rich_and_poor | 1/1 | team_c08 (1) |
| ours_v2 | twin_outposts | 1/1 | team_c09 (1) |
| ours_v2 | two_jewels | 1/1 | team_x1 (1) |
| ours_v2 | distinct | 1/2 | team_c04 (1) |
| ours_v2 | half_reference | 3/3 | team_x4 (1), team_x1 (1), team_c08 (1) |
| ours_v2 | one_team_copied | 2/2 | team_c09 (1), team_x3 (1) |
| ours_v2 | strongest | 2/2 | team_c10 (1), team_x4 (1) |
| ours_v2 | weak | 1/4 | team_x1 (1) |
| proven_1 | equal_sites | 1/1 | team_x2 (1) |
| proven_1 | few_outposts | 1/1 | team_x3 (1) |
| proven_1 | inverted_shelves | 1/1 | team_x3 (1) |
| proven_1 | large_tiny_shelf | 2/2 | team_x4 (2) |
| proven_1 | twin_outposts | 1/1 | team_c09 (1) |
| proven_1 | two_jewels | 1/1 | team_x2 (1) |
| proven_1 | distinct | 1/1 | team_x2 (1) |
| proven_1 | half_reference | 2/3 | team_x4 (1), team_x2 (1) |
| proven_1 | one_team_copied | 2/2 | team_c09 (1), team_x3 (1) |
| proven_1 | strongest | 2/2 | team_x3 (1), team_x4 (1) |
| proven_2 | equal_sites | 1/1 | team_c07 (1) |
| proven_2 | few_outposts | 1/1 | team_x3 (1) |
| proven_2 | inverted_shelves | 1/1 | team_x3 (1) |
| proven_2 | large_tiny_shelf | 2/2 | team_x4 (2) |
| proven_2 | twin_outposts | 1/1 | team_c09 (1) |
| proven_2 | two_jewels | 1/1 | team_x2 (1) |
| proven_2 | distinct | 1/1 | team_c07 (1) |
| proven_2 | half_reference | 2/3 | team_x4 (1), team_x2 (1) |
| proven_2 | one_team_copied | 2/2 | team_c09 (1), team_x3 (1) |
| proven_2 | strongest | 2/2 | team_x3 (1), team_x4 (1) |
| proven_3 | equal_sites | 1/1 | team_c07 (1) |
| proven_3 | few_outposts | 1/1 | team_x2 (1) |
| proven_3 | inverted_shelves | 1/1 | team_x3 (1) |
| proven_3 | large_tiny_shelf | 2/2 | team_x4 (2) |
| proven_3 | twin_outposts | 1/1 | team_c09 (1) |
| proven_3 | two_jewels | 1/1 | team_x2 (1) |
| proven_3 | distinct | 1/1 | team_c07 (1) |
| proven_3 | half_reference | 2/3 | team_x4 (1), team_x2 (1) |
| proven_3 | one_team_copied | 2/2 | team_c09 (1), team_x3 (1) |
| proven_3 | strongest | 2/2 | team_x2 (1), team_x4 (1) |
| v2_three_changes | equal_sites | 1/1 | team_c10 (1) |
| v2_three_changes | few_outposts | 1/1 | team_x3 (1) |
| v2_three_changes | inverted_shelves | 1/1 | team_x3 (1) |
| v2_three_changes | large_tiny_shelf | 2/2 | team_x4 (2) |
| v2_three_changes | twin_outposts | 1/1 | team_c09 (1) |
| v2_three_changes | two_jewels | 1/1 | team_x2 (1) |
| v2_three_changes | distinct | 1/1 | team_c10 (1) |
| v2_three_changes | half_reference | 2/3 | team_x4 (1), team_x2 (1) |
| v2_three_changes | one_team_copied | 2/2 | team_c09 (1), team_x3 (1) |
| v2_three_changes | strongest | 2/2 | team_x3 (1), team_x4 (1) |

## How much outpost choice matters

Outpost earnings are net trading profit before the auction payment, including contract debits and refunds and the end-of-round value of remaining stock. Site correlations are within-match Spearman correlations among sold outposts. Tied or constant inputs can leave a correlation undefined. Each estimate averages available results within a case before averaging cases. The result shards number outposts in map order, with zone indexes pointing to population and the number of outposts sharing each zone.

Holdings R² is the share of variation in team rank associated with ranked outpost count and total lobby value. Site quality adds the lobby value after accounting for count. Trading yield adds net trading profit per unit of shelf-capped demand after accounting for both holdings measures. These descriptive shares reflect how the bots bid and trade on each map.

Lot order is numbered from the first lot. The adjusted column controls for lobby score. Best-portfolio wins divides credit among seats tied for the highest total lobby value.

| Map | Cases | Lobby ρ | Shared population ρ | Shelf-capped demand ρ | Lot order ρ | Lot order adjusted ρ | Lot order vs price ρ | Holdings R² | Site quality ΔR² | Trading yield ΔR² | Best portfolio wins |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| All | 13 | 0.44 ± 0.16 | 0.43 ± 0.16 | 0.37 ± 0.18 | -0.10 ± 0.12 | -0.17 ± 0.16 | -0.67 ± 0.14 | 45.4% ± 17.1% | 9.9% ± 8.9% | 47.1% ± 17.2% | 32.7% ± 15.8% |
| few_big_zones | 1 | 0.34 | 0.34 | 0.34 | -0.07 | -0.15 | -0.80 | 36.4% | 22.1% | 60.0% | 50.0% |
| few_outposts | 1 | 0.80 | 0.80 | 0.80 | -0.04 | -0.25 | -0.36 | 74.6% | 54.9% | 17.3% | 57.1% |
| rich_and_poor | 1 | 0.78 | 0.78 | 0.78 | 0.07 | -0.43 | -0.68 | 90.7% | 11.8% | 7.3% | 14.3% |
| twin_outposts | 1 | 0.07 | 0.07 | 0.07 | -0.31 | -0.34 | -0.81 | 77.3% | 0.3% | 20.8% | 0.0% |
| inverted_shelves | 1 | 0.59 | 0.54 | -0.02 | 0.08 | 0.36 | -0.36 | 46.0% | 27.7% | 15.6% | 28.6% |
| equal_sites | 1 | — | — | — | -0.10 | -0.10 | -0.98 | 19.7% | 0.0% | 77.8% | 5.9% |
| two_jewels | 1 | 0.37 | 0.37 | 0.37 | -0.38 | -0.63 | -0.94 | 71.9% | 7.0% | 21.8% | 57.1% |
| one_crowded_zone | 1 | 0.46 | 0.46 | 0.46 | -0.06 | -0.11 | -0.20 | 37.6% | 1.1% | 58.1% | 50.0% |
| cheap_scarce_supply | 1 | 0.29 | 0.29 | 0.29 | -0.09 | -0.14 | -0.33 | 3.3% | 1.7% | 83.4% | 14.3% |
| one_tight_supplier | 1 | 0.26 | 0.26 | 0.26 | 0.03 | -0.02 | -0.74 | 9.3% | 2.0% | 82.5% | 100.0% |
| one_shared_market | 1 | — | — | — | -0.42 | -0.42 | -0.77 | 41.6% | 0.0% | 53.1% | 33.3% |
| large_tiny_shelf | 2 | — | — | — | 0.03 ± 0.72 | 0.03 ± 0.72 | -0.89 ± 0.03 | 40.9% ± 80.2% | 0.0% ± 0.0% | 57.0% ± 77.8% | 7.0% ± 4.0% |

At least 20 eligible cases per map are required for the most-versus-least comparison.

### Return by auction price relative to lobby value

Return is net trading profit minus the auction payment, divided by the payment. The table uses sold outposts with positive lobby values, pools all matches, and reports medians.

| Paid / lobby value | Outposts | Median return on auction payment |
| --- | --- | --- |
| Below 0.25× | 2385 | 5086.2% |
| 0.25–0.50× | 0 | — |
| 0.50–1× | 0 | — |
| 1–2× | 0 | — |
| 2× and above | 0 | — |

## Coverage and limits

204 of 216 cells are empty. 216 cells have fewer than 20 complete paired cases. The overnight precision target applies to the pooled challenger comparison, and individual cells are exploratory.

The plan targets roughly a two-percentage-point 95% margin with a paired standard deviation near 0.365. Mean ranks and paired differences use 1.96 standard errors. Finish rates use Wilson 95% intervals. A single observation has no estimated standard error.

The simulator uses no network delay, publishes changed auction snapshots every 250 ms, and calls a trading policy once per tick when eligible. The sampled round length is announced to policies that accept it. Each round creates fresh policies with no memory between rounds. The field reference bot bids one credit.

Three copy seats use the featured challenger in each replay. Rival identities are fixed in the other mixes within a case. Team revisions and the adaptive strongest field can change between chunks. Measures here describe these fields and auction orders, with no causal assignment of sites to buyers.

| Map | Paired quota per mix | distinct | half_reference | one_team_copied | challenger_copies | strongest | weak |
| --- | --- | --- | --- | --- | --- | --- | --- |
| default_like | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| scarce_supply | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| abundant_supply | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| few_big_zones | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| many_small_zones | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| high_overlap | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| no_overlap | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| cheap_vs_expensive_suppliers | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| tiny_shelves | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| huge_shelves | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| few_outposts | 10 | 0 | 0 | 0 | 0 | 1 | 0 |
| one_supplier | 10 | 0 | 0 | 0 | 0 | 0 | 0 |
| dominant_zone | 5 | 0 | 0 | 0 | 0 | 0 | 0 |
| rich_and_poor | 4 | 0 | 1 | 0 | 0 | 0 | 0 |
| three_zones_per_site | 4 | 0 | 0 | 0 | 0 | 0 | 0 |
| pure_monopolies | 4 | 0 | 0 | 0 | 0 | 0 | 0 |
| twin_outposts | 4 | 0 | 0 | 1 | 0 | 0 | 0 |
| crowded_centre | 5 | 0 | 0 | 0 | 0 | 0 | 0 |
| uneven_shelves | 4 | 0 | 0 | 0 | 0 | 0 | 0 |
| inverted_shelves | 5 | 0 | 0 | 1 | 0 | 0 | 0 |
| equal_sites | 5 | 1 | 0 | 0 | 0 | 0 | 0 |
| one_jewel | 4 | 0 | 0 | 0 | 0 | 0 | 0 |
| two_jewels | 4 | 0 | 1 | 0 | 0 | 0 | 0 |
| one_crowded_zone | 4 | 0 | 0 | 0 | 0 | 0 | 1 |
| extreme_scarcity | 4 | 0 | 0 | 0 | 0 | 0 | 0 |
| supply_glut | 4 | 0 | 0 | 0 | 0 | 0 | 0 |
| cheap_scarce_supply | 4 | 0 | 0 | 0 | 0 | 0 | 1 |
| one_tight_supplier | 4 | 0 | 0 | 0 | 0 | 0 | 1 |
| five_zones | 4 | 0 | 0 | 0 | 0 | 0 | 0 |
| thirty_zones | 4 | 0 | 0 | 0 | 0 | 0 | 0 |
| one_shared_market | 4 | 0 | 0 | 0 | 0 | 0 | 1 |
| two_shared_markets | 4 | 0 | 0 | 0 | 0 | 0 | 0 |
| hub_and_spokes | 4 | 0 | 0 | 0 | 0 | 0 | 0 |
| large_tiny_shelf | 4 | 0 | 1 | 0 | 0 | 1 | 0 |
| bimodal_shelves | 4 | 0 | 0 | 0 | 0 | 0 | 0 |
| fragmented_supply | 4 | 0 | 0 | 0 | 0 | 0 | 0 |

### Rival mixes

- **distinct**. Different admitted team bots with distinct fillers for spare seats.
- **half_reference**. Up to ten different team bots, with nine one-credit reference seats.
- **one_team_copied**. Thirteen copies of one admitted team bot and six other rivals.
- **challenger_copies**. Sixteen rival seats and three copies of the featured challenger.
- **strongest**. Copies of the six best-ranked admitted team bots, drawing on the distinct and half-reference fields.
- **weak**. Twelve one-credit reference bots, five idle bots, and two rotating rivals.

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
