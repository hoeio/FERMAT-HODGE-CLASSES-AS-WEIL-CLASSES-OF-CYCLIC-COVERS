"""Twisted classes in the secant space B on an abelian fourfold with real quadratic multiplication.

A rational class v in B is *twisted-integral* if e^{-gamma} v is in H^ev(X,Z) for some gamma in H^2(X,Q)
(the twisted Chern character of a sheaf on the gerbe of gamma lies in e^gamma H^ev(X,Z)).  chi(v,v) is
invariant under v -> e^gamma v, so the question is the minimum of chi on twisted-integral nonzero v.
Builds on ../p_scripts/p_core.py (exact model of B on a lattice).  Rational forms are dicts {mask: Fraction}.
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "p_scripts"))
from p_core import *
from fractions import Fraction as Fr

def rw(x, y):
    """wedge of rational forms"""
    out = {}
    for ma, ca in x.items():
        for mb, cb in y.items():
            if ma & mb: continue
            c = ca*cb*sign(ma, mb); m = ma | mb
            out[m] = out.get(m, Fr(0)) + c
    return {m: c for m, c in out.items() if c != 0}
def deg(x, k): return {m: c for m, c in x.items() if bin(m).count("1") == k}
def dual(x): return {m: (c if bin(m).count("1") % 4 == 0 else -c) for m, c in x.items()}
def expo(g, sgn=1):
    """exp(sgn*g) for a rational 2-form g"""
    out = {0: Fr(1)}; t = {0: Fr(1)}
    for k in range(1, 5):
        t = {m: c*sgn/k for m, c in rw(t, g).items()}
        out = rlin((1, out), (1, t))
    return out
def isint(x): return all(c.denominator == 1 for c in x.values())

class TModel:
    def __init__(s, Mo, cs):
        s.Mo = Mo; A = Mo.A; Mo.cs = cs
        T1 = {}
        for i in range(8):
            for j in range(i+1, 8):
                c = psi(A, Mo.cs, Mo.basis[i], Mo.basis[j])
                if c != ZERO: T1[(1 << i) | (1 << j)] = c
        s.T1 = T1
        s.X = Mo.I * A.nm(Mo.q)                 # chi(c1c2)/4 = I Nm(q)
    def theta(s, m):
        """Theta_m = m_1 Theta_1 + m_2 Theta_2 (rational 2-form)"""
        A = s.Mo.A; y = fmul(A, m, s.T1)
        return s.Mo.rat(lin((1, y), (1, fconj(A, y))))
    def v(s, a, b, m):
        Mo = s.Mo
        return rlin((Fr(a), Mo.c1c2), (Fr(b), Mo.t1t2), (1, Mo.wm(m)))
    def chi_formula(s, a, b, m):
        A, q, I = s.Mo.A, s.Mo.q, s.Mo.I
        return 4*I*(A.nm(q)*a*a + b*b + A.tr(A.mul(A.conj(q), A.mul(m, m))))
