# Private rehearsal cups, 6 Dec

Updated 06 Dec 10:09 EET by `python3 -I tools/rehearsal_report.py report`.

| Cup | Team Alpha (Mac, live) | Team Delta (Wi-Fi, live) | Team Eta (Wi-Fi) | Team Theta (Wi-Fi) | Seats |
|---|---|---|---|---|---:|
| private-1 round 1 | 6. 671,319 (2 lots) | 14. 100,000 (0 lots) | 14. 100,000 (0 lots) | 14. 100,000 (0 lots) | 20 |
| private-real-1 round 1 | 6. 928,961 (0 lots) | not seated | not seated | not seated | 13 |
| strong-real-a round 1 | 15. 520,159 (0 lots) | 12. 574,872 (1 lots) | 2. 1,000,871 (0 lots) | 3. 969,136 (0 lots) | 20 |
| strong-real-b round 1 | 9. 1,595,150 (1 lots) | 16. 1,134,412 (0 lots) | 17. 1,120,880 (1 lots) | 10. 1,549,434 (1 lots) | 20 |

Seats: Team Alpha = live bot on the home MacBook (internet, Funnel); Team Delta = the same live policy on a venue laptop (Wi-Fi); Team Eta = steroizi and Team Theta = grace_split on venue laptops; every other seat is a house bot on the server itself (zero latency). Cups: 1 round, 300 ticks of 1000 ms, 5 s lots. The Mac's own client trace is not in this repo, so its auction timing below is server-side only.

## private-1 round 1 (game 30, 09:28:24–09:35:35, FINISHED)

| # | Seat | Bot | Runs on | Net worth | Balance | Outposts |
|---|---|---|---|---:|---:|---:|
| 1 | House 18 | team_petru3 | server (house bot) | 890,541 | 813,447 | 2 |
| 2 | House 17 | team_laur_gamble | server (house bot) | 759,251 | 738,563 | 2 |
| 3 | House 19 | team_vlad3 | server (house bot) | 741,456 | 690,962 | 2 |
| 4 | House 15 | team_vlad2 | server (house bot) | 723,485 | 672,370 | 2 |
| 5 | Team Zeta | team_petru | server (house bot) | 680,202 | 625,134 | 2 |
| 6 | Team Alpha | live (renew-rating) | MacBook, home internet | 671,319 | 635,228 | 2 |
| 7 | House 14 | team_petru4 | server (house bot) | 656,544 | 616,550 | 1 |
| 8 | House 20 | team_vlad6 | server (house bot) | 618,307 | 574,095 | 2 |
| 9 | House 16 | petru5_safe | server (house bot) | 547,231 | 504,223 | 2 |
| 10 | House 09 | steroizi_second | server (house bot) | 530,716 | 522,174 | 2 |
| 11 | Team Epsilon | p5_grace_timing | server (house bot) | 352,775 | 346,634 | 2 |
| 12 | Team Gamma | p5_grace_split | server (house bot) | 269,708 | 268,018 | 1 |
| 13 | Team Beta | live_server | server (house bot) | 239,131 | 236,121 | 2 |
| 14 | Team Delta | live (renew-rating) | laptop, venue Wi-Fi | 100,000 | 100,000 | 0 |
| 14 | Team Eta | steroizi | laptop, venue Wi-Fi | 100,000 | 100,000 | 0 |
| 14 | Team Theta | grace_split | laptop, venue Wi-Fi | 100,000 | 100,000 | 0 |
| 14 | House 10 | rival_p_diana | server (house bot) | 100,000 | 100,000 | 0 |
| 14 | House 11 | rival_h_gamma | server (house bot) | 100,000 | 100,000 | 0 |
| 14 | House 12 | rival_h_erikobot | server (house bot) | 100,000 | 100,000 | 0 |
| 14 | House 13 | team_vlad7 | server (house bot) | 100,000 | 100,000 | 0 |

### Server-side auction (spectator stream on the server)

24 lots. Lead = ms before the lot end at which the team's new high bid showed in the server's 250 ms broadcast (a bid that is outbid inside one poll never shows).

| Seat | Runs on | Lots won | Paid p50 | New leads seen | Lead p50 / min | Lost lots: own last bid vs price |
|---|---|---:|---:|---:|---|---|
| Team Alpha | MacBook, home internet | 2 | 29,400 | 7 | 496 / 251 | 19,054→34,634; 54,148→59,750; 11,822→42,720; 17,613→42,880 |
| Team Delta | laptop, venue Wi-Fi | 0 | – | 0 | – / – | – |
| Team Eta | laptop, venue Wi-Fi | 0 | – | 0 | – / – | – |
| Team Theta | laptop, venue Wi-Fi | 0 | – | 0 | – / – | – |
| Team Beta | server (house bot) | 2 | 29,454 | 4 | 1,002 / 1 | – |
| House 19 | server (house bot) | 2 | 42,720 | 2 | 0 / 0 | – |
| Team Gamma | server (house bot) | 1 | 93,879 | 7 | 3,272 / 1,268 | 8→53,790; 8→59,750; 8→88,300; 8→58,184 … |
| Team Zeta | server (house bot) | 1 | 59,750 | 2 | 2 / 2 | – |
| House 17 | server (house bot) | 1 | 5,472 | 1 | 509 / 509 | – |
| House 18 | server (house bot) | 1 | 5,200 | 1 | 3 / 3 | – |
| House 15 | server (house bot) | 1 | 53,790 | 1 | 2 / 2 | – |
| House 09 | server (house bot) | 1 | 34,634 | 4 | 2,002 / 251 | 47,114→53,790 |
| Team Epsilon | server (house bot) | 1 | 26,033 | 5 | 1,500 / 750 | 20,813→29,454 |
| House 14 | server (house bot) | 1 | 88,300 | 1 | 43 / 43 | – |
| House 11 | server (house bot) | 0 | – | 0 | – / – | – |
| House 16 | server (house bot) | 0 | – | 3 | 504 / 499 | 37,842→53,790; 4,116→29,400; 44,927→58,184 |
| House 13 | server (house bot) | 0 | – | 0 | – / – | – |
| House 20 | server (house bot) | 0 | – | 6 | 4,748 / 1,765 | 32,800→36,080; 23,280→26,033 |
| House 12 | server (house bot) | 0 | – | 0 | – / – | – |
| House 10 | server (house bot) | 0 | – | 0 | – / – | – |

### Laptop client traces (trial/* branches)

No laptop trace covers this cup yet (branches: none).

## private-real-1 round 1 (game 31, 09:35:38–09:46:14, FINISHED)

| # | Seat | Bot | Runs on | Net worth | Balance | Outposts |
|---|---|---|---|---:|---:|---:|
| 1 | House 20 | team_vlad6 | server (house bot) | 1,320,905 | 1,319,861 | 2 |
| 2 | House 16 | petru5_safe | server (house bot) | 1,299,899 | 1,211,249 | 2 |
| 3 | Team Gamma | p5_grace_split | server (house bot) | 1,100,883 | 1,055,023 | 2 |
| 4 | House 18 | team_petru3 | server (house bot) | 1,020,241 | 985,105 | 2 |
| 5 | House 15 | team_vlad2 | server (house bot) | 1,008,640 | 1,005,760 | 2 |
| 6 | Team Alpha | live (renew-rating) | MacBook, home internet | 928,961 | 865,931 | 1 |
| 7 | Team Zeta | team_petru | server (house bot) | 924,981 | 898,722 | 2 |
| 8 | House 19 | team_vlad3 | server (house bot) | 846,449 | 843,191 | 2 |
| 9 | House 09 | steroizi_second | server (house bot) | 731,101 | 659,892 | 2 |
| 10 | House 14 | team_petru4 | server (house bot) | 716,320 | 708,534 | 1 |
| 11 | Team Beta | live_server | server (house bot) | 709,582 | 667,524 | 2 |
| 12 | Team Epsilon | p5_grace_timing | server (house bot) | 682,366 | 615,409 | 2 |
| 13 | House 17 | team_laur_gamble | server (house bot) | 664,637 | 664,457 | 2 |

Not seated (not connected when the cup started): Team Delta, Team Eta, Team Theta.

### Server-side auction (spectator stream on the server)

21 lots. Lead = ms before the lot end at which the team's new high bid showed in the server's 250 ms broadcast (a bid that is outbid inside one poll never shows).

| Seat | Runs on | Lots won | Paid p50 | New leads seen | Lead p50 / min | Lost lots: own last bid vs price |
|---|---|---:|---:|---:|---|---|
| Team Alpha | MacBook, home internet | 0 | – | 0 | – / – | – |
| House 16 | server (house bot) | 2 | 3,971 | 2 | 498 / 498 | – |
| House 18 | server (house bot) | 2 | 19,800 | 2 | 2 / 2 | – |
| Team Epsilon | server (house bot) | 1 | 28,440 | 2 | 362 / 362 | – |
| Team Zeta | server (house bot) | 1 | 59,080 | 1 | 1 / 1 | – |
| House 19 | server (house bot) | 1 | 24,856 | 2 | -2 / -2 | – |
| House 20 | server (house bot) | 1 | 82,000 | 2 | -133 / -133 | – |
| House 09 | server (house bot) | 1 | 53,739 | 10 | 1,370 / 251 | 16,224→94,326; 16,224→72,400; 16,224→59,080 |
| Team Gamma | server (house bot) | 0 | – | 12 | 3,862 / 502 | 58,176→72,400; 51,579→59,080 |
| House 17 | server (house bot) | 0 | – | 1 | 502 / 502 | 50,110→53,739 |
| Team Beta | server (house bot) | 0 | – | 3 | 1,502 / 753 | – |
| House 15 | server (house bot) | 0 | – | 0 | – / – | – |
| House 14 | server (house bot) | 0 | – | 0 | – / – | – |

### Laptop client traces (trial/* branches)

No laptop trace covers this cup yet (branches: none).

## strong-real-a round 1 (game 32, 09:46:19–09:56:53, FINISHED)

| # | Seat | Bot | Runs on | Net worth | Balance | Outposts |
|---|---|---|---|---:|---:|---:|
| 1 | Team Gamma | p5_grace_split | server (house bot) | 1,083,177 | 1,026,734 | 2 |
| 2 | Team Eta | steroizi | laptop, venue Wi-Fi | 1,000,871 | 956,655 | 2 |
| 3 | Team Theta | grace_split | laptop, venue Wi-Fi | 969,136 | 922,206 | 2 |
| 4 | House 15 | team_vlad2 | server (house bot) | 885,761 | 885,113 | 2 |
| 5 | House 20 | team_vlad6 | server (house bot) | 882,705 | 880,779 | 2 |
| 6 | House 09 | steroizi_second | server (house bot) | 852,325 | 802,210 | 1 |
| 7 | House 19 | team_vlad3 | server (house bot) | 818,012 | 816,374 | 2 |
| 8 | House 14 | team_petru4 | server (house bot) | 803,017 | 778,331 | 1 |
| 9 | House 13 | team_vlad7 | server (house bot) | 771,733 | 771,733 | 1 |
| 10 | House 18 | team_petru3 | server (house bot) | 707,111 | 663,233 | 2 |
| 11 | House 12 | rival_h_erikobot | server (house bot) | 647,374 | 646,708 | 1 |
| 12 | Team Delta | live (renew-rating) | laptop, venue Wi-Fi | 574,872 | 546,615 | 1 |
| 13 | Team Beta | live_server | server (house bot) | 559,795 | 521,273 | 1 |
| 14 | House 16 | petru5_safe | server (house bot) | 541,021 | 501,547 | 1 |
| 15 | Team Alpha | live (renew-rating) | MacBook, home internet | 520,159 | 482,298 | 1 |
| 16 | House 11 | rival_h_gamma | server (house bot) | 495,604 | 495,280 | 1 |
| 17 | House 17 | team_laur_gamble | server (house bot) | 470,312 | 470,294 | 1 |
| 18 | Team Epsilon | p5_grace_timing | server (house bot) | 100,000 | 100,000 | 0 |
| 18 | Team Zeta | team_petru | server (house bot) | 100,000 | 100,000 | 0 |
| 18 | House 10 | rival_p_diana | server (house bot) | 100,000 | 100,000 | 0 |

### Server-side auction (spectator stream on the server)

22 lots. Lead = ms before the lot end at which the team's new high bid showed in the server's 250 ms broadcast (a bid that is outbid inside one poll never shows).

| Seat | Runs on | Lots won | Paid p50 | New leads seen | Lead p50 / min | Lost lots: own last bid vs price |
|---|---|---:|---:|---:|---|---|
| Team Alpha | MacBook, home internet | 0 | – | 3 | 502 / 501 | 4,679→28,848 |
| Team Delta | laptop, venue Wi-Fi | 1 | 28,848 | 1 | 252 / 252 | – |
| Team Eta | laptop, venue Wi-Fi | 0 | – | 5 | 749 / 245 | 65,210→72,442; 9,584→35,750; 58,739→64,800 |
| Team Theta | laptop, venue Wi-Fi | 0 | – | 3 | 1,003 / 503 | 9,585→35,750; 58,736→64,800 |
| House 15 | server (house bot) | 2 | 34,283 | 2 | 1 / 1 | – |
| Team Gamma | server (house bot) | 1 | 5,778 | 7 | 504 / -182 | 69,900→74,759; 65,209→72,442; 58,738→64,800 |
| House 11 | server (house bot) | 1 | 35,750 | 1 | 3 / 3 | – |
| House 17 | server (house bot) | 1 | 74,759 | 2 | -5 / -5 | – |
| House 13 | server (house bot) | 1 | 72,442 | 1 | 2 / 2 | – |
| House 18 | server (house bot) | 1 | 64,800 | 1 | 0 / 0 | – |
| House 20 | server (house bot) | 1 | 32,800 | 2 | 3,592 / 3,592 | – |
| Team Zeta | server (house bot) | 0 | – | 0 | – / – | – |
| House 16 | server (house bot) | 0 | – | 0 | – / – | – |
| House 09 | server (house bot) | 0 | – | 2 | 257 / 257 | 901→34,283; 901→45,499 |
| House 12 | server (house bot) | 0 | – | 0 | – / – | – |
| Team Epsilon | server (house bot) | 0 | – | 1 | 252 / 252 | 20,533→35,750 |
| Team Beta | server (house bot) | 0 | – | 2 | 253 / 253 | – |
| House 19 | server (house bot) | 0 | – | 0 | – / – | – |
| House 10 | server (house bot) | 0 | – | 2 | 250 / 250 | 13,129→34,283; 9,583→35,750 |
| House 14 | server (house bot) | 0 | – | 0 | – / – | – |

### Laptop client traces (trial/* branches)

No laptop trace covers this cup yet (branches: none).

## strong-real-b round 1 (game 33, 09:56:55–10:09:13, FINISHED)

| # | Seat | Bot | Runs on | Net worth | Balance | Outposts |
|---|---|---|---|---:|---:|---:|
| 1 | House 09 | steroizi_second | server (house bot) | 2,232,432 | 2,134,670 | 2 |
| 2 | Team Epsilon | p5_grace_timing | server (house bot) | 2,132,382 | 2,025,691 | 2 |
| 3 | Team Gamma | p5_grace_split | server (house bot) | 2,114,343 | 2,030,534 | 2 |
| 4 | Team Beta | live_server | server (house bot) | 2,014,250 | 1,925,252 | 2 |
| 5 | House 18 | team_petru3 | server (house bot) | 1,952,885 | 1,884,210 | 2 |
| 6 | House 10 | rival_p_diana | server (house bot) | 1,952,532 | 1,947,516 | 2 |
| 7 | House 13 | team_vlad7 | server (house bot) | 1,763,445 | 1,761,659 | 2 |
| 8 | House 12 | rival_h_erikobot | server (house bot) | 1,730,454 | 1,728,858 | 2 |
| 9 | Team Alpha | live (renew-rating) | MacBook, home internet | 1,595,150 | 1,424,942 | 2 |
| 10 | Team Theta | grace_split | laptop, venue Wi-Fi | 1,549,434 | 1,495,225 | 2 |
| 11 | House 14 | team_petru4 | server (house bot) | 1,450,676 | 1,403,230 | 2 |
| 12 | House 15 | team_vlad2 | server (house bot) | 1,365,592 | 1,361,754 | 2 |
| 13 | House 19 | team_vlad3 | server (house bot) | 1,340,396 | 1,338,461 | 2 |
| 14 | House 20 | team_vlad6 | server (house bot) | 1,267,317 | 1,255,296 | 2 |
| 15 | Team Zeta | team_petru | server (house bot) | 1,215,018 | 1,163,860 | 2 |
| 16 | Team Delta | live (renew-rating) | laptop, venue Wi-Fi | 1,134,412 | 1,101,953 | 1 |
| 17 | Team Eta | steroizi | laptop, venue Wi-Fi | 1,120,880 | 1,046,065 | 2 |
| 18 | House 17 | team_laur_gamble | server (house bot) | 947,212 | 946,775 | 2 |
| 19 | House 11 | rival_h_gamma | server (house bot) | 921,443 | 920,721 | 1 |
| 20 | House 16 | petru5_safe | server (house bot) | 837,102 | 766,629 | 1 |

### Server-side auction (spectator stream on the server)

37 lots. Lead = ms before the lot end at which the team's new high bid showed in the server's 250 ms broadcast (a bid that is outbid inside one poll never shows).

| Seat | Runs on | Lots won | Paid p50 | New leads seen | Lead p50 / min | Lost lots: own last bid vs price |
|---|---|---:|---:|---:|---|---|
| Team Alpha | MacBook, home internet | 1 | 95,504 | 3 | 498 / 251 | 14,893→32,858; 901→902 |
| Team Delta | laptop, venue Wi-Fi | 0 | – | 5 | 763 / 4 | 81,200→96,585; 75,990→95,504; 75,011→89,619; 57,707→57,727 |
| Team Eta | laptop, venue Wi-Fi | 1 | 10,419 | 9 | 499 / -81 | 83,987→90,818; 81,201→96,585; 8,428→8,429; 75,991→95,504 |
| Team Theta | laptop, venue Wi-Fi | 1 | 8,429 | 7 | 752 / 4 | 67,443→81,830; 26,497→36,985 |
| House 15 | server (house bot) | 2 | 32,858 | 2 | -236 / -236 | – |
| Team Beta | server (house bot) | 2 | 902 | 3 | 4 / 2 | 90,817→90,818 |
| Team Gamma | server (house bot) | 1 | 90,818 | 4 | 752 / 2 | – |
| House 16 | server (house bot) | 1 | 10,382 | 1 | 252 / 252 | – |
| House 17 | server (house bot) | 1 | 36,985 | 5 | 996 / 501 | 67,442→81,830; 40,933→44,216 |
| House 20 | server (house bot) | 1 | 81,830 | 7 | 3,278 / 0 | 3,668→44,216; 3,668→36,985; 3,668→32,858 |
| House 09 | server (house bot) | 1 | 89,619 | 2 | 4 / 4 | 9,244→9,245 |
| House 12 | server (house bot) | 1 | 44,216 | 1 | 4 / 4 | – |
| Team Epsilon | server (house bot) | 1 | 9,245 | 1 | 4 / 4 | – |
| House 14 | server (house bot) | 1 | 57,727 | 1 | 5 / 5 | – |
| Team Zeta | server (house bot) | 0 | – | 0 | – / – | – |
| House 11 | server (house bot) | 0 | – | 0 | – / – | – |
| House 18 | server (house bot) | 0 | – | 0 | – / – | – |
| House 13 | server (house bot) | 0 | – | 0 | – / – | – |
| House 19 | server (house bot) | 0 | – | 0 | – / – | – |
| House 10 | server (house bot) | 0 | – | 0 | – / – | – |

### Laptop client traces (trial/* branches)

No laptop trace covers this cup yet (branches: none).
