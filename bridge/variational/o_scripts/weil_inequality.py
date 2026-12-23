#!/usr/bin/env python3
"""The intrinsic form of the '8/35' invariant: an inequality.

Section 7's decomposition over the two real places rho_1, rho_2 of K^+ gives, for nu = c cbar,
    q(c) := int w_c^2 theta^4 = 2 (k1 P2 rho_1(nu) + k2 P1 rho_2(nu)),
    Q(c) := int w_c^4         = 24 k1 k2 rho_1(nu) rho_2(nu),
    T    := int theta^8       = 70 P1 P2,
so by AM-GM   q(c)^2 >= (1/105) Q(c) T,   with equality iff k1 P2 rho_1(nu) = k2 P1 rho_2(nu).
The model of weil_intersections.py has equality at c = 1, because delta^4 det(phi) is rational there.
TEST: twist the first hyperbolic plane of phi by u in K^+ (u irrational).  Then c = 1 must give strict
inequality, and some c must restore equality (prediction: c = u' or c = u, u' = Galois conjugate)."""
from fractions import Fraction as F
from weil_intersections import CMquart, WeilData, wedge, top2, top3, power

class TwistedWeil(WeilData):
    def __init__(self, Kf, n, u):
        super().__init__(Kf, n); self.u = u
    def phi(self, x, y):
        Kf = self.Kf; tot = self.zero
        for i in range(0, self.n, 2):
            scale = self.u if i == 0 else Kf.one()
            for (a, b) in ((i, i+1), (i+1, i)):
                term = Kf.mul(Kf.mul(scale, x[a]), Kf.conj(y[b]))
                tot = tuple(p+q for p, q in zip(tot, term))
        return tot

Kf = CMquart(33, 3, 0)
def ratio(Wd, c, th, t4, T):
    w = Wd.weil(c); q = top3(w, w, t4, Wd.N); Q = top2(wedge(w, w), wedge(w, w), Wd.N)
    return F(q*q) / (F(Q) * T) * 105, q, Q
ok = True
for label, u in [("untwisted (model)", (F(1), F(0), F(0), F(0))),
                 ("twist u = 2 + s/3", (F(2), F(1, 3), F(0), F(0)))]:
    Wd = TwistedWeil(Kf, 4, u); th = Wd.theta(Kf.one()); t4 = power(th, 4); T = top2(t4, t4, Wd.N)
    up = (u[0], -u[1], F(0), F(0))
    print(f"--- {label}:  int theta^8 = {T}")
    best = None
    for cl, c in [("1", Kf.one()), ("s", (F(0), F(1), F(0), F(0))), ("u", u), ("u'", up), ("1+t", (F(1), F(0), F(1), F(0)))]:
        r, q, Q = ratio(Wd, c, th, t4, T)
        print(f"    c = {cl:4s}: 105 q^2/(Q T) = {r}  = {float(r):.6f}   {'EQUALITY' if r == 1 else ''}")
        ok &= (r >= 1)
        best = r if best is None else min(best, r)
    print(f"    minimum over tested c: {best}")
assert ok
print("inequality q^2 >= Q T / 105 holds in every tested case;  ALL ASSERTIONS PASS")
