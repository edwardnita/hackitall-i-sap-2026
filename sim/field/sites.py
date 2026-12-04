"""Measure the auction and allocate the engine's trading ledger to each outpost."""
from .study import SITE_COLUMNS

from .. import tournament
from ..engine import Engine
from ..run_match import view


def lobby_scores(game_map, settings, seed):
    data, geometry = game_map
    names = [f"House {seat:02}" for seat in range(1, 21)]
    lobby = Engine(data, settings, names, seed)
    lobby.map_geometry = geometry
    snapshot = view(lobby, 0, None, [[0, 0] for _ in names])
    house = tournament.REGISTRY["ours_v2"](params={"playing_ticks": settings["playingTicks"]})
    house.reset(snapshot)
    house._auction_batch(snapshot, ())
    scores = []
    for store in lobby.stores:
        lot = {"storeName": store["name"], "shelfCapacity": store["shelfCapacity"]}
        value, _ = house._lot(lot, house.occupied, house.expected_slots, house.our_zone_count)
        scores.append(round(value, 4))
    return scores


class SiteMeter:
    def __init__(self, lobby):
        self.lobby = lobby

    def start(self, engine, team, auctions):
        self.team = team
        self.engine = engine
        self.units = [0] * len(engine.stores)
        self.paid = [0] * len(engine.stores)
        self.lot = [0] * len(engine.stores)
        self.refunds = [0] * len(engine.stores)
        self.cancelled_seen = [0] * len(engine.names)
        for batch in auctions:
            for lot in batch:
                store = lot["store"]
                owner = engine.owner[store]
                self.lot[store] = lot["round"]
                self.paid[store] = next((amount for amount, _, t in reversed(lot["bids"])
                                         if t == owner), 0)

    def capacity(self, engine):
        penalty = engine.cfg["contractCancelPenaltyPercent"]
        for team, contracts in enumerate(engine.cancelled):
            seen = self.cancelled_seen[team]
            if seen < len(contracts):
                for contract_id in contracts[seen:]:
                    contract = engine.contracts[contract_id]
                    self.refunds[contract.store] += contract.refund(engine.tick, penalty)
                self.cancelled_seen[team] = len(contracts)

    def shop(self, engine):
        for store in engine.trading:
            self.units[store] += engine.sold[store]

    def rows(self, standings):
        e = self.engine
        order = [int(name.rsplit(" ", 1)[1]) for name in e.names]
        profit = [revenue + stock * e.minimum + refund
                  for revenue, stock, refund in zip(e.store_revenue, e.stock, self.refunds, strict=True)]
        for contract in e.contracts.values():
            profit[contract.store] -= contract.qty * contract.offer * contract.duration
        for contract in e.live.values():
            profit[contract.store] += contract.refund(e.tick, e.cfg["contractCancelPenaltyPercent"])

        mapped_zones = [[zone["population"], len(members)] for zone, members in zip(e.zones, e.members, strict=True)]
        by_store = [[] for _ in e.stores]
        for zone, members in enumerate(e.members, 1):
            for store in members:
                by_store[store].append(zone)

        rows = []
        for s, zone_ids in enumerate(by_store):
            features = [mapped_zones[z - 1] for z in zone_ids]
            people = sum(pop for pop, _ in features)
            shared = sum(pop / count for pop, count in features)
            capped = min(e.shelves[s], shared * e.cfg["demandPerCustomer"])
            owner = e.owner[s]
            row = [zone_ids, people, e.shelves[s], self.lot[s], self.lobby[s], round(shared, 4),
                   round(capped, 4), order[owner] if owner >= 0 else 0, self.paid[s], self.units[s],
                   e.store_revenue[s], profit[s]]
            assert len(row) == len(SITE_COLUMNS)
            rows.append(row)

        # The store ledger decomposes the simulator score exactly, including live contract refunds.
        by_name = {row["team"]: row for row in standings}
        for t, name in enumerate(e.names):
            row = by_name[name]
            owned = e.owned[t]
            assert sum(self.paid[s] for s in owned) == row["auction_spend"]
            assert sum(self.units[s] for s in owned) == row["units_sold"]
            assert sum(profit[s] - self.paid[s] for s in owned) + e.cfg["startingBalance"] == row["net_worth"]
        return mapped_zones, rows
