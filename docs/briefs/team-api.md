# Bot interface of the local simulator

This describes how a bot plugs into the simulator. The game's rules are in the kit's
`docs/GAME_MANUAL.md`; the simulator plays the same rules and sends the same payloads as the server.
This page contains no strategy.

## The file

`sim/policies/team_<label>.py` with a class `Policy`. Standard library only. No work at import time,
no files, no network, no threads. One new `Policy` object is created for every match and nothing is
carried from one match to the next.

```python
from .common import SKU, order, quote   # optional helpers, see "Actions"

class Policy:
    def __init__(self, ticks=500): ...      # optional
    def reset(self, view): ...               # once, in the lobby, before the first lot
    def on_auction(self, view): ...          # return an integer bid, or None
    def on_tick(self, view): ...             # return a list of actions, or None
```

`__init__` is called without arguments. If it has a parameter named `ticks`, the runner passes the
round length when the organisers announced it; otherwise your default is used. The length is never in
the view. `tools/team_match.py --unannounced` plays without passing it.

A callback that raises stops the match. Keep every call to a few milliseconds.

## The view

A read-only mapping (`view["key"]`, `view.get`, `in`). Treat everything in it as read-only.

Always present:

| Key | Content |
| --- | --- |
| `phase` | `"LOBBY"` in `reset`, `"AUCTION"`, `"PLAYING"` |
| `tick` | 0 during the auction; in `on_tick` the number of ticks already simulated |
| `nowMs` | the clock in milliseconds |
| `me` | `teamName`, `displayName`, `balance`. The balance is 0 in `reset`; cash arrives when the auction starts |
| `auctionSettings` | `startingBalance`, `roundDurationSeconds`, `pollIntervalMs`, `bidCooldownMs`, `maxStoresPerTeam`, `minBid`, `maxBid` |
| `teamDisplayNames` | every team name (`"House 07"` and so on; names say nothing about the bot behind them) |
| `zones` | list of `id`, `name`, `population` |
| `stores` | every outpost: `id`, `name`, `rating`, `owner` (team name or `None`), `pricing`, `financials`. `pricing` is `[{productCategory, qualityTier, price}]` for your own outposts once you set a price, `None` or empty for all others. `financials` is `None` |
| `storeDetails` | same order as `stores`: `id`, `name`, `rating`, `owner`, `shelfCapacity`, `financials`; your own outposts also have `pricing` and `inventory` |
| `suppliers` | list of `id`, `name`, `pricePerUnit`, `capacityPerTick`, `usedCapacity` (active contracts of all teams), `productCategory`, `qualityTier`, `activeTeams` (`None`) |
| `leaderboard` | every team, best first: `teamName`, `score`, `balance`, `totalRevenue`, `classificationStatus`, `dsqReason` |
| `market` | `{"stores": [...]}`, your own outposts only: `storeId`, `storeName`, `rating`, `shelfCapacity`, `usedShelfSpace`, `inventory` (`[{productCategory, qualityTier, quantity}]`, empty before the first delivery) |
| `contracts` | `{"contracts": [...]}`, your queued and active contracts: `contractId`, `supplierId`, `supplierName`, `storeId`, `quantityPerTick`, `offeredPrice`, `durationTicks`, `startTick` (`None` while queued), `endTick`, `status` (`"QUEUED"` or `"ACTIVE"`). The keys `expired` and `cancelled` appear once with the ids that ended since your last call |
| `map` | `{"mapId", "data"}`. `data` is `None` on the Default map. On other maps it holds `outline`, `stores` (`name`, `shelfCapacity`, `lng`, `lat`, `zones`: names of the zones the outpost serves) and `zones` (`name`, `population`, `center`, `radiusMeters`) |
| `auction`, `auctions` | the lot this call is about and all open lots; `None` and empty outside `on_auction` |

Only from tick 1 on: `zone-stats` = `{"zones": [{zoneId, zoneName, population, stores: [{storeId, storeName, rating, ownerTeam}]}]}`.

Only in `reset`: `lobbyTeams` (`name`, `displayName`, `connected`).

A lot (`view["auction"]`): `roundId`, `storeName`, `shelfCapacity`, `zoneNames`, `currentHighBid` (0 when
there is no bid), `currentLeader` (team name or `None`), `endsAtEpochMs` (same clock as `nowMs`),
`restricted`, `status`, `winOutcome`.

You never see a rival's selling price, stock or contracts. You do see every outpost's owner and rating,
every team's balance and revenue, and how much of each supplier's capacity is in use.

## Auction

Every outpost is sold once, in an order you do not know in advance. With the `SEQUENTIAL` setting one
lot is open at a time. `on_auction(view)` is called once per open lot:

- when the lot opens,
- at each poll (`pollIntervalMs`, 250 ms) at which the lot changed since the last published snapshot,
- at the moments you ask for with a class attribute `timers`, in milliseconds before the lot's
  deadline, for example `timers = (5000,)` for a call halfway through a 10-second lot. You may be called at
  other moments as well.

Between two published snapshots you do not see new bids. Return an integer to bid that amount on
`view["auction"]`, or `None`. Optional `on_bid_result(self, roundId, amount, status)` receives the
answer:

| Status | Meaning |
| --- | --- |
| 200 | accepted, you lead |
| 400 | not above the current high bid, outside `minBid`..`maxBid`, or more than your balance |
| 409 | you already lead, the lot is closed, or you hold `maxStoresPerTeam` outposts |
| 429 | less than `bidCooldownMs` (500 ms) since your previous bid attempt. Rejected attempts count too |

The highest bid at the deadline wins and is paid in full. You cannot raise or withdraw a leading bid.
Once you hold `maxStoresPerTeam` outposts you are no longer called. The simulator has no network
delay; on the real server a bid has to arrive before the deadline.

With the `ZONE_PARALLEL` setting several lots are open together; `on_auction` is then called for each
of them in turn, with the others in `view["auctions"]`.

Optional: set `shield_at_award = True` and define `on_award(self, view)`. It is called right after
you win a lot and may return price actions, so an outpost has a price before trading starts.

## Trading

`on_tick(view)` is called once per tick, before that tick is simulated, for ticks 1 to `ticks - 1`.
Set the class attribute `tick_zero = True` to be called at tick 0 as well. Teams act in an order that
is shuffled per match. A contract signed in the call at tick `t` is activated while tick `t + 1` is
simulated if the supplier has free capacity, otherwise it waits in that supplier's queue (manual).

Return a list of actions. Or write `on_tick` as a generator and `yield` actions one at a time; each
`yield` gives back the status (`status = yield order(...)`). Optional
`on_response(self, action, status, body)` receives every answer with its error text.

## Actions

From `sim/policies/common.py`:

```python
SKU = dict(productCategory="PRODUCE", qualityTier="STANDARD")   # the only product
order(storeId, supplierId, quantityPerTick, durationTicks, offeredPrice)   # sign a contract
quote(storeId, price)                                                      # set the selling price
rounded(x)                                                                 # floor(x + .5)
```

Cancel a contract with `dict(type="cancel", contractId=<id>)`.

| Action | Rules |
| --- | --- |
| contract | all values integers of at least 1; `offeredPrice` at least the supplier's `pricePerUnit`; `quantityPerTick` at most its `capacityPerTick`; `durationTicks` at most a tenth of the round length (server setting); the whole cost `quantityPerTick x offeredPrice x durationTicks` is paid at signing and must fit your balance. At most 256 queued or active contracts and 5,000 signed per match |
| cancel | your own queued or active contract; refund as in the manual |
| price | integer 1 to 1,000,000, your own outpost. The manual says what happens to stock without a price |

Statuses: 200 done, 400 a rule above was broken (the body says which), 409 wrong phase or already
ended, 429 over a limit (about 200 actions per tick).

## Testing

```
cd /home/eduard/Desktop/ai_server/hackitall-i-sap-2026
nice -n 15 python3 tools/team_match.py team_<label> --rivals reference|self|mixed --map default|varied
```

Twenty teams, 100,000 credits, two outposts at most, 10-second lots, 500 ticks unless `--ticks` says
otherwise. `default` is the kit's Default map (24 outposts), `varied` plays four generated maps with
40 outposts. `self` fills the other 19 seats with copies of your bot, `mixed` with nine copies and ten
reference bots. One line per match: net worth (the score), rank of 20, outposts won, auction spend,
units sold, mean rating, your slowest decision. A crash prints the traceback and exits with status 1.
`--seed N` changes the maps and the seating; the same seed replays the same matches. Four matches
take from 2 to about 15 seconds.
