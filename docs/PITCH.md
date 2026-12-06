# Pitch brief

Raw material for the slides, updated 6 Dec 09:30. Every number below has a source in this repo; counts were taken from the git branches and files on 6 Dec morning, with no new simulation run. People are "a teammate"; seat names from games are kept.

## The one sentence

We did not guess a strategy. We rebuilt the game, played it more than 800,000 times on seven of our own computers, and let a rule written in advance pick the bot.

## 1. Numbers

The strongest ones, for the phone:

- **Over 810,000 full simulated matches** (20 teams, 300–800 ticks each): 287,954 in Atlas 1 (`docs/reviews/atlas-report.md`), 147,943 in Atlas 2 (`docs/reviews/atlas2-tables.md`), 376,939 in the field study (374,379 distinct rows on the `origin/field/*` branches plus 2,560 on the server, `data/field/`). Plus 88,125 auction-only runs.
- **7 computers in the lab:** the server plus 6 teammates' laptops and desktops, each pushing results to its own branch (`git branch -r`: `field/`, `machine/`, `atlas2/`; one laptop was renamed mid-night and shares its result files).
- **31 field plans in 3 days** (plans 2–31 on the helper branches, plan 32 running). Plans 23–31 were settled overnight by the autopilot with no AI and nobody awake (`docs/OVERNIGHT.md`).
- **221 bot policies tried** (`sim/policies/`): 69 replicas of real rival seats, 60 teammate and team bots, 37 attack and edge probes, 55 others. Plus 3,224 genomes in Atlas 2 (`docs/reviews/atlas2-finalists.md`) and 9,672 strategies in Atlas 1 (`docs/reviews/atlas-report.md`).
- **4 changes of live bot, each decided on paired games:** 13,651 pairs (Hybrid Pricing, plan 7), 10,525 (safe base bot, plan 15), 1,929 (Steroizi, plan 20), 1,009 (renew-rating, plan 27). That makes 27,114 paired games behind the four switches (`docs/changes/2026-12-04-strategy_lab.md`, `config/bot.toml`).
- **Live bot against the bot it replaced:** +4.2 top-3 points [+2.2, +6.1] over 1,009 paired games; +5.3 against the strongest bots, +5.1 against copies of itself, +59k net worth per round, 0 empty rounds (`docs/reviews/field-plan-27.md`). Confirmed in plan 29: +2.3 [+0.6, +4.1] over 1,369 more (`docs/reviews/field-plan-29.md`).
- **One step earlier:** Steroizi beat the safe base bot by +20.7 top-3 points, 44.5% against 23.8%, over 1,024 paired games (plan 22, `docs/OVERNIGHT.md`).
- **A teammate's six variants all lost to the live bot** by 8.3 to 20.0 top-3 points overall and by 18.7 to 32.2 on the hardest practice field, every range below zero, over 514 paired games each (plan 31, `docs/reviews/field-plan-31.md`).
- **The simulator matches the real server:** 16,395 recorded sales, 97.2% predicted to the exact unit, 99.9% within one; total demand off by 0.005% (`docs/DEMAND-FIDELITY.md`).
- **Practice games:** we rebuilt 12 rival seats from game 15 (10 within 15% of their real score) and the seats of five more practice games (17 of the 26 seats above 1.5M within 15%). Replayed from the 10th-placed seat, Steroizi made the top 3 in 49 of 50 and won 39 (`docs/RIVALS-PRACTICE.md`). In the real practice games we played a decoy, probes and teammates' bots, never the live bot (`docs/RIVALS-GAME67.md`).
- **Speed is the network's, not ours:** a bid decision takes 0.27 ms; a bid round trip on the venue network takes 173 ms (772 ms worst). A C rewrite would save 0.3 ms (`docs/SPEED-BENCHMARK.md`). In 20-team rehearsal cups on the organisers' server behind our delay proxy (cups 27–29, 6 Dec): no delay 438k (3rd), 20–80 ms per trip 395k (4th), 60–400 ms 82k (18th). Two causes found: the proxy let the live feed drift further behind each tick (fixed to a constant lag, `tools/netem_proxy.py`), and the bid timer counted the round trip twice, so under heavy delay the bot bid too early and overpaid (one-line margin fix under test in plan 32).
- **Bug found and fixed today, before it cost a round:** the practice server's `/game/map` sends no map data, so the live bot would have played blind. Knowing the map is worth about 1.7M per game (4.65M against 2.9M, `docs/STRATEGY.md`). The bot now rebuilds the map from `zones[].storeIds` (commit 4521e1a, 43 tests in `bot/test_live.py` pass; `docs/RIVALS-GAME67.md`).

Also quotable:

- 295 commits from 4 Dec 10:14 to 6 Dec 09:08 (56, 162, 77 per day); 76,572 lines of Python in 379 files (simulator and policies 57,390; tools 8,676). The live runtime is 3,216 lines of standard-library Python.
- About 25 minutes for 1,000 paired games on the two fast MacBooks (`docs/OVERNIGHT.md`).
- 37 map families, including the two real 40-outpost maps from the practice day and six recorded practice maps (`sim/field/trial_maps/`).
- One rival seat answers every bid with round(1.5 × high − 25); our replica predicts 12 of its 13 raises exactly (`docs/RIVALS-GAME15.md`).
- Changes that looked clever and lost: supplier tip −7.2 (plan 24), reading the room's bids −2.3 (plan 29), copying a practice winner's price path −2.2 (plan 30). A 150 ms final-bid lead gained +15.4 against the strongest bots and lost −5.9 against the practice-game replicas (plans 23, 25), so it was not adopted.

## 2. Strategy

The live bot is `sim/policies/team_petru5-steroizi-renew-rating.py` ("renew-rating"): Steroizi plus two changes, each measured on its own first. It reads everything at run time (map, round length, lot length, network delay) and assumes nothing about the map or timing.

**Auction: value, budget, one late bid.**

- It values each outpost by the customers it would add: zone population times the share the outpost would take, given who already owns outposts there and how many unsold ones could still fill the zone. It then turns that into profit per tick through the supplier price curve.
- It asks whether this lot is worth more than waiting. Clearing-price tables measured on practice markets tell it what later lots usually cost, so it compares "buy now at this price" with "the chance a better lot is still affordable later".
- It never bids more than the richest rival with a free slot can pay plus one, and keeps a cash reserve to stock the outpost.
- It bids late (220–480 ms before the close, re-bidding only if outbid) at the full price it is willing to pay: the leader cannot raise, the server publishes the auction state 250 ms before the close, and late snipers come in at −0.06 to −0.47 s. The send time is the measured round trip plus jitter, so it adapts to the network.
- Why: plans 7 to 20 picked this auction over Hybrid Pricing, a pickier first outpost, a bigger fixed bid and others. In practice game 67 the winners bought a large two-zone outpost and sold volume, and 11 of 18 singles went for under 6,400, so overpaying for a single is the classic loss.

**Trading: volume, rating, renewal.**

- It prices below the profit-maximising price while the rating is under 5. The cut is sized so that the extra customers the rating brings pay it back before the round ends (the formula is written out in the file). It never prices under cost + max(3, 15%). This is the "rating" change: worth +0.8 alone (plan 24); in the combined bot it was +2.8 [+1.6, +4.0] (plan 26).
- It cancels each running contract one tick before its end when stock covers that tick, getting 80% of two prepaid ticks back for one delivery, and re-orders. This is the "renew" change: +3.1 [+1.2, +5.1], positive on every field (plan 24). The top four of practice game 67 renewed 89–96% of their contracts the same way.
- Supply: cheapest supplier with free capacity first. A queued order that has not started after two ticks is cancelled and placed elsewhere (a queued order that never starts loses 100%). Long contracts on cheap supply when cash is short. Deliveries matched to forecast demand, never overflowing the shelf.
- Why: practice game 67 and the five practice games say the same thing: volume from a high rating wins (the winner sold 241k units at 28–29 and reached rating 5). Selling at 34–36 kept a teammate's bot at rating 2.9 until tick 200 and cost it the start.

**Safety rule.** One round with no outpost is a DNQ and ranks us below every clean team for the whole day, so a challenger that ends more rounds empty is vetoed, whatever else it gains.

## 3. Architecture

```
                 organisers' engine source (Java)
                              |
                read tick by tick, checked on recordings
                              v
  sim/  engine replica · map maker · 221 policies · network delay model
    |                                   ^
    | field plan (JSON on main)         | result rows (field/<machine> branches)
    v                                   |
  join.sh on 6 laptops/desktops --------+      tools/autopilot.py (timer, no AI)
  same case, two bots swapped in one seat      settles each plan, writes the report,
                                               publishes the next one
                              |
                    rule 4 picks the live bot
                              v
  config/bot.toml -> bot/  (client, feed, view, runner, supervisor)
                              |
  rehearsal: practice arena = organisers' server + house bots + delay proxy
                              |
  contest: ./live.sh primary <- heartbeat, takeover, encrypted settings on GitHub -> ./live.sh standby
```

- **Simulator (`sim/`).** A Python copy of the organisers' engine, written from their Java source and down to Java's rounding and summation order. It is checked against a recorded server game (97.2% of 16,395 sales exact). Around it: a map maker using the kit's generator settings (37 map families), the bot policies, rival mixes (strongest bots, copies of ourselves, replicas of real practice games, hardened variants) and an opt-in network delay model fitted to venue round trips (`sim/latency.py`).
- **Live runtime (`bot/`).** Standard-library Python, no AI. `client.py` handles bounded REST calls and one authenticated event stream, with bids on their own connection. `feed.py` assembles committed tick batches. `view.py` turns live data into the exact view the simulator gives a policy, so the same file plays in both. `runner.py` schedules bids from the lot deadline and runs a write-ahead journal, so a restart neither repeats nor loses an order. `supervisor.py` restarts a crashed bot. Tracing never logs credentials. 43 regression tests run without a server (`bot/test_live.py`).
- **Distributed field lab.** One pasted line (`join.sh` / `join.bat`) turns a teammate's computer into a helper: it installs Python with `uv`, keeps the machine awake and plays the current plan on all cores but one. Every two minutes it pushes rows to its own `field/<machine>` branch. Each case is played twice with only the challenger swapped in the same seat, so luck cancels out. `tools/autopilot.py` runs every 10 minutes. It settles a plan at 1,000 paired games (or 400 with every range decided), writes `docs/reviews/field-plan-N.md` and publishes the next queued question.
- **Rule 4, written before the results.** A challenger replaces the live bot only if, paired against it on the same games, its top-3 gain has a 95% range above zero on both the strongest and the self-copies fields, its top-2 rate is not lower, it never ends more rounds with no outpost, and `bot.test_live` passes. Reverting is one line in `config/bot.toml`.
- **Practice arena.** The organisers' game server runs on our own server with 20 seats. Our strategies and every teammate bot pushed to main are seated as house bots, and 3-round cups use the competition's scoring. A watch page with speed buttons runs games faster. A delay proxy (`tools/netem_proxy.py`: 60–400 ms per trip, 1% dropped and 1% timed-out requests, or a 20–80 ms home profile) rehearses the venue network.
- **Contest-day failover (`tools/live.py`, `docs/LIVE.md`).** The primary (Ethernet) pushes a heartbeat to a GitHub branch every 10 s and stops its own bot after 45 s without one. The standby takes over after 60 s of silence plus 15 s, so the two never play on the team key together: at most about 80 s without a bot. A primary left at home publishes a public key; the standby at the venue sends the server URL and team key encrypted for that computer only (RSA-OAEP). No open ports, no VPN, nothing secret in the repo.
- **No AI at runtime.** AI agents helped write and review the code and analyse recordings. The bot that plays is plain rules chosen by evidence: it answers in under a millisecond and behaves the same every time.

## 4. How it happened

- **4 Dec, morning.** First commit 10:14. The rules were read from the organisers' engine source and checked in five scripted local matches.
- **4 Dec, afternoon and evening.** The engine replica, map maker and rival bots went up (13:59). The one-line machine pool followed (16:36), then two independent strategy atlases overnight, 436k matches between them. The mentors' answers came in (40 outposts, about 500 ticks, rivals' prices hidden), and so did the `storeIds` API change, measured the same evening: knowing the map is worth about 1.7M per game.
- **5 Dec, morning.** The owner set three rules: no map known in advance, no timing known in advance, adapt between rounds. The live runtime went up on the first chosen bot, an independent review led to fixes, and the practice arena was opened.
- **5 Dec, afternoon.** Teammates' bots joined the study through `bot/<name>` branches. The goal became top 3 (the pitch can lift us one place), and rule 4 was written. Hybrid Pricing went live (13:46).
- **5 Dec, evening.** The safe base bot replaced it (20:09, 10,525 pairs). The real 40-outpost trial maps became a third of all cases. A bug found at 20:35 meant one teammate bot had never actually played: hyphens in its file name made every game fail. After the fix it won plan 20, and Steroizi went live at 22:34.
- **6 Dec, night.** At 00:20 the speed benchmark showed no rewrite was needed. At 00:39 the demand check found the simulator matches the server. From 01:00 the autopilot (no AI) ran the queue while people slept, settling plans 23–25 by 02:02; helpers kept adding rows until 05:12. From 02:00 to 07:00 the rival seats of six recorded practice games were rebuilt as bots.
- **6 Dec, morning.** At 07:20 renew-rating went live after passing rule 4 in plan 27. Failover over GitHub was built and tested end to end between 07:36 and 08:14. The rehearsal collapse was traced to the delay proxy and fixed (08:41). The practice game 67 analysis exposed the map-data bug at 08:44; it was fixed by 08:46. At 09:07, plan 31 showed that all six of a teammate's variants lose to the live bot.

## 5. Lessons and what we would do next

- **The rule beats intuition.** Of the changes we were sure about, most lost when paired: supplier tip, reading the room's bids, a practice winner's price path, six variants of the base bot. Writing the replacement rule before seeing any number kept us honest.
- **The results depend on who is in the room.** A 150 ms bid lead gained 15 points against strong bots and lost 6 against replicas of real teams. Without rival replicas built from recordings we would have shipped it.
- **The bugs live between the simulator and the server.** The bugs that mattered were all at that boundary: map data null on the real server, the proxy backlog, a file name the study silently refused. Next time we would run the live bot in a real practice game on day one, through the same code path, before tuning anything.
- **Measure before optimising.** Compute is 0.2% of a bid's time, so the effort went into timing and reliability, not a faster language.
- **Next:** learn each rival's habits between rounds from the room itself (our in-auction version lost in simulation, so it needs real rounds to calibrate), and turn the lab into a service: any pricing or bidding rule gets a yes or no with a margin of error in about half an hour.

## If the jury asks

- **Why not a faster language?** We measured: the bot is 0.2% of the time a bid takes. The network is the rest.
- **How do you know the simulator is right?** We checked it against a recorded game on the organisers' server: 16,395 sales, 97.2% predicted to the exact unit, 99.9% within one unit.
- **Why trust a simulation against bots you made up?** Some of them we didn't make up: 69 of our rival bots are rebuilt from the recordings of real practice games, and the decision fields include them.
- **Did the other teams see your bot?** No. In practice games we played a decoy, probes and teammates' bots.
- **What would you do with more time?** Let the bot learn each rival's habits between rounds and adjust its bids to the people actually in the room.
