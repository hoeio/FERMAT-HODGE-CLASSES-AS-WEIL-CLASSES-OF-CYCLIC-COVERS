#!/usr/bin/env python3
"""Is the gauge change dO_2 D_0-EXACT at the full (unpruned, exact) level?
Gauge theory predicts dO_2 = -D_0(dQ_2) with dQ_2 a combination of d1 g, Q1 g, g Q1, mu1(Q,g), mu1(g,Q),
Delta g, g Delta (signs convention-dependent, so solve for the 7 coefficients).  Same g as the scan hit:
entry (0,0), n01=-3, x23=0.  If solvable: the model is gauge-consistent and the pruned-scan class is a
truncation artefact.  If not: genuine inconsistency of the order-t^2 relations (or of my d1/mu1)."""
import random
import sys
import time
from fractions import Fraction as Fr
sys.argv.append('--pivot')
import q_p51_firstlift as M  # noqa: E402

t0 = time.time()
O = M.O1()
basis = M.ansatz()
PAPER = {(0, 27, -3, -1): -1, (0, 28, -4, -3): -1, (0, 29, -4, -1): 1, (0, 29, -3, -2): -1, (0, 30, -2, -1): -1,
         (0, 31, -4, -2): -1, (1, 27, -3, -1): -1, (1, 27, -2, -2): 2, (1, 28, -1, -1): 2, (1, 29, -4, -1): 1,
         (1, 30, -4, -4): 2, (1, 31, -4, -2): -1, (1, 31, -3, -3): 2}
Cp = M.cadd(*[M.cscale(Ck, Fr(PAPER[lab])) for lab, Ck in basis if lab in PAPER])
Q1 = M.cadd(M.lift(M.cscale(M.cmap(O, M.phom), -1), 1), M.lift(Cp, 1))
assert M.cadd(M.D0(Q1, 1), O) == {}
u = [M.mono(a=tuple(1 if i == j else 0 for i in range(4))) for j in range(4)]
g = {(0, 0): M.pmul(M.pmul(M.mono(n=(-3, -3, 0, 0), y=3), u[0]), u[1])}
D = M.D0(g, 0)
dO2 = M.cadd(M.d1(D), M.mu1(M.Q, D), M.mu1(D, M.Q), M.cprod(Q1, D), M.cprod(D, Q1), M.cprod(D, D))
assert M.D0(dO2, 2) == {}
print(f"dO_2 {sum(map(len, dO2.values()))} monomials, D0-closed ({time.time()-t0:.0f}s)", flush=True)
Y = {"d1 g": M.d1(g), "Q1 g": M.cprod(Q1, g), "g Q1": M.cprod(g, Q1), "mu1(Q,g)": M.mu1(M.Q, g),
     "mu1(g,Q)": M.mu1(g, M.Q), "Delta g": M.cprod(D, g), "g Delta": M.cprod(g, D)}
names = list(Y)
V = [M.D0(Y[k], 1) for k in names]
print("D0 images:", {k: sum(map(len, v.values())) for k, v in zip(names, V)}, f"({time.time()-t0:.0f}s)", flush=True)


def flat(C):
    return {(e, m): c for e, P in C.items() for m, c in P.items() if c}


F = [flat(v) for v in V]
b = flat(dO2)
keys = set(b).union(*F)
print("unknowns 7, equations", len(keys), flush=True)
random.seed(1)
small = set().union(*[f for f, k in zip(F, names) if k in ('d1 g', 'mu1(Q,g)', 'mu1(g,Q)', 'Delta g', 'g Delta')])
sample = sorted(small, key=repr) + random.sample(sorted(keys, key=repr), min(400, len(keys)))
rows = [[f.get(k, Fr(0)) for f in F] + [-b.get(k, Fr(0))] for k in sample]
# Gaussian elimination on the sample
n = len(names)
piv = []
r = 0
for c in range(n):
    p = next((i for i in range(r, len(rows)) if rows[i][c] != 0), None)
    if p is None:
        continue
    rows[r], rows[p] = rows[p], rows[r]
    inv = 1 / rows[r][c]
    rows[r] = [x * inv for x in rows[r]]
    for i in range(len(rows)):
        if i != r and rows[i][c] != 0:
            f = rows[i][c]
            rows[i] = [x - f * y for x, y in zip(rows[i], rows[r])]
    piv.append(c)
    r += 1
consistent = all(row[n] == 0 for row in rows[r:])
sol = [Fr(0)] * n
for i, c in enumerate(piv):
    sol[c] = rows[i][n]
print("sample system consistent:", consistent, "; solution", dict(zip(names, map(str, sol))), flush=True)
resid = dict(b)
for s, f in zip(sol, F):
    for k, c in f.items():
        resid[k] = resid.get(k, 0) + s * c
bad = sum(1 for c in resid.values() if c)
print(f"FULL CHECK dO_2 + D0(sum c_i Y_i) = 0: {bad == 0} ({bad} nonzero residual monomials) "
      f"({time.time()-t0:.0f}s)", flush=True)
