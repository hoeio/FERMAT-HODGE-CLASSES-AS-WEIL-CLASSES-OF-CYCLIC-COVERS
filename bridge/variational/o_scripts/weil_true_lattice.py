#!/usr/bin/env python3
"""Integral Weil classes and their intersection numbers on the TRUE lattices of the carriers (b), (d),
from Hodge5's lattice_Aprime_{b,d}.json (conventions in bridge/variational/lattice_Aprime.md).

Lambda = (+)_i O_K w_i, Z-basis e_{4i+a} = omega_a w_i.  So the K-coordinates of e_{4i+a} are omega_a in
slot i, and for j_0<j_1<j_2<j_3 with j_k = 4k + a_k (distinct slots force this ordering)
     w_c(e_{j_0},...,e_{j_3}) = Tr_{K/Q}( c * omega_{a_0} omega_{a_1} omega_{a_2} omega_{a_3} ),
and every other coefficient is 0.  Hence  W_K cap H^4(A,Z) = { w_c : c in (O_K)^dual = d_K^{-1} }.
theta is the 2-form of E.  Orientation: int theta^8 > 0.
Checks: (a) int w theta^6-monomials = 0; Q(c) = 24 kappa N(c); the inequality q^2 >= Q T/105.
"""
import json, sys
from fractions import Fraction as F
from itertools import product
import sympy as sp
from weil_intersections import wedge, top2, top3, power

class Quartic:
    """K = Q(th), minimal polynomial x^4 + p3 x^3 + p2 x^2 + p1 x + p0; elements = 4 rationals."""
    def __init__(self, minpoly_high_first, conj_theta):
        one, p3, p2, p1, p0 = [F(x) for x in minpoly_high_first]; assert one == 1
        self.p = (p0, p1, p2, p3)
        self.ct = tuple(F(x) for x in conj_theta)
        # conj on the power basis: conj(th^k) = ct^k
        self.cmat = [self.one()]
        for k in range(1, 4): self.cmat.append(self.mul(self.cmat[-1], self.ct))
    def one(self): return (F(1), F(0), F(0), F(0))
    def mul(self, a, b):
        r = [F(0)]*7
        for i in range(4):
            for j in range(4): r[i+j] += a[i]*b[j]
        p0, p1, p2, p3 = self.p
        for k in range(6, 3, -1):          # x^4 = -(p3 x^3 + p2 x^2 + p1 x + p0)
            c = r[k]; r[k] = F(0)
            r[k-1] -= c*p3; r[k-2] -= c*p2; r[k-3] -= c*p1; r[k-4] -= c*p0
        return tuple(r[:4])
    def conj(self, a):
        out = [F(0)]*4
        for k in range(4):
            for i in range(4): out[i] += a[k]*self.cmat[k][i]
        return tuple(out)
    def mulmat(self, a):   # columns = a * th^k
        cols = []
        e = self.one()
        for k in range(4):
            cols.append(self.mul(a, e)); e = self.mul(e, (F(0), F(1), F(0), F(0)))
        return sp.Matrix(4, 4, lambda i, j: cols[j][i])
    def trace(self, a): return F(self.mulmat(a).trace())
    def norm(self, a): return F(self.mulmat(a).det())

def run(path):
    J = json.load(open(path))
    K = Quartic(J['K']['minpoly_high_first'], J['K']['conj_theta'])
    ct = K.ct; assert K.conj(ct) == (F(0), F(1), F(0), F(0)), "conj is not an involution"
    om = [tuple(F(x) for x in w) for w in J['K']['integral_basis']]
    E = [[F(x) for x in row] for row in J['E']]; n = 16
    # integral Weil lattice: dual of O_K under the trace form
    TrG = sp.Matrix(4, 4, lambda i, j: K.trace(K.mul(om[i], om[j])))
    discK = TrG.det()
    dual = TrG.inv()                                   # dual basis: om_dual_j = sum_i dual[i,j] om_i
    a_basis = [tuple(sum(F(dual[i, j]) * om[i][k] for i in range(4)) for k in range(4)) for j in range(4)]
    def weil(c):
        f = {}
        for aa in product(range(4), repeat=4):
            pr = K.one()
            for k in range(4): pr = K.mul(pr, om[aa[k]])
            v = K.trace(K.mul(c, pr))
            if v: f[tuple(4*k + aa[k] for k in range(4))] = v
        return f
    W = [weil(c) for c in a_basis]
    assert all(v.denominator == 1 for w in W for v in w.values()), "dual-basis Weil classes not integral"
    # and a slightly bigger lattice is NOT integral (sanity): half of the first dual vector
    half = weil(tuple(x/2 for x in a_basis[0])); assert any(v.denominator != 1 for v in half.values())
    th = {(i, j): E[i][j] for i in range(n) for j in range(i+1, n) if E[i][j]}
    t2 = power(th, 2); t4 = wedge(t2, t2); T8 = top2(t4, t4, n); sgn = 1 if T8 > 0 else -1; T8 *= sgn
    Pf = sp.sqrt(sp.Matrix([[int(x) for x in r] for r in E]).det())
    print(f"=== {J['carrier']} (m = {J['m']}): disc O_K = {discK}, polarization type {J['polarization_type']}")
    print(f"  int theta^8 = {T8} = 8! * {F(T8, 40320)}   (Pfaffian = {Pf})")
    assert F(T8, 40320) == Pf
    # (a) orthogonality to theta^6, via theta^2 * theta^4
    t6w = [top3(w, t2, t4, n) for w in W]
    print(f"  int w theta^6 on the integral Weil basis: {t6w}"); assert all(v == 0 for v in t6w)
    # quadratic and quartic forms on the integral Weil lattice
    G = [[sgn*top3(W[i], W[j], t4, n) for j in range(4)] for i in range(4)]
    Q = []
    for i in range(4):
        sq = wedge(W[i], W[i]); Q.append(sgn*top2(sq, sq, n))
    Nm = [K.norm(c) for c in a_basis]
    kap = {F(Q[i], 24) / Nm[i] for i in range(4)}
    print(f"  Gram int w w' theta^4 on Z-basis of d_K^-1:"); [print("      ", [str(x) for x in r]) for r in G]
    print(f"  det Gram = {sp.Matrix(G).det()}  = {sp.factorint(sp.Matrix(G).det())}")
    print(f"  int w^4 on that basis = {Q};  N(c) = {[str(x) for x in Nm]};  kappa = {kap}")
    assert len(kap) == 1
    # positive definite?
    ev = sp.Matrix(G).eigenvals(); posdef = all(sp.re(sp.N(e)) > 0 for e in ev)
    print(f"  Gram positive definite: {posdef}")
    # inequality at the basis elements and at c = 1 (the K-determinant of the basis w_i)
    def ratio(c):
        w = weil(c); q = sgn*top3(w, w, t4, n); sq = wedge(w, w); Qc = sgn*top2(sq, sq, n)
        return F(q*q*105) / (F(Qc)*T8), q, Qc
    for lab, c in [("1", K.one())] + [(f"dual_{j}", a_basis[j]) for j in range(4)]:
        r, q, Qc = ratio(c)
        print(f"  c = {lab:7s}: q = {q}, int w^4 = {Qc}, 105 q^2/(Q T) = {r} {'(balanced)' if r == 1 else ''}")
        assert r >= 1
    # minimum of q on nonzero integral classes (small search) -- the shortest integral Weil class
    best = None
    rng = range(-2, 3)
    for co in product(rng, repeat=4):
        if not any(co): continue
        v = sum(co[i]*co[j]*G[i][j] for i in range(4) for j in range(4))
        if best is None or v < best[0]: best = (v, co)
    print(f"  min of q over coefficient box [-2,2]^4: {best[0]} at {best[1]}   (q(w) = int w^2 theta^4)")
    return dict(T8=T8, G=G, Q=Q, kappa=list(kap)[0], disc=discK)

if __name__ == '__main__':
    for p in sys.argv[1:]:
        run(p)
    print("ALL ASSERTIONS PASS")
