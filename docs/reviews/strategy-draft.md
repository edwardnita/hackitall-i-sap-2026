# Strategy for the live bot (approved by the owner, 5 Dec)

Built from: the strategy base (`strategy-base.md`, 4 Dec), the field study against 16 blind rival bots (`field-tables-v2.md`, 9,241 matches), Atlas 1 (`atlas-report.md`, 86,767 matches) and the rival diagnosis (`rival-diagnosis.md`). Rematch of the leaders: done (`field-tables-v3.md`). Pickier first outpost: tested and rejected (`field-tables-v4.md`). Still running: the three-round copy test (about 11:00) and the teammate bot challenge (until 23:30). Approved 5 Dec, morning: the live bot is built on Proven 2 with the strategy as a pluggable part.

Sunday is scored on the **sum of net worth over three rounds**, so money earned counts, not only the place in each round.

## The rules

### Before the auction (lobby)
1. Read the whole map from `/game/state`: zones, people, `storeIds`, suppliers, auction settings. Nothing about a map is written into the code (owner's rule 1).
2. Give every outpost one number: the profit it should make over the round (customers it shares ÷ outposts sharing them × units a tick × margin, capped by its shelf and by the supply it can reach). The simple version, people reached ÷ outposts sharing them, predicts earnings just as well (field study, ρ 0.51 either way).

### Auction
3. **Always end with two outposts.** One instead of two costs 41% of net worth (sure).
4. **First outpost: bid only on the best quarter of what is still for sale**; the bar is worked out again after every sale. Pickier (best tenth) was tested on Proven 2 over 1,397 paired matches and rejected: −0.44 places, top 7 on the hardest tables 56.5% against 65.7% (`field-tables-v4.md`).
5. **Second outpost: only the best tenth**, and a zone we already serve counts for less (sure in direct tests).
6. **Never be left with nothing:** when the lots left fall to 1.25 × the teams still without an outpost, drop the bar and take the best one we can afford.
7. **Bid late:** a token opening bid if nobody has bid, otherwise one decisive bid just before the lot's own deadline (`endsAtEpochMs` minus the measured network delay). Bidding early costs 12% (sure).
8. **Bid less for a contested outpost when an equal one is still to come** (part of the three proven changes, sure in direct tests).
9. **No spending cap below 60,000** on the first outpost; budget split between the two outposts by what each would earn. Copying the cheap caps of rival bots loses 7–20% (measured).

### Trading
10. **Start trading at tick 0**: the first contract short, sent the moment trading opens.
11. **Long supplier contracts** after that, the stock bought in 2–4 parts, never one. Short contracts cost 7% (sure).
12. **Price:** halfway between our unit cost and the most customers will pay, about 11–12% lower while a better rating still wins customers. Keeping the rating up is our main edge over the strongest rivals: dropping it to copy their pricing costs 10.5% (measured).
13. **End of round:** keep ordering until the last few ticks; shorten contracts to the ticks left; stop buying when the rest of the round cannot repay an order. Never tune to a guessed round length (owner's rule 2).

### Between rounds (owner's rule 3; organisers, 5 Dec: little time between rounds, no code changes intended)
14. **Same strategy in all three rounds.** No copying the winner, no switching: in the three-round test copying the winner after a loss cost about 26 points of first-place chance and copying visible bids about 16 (`copy-rounds.md`); keeping the strategy was best or level with the best in every rival field, also when most rivals copy the winner.
15. **Automatic round memory, measurements only:** network delay, tick interval, round length and the prices outposts sold for, so the first auction of rounds 2 and 3 is better calibrated. *Safety net, off until tested:* after a round with fewer than two outposts, bid harder for the second outpost next round.

## Decisions for you

1. **Which settings are the base.** Owner, 5 Dec: **Proven 2**, kept after the rematch (`field-tables-v3.md`), because the target is first place: Proven 2 won first in 25.5% of matches against v2's 20.9%, while v2 was steadier (top 7 80.8% against 77.3%; net worth level, −2.0% ± 3.5). Both play the rules above; they differ in a few numbers.
   - **Proven 2** (my recommendation): about 4% more net worth than v2 on the same 1,320 matches, first place 39% against 31%, and in a fresh head-to-head with the two strongest rival bots it averaged place 3.48 against v2's 4.24. Because Sunday adds up money, this counts most.
   - **v2**: the steadiest: top 7 in 89% against 87%, and a few points better on the hardest tables (inside the noise). The rematch at 12:30 settles whether that gap is real.
2. **The Atlas 1 pick (`ours_atlas`) is not the base.** It earns more against ordinary tables but lost ground with copies of itself at the table and won none of 12 rounds against teams that tune their bots; it once priced so high it sold nothing. Its tick-0 opening and refinancing ideas get tested this afternoon in the challenge field.
3. **First outpost pickier (rule 4 candidate): rejected.** Better only on easy tables; worse where it matters.

## After approval

Write the live bot from these rules (map read at run time, timing measured, safe restarts, logging every frame), play it against the kit's local server, then Windows `run.bat`, latency check and pitch material.
