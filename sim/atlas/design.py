"""Portable, independently stratified samples. Indices can be reconstructed without RNG state."""
from functools import lru_cache
import hashlib
import json
from decimal import Decimal, localcontext
import random


def wire(value):
    return json.dumps(value, ensure_ascii=True, sort_keys=True, separators=(",", ":"), allow_nan=False)


def digest(*parts):
    return hashlib.sha256(wire(parts).encode("ascii")).hexdigest()


def seed(*parts):
    return int(digest(*parts)[:16], 16)


@lru_cache(maxsize=16384)
def permutation(key, cycle, size):
    values = list(range(size))
    random.Random(seed(key, cycle)).shuffle(values)
    return tuple(values)


def stratum(key, i, count):
    cycle, pos = divmod(i, count)
    return permutation(key, cycle, count)[pos]


def draw(key, i, low, high, *, steps=4, log=False, integer=False, band=None):
    """Jitter within equiprobable bins. Labels and seed are independent across axes."""
    j = stratum(key, i, steps) if band is None else band
    # Round once on a specified decimal grid, independent of the platform libm.
    scale = 2000000
    with localcontext() as context:
        context.prec = 32
        u = Decimal(j*scale+2*(seed(key,i,"within")%1000000)+1)/(steps*scale)
        a,b = Decimal(str(low)),Decimal(str(high))
        x = a*((b/a).ln()*u).exp() if log else a+u*(b-a)
        return int(x.to_integral_value()) if integer else float(x.quantize(Decimal(".000001")))
