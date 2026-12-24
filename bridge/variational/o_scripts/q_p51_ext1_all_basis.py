"""Harmonic bases by Gamma-character (the two functions of q_p51_ext1_all.py, importable without running it)."""
import itertools
from q_p51_second import TERM


def harmonic_all(p, y):
    res = []
    for du in range(16):
        ranges = []
        for j in range(4):
            k = p - 2 * (y >> j & 1)
            ranges.append(range(k + 1, 0) if du >> j & 1 else range(0, k + 1))
        for n in itertools.product(*ranges):
            res.append(tuple(n) + (y, 0, 0, 0, 0, du))
    return res


def basis_chi(deg, y):
    out = []
    for a in range(32):
        for b in range(32):
            p = TERM[a] - TERM[b]
            for m in harmonic_all(p, y):
                if p + bin(m[9]).count('1') == deg:
                    out.append({(a, b): {m: 1}})
    return out
