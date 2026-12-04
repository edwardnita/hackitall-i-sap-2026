"""Decide orders from market state. Pure function: easy to test and replay from logs."""
from collections import deque


class Strategy:
    def __init__(self):
        self.prices: deque[float] = deque(maxlen=500)

    def decide(self, s: dict, cfg) -> list[dict]:
        # Expected state shape (placeholder): price, budget, stock, storage_cap
        price = s["price"]
        self.prices.append(price)
        window = list(self.prices)[-cfg["fair_window"]:]
        fair = sum(window) / len(window)
        orders = []

        free = s["storage_cap"] * (1 - cfg["storage_reserve"]) - s["stock"]
        if price < cfg["buy_below"] * fair and free >= 1:
            qty = int(min(free, s["budget"] * cfg["max_spend_fraction"] // price))
            if qty > 0:
                orders.append({"side": "buy", "qty": qty, "price": price})
        elif price > cfg["sell_above"] * fair and s["stock"] > 0:
            orders.append({"side": "sell", "qty": s["stock"], "price": price})
        return orders
