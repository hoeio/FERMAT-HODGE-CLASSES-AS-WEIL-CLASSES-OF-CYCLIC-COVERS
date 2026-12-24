#!/usr/bin/env python3
"""Own check of paper 51, Section 6.1: planes P in P^4 on which the Horrocks-Mumford bundle H is unstable.
(1) From my own HM complex: T(v0,v1,v2) = D2(v0) D1(v1) D0(v2) is alternating, and its ten 2x2 minors and the Pluecker
    quadrics cut a locus of affine dimension <= 3: adding 3 random linear forms leaves an algebra that is zero in some
    degree (mod p; the dimension mod p bounds the dimension over Q from above).
(2) Direct test, not using the transgression: H^0(H(-3)|P) = {(s0,s1,s2) in H^0(H(-2)|P)^3 : x_i s_j = x_j s_i in
    H^0(H(-1)|P)}, by linear algebra on the line complex; compared with rank T <= 1 plane by plane."""
import itertools
import random
import sys
import numpy as np
import sympy as sp
import q_p51_hm as HM

v = HM.v
D = HM.build('pivot')
DT = [np.array([[[int(sp.Poly(e, *v).coeff_monomial(x)) if e != 0 else 0 for e in M.row(i)] for i in range(M.rows)]
                for x in v], dtype=np.int64) for M in D]       # DT[k][a] = coefficient matrix of v_a
assert [M.shape for M in D] == [(10, 2), (15, 10), (5, 15)]
at = lambda k, w, p: np.tensordot(w, DT[k], axes=1) % p


def rref(M, p):
    M = M.copy() % p; piv = []; r = 0
    for c in range(M.shape[1]):
        nz = np.nonzero(M[r:, c])[0] if r < M.shape[0] else []
        if len(nz) == 0:
            continue
        j = r + nz[0]; M[[r, j]] = M[[j, r]]
        M[r] = M[r]*pow(int(M[r, c]), -1, p) % p
        o = M[:, c].copy(); o[r] = 0
        M = (M - np.outer(o, M[r])) % p
        piv.append(c); r += 1
    return M[:r], piv


def ker(M, p):
    R, piv = rref(M, p); n = M.shape[1]
    free = [c for c in range(n) if c not in piv]
    K = np.zeros((len(free), n), dtype=np.int64)
    for i, c in enumerate(free):
        K[i, c] = 1
        for j, q in enumerate(piv):
            K[i, q] = -R[j, c] % p
    return K


rk = lambda M, p: len(rref(M, p)[1])
T = lambda P, p: at(2, P[0], p) @ at(1, P[1], p) % p @ at(0, P[2], p) % p


def h0_direct(P, p):                  # (h^0(H(-2)|P), h^0(H(-3)|P))
    d2 = np.vstack([at(2, w, p) for w in P])                        # 15 constants -> 5 x 3 linear forms
    K = ker(d2, p)                                                  # H^0(H(-2)|P)
    k = len(K)
    if not k:
        return 0, 0
    im = np.vstack([at(1, w, p) for w in P])                        # 10 constants -> 15 x 3: image in H^0 of 15 O(1)
    cols, pr = [], [(0, 1), (0, 2), (1, 2)]
    for j in range(3):
        for s in K:                                                 # unknown coefficient of s in s_j
            col = np.zeros(135, dtype=np.int64)
            for e, (a, b) in enumerate(pr):                         # x_a s_b - x_b s_a
                if j == b: col[45*e + 15*a:45*e + 15*a + 15] += s
                if j == a: col[45*e + 15*b:45*e + 15*b + 15] -= s
            cols.append(col)
    for e in range(3):
        for c in range(10):
            col = np.zeros(135, dtype=np.int64); col[45*e:45*e + 45] = im[:, c]; cols.append(col)
    M = np.array(cols).T % p
    return k, len(cols) - rk(M, p) - (30 - 3*rk(im, p))


def main():
    p0 = 32003
    rng = np.random.default_rng(3)
    for _ in range(5):
        P = rng.integers(0, p0, (3, 5)); t = T(P, p0)
        for q in itertools.permutations(range(3)):
            s = HM.sgn(list(q))
            assert ((T(P[list(q)], p0) - s*t) % p0 == 0).all()
        assert rk(t, p0) == 2 and h0_direct(P, p0) == (0, 0)
    print("T is alternating; 5 random planes mod %d: rank T = 2 and h^0(H(-2)|P) = h^0(H(-3)|P) = 0" % p0)

    # T as linear forms in Pluecker coordinates, own matrix
    trip = list(itertools.combinations(range(5), 3))
    Tl = [[{} for _ in range(2)] for _ in range(5)]
    for n, tr in enumerate(trip):
        t = T(np.eye(5, dtype=np.int64)[list(tr)], p0)
        for i in range(5):
            for j in range(2):
                if t[i, j]: Tl[i][j][n] = int(t[i, j])
    lm = lambda a, b, s=1: {tuple(sorted((i, j))): 0 for i in a for j in b}
    def prod(a, b, out, s):
        for i, x in a.items():
            for j, y in b.items():
                m = tuple(sorted((i, j))); out[m] = (out.get(m, 0) + s*x*y) % p0
    quads = []
    for i, k in itertools.combinations(range(5), 2):
        o = {}; prod(Tl[i][0], Tl[k][1], o, 1); prod(Tl[k][0], Tl[i][1], o, -1); quads.append(o)
    idx = {t: n for n, t in enumerate(trip)}
    for i in range(5):                # Pluecker relations of Gr(3,5): sum over j of p_{i a j}... with index i common
        a, b, c, d = [x for x in range(5) if x != i]
        co = lambda *q: (idx[tuple(sorted(q))], HM.sgn(list(q)))
        o = {}
        for (q1, q2, s) in (((i, a, b), (i, c, d), 1), ((i, a, c), (i, b, d), -1), ((i, a, d), (i, b, c), 1)):
            (m1, s1), (m2, s2) = co(*q1), co(*q2)
            m = tuple(sorted((m1, m2))); o[m] = (o.get(m, 0) + s*s1*s2) % p0
        quads.append(o)
    P = rng.integers(0, p0, (3, 5))
    val = [int(round(sp.Matrix(P[:, list(t)].tolist()).det())) % p0 for t in trip]
    assert all(sum(c*val[m[0]]*val[m[1]] for m, c in q.items()) % p0 == 0 for q in quads[10:])
    assert any(sum(c*val[m[0]]*val[m[1]] for m, c in q.items()) % p0 for q in quads[:10])

    # cut by L random linear forms: eliminate the last L variables, Hilbert function of the quotient
    def hilbert(L, dmax):
        nv = 10 - L
        S = np.vstack([np.eye(nv, dtype=np.int64), rng.integers(0, p0, (L, nv))])
        Q = []
        for q in quads:
            A = np.zeros((nv, nv), dtype=np.int64)
            for (i, j), c in q.items(): A = (A + c*np.outer(S[i], S[j])) % p0
            Q.append({(i, j): int((A[i, j] + (A[j, i] if i != j else 0)) % p0) for i in range(nv) for j in range(i, nv)})
        hf = []
        for d in range(2, dmax + 1):
            mon = {m: n for n, m in enumerate(itertools.combinations_with_replacement(range(nv), d))}
            rows = []
            for m in itertools.combinations_with_replacement(range(nv), d - 2):
                for q in Q:
                    r = np.zeros(len(mon), dtype=np.int64)
                    for e, c in q.items(): r[mon[tuple(sorted(m + e))]] = c
                    rows.append(r)
            hf.append(len(mon) - rk(np.array(rows), p0))
            if hf[-1] == 0: break
        return hf
    h3, h2 = hilbert(3, 7), hilbert(2, 6)
    print("Hilbert function (degrees 2,3,..) after 3 random linear cuts:", h3, "; after 2 cuts:", h2)
    assert h3[-1] == 0 and h2[-1] != 0
    print("=> affine dim <= 3, i.e. the unstable locus has dim <= 2, codim >= 4 in Gr(3,5): PASS;",
          "total length 1 + 7 + %d = %d" % (sum(h3), 8 + sum(h3)))

    # (2) all planes over F_p
    for p in [int(a) for a in sys.argv[1:]] or [3, 7]:
        total = bad = direct = mism = low = 0
        rnd = random.Random(p)
        for piv in itertools.combinations(range(5), 3):
            fr = [(r, c) for r in range(3) for c in range(piv[r] + 1, 5) if c not in piv]
            for vals in itertools.product(range(p), repeat=len(fr)):
                P = np.zeros((3, 5), dtype=np.int64)
                for r in range(3): P[r, piv[r]] = 1
                for (r, c), x in zip(fr, vals): P[r, c] = x
                t = T(P, p); total += 1
                un = not any((t[i, 0]*t[k, 1] - t[k, 0]*t[i, 1]) % p for i in range(5) for k in range(i))
                bad += un
                if un or rnd.random() < (1 if p < 5 else 0.05):
                    k, h = h0_direct(P, p); direct += 1; low += (k > 0 and not un)
                    mism += (h > 0) != un or h != 2 - rk(t, p)
        print("p=%d: %d planes, %d unstable (%.2f p^2); direct h^0 on %d planes, %d of them stable with h^0(H(-2)|P)>0; mismatches %d"
              % (p, total, bad, bad/p**2, direct, low, mism), flush=True)
        assert mism == 0 and bad > 0
    print("ALL ASSERTIONS PASS")


if __name__ == '__main__':
    main()
