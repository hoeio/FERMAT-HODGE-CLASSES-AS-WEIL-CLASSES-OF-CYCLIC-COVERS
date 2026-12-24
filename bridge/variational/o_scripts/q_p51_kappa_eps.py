#!/usr/bin/env python3
"""Second must-pass at order t^2 (asked by Hodge5): the polarized direction kappa_s COMBINED with a family tangent
eps of F (translation / flat twist / coefficient variation).  The 2-parameter family (polarized deformation of
X) x (family of objects) exists, so the combined first lift Q_1(kappa_s) + X_eps must have ZERO second-order class.
Commutative deformation (as q_p51_kappa2):  O_2' = K(Q_1 + X) + K2 Q + (Q_1 + X)^2,  and P_D O_2(kappa_s) = 0, so
  P_D dO_2 = P_D( K X + Q_1 X + X Q_1 + X^2 ).
Test in EVERY Gamma-character y separately, with the full (not K-reduced) small complex of that character:
P_D dO_2 restricted to y is a D_P-cocycle and lies in the span of D_P(degree-1 small cochains of character y);
on y = 0 also Psi(Reynolds) = 0.  Sectors: D_P preserves the y-character, so testing each one is exact; no K
reduction is used, so the sigma-parity of the combined lift does not matter.
Detection control: the paper-51 reference P_D O_2(u) added to the y = 0 part raises the rank.
argv[1] = JSON file of Q_1(kappa_s) written by q_p51_kappa1.py (own file)."""
import itertools
import json
import pathlib
import sys
import time
from fractions import Fraction as Fr

import q_p51_second as S
import q_p51_boundary as Bd

M = S.M
t0 = time.time()
TERM, WEIGHT, P, INV2 = S.TERM, S.WEIGHT, S.P, S.INV2
Q = S.cmod(M.Q)
Q1 = S.cmod({(a, b): {tuple(m): Fr(c) for m, c in A} for a, b, A in json.load(open(sys.argv[1]))})   # JSON from q_p51_kappa1.py
H = [S.cmod({0: M.padd(M.mono(n=tuple(1 if i == j else 0 for i in range(4))),
                       M.pmul(M.UJ[j], M.pD(M.ETA[j], j)))})[0] for j in range(4)]


def cK(C):
    out = {}
    for k, A in C.items():
        p = TERM[k[0]] - TERM[k[1]]
        z = S.padd(S.pmul(S.FF[0], S.pcov(A, p, 1), prune=True), S.pmul(S.FF[1], S.pcov(A, p, 0), prune=True))
        if z:
            out[k] = z
    return out


def D0modP(X):
    dX = {}
    for k, A in X.items():
        z = S.cmod({0: M.pbar({m: Fr(v if v < P // 2 else v - P) for m, v in A.items()})})[0]
        if z:
            dX[k] = z
    S.cadd_into(dX, S.cprod(Q, X)); S.cadd_into(dX, S.cprod(X, Q))
    return {k: v for k, v in dX.items() if v}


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
    return [{(a, b): {m: 1}} for a in range(32) for b in range(32)
            for m in harmonic_all(TERM[a] - TERM[b], y) if TERM[a] - TERM[b] + bin(m[9]).count('1') == deg]


IMG = {}


def img(y):
    if y not in IMG:
        v = [Bd.flat(Bd.DP(x, 1)) for x in basis_chi(1, y)]
        IMG[y] = (v, Bd.rank(v))
        print(f"    [character {y:04b}: degree-1 dim {len(v)}, boundary rank {IMG[y][1]} ({time.time()-t0:.0f}s)]",
              flush=True)
    return IMG[y]


def split(C):
    out = {}
    for k, A in C.items():
        for m, c in A.items():
            out.setdefault(m[4], {}).setdefault(k, {})[m] = c
    return out


# tangents
tang = []
for j in range(4):
    cov = {k: z for k, A in Q.items() for z in [S.pcov(A, TERM[k[0]] - TERM[k[1]], j)] if z}
    for c in (1, P - 1, INV2, P - INV2):
        X = {}
        S.cadd_into(X, cov)
        S.cadd_into(X, {(i, i): S.pscale(S.FF[j], c * WEIGHT[i]) for i in range(32)})
        if not D0modP(X):
            tang.append((f"translation {j}", X)); break
    tang.append((f"flat twist {j}", {(i, i): dict(S.FF[j]) for i in range(32)}))
import q_p51_hm as hm  # noqa: E402
import sympy  # noqa: E402
Dm = hm.build('pivot')
for a, eps in [(0, (0, 0, 0, 0)), (1, (1, 0, 0, 0)), (2, (0, 1, 1, 0)), (3, (1, 1, 1, 1)), (4, (0, 0, 1, 1))]:
    out = {}
    for kk, Mx in enumerate(Dm):
        for i in range(Mx.rows):
            for jj in range(Mx.cols):
                c = int(sympy.expand(Mx[i, jj]).coeff(hm.v[a]))
                if c:
                    out[(M.START[kk + 1] + i, M.START[kk] + jj)] = {tuple(eps) + (0, 0, 0, 0, 0, 0): c % P}
    if not D0modP(out):
        tang.append((f"coef a={a} eps={eps}", out))
print(f"{len(tang)} D_0-closed tangents ({time.time()-t0:.0f}s)", flush=True)

ref_path = pathlib.Path('p51_supplement/data/reference_numeric_4_1.json')
ref = {}
for a, b, Pp in json.loads(ref_path.read_text()):      # data only
    z = {tuple(m): S.tomod(Fr(c)) for m, c in Pp}
    z = {m: c for m, c in z.items() if c}
    if z:
        ref[(a, b)] = z
bad, strong = [], []
for idx, (name, X) in enumerate(tang):
    Xin = {}
    for part in (cK(X), S.cprod(Q1, X, prune=True), S.cprod(X, Q1, prune=True), S.cprod(X, X, prune=True)):
        S.cadd_into(Xin, part)
    W = {k: v for k, v in S.projection_series(Xin, 2, Q).items() if v}
    n = sum(map(len, W.values()))
    print(f"{name}: P_D dO_2 {n} monomials ({time.time()-t0:.0f}s)", flush=True)
    for y, V in sorted(split(W).items()):
        v, r = img(y)
        coc = not Bd.DP(V, 2); rk = Bd.rank(v + [Bd.flat(V)])
        extra = ""
        if y == 0:
            extra = f"; Psi(Reynolds) = {Bd.sgn(Bd.psi({k: {mm: c * s for m, c in A.items() for mm, s in Bd.reynolds(m).items()} for k, A in V.items()}))}"
        print(f"   character {y:04b}: {sum(map(len, V.values()))} monomials; cocycle {coc}; rank {r} -> {rk}{extra}",
              flush=True)
        if not (coc and rk == r):
            bad.append((name, y))
    if n:
        strong.append(name)
v0, r0 = img(0)
Vc = {}
S.cadd_into(Vc, ref)
rc = Bd.rank(v0 + [Bd.flat(Vc)])
print(f"detection control: reference P_D O_2(u) in character 0000 raises rank {r0} -> {rc}")
print(f"non-zero projected changes: {len(strong)} of {len(tang)}; failures: {bad}")
assert rc == r0 + 1
print("ALL ASSERTIONS PASS" if not bad else "RED FLAG: non-exact change", f"({time.time()-t0:.0f}s)")
