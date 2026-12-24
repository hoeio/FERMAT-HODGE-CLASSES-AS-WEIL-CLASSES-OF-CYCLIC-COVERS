#!/usr/bin/env python3
"""(ii) for the gauge-scan hit (entry (0,0), g = x0^-3 x1^-3 y0 y1 u0 u1): compute P_D dO_2 with pruning OFF
everywhere (input products and projection series), mod P, and compare with the pruned result.  If equal, the
pruning rule is harmless here and the anomaly is not a truncation artefact.  Reports cocycle / rank / Psi."""
import sys
import time
from fractions import Fraction as Fr

import q_p51_second as S
import q_p51_boundary as Bd

M = S.M
t0 = time.time()
TERM, WEIGHT, INV2 = S.TERM, S.WEIGHT, S.INV2
O = M.O1()
basis = M.ansatz()
PAPER = {(0, 27, -3, -1): -1, (0, 28, -4, -3): -1, (0, 29, -4, -1): 1, (0, 29, -3, -2): -1, (0, 30, -2, -1): -1,
         (0, 31, -4, -2): -1, (1, 27, -3, -1): -1, (1, 27, -2, -2): 2, (1, 28, -1, -1): 2, (1, 29, -4, -1): 1,
         (1, 30, -4, -4): 2, (1, 31, -4, -2): -1, (1, 31, -3, -3): 2}
Cp = M.cadd(*[M.cscale(Ck, Fr(PAPER[lab])) for lab, Ck in basis if lab in PAPER])
Q1f = M.cadd(M.lift(M.cscale(M.cmap(O, M.phom), -1), 1), M.lift(Cp, 1))
u = [M.mono(a=tuple(1 if i == j else 0 for i in range(4))) for j in range(4)]
g = {(0, 0): M.pmul(M.pmul(M.mono(n=(-3, -3, 0, 0), y=3), u[0]), u[1])}
Delta = S.cmod(M.D0(g, 0))
Q = S.cmod(M.Q); Q1 = S.cmod(Q1f)


def d1(C):
    out = {}
    for (t, b), A in C.items():
        p = TERM[t] - TERM[b]
        z = S.padd(S.pmul(S.FF[0], S.pcov(A, p, 1)), S.pscale(S.pmul(S.FF[1], S.pcov(A, p, 0)), -1))
        z = S.pscale(z, -(WEIGHT[t] + WEIGHT[b]) * INV2)
        if z:
            out[(t, b)] = z
    return out


def mu1(A, B, pr):
    out = {}
    S.cadd_into(out, S.cprod(S.ccov(A, 0), S.ccov(B, 1), prune=pr))
    S.cadd_into(out, S.cprod(S.ccov(A, 1), S.ccov(B, 0), prune=pr), -1)
    return {k: S.pscale(v, INV2) for k, v in out.items()}


def dO2(D, pr):
    S.PRUNE[0] = pr
    X = {}
    for part in ((S.cprune(d1(D)) if pr else d1(D)), mu1(Q, D, pr), mu1(D, Q, pr), S.cprod(Q1, D, prune=pr),
                 S.cprod(D, Q1, prune=pr), S.cprod(D, D, prune=pr)):
        S.cadd_into(X, part)
    print(f"  input ({'pruned' if pr else 'UNPRUNED'}): {sum(map(len, X.values()))} monomials "
          f"({time.time()-t0:.0f}s)", flush=True)
    Y = {k: v for k, v in S.projection_series(X, 2, Q).items() if v}
    S.PRUNE[0] = True
    return Y


Yp = dO2(Delta, True)
print(f"pruned P_D dO_2: {sum(map(len, Yp.values()))} monomials ({time.time()-t0:.0f}s)", flush=True)
Yu = dO2(Delta, False)
print(f"unpruned P_D dO_2: {sum(map(len, Yu.values()))} monomials ({time.time()-t0:.0f}s)", flush=True)
print("pruned == unpruned:", Yp == Yu, flush=True)
B1 = Bd.basis(1)
img = [Bd.flat(Bd.DP(x, 1)) for x in B1]
r0 = Bd.rank(img)
for name, Y in (("pruned", Yp), ("unpruned", Yu)):
    print(f"{name}: cocycle {not Bd.DP(Y, 2)}; rank {r0} -> {Bd.rank(img + [Bd.flat(Y)])}; "
          f"Psi = {Bd.sgn(Bd.psi(Y))}", flush=True)
print(f"done ({time.time()-t0:.0f}s)")
