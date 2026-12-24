#!/usr/bin/env python3
"""Direct test of paper 51 §2 'for every first lift' on GENUINELY DIFFERENT (non-gauge) lifts:
Q_1 -> Q_1 + X with X a D_0-closed honest family tangent (translations along factor j, flat twists F_j id, and
D_0-closed coefficient variations).  The change
  dO_2 = d_1 X + mu_1(Q,X) + mu_1(X,Q) + Q_1 X + X Q_1 + X^2
must have Psi = 0 on its Gamma x K-invariant part, and that part must be exact (in the invariant boundary span).
Mod P at (4,1); pruning as in q_p51_second (provably safe).  Control: Delta + non-closed class fires."""
import itertools
import sys
import time
from fractions import Fraction as Fr

import q_p51_second as S
import q_p51_boundary as Bd

M = S.M
t0 = time.time()
TERM, WEIGHT, P, INV2 = S.TERM, S.WEIGHT, S.P, S.INV2
O = M.O1()
basis = M.ansatz()
PAPER = {(0, 27, -3, -1): -1, (0, 28, -4, -3): -1, (0, 29, -4, -1): 1, (0, 29, -3, -2): -1, (0, 30, -2, -1): -1,
         (0, 31, -4, -2): -1, (1, 27, -3, -1): -1, (1, 27, -2, -2): 2, (1, 28, -1, -1): 2, (1, 29, -4, -1): 1,
         (1, 30, -4, -4): 2, (1, 31, -4, -2): -1, (1, 31, -3, -3): 2}
Cp = M.cadd(*[M.cscale(Ck, Fr(PAPER[lab])) for lab, Ck in basis if lab in PAPER])
Q1f = M.cadd(M.lift(M.cscale(M.cmap(O, M.phom), -1), 1), M.lift(Cp, 1))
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


def mu1(A, B):
    out = {}
    S.cadd_into(out, S.cprod(S.ccov(A, 0), S.ccov(B, 1), prune=True))
    S.cadd_into(out, S.cprod(S.ccov(A, 1), S.ccov(B, 0), prune=True), -1)
    return {k: S.pscale(v, INV2) for k, v in out.items()}


def dO2(D):
    X = {}
    for part in (S.cprune(d1(D)), mu1(Q, D), mu1(D, Q), S.cprod(Q1, D, prune=True), S.cprod(D, Q1, prune=True),
                 S.cprod(D, D, prune=True)):
        S.cadd_into(X, part)
    return {k: v for k, v in S.projection_series(X, 2, Q).items() if v}


def D0modP(X):
    dX = {}
    for k, A in X.items():
        z = S.cmod({0: M.pbar({m: Fr(v if v < P // 2 else v - P) for m, v in A.items()})})[0]
        if z:
            dX[k] = z
    S.cadd_into(dX, S.cprod(Q, X)); S.cadd_into(dX, S.cprod(X, Q))
    return {k: v for k, v in dX.items() if v}


def inv_part(C):
    """Gamma-invariant (y = 0) part, then K-Reynolds average (unnormalised)"""
    out = {}
    for k, A in C.items():
        z = {}
        for m, c in A.items():
            if m[4]:
                continue
            for mm, s in Bd.reynolds(m).items():
                S.acc(z, mm, c * s)
        z = {m: c for m, c in z.items() if c % P}
        if z:
            out[k] = z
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
ncoef = 0
for a in range(5):
    for eps in itertools.product((0, 1), repeat=4):
        out = {}
        for kk, Mx in enumerate(Dm):
            for i in range(Mx.rows):
                for jj in range(Mx.cols):
                    c = int(sympy.expand(Mx[i, jj]).coeff(hm.v[a]))
                    if c:
                        out[(M.START[kk + 1] + i, M.START[kk] + jj)] = {tuple(eps) + (0, 0, 0, 0, 0, 0): c % P}
        if not D0modP(out):
            tang.append((f"coef a={a} eps={eps}", out)); ncoef += 1
print(f"{len(tang)} D_0-closed tangents ({ncoef} coefficient variations) ({time.time()-t0:.0f}s)", flush=True)

B1 = Bd.basis(1)
img = [Bd.flat(Bd.DP(x, 1)) for x in B1]
r0 = Bd.rank(img)
ctrl = next(x for x in B1 if Bd.DP(x, 1))
bad = []
for idx, (name, X) in enumerate(tang):
    W = dO2(X)
    V = inv_part(W)
    coc = not Bd.DP(V, 2); rk = Bd.rank(img + [Bd.flat(V)]); ps = Bd.psi(V)
    print(f"{name}: P_D dO_2 {sum(map(len, W.values()))} monomials, invariant part {sum(map(len, V.values()))}; "
          f"cocycle {coc}; rank {r0} -> {rk}; Psi = {Bd.sgn(ps)} ({time.time()-t0:.0f}s)", flush=True)
    if not (coc and rk == r0 and ps == 0):
        bad.append(name)
    if idx == 0:
        Xc = {}
        S.cadd_into(Xc, X); S.cadd_into(Xc, ctrl)
        Vc = inv_part(dO2(Xc))
        print(f"  control (X + non-closed class): cocycle {not Bd.DP(Vc, 2)}; rank {r0} -> "
              f"{Bd.rank(img + [Bd.flat(Vc)])}", flush=True)
print("non-exact invariant changes:", bad)
print("ALL ASSERTIONS PASS" if not bad else "FAILURES", f"({time.time()-t0:.0f}s)")
