#!/usr/bin/env python3
# WITHDRAWN AS EVIDENCE: [P str O_2] = 0 is forced by flip characters alone; see q_p51_str2_vacuity.py.
"""Validate the lemma behind q_p51_str2.py and calibrate how much that test proves.
(a) str[Q,X] = 0 on random cochains X of degree 1 and 2 (the lemma that gives str(P_D O_2) = P str O_2).
(b) Could P_D O_2 have had diagonal support?  A harmonic degree-2 monomial on a diagonal entry (p = 0)
    needs exactly two factors with (y=1, n=-1, du) and two with (y=0, n=0): the F1F2 shape, character {1,2}.
    Count the diagonal columns of the invariant degree-2 basis, and test whether the diagonal F1F2 cochain
    is a D_P-cocycle and whether it is a D_P-boundary.  If it is not a boundary, a non-zero trace part would
    have been a visible inconsistency, so the vanishing in q_p51_str2.py has content.
NOTE (corrected): basis(2) is the y = 0 sector used for H^2, and a diagonal degree-2 harmonic monomial
needs two factors with (y=1, n=-1, du) and two with (y=0, n=0), i.e. y != 0.  So "0 diagonal columns"
below is expected and is NOT what the test rests on.  What it rests on is that q_p51_second.py computes
every one of the 32x32 entries in every character, diagonal ones included: see q_p51_str2_pre.py, where
the diagonal entries of O_2 before projection carry 72,214 monomials whose supertrace cancels exactly.
"""
import random
import time

import q_p51_boundary as Bd
import q_p51_second as S

M = S.M
TERM, P = S.TERM, S.P
t0 = time.time()
Q = S.cmod(M.Q)


def strace(C):
    out = {}
    for (t, s), Pp in C.items():
        if t == s:
            for m, c in Pp.items():
                S.acc(out, m, c * (-1) ** TERM[t])
    return {m: c for m, c in out.items() if c % P}


random.seed(7)
for deg in (1, 2):
    basis = Bd.basis(deg)
    bad = 0
    for X in random.sample(basis, 40):
        br = {}
        S.cadd_into(br, S.cprod(Q, X))
        S.cadd_into(br, S.cprod(X, Q), -(-1) ** deg)
        if strace(br):
            bad += 1
    print(f"(a) degree {deg}: str[Q,X] = 0 on 40 random invariant cochains: {bad == 0} "
          f"({time.time()-t0:.0f}s)", flush=True)

B2 = Bd.basis(2)
diag2 = [x for x in B2 if all(k[0] == k[1] for k in x)]
print(f"(b) invariant degree-2 basis: {len(B2)} columns, of which {len(diag2)} are supported on diagonal "
      f"entries only", flush=True)
F01h = S.cmap({(0, 0): S.pmul(S.FF[0], S.FF[1])}, S.pproj)
D = {(i, i): dict(F01h[(0, 0)]) for i in range(32)}
Dsingle = {(0, 0): dict(F01h[(0, 0)])}
B1 = Bd.basis(1)
img = [Bd.flat(Bd.DP(x, 1)) for x in B1]
r0 = Bd.rank(img)
for name, C in (("diagonal F1F2 on all 32 entries", D), ("F1F2 on entry (0,0) only", Dsingle)):
    coc = not Bd.DP(C, 2)
    rk = Bd.rank(img + [Bd.flat(C)])
    print(f"    {name}: str non-zero {bool(strace(C))}; D_P-cocycle {coc}; "
          f"boundary rank {r0} -> {rk} (boundary: {rk == r0})", flush=True)
print(f"done ({time.time()-t0:.0f}s)")
