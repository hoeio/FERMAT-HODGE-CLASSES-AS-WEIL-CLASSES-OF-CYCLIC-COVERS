#!/usr/bin/env python3
"""Stage 2 of the kappa_s must-pass test (see q_p51_kappa1.py), mod P = 2^61-1 at (g2,g3) = (4,1).
Commutative deformation: composition is undeformed, so the second curvature of the twisted complex is
  O_2 = K Q_1 + K2 Q + Q_1^2,
projected with the same perturbed projection P_D = P sum (-[Q,-]h)^n and the same exact pruning as q_p51_second.
F lifts along kappa_s to all orders (paper 50 §2), so the invariant class [P_D O_2] must be ZERO:
  P_D O_2 is a D_P-cocycle, lies in the span of the 2215 boundary columns (rank 1818 -> 1818), and Psi = 0.
Detection control: the paper-51 class P_D O_2(u) (reference = our own recomputation) raises the rank to 1819."""
import json
import pathlib
import pickle
import sys
import time
from fractions import Fraction as Fr

import q_p51_second as S
import q_p51_boundary as Bd

t0 = time.time()
TERM, P = S.TERM, S.P
Q = S.cmod(S.M.Q)
Q1 = S.cmod(pickle.load(open(sys.argv[1], 'rb')))   # safe: our own file, written by q_p51_kappa1.py in this session
H = [S.cmod({0: S.M.padd(S.M.mono(n=tuple(1 if i == j else 0 for i in range(4))),
                          S.M.pmul(S.M.UJ[j], S.M.pD(S.M.ETA[j], j)))})[0] for j in range(4)]
F0H1, H0F1 = S.pmul(S.FF[0], H[1]), S.pmul(H[0], S.FF[1])


def cK(C):
    out = {}
    for k, A in C.items():
        p = TERM[k[0]] - TERM[k[1]]
        z = S.padd(S.pmul(S.FF[0], S.pcov(A, p, 1), prune=True), S.pmul(S.FF[1], S.pcov(A, p, 0), prune=True))
        if z:
            out[k] = z
    return out


def cK2(C):
    out = {}
    for k, A in C.items():
        p = TERM[k[0]] - TERM[k[1]]
        z = S.padd(S.pmul(F0H1, S.pcov(A, p, 0), prune=True), S.pmul(H0F1, S.pcov(A, p, 1), prune=True))
        if z:
            out[k] = z
    return out


small = {}
for name, X in (("K Q1", cK(Q1)), ("K2 Q", cK2(Q))):
    S.cadd_into(small, X)
    print(f"  {name}: {sum(map(len, X.values()))} kept monomials ({time.time()-t0:.0f}s)", flush=True)
total = {}
S.cadd_into(total, S.projection_series(small, 2, Q))
for a in sorted({k[0] for k in Q1}):
    X = S.cprod(Q1, Q1, prune=True, rows={a})
    S.cadd_into(total, S.projection_series(X, 2, Q))
    print(f"  Q1^2 row {a}: {sum(map(len, X.values()))} kept monomials ({time.time()-t0:.0f}s)", flush=True)
tot = {k: v for k, v in total.items() if v}
print(f"P_D O_2(kappa_s): {len(tot)} entries, {sum(map(len, tot.values()))} monomials", flush=True)

B1 = Bd.basis(1)
img = [Bd.DP(x, 1) for x in B1]
cocycle = not Bd.DP(tot, 2)
r = Bd.rank([Bd.flat(y) for y in img])
r_k = Bd.rank([Bd.flat(y) for y in img] + [Bd.flat(tot)])
psi = Bd.psi(tot)
print(f"kappa_s: cocycle {cocycle}; boundary rank {r} -> {r_k} with P_D O_2 added; Psi = {Bd.sgn(psi)}")
ref_path = pathlib.Path('p51_supplement/data/reference_numeric_4_1.json')
ref = {}
for a, b, Pp in json.loads(ref_path.read_text()):
    z = {tuple(m): S.tomod(Fr(c)) for m, c in Pp}
    z = {m: c for m, c in z.items() if c}
    if z:
        ref[(a, b)] = z
r_u = Bd.rank([Bd.flat(y) for y in img] + [Bd.flat(ref)])
print(f"detection control: paper-51 P_D O_2(u) raises the boundary rank {r} -> {r_u}")
assert cocycle and r == 1818 and r_k == 1818 and psi == 0 and r_u == 1819
print(f"ALL ASSERTIONS PASS: the second-order class along the polarized kappa_s is zero, as it must be "
      f"({time.time()-t0:.0f}s)")
