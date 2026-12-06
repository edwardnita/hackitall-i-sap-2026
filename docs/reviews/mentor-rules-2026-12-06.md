# Mentor rules check, 6 Dec 09:41

Two rules confirmed by the organisers' mentors, checked against the kit server, our simulator and the live bot (`config/bot.toml` -> `sim/policies/team_petru5-steroizi-renew-rating.py`). Read-only review; no simulation run.

## 1. A team may bid several times in the same auction

- Kit: `AuctionService.java:181-189` accepts any later bid above the high bid; it only rejects a bid from the team that is currently leading (`ALREADY_LEADING`). Every admitted attempt costs the 500 ms cooldown.
- Simulator: `sim/engine.py:326-344` has the same checks in the same order. Modelled correctly.
- Live policy: `on_auction` (policy lines 315-343) forgets its pending bid when someone outbids it (329-331) and may bid again in the same round, unless it leads (333). It only bids inside the late window before the deadline (`timers`, 324-326), so a second bid happens only when the window is longer than the cooldown. The runner (`bot/runner.py`, bid path around 468-488) only drops an identical repeat amount, so higher re-bids go through.

## 2. Queued contracts can be cancelled at a 20% penalty

- Kit: `ContractRefundCalculator.java:9-25`. A QUEUED contract refunds 80% of its **full original cost** (`offeredPrice x quantityPerTick x durationTicks`) until its `endTick`, then 0. An ACTIVE one refunds 80% of `price x qty x (duration - (tick - startTick))`. The same value counts in net worth for every live contract at the end (`ScoringService.java:66-76`), so cancelling at the last tick is score-neutral.
- Simulator: `Contract.refund` at `sim/engine.py:60-65`, `_cancel` at 379-390, end value at 493-504. Same formula, including 0 after `endTick` for unstarted contracts and the startTick-based remainder. Modelled correctly.
- Live policy:
  - A QUEUED contract is cancelled after 2 ticks of waiting or one tick before its end (policy 442-448). This pays 20% of the whole contract, but an unactivated contract that expires returns nothing. Every cancel raises that supplier's premium on the next order (464-467). Nothing is left in the queue to expire.
  - An ACTIVE contract with `endTick == tick + 1` that started before this tick is cancelled when stock still covers this tick (455, 506-511). Because the refund counts from `startTick` and `endTick` is fixed at submission, this returns 80% of at least 2 ticks of cost instead of 1 last delivery. That is a gain, not a waste.
  - At game end, live contracts count at their cancellation value, so leftovers are not lost. The only real end-of-game leak is overhang (below).

## Possible improvement (not applied)

Orders do not account for the end of the game. The term is `min(max_term, ...)` (policy 553-556) and goes up to 50 ticks late in the game when cash is plentiful. A contract placed L ticks before the end with term d loses about `0.2 x (d - L - 1)` ticks of its per-tick cost compared with `d = L + 1`. For 50-tick renewals in the last 50 ticks, that could be several thousand per outpost.

Not recommended for the last hour:
- The game length is hidden. The policy assumes `ticks=500` (line 34), and `max_term` is learned only from a 400 response above the limit (360-365). If the contest runs longer than 500 ticks, a cap would force 3-tick contracts that lose one delivery in three.
- It is untested in the simulator.

If it is tried later: `term = min(term, max(3, self.ticks - tick + 1))`, only once the length is confirmed (for example by the organisers or a duration-limit probe), and only after a paired plan against the live bot.

Verdict: both rules are already modelled in the simulator and handled by the live bot. No change to `config/bot.toml` or the live policy.
