#!/usr/bin/env python3
"""Cross-check the WHOLE flat Hodge table 1,2,7,8,13,8,7,2,1 of the quartic eightfold by exterior
algebra over Q.  flat_hodge_ring.py got it by Weyl integration.  For each k we take the classes spanned
by products theta-monomial * (product of Weil classes) in H^{2k} and H^{16-2k}; the rank of the
pairing between them must equal the flat Hodge number.  Odd degrees are omitted: no Weil product
lands there (deg w = 4)."""
from fractions import Fraction as F
from itertools import combinations_with_replacement as cwr
from weil_intersections import CMquart, WeilData, wedge, top2
from weil_middle_gram import matrank, mono

Kf = CMquart(33, 3, 0); W = WeilData(Kf, 4); N = W.N
th = [W.theta(u) for u in Kf.plus_basis()]; wb = [W.weil(c) for c in Kf.basis()]
def spanning(deg):            # deg = cohomological degree, even
    out = []
    for nw in range(0, deg//4 + 1):          # number of Weil factors
        tdeg = (deg - 4*nw)//2               # number of theta factors
        if 4*nw + 2*tdeg != deg: continue
        for ws in cwr(range(4), nw):
            P = {(): F(1)}
            for i in ws: P = wedge(P, wb[i])
            if not P: continue
            for a in range(tdeg + 1):
                Q = wedge(P, mono(th, (a, tdeg - a)))
                if Q: out.append(Q)
    return out
expected = [1, 2, 7, 8, 13, 8, 7, 2, 1]
ok = True
for k in range(0, 9):
    lo, hi = spanning(2*k), spanning(N - 2*k)
    r = matrank([[top2(a, b, N) for b in hi] for a in lo]) if lo and hi else 0
    print(f"H^{2*k:<2d} x H^{N-2*k:<2d}: {len(lo):3d} x {len(hi):3d} spanning, rank {r:3d}, expected {expected[k]:3d}"
          f"  {'OK' if r == expected[k] else 'MISMATCH'}")
    ok &= (r == expected[k])
assert ok
print("ALL ASSERTIONS PASS: the flat Hodge table is reproduced in every degree by a second method")
