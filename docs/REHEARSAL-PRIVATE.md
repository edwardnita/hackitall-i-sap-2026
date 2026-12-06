# Private rehearsal cups, 6 Dec

Updated 06 Dec 09:48 EET by `python3 -I tools/rehearsal_report.py report`.

| Cup | Team Alpha (Mac, live) | Team Delta (Wi-Fi, live) | Team Eta (Wi-Fi) | Team Theta (Wi-Fi) | Seats |
|---|---|---|---|---|---:|
| private-1 round 1 | 6. 671,319 (2 lots) | 14. 100,000 (0 lots) | 14. 100,000 (0 lots) | 14. 100,000 (0 lots) | 20 |
| private-real-1 round 1 | 6. 928,961 (0 lots) | not seated | not seated | not seated | 13 |
| strong-real-a round 1 | not seated | not seated | not seated | not seated | 0 |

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
| Team Epsilon | server (house bot) | 1 | 26,033 | 5 | 1,500 / 750 | 20,813→29,454 |
| House 14 | server (house bot) | 1 | 88,300 | 1 | 43 / 43 | – |
| House 18 | server (house bot) | 1 | 5,200 | 1 | 3 / 3 | – |
| House 17 | server (house bot) | 1 | 5,472 | 1 | 509 / 509 | – |
| House 09 | server (house bot) | 1 | 34,634 | 4 | 2,002 / 251 | 47,114→53,790 |
| House 15 | server (house bot) | 1 | 53,790 | 1 | 2 / 2 | – |
| Team Gamma | server (house bot) | 1 | 93,879 | 7 | 3,272 / 1,268 | 8→53,790; 8→59,750; 8→88,300; 8→58,184 … |
| Team Zeta | server (house bot) | 1 | 59,750 | 2 | 2 / 2 | – |
| House 12 | server (house bot) | 0 | – | 0 | – / – | – |
| House 20 | server (house bot) | 0 | – | 6 | 4,748 / 1,765 | 32,800→36,080; 23,280→26,033 |
| House 10 | server (house bot) | 0 | – | 0 | – / – | – |
| House 13 | server (house bot) | 0 | – | 0 | – / – | – |
| House 16 | server (house bot) | 0 | – | 3 | 504 / 499 | 37,842→53,790; 4,116→29,400; 44,927→58,184 |
| House 11 | server (house bot) | 0 | – | 0 | – / – | – |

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
| House 18 | server (house bot) | 2 | 19,800 | 2 | 2 / 2 | – |
| House 16 | server (house bot) | 2 | 3,971 | 2 | 498 / 498 | – |
| House 09 | server (house bot) | 1 | 53,739 | 10 | 1,370 / 251 | 16,224→94,326; 16,224→72,400; 16,224→59,080 |
| Team Epsilon | server (house bot) | 1 | 28,440 | 2 | 362 / 362 | – |
| Team Zeta | server (house bot) | 1 | 59,080 | 1 | 1 / 1 | – |
| House 20 | server (house bot) | 1 | 82,000 | 2 | -133 / -133 | – |
| House 19 | server (house bot) | 1 | 24,856 | 2 | -2 / -2 | – |
| House 15 | server (house bot) | 0 | – | 0 | – / – | – |
| House 14 | server (house bot) | 0 | – | 0 | – / – | – |
| House 17 | server (house bot) | 0 | – | 1 | 502 / 502 | 50,110→53,739 |
| Team Gamma | server (house bot) | 0 | – | 12 | 3,862 / 502 | 58,176→72,400; 51,579→59,080 |
| Team Beta | server (house bot) | 0 | – | 3 | 1,502 / 753 | – |

### Laptop client traces (trial/* branches)

No laptop trace covers this cup yet (branches: none).

## strong-real-a round 1 (game 32, 09:46:19–?, PLAYING)

| # | Seat | Bot | Runs on | Net worth | Balance | Outposts |
|---|---|---|---|---:|---:|---:|

Not seated (not connected when the cup started): Team Alpha, Team Delta, Team Eta, Team Theta.

### Server-side auction (spectator stream on the server)

22 lots. Lead = ms before the lot end at which the team's new high bid showed in the server's 250 ms broadcast (a bid that is outbid inside one poll never shows).

| Seat | Runs on | Lots won | Paid p50 | New leads seen | Lead p50 / min | Lost lots: own last bid vs price |
|---|---|---:|---:|---:|---|---|

### Laptop client traces (trial/* branches)

No laptop trace covers this cup yet (branches: none).
