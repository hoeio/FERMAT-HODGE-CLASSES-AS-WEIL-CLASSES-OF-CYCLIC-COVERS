#!/usr/bin/env python3
"""Question G (Hodge5): the glue group of the integral flat lattice in H^4 on the true lattices (b), (d).

L    = H^4(A,Z) cap (Sym^2 NS (+) W_K)_Q                     (saturation, rank 7)
Lef  = H^4(A,Z) cap (Sym^2 NS)_Q                             (rank 3)
Wz   = H^4(A,Z) cap W_K = { w_c : c in d_K^{-1} }            (rank 4)
glue = L / (Lef (+) Wz).   We compute its order and generators, and the Weil projections of glue vectors.
Note: on a complex torus c_1^2/2 is integral for every c_1 in H^2(A,Z) (divided powers in wedge^* Z), so
"L + c_1^2/2" = L: for a perfect complex, ch_2 = c_1^2/2 - c_2 is integral and the shift adds nothing.
That is asserted below on a basis of NS.
Saturation: for B (r x N, integer, rank r), [sat : rowspan] = |det HNF(B)|; while it is > 1, for a prime p
dividing it find v != 0 mod p with v B = 0 mod p and replace a row by (v B)/p.
"""
import json, sys
from fractions import Fraction as F
from itertools import product
import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form
from weil_intersections import wedge, top2, top3, power
from weil_true_lattice import Quartic

def vec(forms):
    keys = sorted(set().union(*[f.keys() for f in forms]))
    return keys, [[f.get(k, F(0)) for k in keys] for f in forms]

def index(rows):
    B = sp.Matrix([[int(x) for x in r] for r in rows]); r = B.rank(); assert r == len(rows)
    H = hermite_normal_form(B); assert H.shape == (r, r); return abs(int(H.det()))

def left_kernel_mod_p(rows, p):
    """a nonzero v in F_p^r with v * rows = 0 mod p, or None"""
    r, N = len(rows), len(rows[0])
    # Gaussian elimination on the transpose: columns of rows^T are the rows; track combinations
    M = [[int(x) % p for x in row] + [int(i == j) for j in range(r)] for i, row in enumerate(rows)]
    piv_row = 0
    for c in range(N):
        pr = next((i for i in range(piv_row, r) if M[i][c] % p), None)
        if pr is None: continue
        M[piv_row], M[pr] = M[pr], M[piv_row]
        inv = pow(M[piv_row][c], p - 2, p)
        M[piv_row] = [(x * inv) % p for x in M[piv_row]]
        for i in range(r):
            if i != piv_row and M[i][c] % p:
                f = M[i][c]; M[i] = [(a - f * b) % p for a, b in zip(M[i], M[piv_row])]
        piv_row += 1
        if piv_row == r: return None
    for i in range(piv_row, r):
        if all(x % p == 0 for x in M[i][:N]): return M[i][N:]
    return None

def saturate(rows):
    rows = [list(r) for r in rows]
    while True:
        ix = index(rows)
        if ix == 1: return rows
        p = min(sp.factorint(ix))
        v = left_kernel_mod_p(rows, p); assert v is not None
        new = [F(sum(v[i] * rows[i][k] for i in range(len(rows))), p) for k in range(len(rows[0]))]
        assert all(x.denominator == 1 for x in new)
        i0 = next(i for i in range(len(v)) if v[i] % p)
        rows[i0] = [int(x) for x in new]

def run(path):
    J = json.load(open(path))
    K = Quartic(J['K']['minpoly_high_first'], J['K']['conj_theta'])
    om = [tuple(F(x) for x in w) for w in J['K']['integral_basis']]
    E = sp.Matrix(J['E']); Mth = sp.Matrix([[sp.Rational(x) for x in r] for r in J['action']['theta']])
    Mct = sp.Matrix([[sp.Rational(x) for x in r] for r in J['action']['conj_theta']])
    n = 16
    def twoform(M):
        assert M.T == -M
        return {(i, j): F(int(sp.fraction(M[i, j])[0]), int(sp.fraction(M[i, j])[1])) for i in range(n) for j in range(i+1, n) if M[i, j] != 0}
    # integral NS: saturate span{E, E*(theta + conj theta)} in wedge^2 Z
    g = [twoform(E), twoform(E * (Mth + Mct))]
    keys2, rows2 = vec(g)
    for r in rows2: assert all(x.denominator == 1 for x in r)
    ns = saturate(rows2); NS = [{k: F(v) for k, v in zip(keys2, r) if v} for r in ns]
    # divided powers: c1^2/2 integral for c1 in NS basis and for c1 = sum of the two
    for c1 in NS + [{k: NS[0].get(k, 0) + NS[1].get(k, 0) for k in set(NS[0]) | set(NS[1])}]:
        sq = wedge(c1, c1); assert all((v / 2).denominator == 1 for v in sq.values()), "c1^2/2 not integral"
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
    Wf = [weil(c) for c in a_basis]
    lef_gen = [wedge(NS[0], NS[0]), wedge(NS[0], NS[1]), wedge(NS[1], NS[1])]
    keys, rows_all = vec(lef_gen + Wf)
    for r in rows_all: assert all(x.denominator == 1 for x in r)
    rows_all = [[int(x) for x in r] for r in rows_all]
    Lef = saturate(rows_all[:3]); Wz = saturate(rows_all[3:])
    iW = index(rows_all[3:]); assert iW == 1, "d_K^{-1} Weil classes not saturated"
    base = Lef + Wz
    Lsat = saturate(base)
    # express Lsat in the basis 'base':  Lsat = C * base, C rational 7x7
    Bm = sp.Matrix(base); Lm = sp.Matrix(Lsat)
    C = (Lm * Bm.T) * (Bm * Bm.T).inv()
    assert C * Bm == Lm
    order = abs(sp.Matrix(C).inv().det())
    print(f"=== carrier {J['carrier']}: [Sym^2 NS_sat-products : saturation] = {index(rows_all[:3])},  glue order = {order}")
    if order == 1:
        print("  glue group TRIVIAL: every integral flat class in H^4 is (integral Lefschetz) + (integral Weil),")
        print("  so the Weil part of any integral ch_2 is w_c with c in d_K^{-1}, and min int w^4 = 24|d_K| stands.")
        return dict(order=1)
    # generators: rows of C with non-integral entries, reduced mod Z
    gens = []
    for i in range(7):
        row = [sp.Rational(C[i, j]) for j in range(7)]
        if any(x.q != 1 for x in row):
            gens.append([x - sp.floor(x) for x in row])
    print(f"  glue generators (coords in basis Lef_1..3, w_{{dual_0..3}}), mod Z:")
    for gv in gens: print("    ", [str(x) for x in gv])
    # Weil projections and their norms
    kappa = 1
    for gv in gens:
        b = gv[3:]
        c = tuple(sum(F(int(b[j].p), int(b[j].q)) * a_basis[j][k] for j in range(4)) for k in range(4))
        if any(c):
            Nc = K.norm(c); w = weil(c); sq = wedge(w, w)
            T8 = None
            print(f"    Weil part c = {[str(x) for x in c]} (theta-coords), N(c) = {Nc};  in d_K^-1? {all(F(int(x.p), int(x.q)).denominator == 1 for x in b)}")
    return dict(order=order, gens=gens)

if __name__ == '__main__':
    for p in sys.argv[1:]: run(p)
    print("ALL ASSERTIONS PASS")
