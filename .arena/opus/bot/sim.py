"""Fake market for testing the loop offline. Replace once we know the real rules."""
import random


class SimClient:
    def __init__(self, seed: int = 1):
        self.rng = random.Random(seed)
        self.price, self.budget, self.stock, self.cap = 100.0, 10_000.0, 0, 200

    def state(self) -> dict:
        self.price = max(1.0, self.price * (1 + self.rng.gauss(0, 0.03)))
        return {"price": round(self.price, 2), "budget": self.budget,
                "stock": self.stock, "storage_cap": self.cap}

    def order(self, side: str, qty: int, price: float) -> dict:
        if side == "buy":
            self.budget -= qty * price
            self.stock += qty
        else:
            self.budget += qty * price
            self.stock -= qty
        return {"ok": True}

    def worth(self) -> float:
        return self.budget + self.stock * self.price
