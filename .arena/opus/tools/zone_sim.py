"""Exact one-zone replica of the engine's demand + rating rules, to compare pricing policies."""
import itertools
R, DPC, POP = 65.571, 1.5, 400
def run(T, mine, rivals, c=19.8, rc=24.0):
    # mine(t, T, avg_prev, rating) -> price ; rivals: list of fixed prices (always fully stocked)
    r = [3.0] * (1 + len(rivals)); profit = 0.0; avg = None
    for t in range(1, T + 1):
        prices = [mine(t, T, avg, r[0])] + list(rivals)
        tot = sum(r); sold = []
        for i, p in enumerate(prices):
            pool = round(round(POP * r[i] / tot) * DPC)
            sold.append(round(pool * max(0.0, 1 - p / R)))
        units = sum(sold); avg = sum(p * s for p, s in zip(prices, sold)) / units if units else None
        sellers = sum(1 for s in sold if s > 0)
        profit += sold[0] * (prices[0] - c)
        for i, p in enumerate(prices):
            d = 0.004 if sold[i] > 0 else 0.0
            if sellers >= 2 and sold[i] > 0: d += 0.05 * (avg - p) / avg
            r[i] = min(5.0, max(0.5, r[i] + d))
    return profit, r[0]
PSTAR = round((R + 19.8) / 2)
def fixed(p): return lambda t, T, avg, r: p
def follow(f, harvest): return lambda t, T, avg, r: PSTAR if (avg is None or T - t < harvest) else max(21, min(PSTAR, round(f * avg)))
for label, rivals in [("2 naive rivals @26", [26, 26]), ("2 rivals @43 (monopoly price)", [43, 43]), ("2 rivals @35", [35, 35])]:
    print("==", label)
    for T in (50, 300, 1800):
        res = [("fixed p*=%d" % PSTAR, *run(T, fixed(PSTAR), rivals))]
        for p in (30, 35, 38): res.append(("fixed %d" % p, *run(T, fixed(p), rivals)))
        best = max(((f, h, *run(T, follow(f, h), rivals)) for f in (0.85, 0.95, 1.0, 1.05, 1.08, 1.12, 1.2) for h in (0, 10, 30, 60, 120)), key=lambda x: x[2])
        res.append(("follow avg x%.2f, harvest last %d" % best[:2], best[2], best[3]))
        print(" T=%4d  " % T + " | ".join("%s: %dk (r=%.1f)" % (n, p / 1000, r) for n, p, r in res))
