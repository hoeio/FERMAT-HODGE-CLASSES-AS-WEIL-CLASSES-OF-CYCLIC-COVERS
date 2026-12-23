#!/usr/bin/env python3
"""Is the lower bound 24 |d_K| for int w^4 attained on carrier (c)?  Candidates: c = 1/sqrt21 on Lambda_sat,
c = 1/(2 sqrt21) on Lambda_img (where a' has index 16 over d_K^{-1}).  Membership c in a' <=> every
coefficient Tr(c det_K(f_S)) is an integer; then int w_c^4 = 24 kappa' N(c)."""
import json, sys
from fractions import Fraction as F
import sympy as sp
sys.path.insert(0, '.')
import glue_H4_general as G
from weil_true_lattice import Quartic
J = json.load(open('../../../lattice_Aprime_c.json'))
K = Quartic(J['K']['minpoly_high_first'], J['K']['conj_theta'])
r21 = tuple(F(sp.Rational(x).p, sp.Rational(x).q) for x in J['K']['special']['sqrt(21)']['theta_coords'])
assert K.mul(r21, r21) == (F(21), F(0), F(0), F(0))
inv = lambda a: tuple(F(x) for x in sp.Matrix(K.mulmat(a)).inv()[:, 0])   # a^{-1} = first column of M_a^{-1}
c_sat = inv(r21); c_img = tuple(x / 2 for x in c_sat)
for which, c in [('sat', c_sat), ('img', c_img)]:
    order, rel = G.run('../../../lattice_Aprime_c.json', which)
    om = [tuple(F(x) for x in w) for w in J['K']['integral_basis']]
    omM = sp.Matrix(4, 4, lambda i, j: sp.Rational(om[j][i].numerator, om[j][i].denominator))
    x = rel.inv() * (omM.inv() * sp.Matrix([sp.Rational(v.numerator, v.denominator) for v in c]))
    member = all(t.is_integer for t in x)
    # does c generate a'?  index of c O_K in a' = N(c)/N(a')
    Nc = K.norm(c); Na = abs(rel.det())
    print(f"  {which}: c in a'? {member};  N(c) = {Nc};  N(a') = {Na};  c generates a'? {member and F(Nc) == F(int(sp.Rational(Na).p), int(sp.Rational(Na).q))}")
    assert member
print("ALL ASSERTIONS PASS")
