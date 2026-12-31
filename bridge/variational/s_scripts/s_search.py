"""Exact search for twisted-integral classes v in B with chi(v,v) <= CHIMAX on a given lattice.

rank 0:  (m = 0 is skipped: then v = b Theta1Theta2 is twisted-integral iff it is integral, i.e. untwisted.)
         v = b Theta1Theta2 + w_m, m != 0.  Necessary: Theta_m integral (= degree-2 part of e^{-gamma} v).
         For each candidate (m, b) with chi <= CHIMAX, decide exactly whether some gamma in H^2(Q)/H^2(Z)
         makes e^{-gamma} v integral (Smith normal form of wedge with Theta_m, then enumeration of cosets).
rank 1:  gamma = Theta_m modulo integral classes, so v is twisted-integral iff kappa = e^{-Theta_m} v is integral.
         Necessary: the degree-4 part -(s w1 + s' w2) + C Theta1Theta2 (s = q + m^2, C = b - Nm m) is integral,
         i.e. (s, C) lies in a rank-3 lattice; enumerate it in the box allowed by chi <= CHIMAX.
rank >= 2: chi >= 4 a^2 X with X = I Nm(q); if 4 a^2 X <= CHIMAX, candidates are filtered by the necessary condition
         v^vee v integral (vv_candidates); survivors, if any, are reported as not excluded.
"""
from s_core import *
from math import sqrt, floor, ceil, isqrt
import itertools

def frsqrt(x):
    """rational square root or None"""
    if x < 0: return None
    n, d = x.numerator, x.denominator
    a, b = isqrt(n), isqrt(d)
    return Fr(a, b) if a*a == n and b*b == d else None
def fsqrt(A, x):
    """square roots of x in F = Q(sqrt D) (list)"""
    x0, x1 = x
    if x1 == 0:
        r = frsqrt(x0); out = []
        if r is not None: out.append((r, Fr(0)))
        r = frsqrt(x0 / A.D) if x0 != 0 else None
        if r is not None: out.append((Fr(0), r))
        return [y for y in out] + [(-y[0], -y[1]) for y in out if y != (0, 0)]
    n = frsqrt(A.nm(x))
    if n is None: return []
    out = []
    for e in (n, -n):
        y0 = frsqrt((x0 + e) / 2)
        if y0 is None or y0 == 0: continue
        y1 = x1 / (2*y0)
        if A.mul((y0, y1), (y0, y1)) == x: out += [(y0, y1), (-y0, -y1)]
    return out

def emb(A, x):
    r = sqrt(A.D); return (float(x[0]) + float(x[1])*r, float(x[0]) - float(x[1])*r)

def lll(cols, delta=0.75):
    """LLL on float column vectors; returns (reduced columns, integer transform U) with reduced[k] = sum_i U[k][i] cols[i]"""
    import numpy as np
    b = [np.array(c, dtype=float) for c in cols]; n = len(b)
    U = [[int(i == k) for i in range(n)] for k in range(n)]
    def gs():
        bs = []; mu = [[0.0]*n for _ in range(n)]
        for i in range(n):
            v = b[i].copy()
            for j in range(i):
                mu[i][j] = b[i] @ bs[j] / (bs[j] @ bs[j]); v = v - mu[i][j]*bs[j]
            bs.append(v)
        return bs, mu
    k = 1
    while k < n:
        bs, mu = gs()
        for j in range(k-1, -1, -1):
            r = round(mu[k][j])
            if r:
                b[k] = b[k] - r*b[j]; U[k] = [x - r*y for x, y in zip(U[k], U[j])]; bs, mu = gs()
        if bs[k] @ bs[k] >= (delta - mu[k][k-1]**2) * (bs[k-1] @ bs[k-1]): k += 1
        else:
            b[k], b[k-1] = b[k-1], b[k]; U[k], U[k-1] = U[k-1], U[k]; k = max(k-1, 1)
    return [list(x) for x in b], U

def lattice_points(B, lo, hi):
    """all integer c with sum c_i B_i in the box [lo, hi] are among the yielded c (superset; exact test later).
    The box is scaled to a cube, the basis LLL-reduced in that metric, then a coordinate box is enumerated."""
    import numpy as np
    n = len(B); ctr = [(l + h)/2 for l, h in zip(lo, hi)]; rad = [max((h - l)/2, 1e-9) for l, h in zip(lo, hi)]
    Bs = [[x/r for x, r in zip(col, rad)] for col in B]
    R, U = lll(Bs)
    M = np.array(R, dtype=float).T; Mi = np.linalg.inv(M)
    c0 = Mi @ np.array([c/r for c, r in zip(ctr, rad)])
    rng = []
    for i in range(n):
        w = sum(abs(Mi[i][j]) for j in range(n))
        rng.append(range(floor(c0[i] - w) - 1, ceil(c0[i] + w) + 2))
    tot = 1
    for r in rng: tot *= len(r)
    assert tot < 5_000_000, ("box too large", tot)
    for y in itertools.product(*rng):
        yield tuple(sum(y[k]*U[k][i] for k in range(n)) for i in range(n))

def snf_solve(rows, rhs):
    """Solve rows * y == rhs (mod Z) for y in (Q/Z)^n; rows integer matrix (list of lists, k x n, rank n).
    Returns (particular solution, list of generators of the solution group mod Z^n) or None."""
    import sympy
    from sympy.matrices.normalforms import smith_normal_form
    M = sympy.Matrix(rows)
    k, n = M.shape
    # Smith form via sympy's invariant factors with explicit transforms: do it by hand (Hermite/Smith on integers)
    U, D, V = smith_with_transforms(M)
    # D = U M V, U in GL_k(Z), V in GL_n(Z);  M y = r (mod Z^k) <=> D (V^-1 y) = U r (mod Z^k)
    r = U * sympy.Matrix(rhs)
    z = []; gens = []
    for i in range(k):
        di = D[i, i] if i < n else 0
        if di == 0:
            if sympy.Rational(r[i]).q != 1: return None
        else:
            z.append(sympy.Rational(r[i]) / di)
    if len(z) < n: raise ValueError("not full rank")
    for i in range(n):
        if D[i, i] != 1:
            e = [0]*n; e[i] = sympy.Rational(1, D[i, i]); gens.append((V * sympy.Matrix(e), int(D[i, i])))
    y0 = V * sympy.Matrix(z)
    return y0, gens

def smith_with_transforms(M):
    import sympy
    A = sympy.Matrix(M); k, n = A.shape
    U = sympy.eye(k); V = sympy.eye(n)
    t = 0
    while t < min(k, n):
        # choose pivot: smallest nonzero |entry| in submatrix
        best = None
        for i in range(t, k):
            for j in range(t, n):
                if A[i, j] != 0 and (best is None or abs(A[i, j]) < abs(A[best[0], best[1]])): best = (i, j)
        if best is None: break
        i, j = best
        A.row_swap(t, i); U.row_swap(t, i); A.col_swap(t, j); V.col_swap(t, j)
        done = False
        while not done:
            done = True
            for i in range(t+1, k):
                if A[i, t] != 0:
                    f = A[i, t] // A[t, t]
                    A[i, :] = A[i, :] - f*A[t, :]; U[i, :] = U[i, :] - f*U[t, :]
                    if A[i, t] != 0:
                        A.row_swap(t, i); U.row_swap(t, i); done = False
            for j in range(t+1, n):
                if A[t, j] != 0:
                    f = A[t, j] // A[t, t]
                    A[:, j] = A[:, j] - f*A[:, t]; V[:, j] = V[:, j] - f*V[:, t]
                    if A[t, j] != 0:
                        A.col_swap(t, j); V.col_swap(t, j); done = False
            if done:
                bad = [(i, j) for i in range(t+1, k) for j in range(t+1, n) if A[i, j] % A[t, t] != 0]
                if bad:
                    i, j = bad[0]; A[t, :] = A[t, :] + A[i, :]; U[t, :] = U[t, :] + U[i, :]; done = False
        if A[t, t] < 0: A[t, :] = -A[t, :]; U[t, :] = -U[t, :]
        t += 1
    return U, A, V

MASKS2 = [m for m in range(256) if bin(m).count("1") == 2]
MASKS4 = [m for m in range(256) if bin(m).count("1") == 4]

def gamma_exists(T, v, A2, cap=2_000_000):
    """rank-0 v with integral degree-2 part A2; is there gamma with e^{-gamma} v integral?  exact."""
    import sympy
    # linear map gamma -> gamma ^ A2 : Q^28 -> Q^70 (integer matrix)
    rows = [[0]*28 for _ in range(70)]
    for j, mg in enumerate(MASKS2):
        img = rw({mg: Fr(1)}, A2)
        for mk, c in img.items():
            assert c.denominator == 1; rows[MASKS4.index(mk)][j] = int(c)
    rhs = [deg(v, 4).get(mk, Fr(0)) for mk in MASKS4]
    sol = snf_solve(rows, rhs)
    if sol is None: return False, 0
    y0, gens = sol
    size = 1
    for _, d in gens: size *= d
    if size > cap: return None, size
    for cs in itertools.product(*[range(d) for _, d in gens]):
        y = y0
        for c, (g, _) in zip(cs, gens): y = y + c*g
        gam = {MASKS2[i]: Fr(int(sympy.Rational(y[i]).p), int(sympy.Rational(y[i]).q)) for i in range(28) if y[i] != 0}
        w = rw(expo(gam, -1), v)
        if isint(w): return True, size
    return False, size

def search(T, CHIMAX=6, verbose=False):
    Mo = T.Mo; A = Mo.A; q = Mo.q; I = Mo.I; X = T.X
    found = []; info = {"X": X}
    omega = (Fr(1, 2), Fr(1, 2)) if A.D % 4 == 1 else (Fr(0), Fr(1))
    q1, q2 = emb(A, q)
    # ---------- rank 0
    th = [T.theta(ONE), T.theta(omega)]
    cf = saturate(th)                                   # m in Z-span of these <=> Theta_m integral
    mb = [add(sc(c[0], ONE), sc(c[1], omega)) for c in cf]
    R = CHIMAX / (4*float(I))                           # Tr(qbar m^2) <= R
    lo = [-sqrt(R/q2), -sqrt(R/q1)]; hi = [sqrt(R/q2), sqrt(R/q1)]
    B = [list(emb(A, x)) for x in mb]
    n0 = 0; undecided = []
    for c in lattice_points(B, lo, hi):
        m = add(sc(c[0], mb[0]), sc(c[1], mb[1]))
        if m == ZERO: continue
        Y = I*A.tr(A.mul(A.conj(q), A.mul(m, m)))
        if 4*Y > CHIMAX: continue
        for chi in range(1, CHIMAX + 1):
            b2 = (Fr(chi, 4) - Y) / I
            b = frsqrt(b2)
            if b is None: continue
            for bb in ({b, -b}):
                v = T.v(0, bb, m); assert Mo.chi(v) == chi
                n0 += 1
                try: ok, size = gamma_exists(T, v, T.theta(m))
                except ValueError: ok, size = None, "degenerate Theta_m"   # only possible for split F
                if ok: found.append(("rank0", m, bb, chi))
                elif ok is None: undecided.append(("rank0", m, bb, chi, size))
    info["rank0_candidates"] = n0
    # ---------- rank 1
    if 4*X <= CHIMAX:
        w1 = lin((Fr(1, 2), wedge(A, T.T1, T.T1)))
        def d4(sv):    # degree-4 part of -(s w1 + conj) as rational form
            y = fmul(A, sv, w1); return Mo.rat(lin((-1, y), (-1, fconj(A, y))))
        gens4 = [d4(ONE), d4(omega), Mo.t1t2]
        cf = saturate(gens4)
        Bv = []
        for c in cf:
            sv = add(sc(c[0], ONE), sc(c[1], omega)); Bv.append((sv, c[2]))
        R1 = (CHIMAX/4 - float(X)) / float(I)
        mm1, mm2 = sqrt(max(R1, 0)/q2), sqrt(max(R1, 0)/q1)
        lo = [q1, q2, -sqrt(CHIMAX/(4*float(I))) - mm1*mm2]; hi = [q1 + mm1**2, q2 + mm2**2, -lo[2]]
        B = [list(emb(A, sv)) + [float(C)] for sv, C in Bv]
        n1 = 0
        for c in lattice_points(B, lo, hi):
            sv = ZERO; C = Fr(0)
            for ci, (s_, C_) in zip(c, Bv): sv = add(sv, sc(ci, s_)); C += ci*C_
            for m in fsqrt(A, add(sv, sc(-1, q))):
                b = C + A.nm(m)
                if T.chi_formula(1, b, m) > CHIMAX: continue
                n1 += 1
                v = T.v(1, b, m)
                kap = rw(expo(T.theta(m), -1), v)
                if isint(kap): found.append(("rank1", m, b, Mo.chi(v)))
        info["rank1_candidates"] = n1
    a = 2
    while 4*a*a*X <= CHIMAX:      # rank >= 2: necessary condition v^vee v integral (vv_candidates, defined below)
        c = vv_candidates(T, a, CHIMAX)
        if c: info.setdefault("rank>=2 not excluded", []).append((a, c))
        info.setdefault("rank>=2 vv-checked", []).append(a); a += 1
    info["undecided"] = undecided
    return found, info

def vv_candidates(T, a, CHIMAX=6):
    """rank a >= 1: all (b, m) with chi(v) <= CHIMAX and v^vee v integral (a B-field invariant, so necessary for
    twisted integrality).  Uses (v^vee v)_4 = -2(s' w1 + conj) + 2 C' Theta1Theta2, s' = a^2 q + m^2, C' = ab - Nm m
    (asserted on every candidate against the direct product)."""
    Mo = T.Mo; A = Mo.A; q = Mo.q; I = Mo.I; X = T.X
    omega = (Fr(1, 2), Fr(1, 2)) if A.D % 4 == 1 else (Fr(0), Fr(1))
    q1, q2 = emb(A, q)
    w1 = lin((Fr(1, 2), wedge(A, T.T1, T.T1)))
    def d4(sv):
        y = fmul(A, sv, w1); return Mo.rat(lin((-2, y), (-2, fconj(A, y))))
    gens4 = [d4(ONE), d4(omega), rlin((2, Mo.t1t2))]
    Bv = [(add(sc(c[0], ONE), sc(c[1], omega)), c[2]) for c in saturate(gens4)]
    R1 = (CHIMAX/4 - a*a*float(X)) / float(I)
    if R1 < 0: return []
    mm1, mm2 = sqrt(R1/q2), sqrt(R1/q1); bmax = sqrt(R1)
    lo = [a*a*q1, a*a*q2, -a*bmax - mm1*mm2]; hi = [a*a*q1 + mm1**2, a*a*q2 + mm2**2, a*bmax + mm1*mm2]
    B = [list(emb(A, sv)) + [float(C)] for sv, C in Bv]
    out = []
    for c in lattice_points(B, lo, hi):
        sv = ZERO; C = Fr(0)
        for ci, (s_, C_) in zip(c, Bv): sv = add(sv, sc(ci, s_)); C += ci*C_
        for m in fsqrt(A, add(sv, sc(-a*a, q))):
            b = (C + A.nm(m)) / a
            if T.chi_formula(a, b, m) > CHIMAX: continue
            v = T.v(a, b, m); vv = rw(dual(v), v)
            assert deg(vv, 2) == {} and deg(vv, 6) == {}
            pred = rlin((Fr(1), d4(add(sc(a*a, q), A.mul(m, m)))), (2*(a*b - A.nm(m)), Mo.t1t2))
            assert {k: c for k, c in deg(vv, 4).items() if c} == {k: c for k, c in pred.items() if c}
            if isint(vv): out.append((b, m, Mo.chi(v)))
    return out
