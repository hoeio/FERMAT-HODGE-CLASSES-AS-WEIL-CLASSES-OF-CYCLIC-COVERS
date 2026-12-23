#!/usr/bin/env python3
"""rank Xi on the split quartic-CM eightfold for ch of a codim-2 STRUCTURE SHEAF O_Z with flat ch:
ch_0 = ch_1 = 0, ch_2 = [Z] = w_c + N*theta^2/2, higher ch_k in the flat ring (products of theta's and w).
Controls reuse q_weil8_rank (ch = 1 -> 28, e^theta + w_c -> 104)."""
from fractions import Fraction as F
from q_weil8_rank import W, add, theta, wedge, rank_xi  # noqa
from q_weak_rank import exp_class  # noqa

G = 8
one = {((), ()): F(1)}
assert rank_xi(one, "control ch = 1") == 28
th, th2 = theta(1, 2), theta(2, 7)
w = add(W['s1'], W['s1b'], W['s2'], W['s2b'], coeffs=[1, 1, 3, 3])
assert rank_xi(add(exp_class(th, G), w), "control e^theta + w_c") == 104
t2 = wedge(th, th)
cases = {
    "ch2 = w + theta^2":                      add(w, t2),
    "w + theta^2 + theta w":                  add(w, t2, wedge(th, w)),
    "w + theta^2 + theta w + w^2":            add(w, t2, wedge(th, w), wedge(w, w)),
    "w + th^2 + th3 + th w + th^4 + th^2 w + w^2": add(w, t2, wedge(t2, th), wedge(th, w),
                                                     wedge(t2, t2), wedge(t2, w), wedge(w, w)),
    "w + th^2 + th' w + w^2 (two NS classes)": add(w, t2, wedge(th2, w), wedge(w, w)),
    "w + th th' + th w + th' w + w^2":        add(w, wedge(th, th2), wedge(th, w), wedge(th2, w), wedge(w, w)),
}
res = {k: rank_xi(v, k) for k, v in cases.items()}
assert max(res.values()) <= 112, res          # Griffiths bound (q_xi_eightfold.md Q1)
print("max over structure-sheaf ch:", max(res.values()))
print("ALL ASSERTIONS PASS")
