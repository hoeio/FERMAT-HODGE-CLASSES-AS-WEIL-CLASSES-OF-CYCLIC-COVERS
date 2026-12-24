#!/usr/bin/env python3
"""Debug of the gauge scan hit: entry (0,0), n01 = -3, x23 = 0.  Exact (Fractions), UNPRUNED:
(1) D_0 Delta = 0 and D_0 (Q_1 + Delta) = -O_1;  (2) is the full dO_2 D_0-closed?  (3) unpruned projection
compared with the pruned one;  (4) per-term breakdown of D_0 of each piece."""
import sys
import time
from fractions import Fraction as Fr
sys.argv.append('--pivot')
import q_p51_firstlift as M  # noqa: E402

t0 = time.time()
TERM = M.TERM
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
assert M.endpoints_ok(g[(0, 0)], 0)
D = M.D0(g, 0)
print("Delta monomials", sum(map(len, D.values())), "; D0 Delta = 0:", M.D0(D, 1) == {},
      "; new lift solves:", M.cadd(M.D0(M.cadd(Q1, D), 1), O) == {}, f"({time.time()-t0:.0f}s)", flush=True)
parts = {"d1 Delta": M.d1(D), "mu1(Q,Delta)": M.mu1(M.Q, D), "mu1(Delta,Q)": M.mu1(D, M.Q),
         "Q1 Delta": M.cprod(Q1, D), "Delta Q1": M.cprod(D, Q1), "Delta^2": M.cprod(D, D)}
tot = M.cadd(*parts.values())
for k, X in parts.items():
    print(f"  {k}: {sum(map(len, X.values()))} monomials; D0 = 0: {M.D0(X, 2) == {}}", flush=True)
dt = M.D0(tot, 2)
print(f"full dO_2: {sum(map(len, tot.values()))} monomials; D_0 dO_2 = 0: {dt == {}} "
      f"({sum(map(len, dt.values()))} monomials) ({time.time()-t0:.0f}s)", flush=True)
grp = {}
for k, X in [("d1 Delta", parts["d1 Delta"]), ("mu1 sum", M.cadd(parts["mu1(Q,Delta)"], parts["mu1(Delta,Q)"])),
             ("Q1 Delta + Delta Q1", M.cadd(parts["Q1 Delta"], parts["Delta Q1"]))]:
    grp[k] = M.D0(X, 2)
print("D0(d1 Delta) + D0(mu1 sum) == 0:", M.cadd(grp["d1 Delta"], grp["mu1 sum"]) == {})
print("D0(d1 Delta + mu1 sum + Q1 Delta + Delta Q1) == 0:", M.cadd(*grp.values()) == {})
