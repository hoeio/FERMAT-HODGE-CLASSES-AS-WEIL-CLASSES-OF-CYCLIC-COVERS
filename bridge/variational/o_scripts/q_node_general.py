#!/usr/bin/env python3
"""Dimension-free node lemma (Hodge5's question 3).

Local model: two smooth components P1 = {x = 0} (codim k1) and P2 = {y = 0} (codim k2) meeting transversally
along the smooth P1 cap P2 = {x = y = 0}, times a smooth factor z in C^m:
    I = (x) cap (y) = (x)(y) = m_x [x] m_y [x] R_z,     R = C[x_1..x_k1, y_1..y_k2, z_1..z_m].
(k2 = 0 means a single smooth component of codim k1: I = m_x [x] R.)
Resolution: Koszul(x) (x) Koszul(y), all differentials LINEAR.  A constant bivector beta acts through the
Moyal product; I lifts to first order iff every  C_i = (1/2) sum beta_ab (d_a D_i)(d_b D_{i+1})  vanishes
(C_i are constant; coboundaries D_i E_{i+1} + E_i D_{i+1} have entries in m).

PREDICTED RULE (from Ext^i_{C[x]}(m_x, m_x) = wedge^i C^{k1} for 1 <= i <= k1-1, 0 for i >= k1, and
ev(beta) = beta _| at^2/2,  at = A (x) 1 + 1 (x) B,  at_z = 0):
    beta = beta_xx + beta_xy + beta_yy + (anything with a z-leg)  is obstructed at p  iff
        (beta_xy != 0 and k1 >= 2 and k2 >= 2)  or  (beta_xx != 0 and k1 >= 3)  or  (beta_yy != 0 and k2 >= 3).
z-legs never matter.  The script checks the rule on every basis bivector, for many (k1, k2, m).
"""
import sympy as sp
from itertools import combinations


def koszul(vars_):
    """truncated Koszul resolution of the maximal ideal (vars_): F_i = wedge^{i+1} R^k, i = 0..k-1.
    Returns list of (basis of F_i as sorted index tuples) and differentials D_i : F_i -> F_{i-1}, i >= 1,
    as sympy matrices (rows = target basis), plus the augmentation F_0 -> ideal."""
    k = len(vars_)
    bases = [list(combinations(range(k), i + 1)) for i in range(k)]
    Ds = {}
    for i in range(1, k):
        src, tgt = bases[i], bases[i - 1]
        M = sp.zeros(len(tgt), len(src))
        for c, S in enumerate(src):
            for pos, j in enumerate(S):
                T = S[:pos] + S[pos + 1:]
                M[tgt.index(T), c] += (-1) ** pos * vars_[j]
        Ds[i] = M
    aug = sp.Matrix([[vars_[S[0]] for S in bases[0]]])
    return bases, Ds, aug


def tensor_resolution(xs, ys):
    """resolution of m_x (x) m_y (or m_x alone if ys is empty): total complex, sign d(f(x)g) = df(x)g + (-1)^|f| f(x)dg."""
    bx, Dx, ax = koszul(xs)
    if not ys:
        return [len(b) for b in bx], [Dx[i] for i in range(1, len(xs))]
    by, Dy, ay = koszul(ys)
    nx, ny = [len(b) for b in bx], [len(b) for b in by]
    L = len(xs) + len(ys) - 1                      # top homological degree
    # T_n = (+)_{i+j=n} F_i (x) G_j
    comps = [[(i, n - i) for i in range(len(xs)) if 0 <= n - i < len(ys)] for n in range(L)]
    def offs(n):
        o, out = 0, {}
        for (i, j) in comps[n]:
            out[(i, j)] = o; o += nx[i] * ny[j]
        return out, o
    Ds = []
    for n in range(1, L):
        so, ssz = offs(n); to, tsz = offs(n - 1)
        M = sp.zeros(tsz, ssz)
        for (i, j) in comps[n]:
            if i >= 1:                                         # Dx (x) 1  into (i-1, j)
                blk = sp.kronecker_product(Dx[i], sp.eye(ny[j]))
                M[to[(i - 1, j)]:to[(i - 1, j)] + blk.rows, so[(i, j)]:so[(i, j)] + blk.cols] += blk
            if j >= 1:                                         # (-1)^i 1 (x) Dy  into (i, j-1)
                blk = (-1) ** i * sp.kronecker_product(sp.eye(nx[i]), Dy[j])
                M[to[(i, j - 1)]:to[(i, j - 1)] + blk.rows, so[(i, j)]:so[(i, j)] + blk.cols] += blk
        Ds.append(M)
    return None, Ds


def obstructed(Ds, allvars, a, b):
    for i in range(len(Ds) - 1):
        assert sp.expand(Ds[i] * Ds[i + 1]) == sp.zeros(Ds[i].rows, Ds[i + 1].cols), "not a complex"
        C = sp.Rational(1, 2) * (sp.diff(Ds[i], allvars[a]) * sp.diff(Ds[i + 1], allvars[b])
                                 - sp.diff(Ds[i], allvars[b]) * sp.diff(Ds[i + 1], allvars[a]))
        C = sp.expand(C)
        assert all(sp.Poly(e, *allvars).total_degree() <= 0 for e in C if e != 0)
        if any(e != 0 for e in C):
            return True
    return False


def run(k1, k2, m):
    xs = sp.symbols(f'x1:{k1+1}'); ys = sp.symbols(f'y1:{k2+1}') if k2 else (); zs = sp.symbols(f'z1:{m+1}') if m else ()
    allv = list(xs) + list(ys) + list(zs)
    _, Ds = tensor_resolution(list(xs), list(ys))
    kind = lambda v: 'x' if v in xs else ('y' if v in ys else 'z')
    bad = []
    for a, b in combinations(range(len(allv)), 2):
        ka, kb = sorted((kind(allv[a]), kind(allv[b])))
        pred = ((ka, kb) == ('x', 'y') and k1 >= 2 and k2 >= 2) or ((ka, kb) == ('x', 'x') and k1 >= 3) \
            or ((ka, kb) == ('y', 'y') and k2 >= 3)
        got = obstructed(Ds, allv, a, b) if Ds and len(Ds) >= 2 else False
        if got != pred:
            bad.append((str(allv[a]), str(allv[b]), got, pred))
    N = k1 + k2 + m
    print(f"  k1={k1} k2={k2} m={m} (ambient {N}, resolution length {len(Ds)}): rule "
          f"{'CONFIRMED on all ' + str(len(allv)*(len(allv)-1)//2) + ' basis bivectors' if not bad else 'FAILS ' + str(bad)}")
    assert not bad


if __name__ == '__main__':
    print("two components crossing transversally, times a smooth factor:")
    for k1, k2, m in [(2, 2, 0), (2, 2, 1), (2, 2, 2), (3, 2, 0), (2, 3, 1), (3, 3, 0), (1, 2, 1), (1, 3, 0), (4, 2, 0)]:
        run(k1, k2, m)
    print("a single smooth component of codimension k (k2 = 0):")
    for k1, m in [(2, 2), (3, 1), (3, 0), (4, 0)]:
        run(k1, 0, m)
    print("ALL ASSERTIONS PASS")
