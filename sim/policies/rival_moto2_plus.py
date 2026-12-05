"""Moto 2, improved: rival_moto2's "top the standing bid by 800" auction and thin-margin selling, with the
evident weaknesses fixed.

- Auction: the endgame and cheap-lot rules of rival_diana1_plus.Plus at its 0.54 s timer, so it no longer
  ignores lots whose high bid is under 10,000 (it only ever topped big bids, or bid 12,000 on an empty lot
  in the last 12% when it owned nothing).
- Shelf: an empty shelf quotes the idle price above the reservation price instead of 40, so stockouts stop
  costing rating (39 stockout ticks in the recording), and it keeps a slightly larger buffer.
- Supply: falls back to the list-23 suppliers when the list-20 ones are full instead of queueing on a full
  supplier, and cancels each contract one tick before it ends (80% refund of two ticks, one delivery lost).
  Tip 3 and 5-20 tick contracts are kept.
"""
from .rival_diana1 import Tracker
from .rival_diana1_plus import Plus
from .rival_moto2 import Policy as Moto2


class Policy(Plus, Moto2):
    grab_ms = 540
    grab_from = .80
    cap_share = .62
    idle_price = Tracker.idle_price
    buffer = .25
    list_cap = None
    cancel_before_end = True
