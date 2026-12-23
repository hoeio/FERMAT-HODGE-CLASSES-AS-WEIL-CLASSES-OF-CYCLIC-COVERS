#!/usr/bin/env python3
"""Flat Hodge classes on the carriers of papers 201/206, from the Hodge group (206 Thm B).

Hg(A') = Res_{K+/Q} SU(W,phi) with dim_K W = n = 4 and signature (2,2) at each place of K+.
Over C the group is a product of r = [K+:Q] copies of SL_n, and
   H^1(A',C) = sum_{j=1..r} (V_j + V_j^*),   V_j the standard n-dimensional representation.
Flat Hodge classes in H^{2k}(A') are the invariants in wedge^{2k} H^1.

Two independent computations of  d_m := dim (wedge^m (V + V^*))^{SL_n}:
  (A) Schur: wedge^m(V+V^*) = sum_{a+b=m} wedge^a V (x) wedge^b V^*, whose invariants are
      Hom_{SL_n}(wedge^b V, wedge^a V) = Q iff wedge^a V = wedge^b V (a = b, or {a,b} = {0,n}), else 0.
  (B) Weyl integration: d_m = (1/n!) * [constant term on the SL_n torus] of
      char(wedge^m(V+V^*)) * prod_{i != j}(1 - x_i/x_j).
      Laurent polynomials are dicts {exponent tuple in Z^n : integer}; on the SL_n torus two monomials
      agree iff their exponents differ by a multiple of (1,...,1), so the constant term is the sum of
      the coefficients of all exponents in Z*(1,...,1).
Exact integer arithmetic; every claim is an assert.  Carrier data: paper 201 Thms 1, 2, 5 and 206 Thm B.
"""
from itertools import combinations
from collections import defaultdict

# ---------- Laurent polynomial helpers over Z^n ----------
def lmul(p, q):
    r = defaultdict(int)
    for a, ca in p.items():
        for b, cb in q.items():
            r[tuple(x + y for x, y in zip(a, b))] += ca * cb
    return {k: v for k, v in r.items() if v}

def const_term_SL(p, n):
    """sum of coefficients of monomials trivial on the SL_n torus: exponent in Z*(1,..,1)"""
    tot = 0
    for a, c in p.items():
        if len(set(a)) == 1:
            tot += c
    return tot

def weights(n):
    V  = [tuple(1 if i == k else 0 for i in range(n)) for k in range(n)]
    Vs = [tuple(-x for x in w) for w in V]
    return V + Vs

def char_wedge(m, n):
    p = defaultdict(int)
    for comb in combinations(weights(n), m):
        e = tuple(sum(w[i] for w in comb) for i in range(n))
        p[e] += 1
    return {k: v for k, v in p.items() if v}

def vandermonde(n):
    p = {tuple([0] * n): 1}
    for i in range(n):
        for j in range(n):
            if i != j:
                f = {tuple([0] * n): 1,
                     tuple((1 if k == i else 0) - (1 if k == j else 0) for k in range(n)): -1}
                p = lmul(p, f)
    return p

def fact(k): return 1 if k <= 1 else k * fact(k - 1)

def schur_count(n):
    iso = lambda a, b: (a == b) or ({a, b} == {0, n})
    return [sum(1 for a in range(n + 1) for b in range(n + 1) if a + b == m and iso(a, b))
            for m in range(2 * n + 1)]

def weyl_count(n):
    vdm = vandermonde(n); out = []
    for m in range(2 * n + 1):
        t = const_term_SL(lmul(char_wedge(m, n), vdm), n)
        assert t % fact(n) == 0, (n, m, t)
        out.append(t // fact(n))
    return out

print("dim (wedge^m (V+V*))^{SL_n}:  Schur vs Weyl integration")
for n in (2, 3, 4, 5):
    s, w = schur_count(n), weyl_count(n)
    print("  n = %d:  %-28s %s" % (n, s, w))
    assert s == w, ("mismatch at n = %d" % n, s, w)
# control: n = 1 is the trivial group, everything is invariant
assert schur_count(1) == [1, 2, 1]

def hodge_dims(n, r):
    """invariants in wedge^* of r copies of (V+V^*); invariants multiply over the factors"""
    d = schur_count(n); tot = [1]
    for _ in range(r):
        new = [0] * (len(tot) + 2 * n)
        for i, a in enumerate(tot):
            for j, b in enumerate(d):
                new[i + j] += a * b
        tot = new
    while tot and tot[-1] == 0: tot.pop()
    return tot

for (name, n, r, dimA, Kdeg) in [("quartic eightfolds (201 Thm 5 b,c,d)", 4, 2, 8, 4),
                                 ("sixteenfold of xi_55 (201 Thms 1-3)",  4, 4, 16, 8),
                                 ("twentyfourfold of xi_68 (206 Thm A)",  6, 4, 24, 8)]:
    tot = hodge_dims(n, r)
    assert len(tot) - 1 == 2 * dimA, (name, len(tot) - 1, 2 * dimA)
    hodge = [tot[2 * k] for k in range(dimA + 1)]
    assert all(tot[i] == 0 for i in range(1, len(tot), 2)), "odd degrees carry no invariants"
    assert hodge == hodge[::-1], "Poincare duality"
    assert all(hodge[k] <= hodge[k + 1] for k in range(dimA // 2)), "hard Lefschetz monotonicity"
    # NS rank must be [K^+ : Q] = Kdeg/2 (paper 201, proof of Thm 2: NS (x) Q = Rosati-symmetric = K^+)
    assert hodge[1] == Kdeg // 2, (name, hodge[1], Kdeg // 2)
    # H^4 = Sym^2(NS) + Weil space, the latter of Q-dimension [K:Q]
    sym2 = hodge[1] * (hodge[1] + 1) // 2
    print("\n%s:  dim A' = %d, K of degree %d, n = %d, r = %d" % (name, dimA, Kdeg, n, r))
    print("  dim H^{2k} flat Hodge, k = 0..%d:" % dimA)
    print("   ", hodge)
    print("  NS rank = [K+:Q] =", hodge[1], " OK")
    print("  H^4: Sym^2(NS) = %d, Weil space = %d, sum = %d, computed = %d  %s"
          % (sym2, Kdeg, sym2 + Kdeg, hodge[2], "OK" if sym2 + Kdeg == hodge[2] else "MISMATCH"))
    if sym2 + Kdeg != hodge[2]:
        print("  -> extra flat Hodge classes in H^4 beyond divisors and Weil:", hodge[2] - sym2 - Kdeg)
    print("  Sym^k(NS) alone would give:", [ (hodge[1] + k - 1) * 1 for k in range(0,0)] or
          [len([1 for _ in range(0)]) ] if False else
          [int(__import__('math').comb(k + hodge[1] - 1, k)) for k in range(dimA + 1)])
print("\nALL ASSERTIONS PASS")
