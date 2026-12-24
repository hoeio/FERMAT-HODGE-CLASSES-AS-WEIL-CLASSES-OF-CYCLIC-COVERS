#!/usr/bin/env python3
"""Which objects of the gauge test are K-invariant (K = S2 x S2 on factors, Koszul sign on du, entries fixed,
the action used by q_p51_boundary)?  g, Delta, Q, Q1, dO_2, P_D dO_2, and the reference P_D O_2 data."""
import sys
import time
from fractions import Fraction as Fr

import q_p51_second as S
import q_p51_boundary as Bd

M = S.M
t0 = time.time()


def Kimg(C, perm):
    out = {}
    for k, A in C.items():
        z = {}
        for m, c in A.items():
            mm, s = Bd.act(m, perm)
            z[mm] = z.get(mm, 0) + c * s
        out[k] = {m: c for m, c in z.items() if c}
    return {k: A for k, A in out.items() if A}


def inv(C):
    return [Kimg(C, p) == {k: A for k, A in C.items() if A} for p in Bd.K[1:]]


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
print("K elements tested:", Bd.K[1:])
for name, C in (("Q", M.Q), ("O1", O), ("Q1", Q1), ("g", g), ("Delta", D)):
    print(f"  {name}: invariant under each = {inv(C)}", flush=True)
dO2 = M.cadd(M.d1(D), M.mu1(M.Q, D), M.mu1(D, M.Q), M.cprod(Q1, D), M.cprod(D, Q1), M.cprod(D, D))
print(f"  dO_2: {inv(dO2)} ({time.time()-t0:.0f}s)", flush=True)
W = {k: v for k, v in S.projection_series(S.cmod(dO2), 2, S.cmod(M.Q)).items() if v}
print(f"  P_D dO_2: {inv(W)}", flush=True)
for k, A in sorted(W.items()):
    for m, c in sorted(A.items()):
        print("    ", k, m, Bd.sgn(c))
