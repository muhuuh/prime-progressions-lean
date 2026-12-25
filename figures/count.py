"""Exact values of the weighted count S(X), written to values.json. Python 3 and NumPy. Not part of the proof.

S(X) is the sum of L(x - 2y) L(x) L(x + 2y) over all whole numbers x, y with (x - 2y) x (x + 2y) <= X and x - 2y, x + 2y > 0.
Here L(p^k) = log p for a prime p, and L(n) = 0 otherwise. So the gap 2y is even, progressions upwards and downwards both count,
and so do the constant ones.
"""
import json
import math
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent


def weights(size):
    prime = np.ones(size + 1, bool)
    prime[:2] = False
    for i in range(2, math.isqrt(size) + 1):
        if prime[i]:
            prime[i * i::i] = False
    w = np.zeros(size + 1)
    p = np.nonzero(prime)[0]
    w[p] = np.log(p)
    for q in p[p <= math.isqrt(size)]:
        n = int(q) ** 2
        while n <= size:
            w[n] = math.log(q)
            n *= int(q)
    return w


def last_middle(a, X):
    """Largest c with a c (2c - a) <= X."""
    c = (a + math.isqrt(a * a + 8 * X // a)) // 4 + 2
    while a * c * (2 * c - a) > X:
        c -= 1
    return c


def total(X, w):
    s = 0.0
    a = 2
    while a ** 3 <= X:
        if w[a]:
            c = last_middle(a, X)
            t = w[a:c + 1:2] * w[a:2 * c - a + 1:4]      # the middle number has the parity of a
            s += w[a] * (2 * t.sum() - t[0])
        a += 1
    return float(s)


def constant():
    w = weights(20_000_000)
    p = np.nonzero(np.isclose(w[3:], np.log(np.arange(3, len(w)))))[0] + 3.0
    twin = math.exp(np.log1p(-1 / (p - 1) ** 2).sum())
    return 4 * twin * math.gamma(1 / 3) ** 2 / (2 ** (7 / 3) * math.gamma(2 / 3)), twin


if __name__ == "__main__":
    limit, twin = constant()
    print("twin prime constant", twin, "limit", limit)
    w = weights(2 * 10 ** 7 + 100)
    small = total(105, w)
    print("S(105) =", small)
    grid = [round(10 ** (k / 16)) for k in range(32, 193)] + [10 ** 13, 10 ** 14]
    values = [[X, total(X, w)] for X in grid]
    for X, s in values:
        if math.log10(X) % 1 == 0:
            print(f"10^{round(math.log10(X))}: {s:.6g}  {s / X ** (2 / 3):.4f}  {100 * s / X ** (2 / 3) / limit:.1f} %")
    (HERE / "values.json").write_text(json.dumps({"limit": limit, "values": values}, indent=0) + "\n", "utf-8")
