#!/usr/bin/env python3
"""Question G for an arbitrary O_K-stable lattice Lambda' = B Z^16 inside Lambda_sat (columns of B in
e-coordinates).  Needed for carrier (c), whose image lattice has index 16 in the saturated one.
On Lambda': E' = B^T E B, M' = B^{-1} M B, and f_j = sum_i B_ij e_i has K-coordinates
(sum_a B_{4i+a, j} omega_a)_i.  The integral Weil lattice a' = {c : Tr(c det_K(f_S)) in Z for all S}
is the dual of the Z-span of the rows (Tr(b_k det_K(f_S)))_k.
CONTROL: B = I must reproduce glue_H4.py on Lambda_sat (a' = d_K^{-1}, glue 1)."""
import json, sys
from fractions import Fraction as F
from itertools import combinations
import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form
from weil_intersections import wedge
from weil_true_lattice import Quartic
from glue_H4 import saturate, index, vec

def fr(x):
    x = sp.Rational(x); return F(int(x.p), int(x.q))

def run(path, which):
    J = json.load(open(path)); n = 16
    K = Quartic(J['K']['minpoly_high_first'], J['K']['conj_theta'])
    om = [tuple(F(x) for x in w) for w in J['K']['integral_basis']]
    E = sp.Matrix(J['E']); Mth = sp.Matrix([[sp.Rational(x) for x in r] for r in J['action']['theta']])
    Mct = sp.Matrix([[sp.Rational(x) for x in r] for r in J['action']['conj_theta']])
    B = sp.eye(16) if which == 'sat' else sp.Matrix(J['image_lattice']['basis_in_e'])
    Bi = B.inv()
    E2 = B.T * E * B; R2 = Bi * (Mth + Mct) * B
    assert all(x.is_integer for x in E2), "E not integral on the sublattice"
    for a in range(4):
        Ma = Bi * sp.Matrix([[sp.Rational(x) for x in r] for r in J['action']['integral_basis'][a]]) * B
        assert all(x.is_integer for x in Ma), "sublattice not O_K-stable"
    def twoform(M):
        assert M.T == -M
        return {(i, j): fr(M[i, j]) for i in range(n) for j in range(i+1, n) if M[i, j] != 0}
    keys2, rows2 = vec([twoform(E2), twoform(E2 * R2)])
    ns = saturate([[int(x) for x in r] for r in rows2]); NS = [{k: F(v) for k, v in zip(keys2, r) if v} for r in ns]
    for c1 in NS:
        assert all((v / 2).denominator == 1 for v in wedge(c1, c1).values())
    # K-coordinates of f_j
    zero = (F(0),)*4
    def kc(j):
        out = []
        for i0 in range(4):
            acc = zero
            for a in range(4):
                b = fr(B[4*i0 + a, j])
                if b: acc = tuple(x + b*y for x, y in zip(acc, om[a]))
            out.append(acc)
        return out
    KC = [kc(j) for j in range(n)]
    def detK(rows):
        def dt(r, cols):
            if not cols: return K.one()
            tot = zero; i = r[0]
            for idx, j in enumerate(cols):
                sub = dt(r[1:], cols[:idx] + cols[idx+1:])
                t = K.mul(rows[i][j], sub); sg = 1 if idx % 2 == 0 else -1
                tot = tuple(p + sg*x for p, x in zip(tot, t))
            return tot
        return dt(tuple(range(4)), tuple(range(4)))
    dets = {S: detK([KC[k] for k in S]) for S in combinations(range(n), 4)}
    pb = [K.one(), (F(0), F(1), F(0), F(0)), (F(0), F(0), F(1), F(0)), (F(0), F(0), F(0), F(1))]
    rows = [[K.trace(K.mul(b, d)) for b in pb] for d in dets.values()]
    den = sp.ilcm(*[x.denominator for r in rows for x in r])
    Rm = sp.Matrix([[int(x * den) for x in r] for r in rows if any(r)])
    H = hermite_normal_form(Rm.T)
    assert H.shape == (4, 4)
    Rb = H.T / den                                  # rows: Z-basis of the row lattice, in power basis
    ab = Rb.inv()                                   # columns: basis of a' = {x : Rb x in Z^4}
    a_basis = [tuple(fr(ab[i, j]) for i in range(4)) for j in range(4)]
    def weil(c):
        f = {}
        for S, d in dets.items():
            v = K.trace(K.mul(c, d))
            if v: f[S] = v
        return f
    Wf = [weil(c) for c in a_basis]
    for w in Wf: assert all(v.denominator == 1 for v in w.values())
    lef = [wedge(NS[0], NS[0]), wedge(NS[0], NS[1]), wedge(NS[1], NS[1])]
    keys, ra = vec(lef + Wf); ra = [[int(x) for x in r] for r in ra]
    assert index(ra[3:]) == 1
    Lef = saturate(ra[:3]); Wz = ra[3:]; base = Lef + Wz; L = saturate(base)
    Bm, Lm = sp.Matrix(base), sp.Matrix(L); C = (Lm * Bm.T) * (Bm * Bm.T).inv(); assert C * Bm == Lm
    order = abs(C.inv().det())
    # norm data of a' relative to O_K:  [a' : O_K]-type invariant via the 4x4 change of basis
    ombasis = sp.Matrix(4, 4, lambda i, j: sp.Rational(om[j][i].numerator, om[j][i].denominator))
    rel = ombasis.inv() * ab                       # a' in O_K-coordinates
    print(f"=== carrier {J['carrier']} lattice = {which}:  [Lef : products] = {index(ra[:3])},  glue order = {order},  "
          f"covolume of a' relative to O_K = {abs(rel.det())}  (d_K^-1 would be 1/{J['K']['disc']})")
    gens = []
    if order != 1:
        for i in range(7):
            row = [sp.Rational(C[i, j]) for j in range(7)]
            if any(x.q != 1 for x in row): gens.append([str(x - sp.floor(x)) for x in row])
        print("  glue generators (Lef_1..3, w_1..4), mod Z:", gens)
    return order, rel

if __name__ == '__main__':
    if len(sys.argv) < 3:
        sys.exit("usage (run from o_scripts/): glue_H4_general.py ../../../lattice_Aprime_X.json {sat|img}...\n"
                 "  the quartic minimum: python3 -c \"from glue_H4_general import quartic_min; "
                 "quartic_min('<json>', 'sat')\"")
    path = sys.argv[1]
    for which in sys.argv[2:]: run(path, which)
    print("ALL ASSERTIONS PASS")

def quartic_min(path, which):
    """int w^4 on the integral Weil lattice of Lambda': kappa', whether a' is an O_K-module, min over a box."""
    import itertools
    J = json.load(open(path)); n = 16
    K = Quartic(J['K']['minpoly_high_first'], J['K']['conj_theta'])
    om = [tuple(F(x) for x in w) for w in J['K']['integral_basis']]
    order, rel = run(path, which)                    # rel: a' in O_K coordinates (columns)
    ab = [tuple(sum(fr(rel[i, j]) * om[i][k] for i in range(4)) for k in range(4)) for j in range(4)]
    # O_K-stability of a': omega_a * a' subset a'
    relinv = rel.inv(); stable = True
    for a in range(4):
        for j in range(4):
            prod_ = K.mul(om[a], ab[j])
            # coordinates of prod_ in O_K basis, then in a'-basis
            omM = sp.Matrix(4, 4, lambda i, jj: sp.Rational(om[jj][i].numerator, om[jj][i].denominator))
            x = relinv * (omM.inv() * sp.Matrix([sp.Rational(v.numerator, v.denominator) for v in prod_]))
            if any(not t.is_integer for t in x): stable = False
    # recompute weil forms and int w^4 on Lambda' (top coefficient in the f-basis, sign fixed by theta^8 > 0)
    from weil_intersections import top2, power
    B = sp.eye(16) if which == 'sat' else sp.Matrix(J['image_lattice']['basis_in_e'])
    E2 = B.T * sp.Matrix(J['E']) * B
    th = {(i, j): fr(E2[i, j]) for i in range(n) for j in range(i+1, n) if E2[i, j] != 0}
    t4 = power(th, 4); T8 = top2(t4, t4, n); sgn = 1 if T8 > 0 else -1
    zero = (F(0),)*4
    def kc(j):
        out = []
        for i0 in range(4):
            acc = zero
            for a in range(4):
                b = fr(B[4*i0 + a, j])
                if b: acc = tuple(x + b*y for x, y in zip(acc, om[a]))
            out.append(acc)
        return out
    KC = [kc(j) for j in range(n)]
    def detK(rows):
        def dt(r, cols):
            if not cols: return K.one()
            tot = zero; i = r[0]
            for idx, j in enumerate(cols):
                sub = dt(r[1:], cols[:idx] + cols[idx+1:]); t = K.mul(rows[i][j], sub); sg = 1 if idx % 2 == 0 else -1
                tot = tuple(p + sg*x for p, x in zip(tot, t))
            return tot
        return dt(tuple(range(4)), tuple(range(4)))
    dets = {S: detK([KC[k] for k in S]) for S in combinations(range(n), 4)}
    def weil(c): return {S: K.trace(K.mul(c, d)) for S, d in dets.items() if K.trace(K.mul(c, d))}
    w0 = weil(ab[0]); Q0 = sgn * top2(wedge(w0, w0), wedge(w0, w0), n); kap = F(Q0, 24) / K.norm(ab[0])
    best = None
    for co in itertools.product(range(-2, 3), repeat=4):
        if not any(co): continue
        c = tuple(sum(co[j] * ab[j][k] for j in range(4)) for k in range(4))
        v = 24 * kap * K.norm(c)
        if best is None or v < best[0]: best = (v, co)
    print(f"    {which}: a' O_K-stable: {stable};  kappa' = {kap};  N(a') (covolume) = {abs(rel.det())};"
          f"  24 kappa' N(a') = {24*kap*abs(rel.det())};  min int w^4 over box [-2,2]^4 of a' = {best[0]} at {best[1]};"
          f"  int theta^8 = {sgn*T8}")
    return best[0]

if __name__ == '__main__' and len(sys.argv) > 2 and sys.argv[2] == 'quartic':
    pass
