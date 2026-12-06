# Pitch brief

Draft of 6 Dec 00:50. Numbers marked (open) are still being measured tonight; the coordinator updates this page before morning.

## The one sentence

We did not guess a strategy. We built a copy of the game, played it more than 300,000 times on our own laptops, and let the results pick the bot.

## The story, in three minutes

1. **The game punishes guessing.** Forty outposts, twenty teams, one auction per outpost, and the purchase price never comes back. A bot that looks clever in one match can be unlucky in the next. One match proves nothing.
2. **So we built a laboratory.** A simulator that follows the organisers' engine tick by tick, and a study that every team laptop can join with one command. Each laptop plays the same games with two bots swapped in the same seat, so luck cancels out and only the difference between the bots is left.
3. **Rules before results.** A new bot replaces the live one only if it reaches the top 3 more often, with a 95% range above zero, against the strongest rivals and against copies of itself, and never ends more rounds with no outpost. We wrote that rule before looking at any number.
4. **We studied the rivals, not just ourselves.** From one recorded practice game we rebuilt all twelve rival seats as bots. One of them answers every bid with 1.5 × the high bid − 25: our copy predicts 12 of its 13 bids exactly. Our live bot now trains against those copies.
5. **We measured speed instead of arguing about it.** Our bot decides a bid in 0.27 ms. The network takes 173 ms on a normal bid and up to 772 ms on a bad one. Rewriting the bot in C would save 0.3 ms. Sending the last bid at the right moment is worth hundreds of times more, so that is what we tuned.
6. **In the practice games we played a decoy.** The other teams never saw the bot we run today.

## Numbers to quote

| What | Number |
|---|---|
| Simulated matches played | 347,900 by 6 Dec 06:20, on six laptops; four field plans settled overnight (22 to 25) |
| Map shapes tested | 37 families, including the two real 40-outpost maps from the practice day |
| Rival seats rebuilt from a recording | 12, ten of them within 15% of their real score |
| Simulator against the real server | 16,395 recorded sales: 97.2% predicted exactly, 99.9% within one unit |
| Live bot against our previous one | reaches the top 3 in 44.5% of games against 23.8%, a gain of 20.7 points (range 17.2 to 24.3) over 1,024 paired games |
| Time to settle a question | about 25 minutes for 1,000 paired games |
| Bot decision time against network time | 0.27 ms against 173 ms median |
| Best moment for the last bid | a 150 ms lead gains 15.4 top-3 points against the strongest field but loses 5.9 against the game-15 rival replicas, so no single lead wins everywhere; to be re-measured on the real server's round trips (plans 23, 25) |
| Value of each change tested tonight | renew a contract one tick early +3.1 top-3 points (range 1.2 to 5.1); rating price +0.8 and second-outpost bid +0.8 (not decided); opening-stock cap -0.1; supplier tip -7.2 (rejected); 825 paired games each (plan 24). Combined bot: (open: plan 26) |

## What makes it more than a contest bot

- The laboratory is the product: any pricing or bidding rule can be put on trial in half an hour and gets a yes or no with a margin of error.
- No AI runs during the game. The bot is plain rules, chosen by evidence, so it answers in under a millisecond and behaves the same every time.
- It reads everything from the game at run time: the map, the round length, the lot length, the network delay. Nothing is assumed in advance.

## If the jury asks

- **Why not a faster language?** We measured: the bot is 0.2% of the time a bid takes. The network is the rest.
- **How do you know the simulator is right?** We checked it against a recorded game on the organisers' server: 16,395 sales, 97.2% predicted to the exact unit, 99.9% within one unit.
- **What would you do with more time?** Let the bot learn each rival's habits between rounds and adjust its bids to the people actually in the room.
