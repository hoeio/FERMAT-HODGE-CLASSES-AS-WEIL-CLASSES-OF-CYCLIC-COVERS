#!/usr/bin/env python3
"""H^2(O) component of the first-order class of paper 51's TW deformation, via the supertrace.
str: Hom complex -> TW complex of O is a chain map (str [Q, X] = 0), so a first lift (D_0 Q_1 = -O_1) forces
[P str O_1] = 0 in H^2(O).  With gerbe constant b in place of 15 (B = (b/2) iota_pi theta^2), the diagonal
curvature is (m^2 + b) F1F2 and str diag = sum (-1)^i r_i (m_i^2 + b) F1F2 = (2b - 30) F1F2.
Check: [P str O_1(b)] = 0 exactly for b = 15 and != 0 for b = 14, 16 (wrong B: control that must fire)."""
from fractions import Fraction as Fr
import q_p51_firstlift as M

F01 = M.pmul(M.FF[0], M.FF[1])


def O1(b):
    curv = {(i, i): M.pscale(F01, M.WEIGHT[i] ** 2 + b) for i in range(32)}
    return M.cadd(curv, M.d1(M.Q), M.mu1(M.Q, M.Q))


def str_(C):
    out = {}
    for (t, s), P in C.items():
        if t == s:
            out = M.padd(out, M.pscale(P, (-1) ** M.TERM[t]))
    return out


for name, X in (("d1(Q)", M.d1(M.Q)), ("mu1(Q,Q)", M.mu1(M.Q, M.Q))):
    print(f"P str {name} =", M.pproj(str_(X), 0))
res = {}
for b in (15, 14, 16):
    c = M.pproj(str_(O1(b)), 0)
    res[b] = c
    print(f"b = {b}: [P str O_1] =", c, " (F1F2 harmonic rep:", M.pproj(F01, 0), ")")
assert res[15] == {} and res[14] and res[16]
assert M.padd(res[14], M.pscale(M.pproj(F01, 0), 2)) == {}     # (2b - 30) F1F2 at b = 14
print("ALL ASSERTIONS PASS: H^2(O) part of the class is consistent only with B = (15/2) iota_pi theta^2")
