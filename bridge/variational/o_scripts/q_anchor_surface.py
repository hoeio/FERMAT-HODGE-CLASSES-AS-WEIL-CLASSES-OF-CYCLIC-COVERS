#!/usr/bin/env python3
"""rank Xi for O_S, S a SURFACE in the split quartic-CM eightfold (codim 6): ch = ch_6 + ch_7 + ch_8,
ch_6 = [S] = w*theta^4 + N*theta^6 (Lefschetz image of the Weil class plus a positive multiple of theta^6)."""
from fractions import Fraction as F
from q_weil8_rank import W, add, theta, wedge, rank_xi  # noqa

def pw(a, k):
    r = {((), ()): F(1)}
    for _ in range(k):
        r = wedge(r, a)
    return r

th, th2 = theta(1, 2), theta(2, 7)
w = add(W['s1'], W['s1b'], W['s2'], W['s2b'], coeffs=[1, 1, 3, 3])
cases = {
    "[S] = w th^4 + th^6":                 add(wedge(w, pw(th, 4)), pw(th, 6)),
    "+ ch7 = th^7 + w th^5":               add(wedge(w, pw(th, 4)), pw(th, 6), pw(th, 7), wedge(w, pw(th, 5))),
    "+ ch8 = th^8":                        add(wedge(w, pw(th, 4)), pw(th, 6), pw(th, 7), pw(th, 8)),
    "[S] = w th^2 th'^2 + th^3 th'^3":     add(wedge(w, wedge(pw(th, 2), pw(th2, 2))), wedge(pw(th, 3), pw(th2, 3))),
    "[S] = w^2 th^2 + th^6 (w^2 part)":    add(wedge(wedge(w, w), pw(th, 2)), pw(th, 6)),
    "control: [pt] = th^8 only":           pw(th, 8),
}
res = {k: rank_xi(v, k) for k, v in cases.items()}
assert res["control: [pt] = th^8 only"] == 28 and max(res.values()) <= 112
print("ALL ASSERTIONS PASS")
