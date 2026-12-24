#!/usr/bin/env python3
"""Swap sigma = (factor 0 <-> factor 1), with the Koszul sign on du: every first-order piece of paper 51's TW
deformation is sigma-ODD (as u = (B,0,pi) is: pi -> -pi, B -> -B), while Q is sigma-even.  Hence the first-order
Hochschild class has no sigma-even (polarized, D1 dzb2 + D2 dzb1) H^1(T) part; with the m-even line curvature
(m^2+15)F1F2 (no m-linear term, so no antisymmetric H^1(T) part) the class is (B,0,pi).
Control: the sigma-even combination F1 D2 + F2 D1 applied to Q is NOT sigma-odd."""
import q_p51_firstlift as M
from q_p51_boundary import act


def sig(C):
    out = {}
    for k, A in C.items():
        B = {}
        for m, c in A.items():
            mm, s = act(m, (1, 0, 2, 3))
            B[mm] = B.get(mm, 0) + s * c
        B = {m: c for m, c in B.items() if c}
        if B:
            out[k] = B
    return out


Q = M.Q
assert sig(Q) == Q, "Q not sigma-even"
for name, X in (("curvature diag(m^2+15)F1F2", {(i, i): M.pscale(M.pmul(M.FF[0], M.FF[1]), M.WEIGHT[i] ** 2 + 15)
                                                  for i in range(32)}),
                ("d1(Q)", M.d1(Q)), ("mu1(Q,Q)", M.mu1(Q, Q)), ("O1", M.O1())):
    assert sig(X) == M.cscale(X, -1), name + " not sigma-odd"
    print(f"{name}: sigma-odd ({sum(map(len, X.values()))} monomials)")
even = {}
for (t, b), P in Q.items():
    p = M.TERM[t] - M.TERM[b]
    z = M.padd(M.pmul(M.FF[0], M.pcov(P, p, 1)), M.pmul(M.FF[1], M.pcov(P, p, 0)))
    if z:
        even[(t, b)] = z
assert sig(even) != M.cscale(even, -1) and sig(even) == even
print("control: (F1 D2 + F2 D1) Q is sigma-even, not odd")
print("ALL ASSERTIONS PASS")
