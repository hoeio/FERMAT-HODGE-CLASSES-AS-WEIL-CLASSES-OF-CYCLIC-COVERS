#!/usr/bin/env python3
# WITHDRAWN AS EVIDENCE: [P str O_2] = 0 is forced by flip characters alone; see q_p51_str2_vacuity.py.
"""Is the vanishing of the order-t^2 trace part an absence or a cancellation?
Compute the DIAGONAL entries (a,a) of each term of O_2 BEFORE the projection series, and their harmonic
projection.  The cheap terms (d2Q, d1Q1, mu1(Q,Q1), mu1(Q1,Q), mu2(Q,Q)) are done in full; the expensive
Q1^2 is done row by row, keeping only the (a,a) entry, so memory stays low.
Necessary condition being tested: [P str O_2] = 0 in H^2(O), since the model's central curvature -tB_0 has
no t^2 term and F has non-zero rank.  Set P51_SMALL_ONLY=1 to skip Q1^2."""
import os
import time
from fractions import Fraction as Fr

import q_p51_second as S

M = S.M
TERM, WEIGHT, P, INV2, INV8 = S.TERM, S.WEIGHT, S.P, S.INV2, S.INV8
t0 = time.time()
O = M.O1()
basis = M.ansatz()
PAPER = {(0, 27, -3, -1): -1, (0, 28, -4, -3): -1, (0, 29, -4, -1): 1, (0, 29, -3, -2): -1, (0, 30, -2, -1): -1,
         (0, 31, -4, -2): -1, (1, 27, -3, -1): -1, (1, 27, -2, -2): 2, (1, 28, -1, -1): 2, (1, 29, -4, -1): 1,
         (1, 30, -4, -4): 2, (1, 31, -4, -2): -1, (1, 31, -3, -3): 2}
Cp = M.cadd(*[M.cscale(Ck, Fr(PAPER[lab])) for lab, Ck in basis if lab in PAPER])
Q1f = M.cadd(M.lift(M.cscale(M.cmap(O, M.phom), -1), 1), M.lift(Cp, 1))
assert M.cadd(M.D0(Q1f, 1), O) == {}
Q = S.cmod(M.Q); Q1 = S.cmod(Q1f)
V0 = S.pscale(S.pmul(S.FF[0], S.cmod({0: M.padd(M.mono(n=(0, 1, 0, 0)), M.pmul(M.UJ[1], M.pD(M.ETA[1], 1)))})[0]), 15)
V1 = S.pscale(S.pmul(S.cmod({0: M.padd(M.mono(n=(1, 0, 0, 0)), M.pmul(M.UJ[0], M.pD(M.ETA[0], 0)))})[0], S.FF[1]), 15)
DF = [S.pD(S.FF[0], 0), S.pD(S.FF[1], 1)]


def d1(C):
    out = {}
    for (t, b), A in C.items():
        p = TERM[t] - TERM[b]
        z = S.padd(S.pmul(S.FF[0], S.pcov(A, p, 1)), S.pscale(S.pmul(S.FF[1], S.pcov(A, p, 0)), -1))
        z = S.pscale(z, -(WEIGHT[t] + WEIGHT[b]) * INV2)
        if z:
            out[(t, b)] = z
    return out


def d2(C):
    out = {}
    for (t, b), A in C.items():
        p = TERM[t] - TERM[b]
        z = S.padd(S.pmul(V0, S.pcov(A, p, 0)), S.pmul(V1, S.pcov(A, p, 1)))
        sec = S.padd(S.pmul(DF[0], S.pcov(S.pcov(A, p, 1), p, 1)), S.pmul(DF[1], S.pcov(S.pcov(A, p, 0), p, 0)))
        z = S.padd(z, S.pscale(sec, -(WEIGHT[t] - WEIGHT[b]) * INV8))
        if z:
            out[(t, b)] = z
    return out


def mu1(A, B, rows=None):
    out = {}
    S.cadd_into(out, S.cprod(S.ccov(A, 0), S.ccov(B, 1), prune=True, rows=rows))
    S.cadd_into(out, S.cprod(S.ccov(A, 1), S.ccov(B, 0), prune=True, rows=rows), -1)
    return {k: S.pscale(v, INV2) for k, v in out.items()}


def mu2(A, B):
    out = {}
    S.cadd_into(out, S.cprod(S.ccov(S.ccov(A, 0), 0), S.ccov(S.ccov(B, 1), 1), prune=True))
    S.cadd_into(out, S.cprod(S.ccov(S.ccov(A, 0), 1), S.ccov(S.ccov(B, 0), 1), prune=True), -2)
    S.cadd_into(out, S.cprod(S.ccov(S.ccov(A, 1), 1), S.ccov(S.ccov(B, 0), 0), prune=True))
    return {k: S.pscale(v, INV8) for k, v in out.items()}


def diag(C):
    return {k: v for k, v in C.items() if k[0] == k[1] and v}


def strace(C):
    out = {}
    for (t, s), Pp in C.items():
        if t == s:
            for m, c in Pp.items():
                S.acc(out, m, c * (-1) ** TERM[t])
    return {m: c for m, c in out.items() if c % P}


# lemma check: str of a graded commutator vanishes, and X odd => X^2 = 1/2 [X,X], so str(X^2) = 0.
# This is what makes the Q1^2 term's trace vanish without computing it.
import random
random.seed(11)
import q_p51_boundary as Bd
bad2 = 0
for X in random.sample(Bd.basis(1), 25):
    if strace(S.cprod(X, X)):
        bad2 += 1
mix = {}
for X in random.sample(Bd.basis(1), 6):
    S.cadd_into(mix, X)
print(f"  lemma: str(X^2) = 0 on 25 random odd cochains: {bad2 == 0}; on their sum: "
      f"{not strace(S.cprod(mix, mix))} ({time.time()-t0:.0f}s)", flush=True)
print(f"  lemma: str(Q1^2) = 0 predicted; str([Q,Q1]) = 0: "
      f"{not strace(S.cadd_into({}, S.cprod(Q, Q1)) or {}) if False else 'see per-term below'}", flush=True)

pre = {}
for name, X in (("d2Q", d2(Q)), ("d1Q1", d1(Q1)), ("mu1(Q,Q1)", mu1(Q, Q1)), ("mu1(Q1,Q)", mu1(Q1, Q)),
                ("mu2(Q,Q)", mu2(Q, Q))):
    d = diag(X)
    S.cadd_into(pre, d)
    st = strace(d)
    print(f"  {name}: {len(d)} diagonal entries, {sum(map(len, d.values()))} monomials; "
          f"own str: {len(st)} monomials ({time.time()-t0:.0f}s)", flush=True)
if not os.environ.get('P51_SMALL_ONLY'):
    for a in sorted({k[0] for k in Q1}):
        X = S.cprod(Q1, Q1, prune=True, rows={a})
        d = {k: v for k, v in X.items() if k == (a, a) and v}
        S.cadd_into(pre, d)
        print(f"  Q1^2 diagonal ({a},{a}): {sum(map(len, d.values()))} monomials ({time.time()-t0:.0f}s)",
              flush=True)
        del X
pre = {k: v for k, v in pre.items() if v}


st_pre = strace(pre)
st_proj = S.pproj(st_pre, 0) if st_pre else {}
print(f"BEFORE projection: diagonal entries {sorted(pre)}, {sum(map(len, pre.values()))} monomials; "
      f"str has {len(st_pre)} monomials", flush=True)
print(f"[P str O_2] = {st_proj} -> zero: {not st_proj} ({time.time()-t0:.0f}s)")
print("verdict:", "ABSENCE (no diagonal support at all)" if not pre else
      ("CANCELLATION in str" if not st_pre else
       ("CANCELLATION under P" if not st_proj else "NON-ZERO: inconsistency")))
