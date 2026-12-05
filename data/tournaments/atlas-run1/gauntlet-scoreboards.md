# Atlas 1 defender gauntlets

The portfolio holdout reached 1,528/1,800 cells at the deadline. The current defender previously completed the same holdout schedule. The primary comparisons below use identical cell IDs.

## Train · portfolio

| Slice | Matches | DNQ | Mean / best | P10 / best | Relative worth | Wins |
|---|---:|---:|---:|---:|---:|---:|
| All | 1800 | 0 | 1.3586 | 0.5383 | 5.1234 | 68.6% |
| sunday | 1260 | 0 | 1.5049 | 0.8134 | 6.0494 | 79.4% |
| sunday blind | 252 | 0 | 1.7255 | 1.0706 | 6.6583 | 94.0% |
| sunday hostile | 252 | 0 | 0.8563 | 0.5298 | 2.5701 | 25.8% |
| sunday mirror | 252 | 0 | 1.3057 | 0.9272 | 3.5650 | 81.3% |
| sunday mixed | 252 | 0 | 1.8045 | 1.2815 | 8.3424 | 97.2% |
| sunday weak | 252 | 0 | 1.8325 | 1.2385 | 9.1110 | 98.4% |
| robustness | 540 | 0 | 1.0171 | 0.1169 | 2.9627 | 43.5% |
| robustness blind | 108 | 0 | 1.2621 | 0.3029 | 3.4132 | 62.0% |
| robustness hostile | 108 | 0 | 0.5408 | 0.0381 | 1.6440 | 10.2% |
| robustness mirror | 108 | 0 | 0.6787 | 0.1397 | 1.7237 | 21.3% |
| robustness mixed | 108 | 0 | 1.2454 | 0.1254 | 3.5854 | 57.4% |
| robustness weak | 108 | 0 | 1.3588 | 0.2360 | 4.4472 | 66.7% |
| field blind | 360 | 0 | 1.5865 | 0.8332 | 5.6848 | 84.4% |
| field hostile | 360 | 0 | 0.7617 | 0.3192 | 2.2922 | 21.1% |
| field mirror | 360 | 0 | 1.1176 | 0.4898 | 3.0126 | 63.3% |
| field mixed | 360 | 0 | 1.6368 | 0.8383 | 6.9153 | 85.3% |
| field weak | 360 | 0 | 1.6904 | 0.9319 | 7.7119 | 88.9% |
| ticks 50 | 180 | 0 | 0.6603 | 0.0891 | 1.1265 | 18.3% |
| ticks 300 | 180 | 0 | 1.2195 | 0.3155 | 3.4668 | 57.8% |
| ticks 400 | 300 | 0 | 1.4886 | 0.8153 | 5.5473 | 79.0% |
| ticks 500 | 660 | 0 | 1.5208 | 0.8440 | 6.2995 | 80.6% |
| ticks 600 | 300 | 0 | 1.4864 | 0.7060 | 6.0010 | 77.0% |
| ticks 1800 | 180 | 0 | 1.1717 | 0.1469 | 4.2948 | 54.4% |
| teams 8 | 141 | 0 | 1.2284 | 0.2343 | 2.6977 | 63.1% |
| teams 12 | 141 | 0 | 1.1242 | 0.1212 | 3.2276 | 48.2% |
| teams 20 | 1518 | 0 | 1.3925 | 0.6157 | 5.5248 | 71.0% |
| mode SEQUENTIAL | 1530 | 0 | 1.4195 | 0.6795 | 5.5062 | 73.0% |
| mode ZONE_PARALLEL | 270 | 0 | 1.0132 | 0.0953 | 2.9540 | 43.7% |
| family abundant_supply | 147 | 0 | 1.3016 | 0.5623 | 4.8906 | 66.0% |
| family cheap_vs_expensive_suppliers | 149 | 0 | 1.4383 | 0.5277 | 5.6159 | 76.5% |
| family default_like | 151 | 0 | 1.3862 | 0.5353 | 5.1095 | 72.2% |
| family few_big_zones | 148 | 0 | 1.4042 | 0.5316 | 5.5645 | 66.2% |
| family few_outposts | 149 | 0 | 1.3569 | 0.4690 | 5.5333 | 65.8% |
| family high_overlap | 155 | 0 | 1.3156 | 0.6214 | 5.2460 | 61.3% |
| family huge_shelves | 151 | 0 | 1.4121 | 0.4946 | 5.1712 | 73.5% |
| family many_small_zones | 153 | 0 | 1.3614 | 0.5791 | 4.6397 | 69.9% |
| family no_overlap | 150 | 0 | 1.3413 | 0.6389 | 4.9777 | 68.0% |
| family one_supplier | 149 | 0 | 1.3751 | 0.6131 | 5.4566 | 71.8% |
| family scarce_supply | 146 | 0 | 1.4511 | 0.5665 | 5.7964 | 71.2% |
| family tiny_shelves | 152 | 0 | 1.1654 | 0.6347 | 3.5328 | 61.2% |
| announced False | 900 | 0 | 1.4649 | 0.4709 | 7.4021 | 69.7% |
| announced True | 900 | 0 | 1.2523 | 0.5971 | 2.8447 | 67.6% |

| Worst cell | Field | Map (seed) | Teams | Ticks | Mode | Fraction | Announced | Settings | Game seed | Rival | Ratio |
|---:|---|---|---:|---:|---|---:|---|---|---:|---|---:|
| 717 | mirror | few_outposts  (1) | 8 | 300 | SEQUENTIAL | 0.1 | True | {} | 127710578 | blind_opus | 0.0000 |
| 1797 | mirror | few_outposts  (1) | 20 | 1800 | SEQUENTIAL | 0.1 | True | {"demandPerCustomer":1,"demandElasticityK":2,"contractCancelPenaltyPercent":40,"startingBalance":50000,"auctionMaxStoresPerTeam":3} | 127711245 | ours_v0 | 0.0000 |
| 884 | mirror | high_overlap  (3) | 8 | 1800 | SEQUENTIAL | 0.1 | True | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":40,"startingBalance":50000,"auctionMaxStoresPerTeam":3} | 127710927 | ours_v0 | 0.0004 |
| 763 | hostile | one_supplier  (2) | 20 | 1800 | SEQUENTIAL | 0.1 | True | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":40,"startingBalance":50000,"auctionMaxStoresPerTeam":3} | 127710649 | rival_best | 0.0018 |
| 1257 | hostile | no_overlap  (2) | 20 | 1800 | ZONE_PARALLEL | 0.1 | True | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":10,"startingBalance":200000,"auctionMaxStoresPerTeam":1} | 127710886 | anti_parallel_fallback | 0.0023 |
| 797 | hostile | tiny_shelves  (3) | 20 | 1800 | SEQUENTIAL | 0.1 | True | {"demandPerCustomer":1,"demandElasticityK":2,"contractCancelPenaltyPercent":10,"startingBalance":50000,"auctionMaxStoresPerTeam":1} | 127710968 | blind_opus | 0.0026 |
| 159 | mixed | tiny_shelves  (3) | 20 | 300 | ZONE_PARALLEL | 0.5 | True | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":40,"startingBalance":200000,"auctionMaxStoresPerTeam":1} | 127710303 | monopoly_fixed | 0.0027 |
| 326 | mixed | tiny_shelves  (2) | 8 | 50 | ZONE_PARALLEL | 0.5 | True | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":40,"startingBalance":200000,"auctionMaxStoresPerTeam":1} | 127711272 | late_starter | 0.0035 |
| 617 | hostile | scarce_supply  (3) | 20 | 300 | SEQUENTIAL | 0.5 | False | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":40,"startingBalance":50000,"auctionMaxStoresPerTeam":1} | 127710180 | anti_second_bait | 0.0038 |
| 907 | mixed | tiny_shelves  (1) | 20 | 50 | ZONE_PARALLEL | 0.1 | False | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":10,"startingBalance":200000,"auctionMaxStoresPerTeam":1} | 127711239 | monopoly_fixed | 0.0042 |
| 439 | mixed | tiny_shelves  (2) | 12 | 300 | ZONE_PARALLEL | 0.1 | False | {"demandPerCustomer":1,"demandElasticityK":2,"contractCancelPenaltyPercent":10,"startingBalance":200000,"auctionMaxStoresPerTeam":1} | 127710896 | reference | 0.0046 |
| 1611 | mirror | scarce_supply  (2) | 20 | 1800 | SEQUENTIAL | 0.1 | True | {"demandPerCustomer":1,"demandElasticityK":2,"contractCancelPenaltyPercent":10,"startingBalance":50000,"auctionMaxStoresPerTeam":1} | 127711124 | ours_v0 | 0.0048 |
| 782 | weak | tiny_shelves  (3) | 12 | 300 | ZONE_PARALLEL | 0.1 | False | {"demandPerCustomer":1,"demandElasticityK":2,"contractCancelPenaltyPercent":10,"startingBalance":200000,"auctionMaxStoresPerTeam":1} | 127710503 | reference | 0.0049 |
| 476 | hostile | abundant_supply  (2) | 20 | 300 | ZONE_PARALLEL | 0.5 | True | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":10,"startingBalance":50000,"auctionMaxStoresPerTeam":1} | 127710627 | anti_dump | 0.0052 |
| 1032 | hostile | tiny_shelves  (2) | 20 | 300 | ZONE_PARALLEL | 0.5 | False | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":40,"startingBalance":200000,"auctionMaxStoresPerTeam":3} | 127710617 | anti_second_bait | 0.0057 |

## Train · current

| Slice | Matches | DNQ | Mean / best | P10 / best | Relative worth | Wins |
|---|---:|---:|---:|---:|---:|---:|
| All | 1800 | 0 | 1.3007 | 0.5049 | 5.0538 | 64.6% |
| sunday | 1260 | 0 | 1.4208 | 0.7134 | 5.8099 | 74.0% |
| sunday blind | 252 | 0 | 1.6584 | 1.0143 | 6.5212 | 91.3% |
| sunday hostile | 252 | 0 | 0.7504 | 0.4580 | 2.2786 | 14.7% |
| sunday mirror | 252 | 0 | 1.2112 | 0.8751 | 3.4009 | 73.0% |
| sunday mixed | 252 | 0 | 1.7243 | 1.1180 | 8.0723 | 95.2% |
| sunday weak | 252 | 0 | 1.7596 | 1.1841 | 8.7764 | 96.0% |
| robustness | 540 | 0 | 1.0203 | 0.0898 | 3.2896 | 42.6% |
| robustness blind | 108 | 0 | 1.1697 | 0.1443 | 3.6736 | 54.6% |
| robustness hostile | 108 | 0 | 0.6168 | 0.0312 | 1.9332 | 14.8% |
| robustness mirror | 108 | 0 | 0.8188 | 0.1095 | 2.2285 | 31.5% |
| robustness mixed | 108 | 0 | 1.1832 | 0.0981 | 3.8082 | 51.9% |
| robustness weak | 108 | 0 | 1.3132 | 0.3223 | 4.8046 | 60.2% |
| field blind | 360 | 0 | 1.5118 | 0.7495 | 5.6669 | 80.3% |
| field hostile | 360 | 0 | 0.7103 | 0.3532 | 2.1750 | 14.7% |
| field mirror | 360 | 0 | 1.0935 | 0.6179 | 3.0492 | 60.6% |
| field mixed | 360 | 0 | 1.5620 | 0.7555 | 6.7930 | 82.2% |
| field weak | 360 | 0 | 1.6257 | 0.8272 | 7.5848 | 85.3% |
| ticks 50 | 180 | 0 | 0.5995 | 0.0619 | 1.0547 | 12.8% |
| ticks 300 | 180 | 0 | 1.1669 | 0.1149 | 3.2508 | 51.7% |
| ticks 400 | 300 | 0 | 1.4220 | 0.7263 | 5.3195 | 74.3% |
| ticks 500 | 660 | 0 | 1.4283 | 0.7270 | 5.9270 | 73.6% |
| ticks 600 | 300 | 0 | 1.4030 | 0.6593 | 6.0426 | 74.7% |
| ticks 1800 | 180 | 0 | 1.2946 | 0.3091 | 5.5634 | 63.3% |
| teams 8 | 141 | 0 | 1.1795 | 0.1148 | 2.7421 | 58.9% |
| teams 12 | 141 | 0 | 1.1442 | 0.1262 | 3.6059 | 48.2% |
| teams 20 | 1518 | 0 | 1.3264 | 0.5773 | 5.4030 | 66.7% |
| mode SEQUENTIAL | 1530 | 0 | 1.3456 | 0.5875 | 5.3478 | 68.1% |
| mode ZONE_PARALLEL | 270 | 0 | 1.0458 | 0.0687 | 3.3878 | 44.8% |
| family abundant_supply | 147 | 0 | 1.2733 | 0.5848 | 4.9397 | 63.3% |
| family cheap_vs_expensive_suppliers | 149 | 0 | 1.3106 | 0.4871 | 5.3001 | 66.4% |
| family default_like | 151 | 0 | 1.3213 | 0.5616 | 5.0422 | 63.6% |
| family few_big_zones | 148 | 0 | 1.3150 | 0.4755 | 5.3590 | 61.5% |
| family few_outposts | 149 | 0 | 1.3299 | 0.4632 | 5.5553 | 66.4% |
| family high_overlap | 155 | 0 | 1.3274 | 0.6439 | 5.4362 | 64.5% |
| family huge_shelves | 151 | 0 | 1.3262 | 0.5337 | 5.0779 | 66.2% |
| family many_small_zones | 153 | 0 | 1.2813 | 0.4723 | 4.5804 | 68.6% |
| family no_overlap | 150 | 0 | 1.3097 | 0.4543 | 4.9512 | 66.7% |
| family one_supplier | 149 | 0 | 1.3114 | 0.6011 | 5.3297 | 63.8% |
| family scarce_supply | 146 | 0 | 1.3529 | 0.4578 | 5.5047 | 69.9% |
| family tiny_shelves | 152 | 0 | 1.1515 | 0.6157 | 3.6056 | 54.6% |
| announced False | 900 | 0 | 1.4767 | 0.5224 | 7.5355 | 70.8% |
| announced True | 900 | 0 | 1.1246 | 0.4935 | 2.5721 | 58.4% |

| Worst cell | Field | Map (seed) | Teams | Ticks | Mode | Fraction | Announced | Settings | Game seed | Rival | Ratio |
|---:|---|---|---:|---:|---|---:|---|---|---:|---|---:|
| 717 | mirror | few_outposts  (1) | 8 | 300 | SEQUENTIAL | 0.1 | True | {} | 127710578 | blind_opus | 0.0000 |
| 1797 | mirror | few_outposts  (1) | 20 | 1800 | SEQUENTIAL | 0.1 | True | {"demandPerCustomer":1,"demandElasticityK":2,"contractCancelPenaltyPercent":40,"startingBalance":50000,"auctionMaxStoresPerTeam":3} | 127711245 | ours_v0 | 0.0000 |
| 884 | mirror | high_overlap  (3) | 8 | 1800 | SEQUENTIAL | 0.1 | True | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":40,"startingBalance":50000,"auctionMaxStoresPerTeam":3} | 127710927 | ours_v0 | 0.0007 |
| 1257 | hostile | no_overlap  (2) | 20 | 1800 | ZONE_PARALLEL | 0.1 | True | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":10,"startingBalance":200000,"auctionMaxStoresPerTeam":1} | 127710886 | anti_parallel_fallback | 0.0024 |
| 797 | hostile | tiny_shelves  (3) | 20 | 1800 | SEQUENTIAL | 0.1 | True | {"demandPerCustomer":1,"demandElasticityK":2,"contractCancelPenaltyPercent":10,"startingBalance":50000,"auctionMaxStoresPerTeam":1} | 127710968 | blind_opus | 0.0026 |
| 159 | mixed | tiny_shelves  (3) | 20 | 300 | ZONE_PARALLEL | 0.5 | True | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":40,"startingBalance":200000,"auctionMaxStoresPerTeam":1} | 127710303 | monopoly_fixed | 0.0027 |
| 326 | mixed | tiny_shelves  (2) | 8 | 50 | ZONE_PARALLEL | 0.5 | True | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":40,"startingBalance":200000,"auctionMaxStoresPerTeam":1} | 127711272 | late_starter | 0.0033 |
| 907 | mixed | tiny_shelves  (1) | 20 | 50 | ZONE_PARALLEL | 0.1 | False | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":10,"startingBalance":200000,"auctionMaxStoresPerTeam":1} | 127711239 | monopoly_fixed | 0.0042 |
| 439 | mixed | tiny_shelves  (2) | 12 | 300 | ZONE_PARALLEL | 0.1 | False | {"demandPerCustomer":1,"demandElasticityK":2,"contractCancelPenaltyPercent":10,"startingBalance":200000,"auctionMaxStoresPerTeam":1} | 127710896 | reference | 0.0046 |
| 782 | weak | tiny_shelves  (3) | 12 | 300 | ZONE_PARALLEL | 0.1 | False | {"demandPerCustomer":1,"demandElasticityK":2,"contractCancelPenaltyPercent":10,"startingBalance":200000,"auctionMaxStoresPerTeam":1} | 127710503 | reference | 0.0049 |
| 476 | hostile | abundant_supply  (2) | 20 | 300 | ZONE_PARALLEL | 0.5 | True | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":10,"startingBalance":50000,"auctionMaxStoresPerTeam":1} | 127710627 | anti_dump | 0.0052 |
| 917 | mirror | no_overlap  (3) | 8 | 1800 | SEQUENTIAL | 0.5 | True | {"demandPerCustomer":1,"demandElasticityK":2,"contractCancelPenaltyPercent":40,"startingBalance":50000,"auctionMaxStoresPerTeam":1} | 127710061 | ours_v0 | 0.0052 |
| 1032 | hostile | tiny_shelves  (2) | 20 | 300 | ZONE_PARALLEL | 0.5 | False | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":40,"startingBalance":200000,"auctionMaxStoresPerTeam":3} | 127710617 | anti_second_bait | 0.0056 |
| 1659 | mixed | tiny_shelves  (3) | 20 | 1800 | SEQUENTIAL | 0.5 | False | {"demandPerCustomer":1,"demandElasticityK":2,"contractCancelPenaltyPercent":10,"startingBalance":200000,"auctionMaxStoresPerTeam":1} | 127710109 | reference | 0.0058 |
| 617 | hostile | scarce_supply  (3) | 20 | 300 | SEQUENTIAL | 0.5 | False | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":40,"startingBalance":50000,"auctionMaxStoresPerTeam":1} | 127710180 | anti_demand_band | 0.0067 |

## Holdout at cutoff · portfolio

| Slice | Matches | DNQ | Mean / best | P10 / best | Relative worth | Wins |
|---|---:|---:|---:|---:|---:|---:|
| All | 1528 | 1 | 1.3624 | 0.5294 | 5.1620 | 69.7% |
| sunday | 1072 | 0 | 1.5040 | 0.8098 | 6.1047 | 80.2% |
| sunday blind | 212 | 0 | 1.7316 | 1.1204 | 6.6967 | 96.2% |
| sunday hostile | 211 | 0 | 0.8459 | 0.5300 | 2.5707 | 26.1% |
| sunday mirror | 219 | 0 | 1.3072 | 0.8951 | 3.6677 | 82.6% |
| sunday mixed | 213 | 0 | 1.7916 | 1.1691 | 8.3932 | 97.2% |
| sunday weak | 217 | 0 | 1.8379 | 1.3376 | 9.1759 | 98.2% |
| robustness | 456 | 1 | 1.0294 | 0.1268 | 2.9459 | 45.0% |
| robustness blind | 91 | 0 | 1.2633 | 0.2885 | 3.6581 | 59.3% |
| robustness hostile | 93 | 0 | 0.5746 | 0.1069 | 1.6346 | 14.0% |
| robustness mirror | 88 | 1 | 0.7490 | 0.0348 | 1.5454 | 31.8% |
| robustness mixed | 90 | 0 | 1.2854 | 0.1286 | 3.9457 | 62.2% |
| robustness weak | 94 | 0 | 1.2702 | 0.2098 | 3.9078 | 57.4% |
| field blind | 303 | 0 | 1.5910 | 0.8265 | 5.7841 | 85.1% |
| field hostile | 304 | 0 | 0.7629 | 0.2988 | 2.2843 | 22.4% |
| field mirror | 307 | 1 | 1.1472 | 0.4626 | 3.0594 | 68.1% |
| field mixed | 303 | 0 | 1.6412 | 0.8761 | 7.0721 | 86.8% |
| field weak | 311 | 0 | 1.6663 | 0.8457 | 7.5836 | 85.9% |
| ticks 50 | 154 | 1 | 0.6753 | 0.1222 | 1.1706 | 19.5% |
| ticks 300 | 148 | 0 | 1.2682 | 0.2111 | 3.5696 | 62.2% |
| ticks 400 | 263 | 0 | 1.4787 | 0.7941 | 5.5901 | 77.9% |
| ticks 500 | 555 | 0 | 1.5171 | 0.8266 | 6.2521 | 81.8% |
| ticks 600 | 254 | 0 | 1.5017 | 0.7955 | 6.3154 | 79.1% |
| ticks 1800 | 154 | 0 | 1.1538 | 0.1072 | 4.1219 | 53.9% |
| teams 8 | 124 | 1 | 1.1515 | 0.1168 | 2.5601 | 54.8% |
| teams 12 | 122 | 0 | 1.2218 | 0.3010 | 3.2582 | 57.4% |
| teams 20 | 1282 | 0 | 1.3961 | 0.6147 | 5.5949 | 72.3% |
| mode SEQUENTIAL | 1300 | 0 | 1.4207 | 0.6315 | 5.5660 | 74.2% |
| mode ZONE_PARALLEL | 228 | 1 | 1.0295 | 0.1822 | 2.8587 | 44.3% |
| family abundant_supply | 132 | 0 | 1.2956 | 0.5171 | 4.8421 | 64.4% |
| family cheap_vs_expensive_suppliers | 135 | 0 | 1.5596 | 0.6473 | 6.1839 | 79.3% |
| family default_like | 128 | 0 | 1.3775 | 0.4463 | 5.3405 | 68.8% |
| family few_big_zones | 134 | 0 | 1.4529 | 0.6461 | 5.2877 | 75.4% |
| family few_outposts | 126 | 1 | 1.3568 | 0.4826 | 5.1664 | 70.6% |
| family high_overlap | 125 | 0 | 1.3415 | 0.7085 | 4.5310 | 72.0% |
| family huge_shelves | 115 | 0 | 1.3438 | 0.4020 | 5.1031 | 69.6% |
| family many_small_zones | 129 | 0 | 1.2861 | 0.3680 | 4.7895 | 66.7% |
| family no_overlap | 123 | 0 | 1.2940 | 0.5115 | 5.1936 | 63.4% |
| family one_supplier | 132 | 0 | 1.3130 | 0.4508 | 5.1841 | 68.2% |
| family scarce_supply | 127 | 0 | 1.4266 | 0.4207 | 6.1633 | 69.3% |
| family tiny_shelves | 122 | 0 | 1.2817 | 0.7758 | 4.0459 | 68.0% |
| announced False | 768 | 1 | 1.4474 | 0.4007 | 7.4177 | 69.9% |
| announced True | 760 | 0 | 1.2764 | 0.6426 | 2.8827 | 69.5% |

| Worst cell | Field | Map (seed) | Teams | Ticks | Mode | Fraction | Announced | Settings | Game seed | Rival | Ratio |
|---:|---|---|---:|---:|---|---:|---|---|---:|---|---:|
| 1048 | mirror | few_outposts  (5) | 8 | 50 | SEQUENTIAL | 0.5 | False | {"demandPerCustomer":1,"demandElasticityK":4,"contractCancelPenaltyPercent":40,"startingBalance":200000,"auctionMaxStoresPerTeam":3} | 952121293 | ours_v0 | 0.0000 |
| 952 | mirror | many_small_zones  (4) | 12 | 1800 | ZONE_PARALLEL | 0.5 | False | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":40,"startingBalance":50000,"auctionMaxStoresPerTeam":3} | 952121234 | ours_v0 | 0.0008 |
| 880 | mirror | high_overlap  (4) | 20 | 1800 | SEQUENTIAL | 0.1 | False | {"demandPerCustomer":1,"demandElasticityK":2,"contractCancelPenaltyPercent":40,"startingBalance":50000,"auctionMaxStoresPerTeam":3} | 952120045 | ours_v0 | 0.0008 |
| 1028 | mirror | scarce_supply  (4) | 8 | 1800 | SEQUENTIAL | 0.5 | True | {"demandPerCustomer":1,"demandElasticityK":2,"contractCancelPenaltyPercent":40,"startingBalance":200000,"auctionMaxStoresPerTeam":3} | 952120845 | ours_v0 | 0.0008 |
| 1019 | mirror | high_overlap  (5) | 20 | 1800 | SEQUENTIAL | 0.5 | True | {"demandPerCustomer":1,"demandElasticityK":2,"contractCancelPenaltyPercent":10,"startingBalance":50000,"auctionMaxStoresPerTeam":3} | 952120730 | ours_v0 | 0.0014 |
| 996 | hostile | abundant_supply  (5) | 20 | 1800 | ZONE_PARALLEL | 0.5 | True | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":10,"startingBalance":50000,"auctionMaxStoresPerTeam":1} | 952121286 | anti_rating | 0.0016 |
| 758 | mirror | many_small_zones  (4) | 12 | 1800 | SEQUENTIAL | 0.5 | True | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":10,"startingBalance":50000,"auctionMaxStoresPerTeam":1} | 952120048 | ours_v0 | 0.0021 |
| 800 | mirror | one_supplier  (5) | 20 | 1800 | SEQUENTIAL | 0.5 | False | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":40,"startingBalance":50000,"auctionMaxStoresPerTeam":3} | 952120031 | ours_v0 | 0.0024 |
| 308 | mirror | scarce_supply  (4) | 20 | 300 | ZONE_PARALLEL | 0.1 | True | {"demandPerCustomer":1,"demandElasticityK":2,"contractCancelPenaltyPercent":40,"startingBalance":50000,"auctionMaxStoresPerTeam":3} | 952120454 | blind_opus | 0.0051 |
| 196 | mirror | default_like  (4) | 8 | 300 | SEQUENTIAL | 0.5 | False | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":40,"startingBalance":50000,"auctionMaxStoresPerTeam":3} | 952121170 | ours_v0 | 0.0052 |
| 472 | hostile | no_overlap  (4) | 20 | 1800 | SEQUENTIAL | 0.5 | False | {"demandPerCustomer":1,"demandElasticityK":2,"contractCancelPenaltyPercent":10,"startingBalance":200000,"auctionMaxStoresPerTeam":1} | 952121067 | anti_second_bait | 0.0080 |
| 1087 | weak | tiny_shelves  (5) | 8 | 300 | SEQUENTIAL | 0.1 | False | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":10,"startingBalance":50000,"auctionMaxStoresPerTeam":1} | 952120078 | reference | 0.0196 |
| 1316 | hostile | scarce_supply  (4) | 20 | 300 | ZONE_PARALLEL | 0.1 | False | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":10,"startingBalance":50000,"auctionMaxStoresPerTeam":1} | 952121079 | anti_price_signal | 0.0233 |
| 1466 | weak | many_small_zones  (5) | 20 | 50 | SEQUENTIAL | 0.5 | False | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":10,"startingBalance":200000,"auctionMaxStoresPerTeam":1} | 952121167 | blind_opus | 0.0233 |
| 616 | weak | high_overlap  (5) | 20 | 1800 | SEQUENTIAL | 0.1 | True | {"demandPerCustomer":1,"demandElasticityK":2,"contractCancelPenaltyPercent":10,"startingBalance":200000,"auctionMaxStoresPerTeam":1} | 952121386 | reference | 0.0280 |

## Holdout at cutoff · current comparator

| Slice | Matches | DNQ | Mean / best | P10 / best | Relative worth | Wins |
|---|---:|---:|---:|---:|---:|---:|
| All | 1528 | 1 | 1.3026 | 0.5329 | 5.0723 | 64.6% |
| sunday | 1072 | 0 | 1.4251 | 0.7117 | 5.8777 | 74.0% |
| sunday blind | 212 | 0 | 1.6537 | 1.0290 | 6.6318 | 92.0% |
| sunday hostile | 211 | 0 | 0.7735 | 0.4793 | 2.3996 | 16.1% |
| sunday mirror | 219 | 0 | 1.2363 | 0.8605 | 3.5470 | 73.5% |
| sunday mixed | 213 | 0 | 1.7121 | 1.0534 | 8.0865 | 92.0% |
| sunday weak | 217 | 0 | 1.7441 | 1.1577 | 8.7071 | 95.4% |
| robustness | 456 | 1 | 1.0147 | 0.1086 | 3.1789 | 42.5% |
| robustness blind | 91 | 0 | 1.2132 | 0.2182 | 3.8140 | 56.0% |
| robustness hostile | 93 | 0 | 0.6121 | 0.0733 | 1.8358 | 12.9% |
| robustness mirror | 88 | 1 | 0.7836 | 0.0050 | 1.7654 | 29.5% |
| robustness mixed | 90 | 0 | 1.2565 | 0.2142 | 4.2834 | 60.0% |
| robustness weak | 94 | 0 | 1.2056 | 0.1901 | 4.1584 | 54.3% |
| field blind | 303 | 0 | 1.5214 | 0.7143 | 5.7856 | 81.2% |
| field hostile | 304 | 0 | 0.7241 | 0.3776 | 2.2271 | 15.1% |
| field mirror | 307 | 1 | 1.1065 | 0.5757 | 3.0363 | 60.9% |
| field mixed | 303 | 0 | 1.5768 | 0.7656 | 6.9569 | 82.5% |
| field weak | 311 | 0 | 1.5813 | 0.7409 | 7.3322 | 83.0% |
| ticks 50 | 154 | 1 | 0.6378 | 0.0744 | 1.1330 | 16.9% |
| ticks 300 | 148 | 0 | 1.2109 | 0.2888 | 3.4066 | 55.4% |
| ticks 400 | 263 | 0 | 1.4009 | 0.6865 | 5.3139 | 71.9% |
| ticks 500 | 555 | 0 | 1.4251 | 0.7243 | 5.9167 | 73.9% |
| ticks 600 | 254 | 0 | 1.4500 | 0.7350 | 6.3763 | 76.4% |
| ticks 1800 | 154 | 0 | 1.2030 | 0.1348 | 5.0059 | 55.8% |
| teams 8 | 124 | 1 | 1.1268 | 0.0901 | 2.6550 | 52.4% |
| teams 12 | 122 | 0 | 1.1885 | 0.2707 | 3.4775 | 54.1% |
| teams 20 | 1282 | 0 | 1.3305 | 0.5768 | 5.4579 | 66.8% |
| mode SEQUENTIAL | 1300 | 0 | 1.3479 | 0.5897 | 5.4022 | 68.0% |
| mode ZONE_PARALLEL | 228 | 1 | 1.0445 | 0.1900 | 3.1913 | 45.2% |
| family abundant_supply | 132 | 0 | 1.2324 | 0.5377 | 4.7809 | 57.6% |
| family cheap_vs_expensive_suppliers | 135 | 0 | 1.4917 | 0.5761 | 6.0070 | 77.0% |
| family default_like | 128 | 0 | 1.3302 | 0.5400 | 5.2463 | 64.8% |
| family few_big_zones | 134 | 0 | 1.3521 | 0.5775 | 5.0654 | 64.2% |
| family few_outposts | 126 | 1 | 1.2802 | 0.5005 | 4.9652 | 61.1% |
| family high_overlap | 125 | 0 | 1.2489 | 0.5760 | 4.5251 | 66.4% |
| family huge_shelves | 115 | 0 | 1.3335 | 0.5475 | 5.1914 | 69.6% |
| family many_small_zones | 129 | 0 | 1.2595 | 0.4700 | 4.6695 | 62.8% |
| family no_overlap | 123 | 0 | 1.2288 | 0.4112 | 5.0526 | 56.9% |
| family one_supplier | 132 | 0 | 1.2186 | 0.4542 | 5.0009 | 59.1% |
| family scarce_supply | 127 | 0 | 1.3739 | 0.5028 | 6.0386 | 70.9% |
| family tiny_shelves | 122 | 0 | 1.2719 | 0.7611 | 4.2544 | 64.8% |
| announced False | 768 | 1 | 1.4594 | 0.4881 | 7.5259 | 69.7% |
| announced True | 760 | 0 | 1.1441 | 0.5505 | 2.5929 | 59.5% |

| Worst cell | Field | Map (seed) | Teams | Ticks | Mode | Fraction | Announced | Settings | Game seed | Rival | Ratio |
|---:|---|---|---:|---:|---|---:|---|---|---:|---|---:|
| 1048 | mirror | few_outposts  (5) | 8 | 50 | SEQUENTIAL | 0.5 | False | {"demandPerCustomer":1,"demandElasticityK":4,"contractCancelPenaltyPercent":40,"startingBalance":200000,"auctionMaxStoresPerTeam":3} | 952121293 | ours_v0 | 0.0000 |
| 1028 | mirror | scarce_supply  (4) | 8 | 1800 | SEQUENTIAL | 0.5 | True | {"demandPerCustomer":1,"demandElasticityK":2,"contractCancelPenaltyPercent":40,"startingBalance":200000,"auctionMaxStoresPerTeam":3} | 952120845 | ours_v0 | 0.0005 |
| 952 | mirror | many_small_zones  (4) | 12 | 1800 | ZONE_PARALLEL | 0.5 | False | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":40,"startingBalance":50000,"auctionMaxStoresPerTeam":3} | 952121234 | ours_v0 | 0.0008 |
| 880 | mirror | high_overlap  (4) | 20 | 1800 | SEQUENTIAL | 0.1 | False | {"demandPerCustomer":1,"demandElasticityK":2,"contractCancelPenaltyPercent":40,"startingBalance":50000,"auctionMaxStoresPerTeam":3} | 952120045 | ours_v0 | 0.0011 |
| 1019 | mirror | high_overlap  (5) | 20 | 1800 | SEQUENTIAL | 0.5 | True | {"demandPerCustomer":1,"demandElasticityK":2,"contractCancelPenaltyPercent":10,"startingBalance":50000,"auctionMaxStoresPerTeam":3} | 952120730 | ours_v0 | 0.0012 |
| 996 | hostile | abundant_supply  (5) | 20 | 1800 | ZONE_PARALLEL | 0.5 | True | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":10,"startingBalance":50000,"auctionMaxStoresPerTeam":1} | 952121286 | anti_rating | 0.0016 |
| 800 | mirror | one_supplier  (5) | 20 | 1800 | SEQUENTIAL | 0.5 | False | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":40,"startingBalance":50000,"auctionMaxStoresPerTeam":3} | 952120031 | ours_v0 | 0.0017 |
| 758 | mirror | many_small_zones  (4) | 12 | 1800 | SEQUENTIAL | 0.5 | True | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":10,"startingBalance":50000,"auctionMaxStoresPerTeam":1} | 952120048 | ours_v0 | 0.0021 |
| 1485 | mirror | high_overlap  (4) | 20 | 300 | ZONE_PARALLEL | 0.1 | True | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":40,"startingBalance":50000,"auctionMaxStoresPerTeam":3} | 952121222 | ours_v0 | 0.0024 |
| 916 | hostile | high_overlap  (4) | 20 | 1800 | ZONE_PARALLEL | 0.5 | False | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":40,"startingBalance":50000,"auctionMaxStoresPerTeam":1} | 952120217 | rival_best | 0.0024 |
| 196 | mirror | default_like  (4) | 8 | 300 | SEQUENTIAL | 0.5 | False | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":40,"startingBalance":50000,"auctionMaxStoresPerTeam":3} | 952121170 | ours_v0 | 0.0047 |
| 472 | hostile | no_overlap  (4) | 20 | 1800 | SEQUENTIAL | 0.5 | False | {"demandPerCustomer":1,"demandElasticityK":2,"contractCancelPenaltyPercent":10,"startingBalance":200000,"auctionMaxStoresPerTeam":1} | 952121067 | anti_second_bait | 0.0050 |
| 308 | mirror | scarce_supply  (4) | 20 | 300 | ZONE_PARALLEL | 0.1 | True | {"demandPerCustomer":1,"demandElasticityK":2,"contractCancelPenaltyPercent":40,"startingBalance":50000,"auctionMaxStoresPerTeam":3} | 952120454 | blind_opus | 0.0052 |
| 1055 | weak | abundant_supply  (5) | 20 | 300 | SEQUENTIAL | 0.1 | True | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":10,"startingBalance":50000,"auctionMaxStoresPerTeam":3} | 952120364 | blind_opus | 0.0130 |
| 1087 | weak | tiny_shelves  (5) | 8 | 300 | SEQUENTIAL | 0.1 | False | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":10,"startingBalance":50000,"auctionMaxStoresPerTeam":1} | 952120078 | reference | 0.0194 |

## Earlier full current holdout

| Slice | Matches | DNQ | Mean / best | P10 / best | Relative worth | Wins |
|---|---:|---:|---:|---:|---:|---:|
| All | 1800 | 1 | 1.3007 | 0.5221 | 5.0775 | 64.2% |
| sunday | 1260 | 0 | 1.4262 | 0.7084 | 5.8968 | 73.7% |
| sunday blind | 252 | 0 | 1.6606 | 1.0290 | 6.7063 | 91.7% |
| sunday hostile | 252 | 0 | 0.7673 | 0.4745 | 2.3710 | 15.1% |
| sunday mirror | 252 | 0 | 1.2329 | 0.8684 | 3.4931 | 73.8% |
| sunday mixed | 252 | 0 | 1.7210 | 1.0685 | 8.1343 | 92.9% |
| sunday weak | 252 | 0 | 1.7493 | 1.1455 | 8.7794 | 94.8% |
| robustness | 540 | 1 | 1.0080 | 0.1152 | 3.1658 | 42.0% |
| robustness blind | 108 | 0 | 1.2148 | 0.2134 | 3.8593 | 56.5% |
| robustness hostile | 108 | 0 | 0.6171 | 0.1064 | 1.8694 | 12.0% |
| robustness mirror | 108 | 1 | 0.7497 | 0.0043 | 1.6905 | 29.6% |
| robustness mixed | 108 | 0 | 1.2406 | 0.2425 | 4.2032 | 57.4% |
| robustness weak | 108 | 0 | 1.2177 | 0.1710 | 4.2065 | 54.6% |
| field blind | 360 | 0 | 1.5269 | 0.7145 | 5.8522 | 81.1% |
| field hostile | 360 | 0 | 0.7222 | 0.3836 | 2.2205 | 14.2% |
| field mirror | 360 | 1 | 1.0879 | 0.5356 | 2.9523 | 60.6% |
| field mixed | 360 | 0 | 1.5769 | 0.7635 | 6.9550 | 82.2% |
| field weak | 360 | 0 | 1.5898 | 0.7407 | 7.4076 | 82.8% |
| ticks 50 | 180 | 1 | 0.6353 | 0.0854 | 1.1269 | 16.1% |
| ticks 300 | 180 | 0 | 1.1983 | 0.3637 | 3.4040 | 55.0% |
| ticks 400 | 300 | 0 | 1.4208 | 0.6864 | 5.4903 | 73.0% |
| ticks 500 | 660 | 0 | 1.4265 | 0.7184 | 5.9060 | 73.6% |
| ticks 600 | 300 | 0 | 1.4309 | 0.7180 | 6.2832 | 74.3% |
| ticks 1800 | 180 | 0 | 1.1904 | 0.0847 | 4.9663 | 55.0% |
| teams 8 | 148 | 1 | 1.1129 | 0.0638 | 2.5914 | 51.4% |
| teams 12 | 141 | 0 | 1.1634 | 0.2392 | 3.3621 | 52.5% |
| teams 20 | 1511 | 0 | 1.3320 | 0.5753 | 5.4811 | 66.5% |
| mode SEQUENTIAL | 1530 | 0 | 1.3463 | 0.5879 | 5.3966 | 67.7% |
| mode ZONE_PARALLEL | 270 | 1 | 1.0426 | 0.1913 | 3.2694 | 44.1% |
| family abundant_supply | 154 | 0 | 1.2561 | 0.5389 | 5.0434 | 59.7% |
| family cheap_vs_expensive_suppliers | 150 | 0 | 1.4752 | 0.5608 | 5.9450 | 76.0% |
| family default_like | 147 | 0 | 1.3410 | 0.5468 | 5.3553 | 66.0% |
| family few_big_zones | 153 | 0 | 1.3478 | 0.5427 | 5.1336 | 63.4% |
| family few_outposts | 151 | 1 | 1.2431 | 0.4000 | 4.8686 | 58.9% |
| family high_overlap | 149 | 0 | 1.2531 | 0.6197 | 4.5769 | 65.1% |
| family huge_shelves | 151 | 0 | 1.3402 | 0.5472 | 5.2636 | 69.5% |
| family many_small_zones | 152 | 0 | 1.2383 | 0.4627 | 4.5613 | 61.2% |
| family no_overlap | 147 | 0 | 1.2411 | 0.4218 | 5.0482 | 56.5% |
| family one_supplier | 150 | 0 | 1.2224 | 0.4528 | 4.9705 | 59.3% |
| family scarce_supply | 148 | 0 | 1.3798 | 0.5118 | 5.8920 | 70.3% |
| family tiny_shelves | 148 | 0 | 1.2719 | 0.7545 | 4.2804 | 64.2% |
| announced False | 900 | 1 | 1.4631 | 0.4884 | 7.5644 | 69.8% |
| announced True | 900 | 0 | 1.1384 | 0.5412 | 2.5906 | 58.6% |

| Worst cell | Field | Map (seed) | Teams | Ticks | Mode | Fraction | Announced | Settings | Game seed | Rival | Ratio |
|---:|---|---|---:|---:|---|---:|---|---|---:|---|---:|
| 1048 | mirror | few_outposts  (5) | 8 | 50 | SEQUENTIAL | 0.5 | False | {"demandPerCustomer":1,"demandElasticityK":4,"contractCancelPenaltyPercent":40,"startingBalance":200000,"auctionMaxStoresPerTeam":3} | 952121293 | ours_v0 | 0.0000 |
| 1741 | mirror | few_outposts  (5) | 12 | 1800 | SEQUENTIAL | 0.1 | True | {} | 952120542 | ours_v0 | 0.0000 |
| 1028 | mirror | scarce_supply  (4) | 8 | 1800 | SEQUENTIAL | 0.5 | True | {"demandPerCustomer":1,"demandElasticityK":2,"contractCancelPenaltyPercent":40,"startingBalance":200000,"auctionMaxStoresPerTeam":3} | 952120845 | ours_v0 | 0.0005 |
| 952 | mirror | many_small_zones  (4) | 12 | 1800 | ZONE_PARALLEL | 0.5 | False | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":40,"startingBalance":50000,"auctionMaxStoresPerTeam":3} | 952121234 | ours_v0 | 0.0008 |
| 880 | mirror | high_overlap  (4) | 20 | 1800 | SEQUENTIAL | 0.1 | False | {"demandPerCustomer":1,"demandElasticityK":2,"contractCancelPenaltyPercent":40,"startingBalance":50000,"auctionMaxStoresPerTeam":3} | 952120045 | ours_v0 | 0.0011 |
| 1019 | mirror | high_overlap  (5) | 20 | 1800 | SEQUENTIAL | 0.5 | True | {"demandPerCustomer":1,"demandElasticityK":2,"contractCancelPenaltyPercent":10,"startingBalance":50000,"auctionMaxStoresPerTeam":3} | 952120730 | ours_v0 | 0.0012 |
| 1680 | mirror | abundant_supply  (5) | 12 | 1800 | SEQUENTIAL | 0.5 | False | {"demandPerCustomer":1,"demandElasticityK":2,"contractCancelPenaltyPercent":10,"startingBalance":50000,"auctionMaxStoresPerTeam":3} | 952120531 | ours_v0 | 0.0014 |
| 996 | hostile | abundant_supply  (5) | 20 | 1800 | ZONE_PARALLEL | 0.5 | True | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":10,"startingBalance":50000,"auctionMaxStoresPerTeam":1} | 952121286 | anti_rating | 0.0016 |
| 800 | mirror | one_supplier  (5) | 20 | 1800 | SEQUENTIAL | 0.5 | False | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":40,"startingBalance":50000,"auctionMaxStoresPerTeam":3} | 952120031 | ours_v0 | 0.0017 |
| 758 | mirror | many_small_zones  (4) | 12 | 1800 | SEQUENTIAL | 0.5 | True | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":10,"startingBalance":50000,"auctionMaxStoresPerTeam":1} | 952120048 | ours_v0 | 0.0021 |
| 1485 | mirror | high_overlap  (4) | 20 | 300 | ZONE_PARALLEL | 0.1 | True | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":40,"startingBalance":50000,"auctionMaxStoresPerTeam":3} | 952121222 | ours_v0 | 0.0024 |
| 916 | hostile | high_overlap  (4) | 20 | 1800 | ZONE_PARALLEL | 0.5 | False | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":40,"startingBalance":50000,"auctionMaxStoresPerTeam":1} | 952120217 | rival_best | 0.0024 |
| 1682 | mirror | one_supplier  (4) | 12 | 1800 | SEQUENTIAL | 0.1 | True | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":10,"startingBalance":50000,"auctionMaxStoresPerTeam":1} | 952120212 | ours_v0 | 0.0033 |
| 196 | mirror | default_like  (4) | 8 | 300 | SEQUENTIAL | 0.5 | False | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":40,"startingBalance":50000,"auctionMaxStoresPerTeam":3} | 952121170 | ours_v0 | 0.0047 |
| 472 | hostile | no_overlap  (4) | 20 | 1800 | SEQUENTIAL | 0.5 | False | {"demandPerCustomer":1,"demandElasticityK":2,"contractCancelPenaltyPercent":10,"startingBalance":200000,"auctionMaxStoresPerTeam":1} | 952121067 | anti_second_bait | 0.0050 |
