#!/usr/bin/env python3
"""Own check of paper 51 (7): Ext^1(F,F) has no Gamma-character {1,2} part, the input of §2's lift independence.
Degree-1 small-model classes of Gamma-character {1,2} (y-bits exactly {0,1}) are only top-row ones (own count, see
q_paper51.md): entries 5-block -> 2-block (p = -3), du = 1111, n_j in [-4,-1] for j = 0,1 (y_j, k = -5) and
n_j in [-2,-1] for j = 2,3 (k = -3): 10 * 16 * 4 = 640 classes; no ordinary or H^1(O) class has this character.
Ext^1_{1,2} = ker(D_P : deg 1 -> deg 2) / im(deg 0): it vanishes if D_P is injective on these 640 classes.
D_P involves no derivative, so the result holds for every (g2, g3).  Also: the K-invariant 100-dim subspace (the
first-lift ansatz) has rank 100.
Guard: the generic enumeration must find exactly 640 classes, all top-row (target in the 2-block, du = 1111)."""
import itertools
import time

import q_p51_boundary as Bd
import q_p51_second as S

t0 = time.time()
TERM = S.TERM
# all degree-1 harmonic monomials with y-bits {0,1}, over all entries (generic enumeration as in q_p51_boundary)
cls = []
for a in range(32):
    for b in range(32):
        p = TERM[a] - TERM[b]
        for du in range(16):
            ranges = []
            for j in range(4):
                k = p - 2 * (1 if j < 2 else 0)
                ranges.append(range(k + 1, 0) if du >> j & 1 else range(0, k + 1))
            for n in itertools.product(*ranges):
                if p + bin(du).count('1') != 1:
                    continue
                cls.append({(a, b): {tuple(n) + (3, 0, 0, 0, 0, du): 1}})
kinds = {(next(iter(c))[0] < 2, next(iter(next(iter(c.values()))))[9]) for c in cls}
print(f"degree-1 harmonic classes of character {{1,2}}: {len(cls)}; (target in 2-block, du) kinds: {sorted(kinds)}")
assert len(cls) == 640 and kinds == {(True, 15)}
img = [Bd.flat(Bd.DP(c, 1)) for c in cls]
r = Bd.rank(img)
print(f"rank of D_P on them: {r} / 640 ({time.time()-t0:.0f}s)")
anz = [S.cmod(C) for _, C in S.M.ansatz()]
r100 = Bd.rank([Bd.flat(Bd.DP(c, 1)) for c in anz])
print(f"K-invariant first-lift ansatz: rank {r100} / {len(anz)}")
assert r == 640 and r100 == 100
print("ALL ASSERTIONS PASS: Ext^1_{1,2}(F,F) = 0 (every curve), so first lifts in character {1,2} are unique "
      "up to D_0-exact changes")
