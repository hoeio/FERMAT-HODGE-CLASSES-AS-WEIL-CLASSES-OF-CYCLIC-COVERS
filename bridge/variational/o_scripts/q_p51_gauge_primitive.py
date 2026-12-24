#!/usr/bin/env python3
"""Where does the gauge anomaly come from?  dO_2 = -D_0 Y exactly (q_p51_gauge_exact.py), Y = d1 g + [Q1,g] +
mu1(Q,g) + Delta g.  P_D is a chain map, so P_D dO_2 should be -D_P(Z), Z = P_D Y.  Check that, then test
whether Z lies in the span of the 2215 K-invariant degree-1 basis used for the boundary rank (q_p51_boundary)."""
import sys
import time
from fractions import Fraction as Fr

import q_p51_second as S
import q_p51_boundary as Bd

M = S.M
t0 = time.time()
O = M.O1()
basis = M.ansatz()
PAPER = {(0, 27, -3, -1): -1, (0, 28, -4, -3): -1, (0, 29, -4, -1): 1, (0, 29, -3, -2): -1, (0, 30, -2, -1): -1,
         (0, 31, -4, -2): -1, (1, 27, -3, -1): -1, (1, 27, -2, -2): 2, (1, 28, -1, -1): 2, (1, 29, -4, -1): 1,
         (1, 30, -4, -4): 2, (1, 31, -4, -2): -1, (1, 31, -3, -3): 2}
Cp = M.cadd(*[M.cscale(Ck, Fr(PAPER[lab])) for lab, Ck in basis if lab in PAPER])
Q1 = M.cadd(M.lift(M.cscale(M.cmap(O, M.phom), -1), 1), M.lift(Cp, 1))
u = [M.mono(a=tuple(1 if i == j else 0 for i in range(4))) for j in range(4)]
g = {(0, 0): M.pmul(M.pmul(M.mono(n=(-3, -3, 0, 0), y=3), u[0]), u[1])}
D = M.D0(g, 0)
dO2 = M.cadd(M.d1(D), M.mu1(M.Q, D), M.mu1(D, M.Q), M.cprod(Q1, D), M.cprod(D, Q1), M.cprod(D, D))
Y = M.cadd(M.d1(g), M.cprod(Q1, g), M.cscale(M.cprod(g, Q1), -1), M.mu1(M.Q, g), M.cprod(D, g))
assert M.cadd(dO2, M.D0(Y, 1)) == {}
print(f"dO_2 = -D_0 Y exactly; Y {sum(map(len, Y.values()))} monomials ({time.time()-t0:.0f}s)", flush=True)
Q = S.cmod(M.Q)
S.PRUNE[0] = False
W = {k: v for k, v in S.projection_series(S.cmod(dO2), 2, Q).items() if v}
Z = {k: v for k, v in S.projection_series(S.cmod(Y), 1, Q).items() if v}
S.PRUNE[0] = True
DZ = Bd.DP(Z, 1)
chk = {}
S.cadd_into(chk, W); S.cadd_into(chk, DZ)
chk = {k: v for k, v in chk.items() if v}
print(f"P_D dO_2 {sum(map(len, W.values()))} monomials; Z = P_D Y {sum(map(len, Z.values()))} monomials; "
      f"chain map P_D dO_2 + D_P Z = 0: {not chk} ({time.time()-t0:.0f}s)", flush=True)
print("Z entries/monomials:")
for k, A in sorted(Z.items()):
    for m, c in sorted(A.items()):
        print("  ", k, "p =", S.TERM[k[0]] - S.TERM[k[1]], m, Bd.sgn(c))
B1 = Bd.basis(1)
r0 = Bd.rank([Bd.flat(x) for x in B1])
rZ = Bd.rank([Bd.flat(x) for x in B1] + [Bd.flat(Z)])
Zr = {k: {} for k in Z}
for k, A in Z.items():
    for m, c in A.items():
        for mm, s in Bd.reynolds(m).items():
            S.acc(Zr[k], mm, c * s)
Zr = {k: {m: c for m, c in A.items() if c % S.P} for k, A in Zr.items()}
Zr = {k: A for k, A in Zr.items() if A}
rZr = Bd.rank([Bd.flat(x) for x in B1] + [Bd.flat(Zr)]) if Zr else r0
print(f"rank of degree-1 basis {r0}; with Z {rZ}; with Reynolds(Z) {rZr}; Reynolds(Z) zero: {not Zr}")
print(f"done ({time.time()-t0:.0f}s)")
