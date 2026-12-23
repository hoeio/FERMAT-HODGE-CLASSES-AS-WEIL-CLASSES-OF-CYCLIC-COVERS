#!/usr/bin/env python3
"""Glue in the middle degree H^8 (the degree of ch_4) on the true lattices (b), (d).

Over Q:  H^8_flat = U (+) U^perp, orthogonal for the middle pairing, with
   U      = image of Sym^4 NS                         (dim 5, Lefschetz)
   U^perp = V (+) W_E1 (+) W_E2,   V = W_K . theta^2  (dim 4, the definite form of section 2(b)),
            W_E = wedge^8_E H^1 for the imaginary quadratic subfields E (dim 2 each), = Z cap U^perp.
We compute, for the integral lattice L8 = H^8(A,Z) cap H^8_flat:
   g_outer = [L8 : sat(U) (+) sat(U^perp)]          and
   g_inner = [sat(U^perp) : sat(V) (+) sat(Z cap U^perp)].
Saturation: primes dividing [sat : span B] divide gcd of maximal minors; we take the gcd of several random
nonsingular maximal minors, factor it, and for each prime p with rank_p(B) < rank(B) repair a row by vB/p.
"""
import json, sys, random
from fractions import Fraction as F
from itertools import product, combinations_with_replacement as cwr
import sympy as sp
from weil_intersections import wedge, top2
from weil_true_lattice import Quartic
from glue_H4 import left_kernel_mod_p

def rank_mod(rows, p):
    M = [[x % p for x in r] for r in rows]; r = 0; N = len(M[0])
    for c in range(N):
        pr = next((i for i in range(r, len(M)) if M[i][c]), None)
        if pr is None: continue
        M[r], M[pr] = M[pr], M[r]; iv = pow(M[r][c], p-2, p); M[r] = [(x*iv) % p for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]:
                f = M[i][c]; M[i] = [(a - f*b) % p for a, b in zip(M[i], M[r])]
        r += 1
        if r == len(M): break
    return r

def pivots_mod_p(rows, p, order):
    M = [[rows[i][j] % p for j in order] for i in range(len(rows))]; r = 0; piv = []
    for c in range(len(order)):
        pr = next((i for i in range(r, len(M)) if M[i][c]), None)
        if pr is None: continue
        M[r], M[pr] = M[pr], M[r]; iv = pow(M[r][c], p-2, p); M[r] = [(x*iv) % p for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]:
                f = M[i][c]; M[i] = [(a - f*b) % p for a, b in zip(M[i], M[r])]
        piv.append(order[c]); r += 1
        if r == len(M): break
    return piv

def cand_primes(rows, trials=6):
    """primes that can divide [sat : span]: they divide every nonzero maximal minor; take gcd of minors on
    pivot sets found mod a large prime under random column orders (each such minor is nonzero)."""
    r = len(rows); P = 2**61 - 1; random.seed(7)
    cols_nz = [j for j in range(len(rows[0])) if any(rows[i][j] for i in range(r))]
    g = 0
    for t in range(trials):
        order = cols_nz[:]; random.shuffle(order)
        S = pivots_mod_p(rows, P, order); assert len(S) == r
        d = int(sp.Matrix([[rows[i][j] for j in S] for i in range(r)]).det()); assert d != 0
        g = sp.gcd(g, d)
    return sorted(sp.factorint(abs(int(g))).keys())

def saturate(rows):
    rows = [list(map(int, r)) for r in rows]
    while True:
        changed = False
        for p in cand_primes(rows):
            while rank_mod(rows, p) < len(rows):
                v = left_kernel_mod_p(rows, p); assert v is not None
                new = [sum(v[i]*rows[i][k] for i in range(len(rows))) for k in range(len(rows[0]))]
                assert all(x % p == 0 for x in new)
                i0 = next(i for i in range(len(v)) if v[i] % p)
                rows[i0] = [x // p for x in new]; changed = True
        if not changed: return rows

def to_rows(forms, keys):
    rows = [[f.get(k, F(0)) for k in keys] for f in forms]
    den = sp.ilcm(*[x.denominator for r in rows for x in r]) if rows else 1
    return [[int(x * den) for x in r] for r in rows], den

def glue_order(A, B):
    base = A + B; L = saturate(base)
    Bm, Lm = sp.Matrix(base), sp.Matrix(L); C = (Lm * Bm.T) * (Bm * Bm.T).inv(); assert C * Bm == Lm
    return abs(C.inv().det()), L

def run(path):
    J = json.load(open(path))
    K = Quartic(J['K']['minpoly_high_first'], J['K']['conj_theta'])
    om = [tuple(F(x) for x in w) for w in J['K']['integral_basis']]
    E = sp.Matrix(J['E']); Mth = sp.Matrix([[sp.Rational(x) for x in r] for r in J['action']['theta']])
    Mct = sp.Matrix([[sp.Rational(x) for x in r] for r in J['action']['conj_theta']]); n = 16
    def twoform(M):
        return {(i, j): F(int(sp.fraction(M[i, j])[0]), int(sp.fraction(M[i, j])[1])) for i in range(n) for j in range(i+1, n) if M[i, j] != 0}
    t1, t2 = twoform(E), twoform(E * (Mth + Mct))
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
    def mono(a, b):
        r = {(): F(1)}
        for _ in range(a): r = wedge(r, t1)
        for _ in range(b): r = wedge(r, t2)
        return r
    t12 = mono(2, 0)
    U = [mono(a, 4-a) for a in range(5)]
    V = [wedge(w, t12) for w in W]
    Zg = [wedge(W[i], W[j]) for i, j in cwr(range(4), 2)]
    # orthogonal projection of Z onto U^perp, over Q
    GU = sp.Matrix(5, 5, lambda i, j: top2(U[i], U[j], n)); GUi = GU.inv()
    def proj(z):
        c = GUi * sp.Matrix([top2(u, z, n) for u in U])
        out = dict(z)
        for i in range(5):
            ci = F(int(sp.fraction(c[i])[0]), int(sp.fraction(c[i])[1]))
            for k, v in U[i].items(): out[k] = out.get(k, F(0)) - ci * v
        return {k: v for k, v in out.items() if v}
    Zp = [proj(z) for z in Zg]
    keys = sorted(set().union(*[f.keys() for f in U + V + Zp]))
    # independent subsets
    def indep(forms):
        out = []
        for f in forms:
            trial = out + [f]
            if sp.Matrix(to_rows(trial, keys)[0]).rank() == len(trial): out = trial
        return out
    Zp = indep(Zp); assert len(Zp) == 4, len(Zp)
    assert all(top2(z, u, n) == 0 for z in Zp for u in U) and all(top2(v, u, n) == 0 for v in V for u in U)
    rU, _ = to_rows(U, keys); rV, _ = to_rows(V, keys); rZ, _ = to_rows(Zp, keys)
    sU, sV, sZ = saturate(rU), saturate(rV), saturate(rZ)
    g_in, sUp = glue_order(sV, sZ)
    g_out, L8 = glue_order(sU, sUp)
    # glue generators: L8 = C (sU (+) sUp), sUp = sV (+) sZ when g_inner = 1
    assert g_in == 1
    base = sU + sV + sZ
    Bm, Lm = sp.Matrix(base), sp.Matrix(L8); Cm = (Lm * Bm.T) * (Bm * Bm.T).inv(); assert Cm * Bm == Lm
    gens = []
    for i in range(13):
        row = [sp.Rational(Cm[i, j]) for j in range(13)]
        fr_ = [x - sp.floor(x) for x in row]
        if any(x != 0 for x in fr_): gens.append(fr_)
    print(f"  glue generators mod Z  [U(5) | V(4) | Sym^2W-perp(4)]:")
    for gv in gens:
        print("     ", [str(x) for x in gv[:5]], "|", [str(x) for x in gv[5:9]], "|", [str(x) for x in gv[9:]])
    # do products of INTEGRAL Weil classes realize the glue?  w_i w_j is integral; test if it lies in sU (+) sV (+) sZ
    Bfull = sp.Matrix(base)
    nonsplit = 0
    for i, j in cwr(range(4), 2):
        v = sp.Matrix([to_rows([wedge(W[i], W[j])], keys)[0][0]])
        coeff = (v * Bfull.T) * (Bfull * Bfull.T).inv()
        assert coeff * Bfull == v
        if any(not sp.Rational(x).is_integer for x in coeff): nonsplit += 1
    print(f"  products w_i w_j of integral Weil classes NOT in sat U (+) sat U^perp: {nonsplit} of 10")
    reachV = any(any(x != 0 for x in gv[5:9]) for gv in gens)
    reachZ = any(any(x != 0 for x in gv[9:]) for gv in gens)
    print(f"  glue reaches V (the definite W.theta^2 part): {reachV};  reaches Sym^2 W cap U^perp: {reachZ}")
    print(f"=== carrier {J['carrier']}:  g_outer = [L8 : sat U (+) sat U^perp] = {g_out} = {sp.factorint(int(g_out))}")
    print(f"    g_inner = [sat U^perp : sat V (+) sat W_E] = {g_in} = {sp.factorint(int(g_in))}")
    # discriminants of the pieces (middle pairing), for the record
    def gram(rows): 
        fs = [{k: F(x) for k, x in zip(keys, r) if x} for r in rows]
        return sp.Matrix(len(fs), len(fs), lambda i, j: top2(fs[i], fs[j], n))
    dU, dV, dZ = gram(sU).det(), gram(sV).det(), gram(sZ).det()
    print(f"    disc sat U = {dU} = {sp.factorint(dU)}")
    print(f"    disc sat V = {dV} = {sp.factorint(dV)}   (V: the definite part)")
    print(f"    disc sat W_E = {dZ} = {sp.factorint(dZ)}")
    dL = gram(L8).det()
    print(f"    disc L8 = {dL} = {sp.factorint(dL)};  check disc(U)disc(U^perp)/g_out^2 = disc L8: "
          f"{dU * gram(sUp).det() == dL * g_out**2}")
    assert dU * gram(sUp).det() == dL * g_out**2
    assert gram(sUp).det() * g_in**2 == dV * dZ
    return g_out, g_in

if __name__ == '__main__':
    for p in sys.argv[1:]: run(p)
    print("ALL ASSERTIONS PASS")
