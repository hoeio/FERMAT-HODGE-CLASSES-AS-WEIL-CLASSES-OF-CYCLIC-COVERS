#!/usr/bin/env python3
"""GLUE between the Lefschetz and the Weil parts of the integral flat Hodge lattice, on the true lattices.

In H^{2k}(A,Z) = wedge^{2k} Hom(Lambda, Z), let L = saturation of the flat Hodge classes (Q-span of
products of NS and W_K), Lef = saturation of the Q-span of products of NS alone, Wt = saturation of the
part containing Weil factors.  The glue index g = [L : Lef (+) Wt] measures whether an INTEGRAL flat class
can have a fractional Lefschetz part and a fractional Weil part, e.g. (theta^2 + w)/2.
For a generating integer matrix B (r x N, rank r), [saturation : rowspan] = product of invariant
factors = |det HNF(B)| (column lattice in Z^r).  So  g = inv(B_all) / (inv(B_lef) inv(B_W)).
Degrees: H^4 (ch_2) and H^8 (ch_4).  In H^8 the "Weil part" is spanned by w*theta^2 and w*w classes;
note Z = image of Sym^2 W meets Lef in rank 2 (section 3), so in H^8 we split as
Lef8 = sat(theta^4-span + W_{K+})  vs  Wt8 = sat(w theta^2, W_E1, W_E2) -- see the printout."""
import json, sys
from fractions import Fraction as F
from itertools import product, combinations_with_replacement as cwr
import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form
from weil_intersections import wedge, power
from weil_true_lattice import Quartic

def load(path):
    J = json.load(open(path))
    K = Quartic(J['K']['minpoly_high_first'], J['K']['conj_theta'])
    om = [tuple(F(x) for x in w) for w in J['K']['integral_basis']]
    E = sp.Matrix(J['E']); Mth = sp.Matrix([[sp.Rational(x) for x in r] for r in J['action']['theta']])
    Mct = sp.Matrix([[sp.Rational(x) for x in r] for r in J['action']['conj_theta']])
    return J, K, om, E, Mth, Mct

def twoform(M):
    n = M.rows; assert M.T == -M, "not alternating"
    return {(i, j): F(int(sp.fraction(M[i, j])[0]), int(sp.fraction(M[i, j])[1])) for i in range(n) for j in range(i+1, n) if M[i, j] != 0}

def inv(forms):
    """product of invariant factors of the integer matrix whose rows are the forms (after clearing denominators
    they must already be integral)."""
    keys = sorted(set().union(*[f.keys() for f in forms]))
    rows = [[f.get(k, F(0)) for k in keys] for f in forms]
    for r in rows:
        for x in r: assert x.denominator == 1, "non-integral generator"
    B = sp.Matrix([[int(x) for x in r] for r in rows])
    r = B.rank(); assert r == len(forms), (r, len(forms))
    H = hermite_normal_form(B)
    assert H.shape == (r, r), H.shape
    return abs(H.det())

def run(path):
    J, K, om, E, Mth, Mct = load(path)
    # NS (x) Q = { E * M_u : u in K^+ };  K^+ = Q(1, theta + conj theta)
    rho = Mth + Mct
    th1, th2 = twoform(E), twoform(E * rho)
    # integral NS: saturate the span of th1, th2 in wedge^2
    i_ns = inv([th1, th2])
    # Weil classes over d_K^{-1}
    TrG = sp.Matrix(4, 4, lambda i, j: K.trace(K.mul(om[i], om[j]))); dual = TrG.inv()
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
    print(f"=== carrier {J['carrier']}:  [NS_sat : Z theta_1 + Z theta_rho] = {i_ns}")
    # ---- H^4 ----
    lef4 = [wedge(th1, th1), wedge(th1, th2), wedge(th2, th2)]
    iL, iW, iA = inv(lef4), inv(W), inv(lef4 + W)
    g4 = F(iA, iL * iW)
    print(f"  H^4:  inv(Lef gens) = {iL}, inv(W_K over d^-1) = {iW}, inv(all) = {iA}  ->  glue index g4 = {g4}")
    assert iW == 1, "W over d_K^{-1} should already be saturated"
    # ---- H^8 ----
    def mono(a, b): 
        r = {(): F(1)}
        for _ in range(a): r = wedge(r, th1)
        for _ in range(b): r = wedge(r, th2)
        return r
    lef8 = [mono(a, 4 - a) for a in range(5)]
    wth2 = [wedge(w, m) for w in W for m in (mono(2, 0), mono(1, 1), mono(0, 2))]
    ww = [wedge(W[i], W[j]) for i, j in cwr(range(4), 2)]
    # choose independent generators within each family (rank-revealing greedy)
    def indep(fs):
        out = []
        for f in fs:
            trial = out + [f]
            keys = sorted(set().union(*[g.keys() for g in trial]))
            if sp.Matrix([[g.get(k, 0) for k in keys] for g in trial]).rank() == len(trial): out = trial
        return out
    L8 = indep(lef8 + ww)          # Lefschetz + all Weil products: spans U + Z (dim 9)
    V8 = indep(wth2)               # w theta^2 (dim 4)
    A8 = indep(lef8 + ww + wth2)   # everything (dim 13)
    print(f"  H^8:  dim(U+Z) = {len(L8)}, dim V = {len(V8)}, dim total = {len(A8)}")
    iUZ, iV, iA8 = inv(L8), inv(V8), inv(A8)
    # A8 generators must be the union of L8 and V8 generators for the formula; enforce:
    A8b = L8 + V8; assert len(A8b) == 13
    iA8 = inv(A8b)
    g8 = F(iA8, iUZ * iV)
    print(f"  H^8:  inv(U+Z gens) = {iUZ}, inv(V gens) = {iV}, inv(all) = {iA8}  ->  glue [L8 : (U+Z)_sat (+) V_sat] = {g8}")
    # and the glue between Lefschetz and the genuine-Weil products inside U+Z
    U5 = indep(lef8); iU = inv(U5)
    print(f"        [U_sat : Z-span of theta-monomials] = {iU}")
    return g4, g8

if __name__ == '__main__':
    for p in sys.argv[1:]:
        run(p)
    print("ALL ASSERTIONS PASS")
