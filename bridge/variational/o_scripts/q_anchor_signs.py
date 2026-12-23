#!/usr/bin/env python3
"""Paper 201 Thm 5 identities in Z[Z/m minus 0]/([x]+[-x]); and their all-plus form via -[b] = [-b]."""
from collections import Counter


def red(m, terms):
    c, half = Counter(), 0
    for sgn, t in terms:
        for x in t:
            x %= m
            if 2 * x == m:
                half += 1                      # [m/2] has order 2
            elif x > m - x:
                c[m - x] -= sgn
            else:
                c[x] += sgn
    return {k: v for k, v in c.items() if v}, half % 2


DATA = {66: ((1, 25, 31, 49, 37, 55), [(1, (1, 25, 44, 62)), (-1, (2, 33, 35, 62)), (1, (2, 37, 44, 49)), (-1, (11, 33, 44, 44))]),
        84: ((1, 79, 25, 43, 37, 67), [(1, (1, 42, 43, 82)), (1, (2, 25, 67, 74)), (-1, (5, 42, 47, 74))]),
        39: ((1, 29, 22, 14, 16, 35), [(1, (1, 14, 27, 36)), (1, (3, 16, 29, 30)), (-1, (4, 17, 27, 30))])}
for m, (a, terms) in DATA.items():
    assert sum(a) % m == 0 and all(sum(t) % m == 0 for _, t in terms)
    pos = [(1, tuple((-x) % m for x in t)) if s < 0 else (1, t) for s, t in terms]
    assert red(m, [(1, a)]) == red(m, terms) == red(m, pos)
    print(m, "identity and all-plus form hold:", [t for _, t in pos])
print("ALL ASSERTIONS PASS")
