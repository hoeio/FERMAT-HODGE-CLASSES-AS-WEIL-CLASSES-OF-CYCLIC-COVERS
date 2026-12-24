#!/usr/bin/env python3
"""Strong internal test of paper 51 §5 (14) in the actual u-problem, with the full 80,001-monomial first lift.
A degree-0 cochain g (character {1,2}, K-invariant, endpoint-regular) gives the isomorphic first-order object
Q_1 -> Q_1 + Delta, Delta = D_0 g (isomorphism 1 + t g).  By (14) the second-order class cannot change, so
  dO_2 = d_1 Delta + mu_1(Q,Delta) + mu_1(Delta,Q) + Q_1 Delta + Delta Q_1 + Delta^2
must have ZERO class: P_D dO_2 is a D_P-cocycle in the span of the boundaries, Psi(P_D dO_2) = 0.  This exercises
d_1, mu_1, the projection series and the comparison of isomorphic curved objects with a non-trivial Q_1.
Control that must fire: Delta' = Delta + (one lifted ansatz column, not D_0-closed) gives a non-zero class.
Run mod P = 2^61-1 at (g2,g3) = (4,1)."""
import sys
import time
ARGS = [a for a in sys.argv[1:] if not a.startswith("--")]
from fractions import Fraction as Fr

import q_p51_second as S
import q_p51_boundary as Bd

M = S.M
t0 = time.time()
TERM, WEIGHT, P = S.TERM, S.WEIGHT, S.P
INV2 = S.INV2

O = M.O1()
basis = M.ansatz()
PAPER = {(0, 27, -3, -1): -1, (0, 28, -4, -3): -1, (0, 29, -4, -1): 1, (0, 29, -3, -2): -1, (0, 30, -2, -1): -1,
         (0, 31, -4, -2): -1, (1, 27, -3, -1): -1, (1, 27, -2, -2): 2, (1, 28, -1, -1): 2, (1, 29, -4, -1): 1,
         (1, 30, -4, -4): 2, (1, 31, -4, -2): -1, (1, 31, -3, -3): 2}
Cp = M.cadd(*[M.cscale(Ck, Fr(PAPER[lab])) for lab, Ck in basis if lab in PAPER])
Q1f = M.cadd(M.lift(M.cscale(M.cmap(O, M.phom), -1), 1), M.lift(Cp, 1))
assert M.cadd(M.D0(Q1f, 1), O) == {}
print(f"u: Q_1 {sum(map(len, Q1f.values()))} monomials, D_0 Q_1 = -O_1 ({time.time()-t0:.0f}s)", flush=True)

MODE = ARGS[0] if ARGS else "bump:12"
def bumpf(j, lo, hi):        # endpoint factor for factor j: u_j if needed at 0, (1-u_j) if needed at 1
    out = M.mono()
    uj = M.mono(a=tuple(1 if i == j else 0 for i in range(4)))
    if lo:
        out = M.pmul(out, uj)
    if hi:
        out = M.pmul(out, M.padd(M.mono(), M.pscale(uj, -1)))
    return out


def gauge_poly(n01, x23):
    """K-invariant degree-0 character-{1,2} polynomial on a p = 0 entry: y0 y1 x0^n x1^n (k = -2 in factors 0,1)
    times 1 or x2 x3 (k = 0 in factors 2,3), with the endpoint factors regularity requires"""
    Pp = M.mono(n=(n01, n01, x23, x23), y=3)
    for j, (n, k) in enumerate(((n01, -2), (n01, -2), (x23, 0), (x23, 0))):
        Pp = M.pmul(Pp, bumpf(j, n < 0, n > k))
    assert M.endpoints_ok(Pp, 0)
    return Pp


if MODE.startswith("odd"):
    # sigma-odd gauge (sigma = swap of factors 0,1): Q_1 is sigma-odd, so only a sigma-odd g keeps Q_1 + D_0 g in
    # the symmetry class of the first lift, and then dO_2 lies in the invariant sector where O_2 lives.
    a, b = (int(v) for v in MODE.split(":")[1].split(","))
    ENTRY = (0, 0)
    u01 = M.pmul(M.mono(a=(1, 0, 0, 0)), M.mono(a=(0, 1, 0, 0)))
    if max(a, b) > -2:      # n > k = -2 in factor 0 or 1: also vanish at u = 1 (symmetrically in both factors)
        u01 = M.pmul(M.pmul(u01, bumpf(0, False, True)), bumpf(1, False, True))
    godd = M.pmul(M.padd(M.mono(n=(a, b, 0, 0), y=3), M.pscale(M.mono(n=(b, a, 0, 0), y=3), -1)), u01)
    assert M.endpoints_ok(godd, 0)
    GAUGES = [(f"{MODE} entry {e}", {e: godd}) for e in ((0, 0), (1, 1), (12, 12), (27, 27))]
elif MODE == "scan":
    GAUGES = [(f"entry {e} n01={n} x23={x}", {e: gauge_poly(n, x)})
              for e in ((0, 0), (1, 1), (0, 1), (12, 12), (27, 27), (2, 5))
              for n in (-3, -2, -1, 0) for x in (0, 1)]
else:
    kind, arg = MODE.split(":")
    if kind == "bump":
        ENTRY = int(arg)
        GAUGES = [(MODE, {(ENTRY, ENTRY): gauge_poly(-1, 0)})]
    else:
        ks = [int(k) for k in arg.split(",")]
        GAUGES = [(MODE, M.cmap(M.cadd(*[basis[k][1] for k in ks]), M.phom))]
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


def plus(A, B):
    out = {}
    S.cadd_into(out, A); S.cadd_into(out, B)
    return out


B1 = Bd.basis(1)
imgs = [Bd.DP(x, 1) for x in B1]
img = [Bd.flat(y) for y in imgs]
r0 = Bd.rank(img)
ctrl = next(x for x, y in zip(B1, imgs) if y)          # small degree-1 class with D_P x != 0: not closed
nontriv = 0
strong = []
ctrl_done = False
for gname, g in GAUGES:
    Delta = M.D0(g, 0)
    nd = sum(map(len, Delta.values()))
    if not nd:
        print(f"{gname}: Delta = 0 (trivial gauge, skipped)", flush=True)
        continue
    assert M.D0(Delta, 1) == {}
    nontriv += 1
    Y = dO2(S.cmod(Delta))
    coc = not Bd.DP(Y, 2); rk = Bd.rank(img + [Bd.flat(Y)]); ps = Bd.psi(Y)
    ny = sum(map(len, Y.values()))
    print(f"{gname}: Delta {nd} monomials; P_D dO_2 {ny} monomials; cocycle {coc}; rank {r0} -> {rk}; "
          f"Psi = {Bd.sgn(ps)} ({time.time()-t0:.0f}s)", flush=True)
    assert coc and rk == r0 and ps == 0, "RED FLAG: gauge-equivalent first lift changes the second-order class"
    if ny:
        strong.append(gname)
    if not ctrl_done:
        Yc = dO2(plus(S.cmod(Delta), ctrl))
        cc = not Bd.DP(Yc, 2); rc = Bd.rank(img + [Bd.flat(Yc)])
        print(f"  control (Delta + non-closed class): cocycle {cc}; rank {r0} -> {rc}", flush=True)
        assert (not cc) or rc > r0, "control did not fire"
        ctrl_done = True
print(f"{nontriv} non-trivial gauges, all with zero class; {len(strong)} with a NON-ZERO exact projected cochain: "
      f"{strong}")
print(f"ALL ASSERTIONS PASS ({time.time()-t0:.0f}s)")
