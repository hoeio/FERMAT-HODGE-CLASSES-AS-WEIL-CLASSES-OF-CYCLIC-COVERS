#!/usr/bin/env python3
"""Paper 51 (rStation, v3): F = f^*H (x) L^{-5} on E^4, ch(F) = e^{s theta} + e^{-s theta}, s^2 = -15 (rational:
ch = 2 - 15 theta^2 + (225/12) theta^4). Rank of Xi, its kernel, and whether a gerby kernel vector over pi = D1^D2
with NO H^1(T) part exists (paper's u = (B, 0, pi), eq. (3))."""
from fractions import Fraction as F
from q_weak_rank import oneone, ch_from_coeffs, hh2_images, matrix_of, kernel, rank_of  # noqa

g = 4
theta = oneone([[1 if i == j else 0 for j in range(g)] for i in range(g)], g)
ch = ch_from_coeffs([F(2), F(0), F(-30), F(0), F(450)], theta, g)   # a_k = s^k + (-s)^k
r = rank_of(ch, g)[0]
_, lab = hh2_images(ch, g)
K = kernel(ch, g)
print(f"rank Xi = {r} / 28, ker = {len(K)}")
assert r == 12 and len(K) == 16
# kernel vectors whose T1 part vanishes and whose T2 part is pi = d0^d1 only
iT2 = [i for i, l in enumerate(lab) if l.startswith("T2")]
iT1 = [i for i, l in enumerate(lab) if l.startswith("T1")]
iO2 = [i for i, l in enumerate(lab) if l.startswith("O2")]
import sympy as sp
Km = sp.Matrix([[k[i] for i in range(len(lab))] for k in K]).T      # columns = kernel basis
pi_idx = lab.index("T2[0,1]")
# solve: combination c with T1-part 0, T2 part = e_{pi}
A = sp.Matrix.vstack(Km.extract(iT1, list(range(Km.cols))), Km.extract(iT2, list(range(Km.cols))))
rhs = sp.Matrix([0] * len(iT1) + [1 if i == pi_idx else 0 for i in iT2])
sol, params = A.gauss_jordan_solve(rhs)
sol = sol.subs({p: 0 for p in params})
u = Km * sol
print("u = (B, 0, pi) exists in ker Xi; its O2 (gerby) part:", {lab[i]: u[i] for i in iO2 if u[i] != 0})
assert all(u[i] == 0 for i in iT1) and u[pi_idx] == 1
# the T2-projection of the kernel
print("rank of ker -> wedge^2 T:", sp.Matrix([[k[i] for i in iT2] for k in K]).rank())
# ch of the HM line complex: weights (-5,-3,-1,1), ranks (2,10,15,5), alternating
x = sp.symbols('x')
lc = sp.series(2*sp.exp(-5*x) - 10*sp.exp(-3*x) + 15*sp.exp(-x) - 5*sp.exp(x), x, 0, 5).removeO()
coeffs = [sp.factorial(k) * lc.coeff(x, k) for k in range(5)]
print("line complex ch coefficients (basis theta^k/k!):", coeffs)
assert coeffs == [2, 0, -30, 0, 450]
print("ALL ASSERTIONS PASS")
