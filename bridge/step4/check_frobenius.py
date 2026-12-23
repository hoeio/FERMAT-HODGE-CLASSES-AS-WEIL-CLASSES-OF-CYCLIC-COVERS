#!/usr/bin/env python3
"""Frobenius shadow of the transfer  (+)_u V(ua)  <->  wedge^n_F H^1(J^new).

For chi of order m on F_p (p = 1 mod m), f(t) = prod_j (t-p_j)^{a_j}, sum a_j = 0 mod m, n+2 distinct points,
L(X) = sum_{D>=0 on P^1 - S} chi(f(D)) X^deg D = prod_{i=1..n} (1 - alpha_i X)   (H^1_c of the rank-one sheaf).
Counting effective divisors of degree n = points [F] of P^n with all F(p_j) != 0, and using the single linear
relation sum_j c_j F(p_j) = 0, c_j = 1/prod_{i!=j}(p_j-p_i), gives the identity

    e_n := prod_i alpha_i = (-1)^n * chi(prod_j prod_{i!=j} (p_j-p_i)^{a_j}) * (1/p) * prod_j g(chi^{a_j}),      (*)

i.e. det of Frobenius on H^1(C)_chi = twist * (Frobenius eigenvalue of the Fermat line V(a)).
We compute the LEFT side from point counts on the curve over F_p..F_{p^{n/2}} (e_{n/2}, then the functional
equation e_n = p^{n/2} e_{n/2}/conj(e_{n/2})) and the RIGHT side from Gauss sums, for EVERY unit u (chi -> chi^u),
at the symmetric configuration and at a random one.  Also: fold-invariance e_i(chi^{u0 u}) = e_i(chi^u) must
hold at the symmetric configuration (K-structure) and must FAIL at a random one.
Negative controls: (N1) right side without the twist at a random configuration, (N2) right side with a wrong
tuple.  Python 3.8 + numpy.  Run: python3 check_frobenius.py   (about a minute)"""
import sys, random, cmath
import numpy as np

def prim_root(p):
    fs = set(); x = p - 1; d = 2
    while d * d <= x:
        while x % d == 0: fs.add(d); x //= d
        d += 1
    if x > 1: fs.add(x)
    return next(g for g in range(2, p) if all(pow(g, (p - 1) // q, p) != 1 for q in fs))

def setup(p, m):
    g = prim_root(p)
    dlog = np.full(p, -1, dtype=np.int64); x = 1
    for k in range(p - 1):
        dlog[x] = k % m; x = x * g % p
    return g, dlog                      # chi(x) = zeta_m^{dlog[x]}; dlog[0] = -1

def hist_exponent(norms_list, a, m, dlog):
    """norms_list[j] = array of N(t - p_j) in F_p over all t; returns histogram of E(t)=sum a_j dlog N(t-p_j) mod m
    over t with f(t) != 0."""
    E = np.zeros(norms_list[0].shape, dtype=np.int64); ok = np.ones(E.shape, dtype=bool)
    for aj, nv in zip(a, norms_list):
        d = dlog[nv]; ok &= d >= 0; E += aj * d
    return np.bincount((E % m)[ok], minlength=m)

def hists(p, m, a, pts, dlog, kmax):
    """histograms of chi-exponent of f(t) over F_{p^k}, k = 1..kmax (kmax <= 3)."""
    H = []
    t = np.arange(p, dtype=np.int64)
    H.append(hist_exponent([(t - c) % p for c in pts], a, m, dlog))
    if kmax >= 2:
        s = next(s for s in range(2, p) if pow(s, (p - 1) // 2, p) != 1)      # theta^2 = s
        y0, y1 = np.meshgrid(t, t, indexing='ij')
        H.append(hist_exponent([(((y0 - c) % p) ** 2 - s * y1 * y1) % p for c in pts], a, m, dlog))
    if kmax >= 3:
        assert p % 3 == 1
        s = next(s for s in range(2, p) if pow(s, (p - 1) // 3, p) != 1)      # theta^3 = s
        y1, y2 = np.meshgrid(t, t, indexing='ij')
        base = (s * y1 ** 3 + s * s % p * y2 ** 3) % p; cross = 3 * s * y1 * y2 % p
        h = np.zeros(m, dtype=np.int64)
        for y0 in range(p):
            h += hist_exponent([(((y0 - c) % p) ** 3 + base - ((y0 - c) % p) * cross) % p for c in pts], a, m, dlog)
        H.append(h)
    return H

def esym(H, m, u, p):
    """elementary symmetric functions e_1..e_k of Frobenius eigenvalues on H^1_c for chi^u; +1 = point at infinity."""
    z = np.exp(2j * np.pi * u * np.arange(m) / m)
    S = [complex(np.dot(h, z)) + 1 for h in H]             # S_k = -p_k (power sums)
    e = [-S[0]]
    if len(S) >= 2: e.append((S[0] ** 2 + S[1]) / 2)
    if len(S) >= 3: e.append(-(S[0] ** 3 + 3 * S[0] * S[1] + 2 * S[2]) / 6)
    return e

def gauss(p, m, k, dlog):
    x = np.arange(1, p)
    return complex(np.sum(np.exp(2j * np.pi * ((k * dlog[x]) % m) / m) * np.exp(2j * np.pi * x / p)))

def rhs(p, m, a, pts, dlog, u, twist=True):
    n = len(a) - 2; val = 1.0 / p
    for aj in a: val *= gauss(p, m, (u * aj) % m, dlog)
    if twist:
        ex = 0
        for j, pj in enumerate(pts):
            for i, pi_ in enumerate(pts):
                if i != j: ex += a[j] * int(dlog[(pj - pi_) % p])
        val *= cmath.exp(2j * cmath.pi * ((u * ex) % m) / m)
    return (-1) ** n * val

def run(name, p, m, a, pts, u0, expect_fold):
    n = len(a) - 2; g, dlog = setup(p, m)
    assert len(set(pts)) == len(pts) == n + 2
    H = hists(p, m, a, pts, dlog, n // 2)
    units = [u for u in range(1, m) if np.gcd(u, m) == 1]
    worst = 0.0; worst_not = 0.0; foldmax = 0.0; unit_dev = 0.0
    E = {}
    for u in units:
        e = esym(H, m, u, p); E[u] = e
        assert abs(e[-1]) > 1e-6
        lhs = p ** (n // 2) * e[-1] / e[-1].conjugate()
        r = rhs(p, m, a, pts, dlog, u)
        worst = max(worst, abs(lhs - r) / p ** (n // 2))
        worst_not = max(worst_not, abs(lhs - rhs(p, m, a, pts, dlog, u, twist=False)) / p ** (n // 2))
        w = r / p ** (n // 2); unit_dev = max(unit_dev, abs(abs(w) - 1), abs(w ** (2 * m) - 1))
    for u in units:
        foldmax = max(foldmax, max(abs(x - y) for x, y in zip(E[u], E[(u * u0) % m])) / p ** 0.5)
    print("%-34s p=%d  max|LHS-RHS|/p^(n/2) = %.2e   (without twist: %.2e)   fold-defect = %.2e   "
          "|RHS/p^(n/2) not a 2m-th root of 1| = %.1e" % (name, p, worst, worst_not, foldmax, unit_dev))
    return worst, worst_not, foldmax, H, dlog

if __name__ == "__main__":
    random.seed(4); TOL = 1e-6
    # ---------------- xi_55 ----------------
    m, p, u0 = 110, 331, 31; a = (1, 31, 81, 91, 71, 55); g = prim_root(p); z5 = pow(g, (p - 1) // 5, p)
    sym = [pow(z5, k, p) for k in range(5)] + [0]
    w, wn, fd, H, dlog = run("xi_55 symmetric (zeta_5^k, 0)", p, m, a, sym, u0, True)
    assert w < TOL and fd < TOL
    gen = random.sample(range(p), 6)
    w, wn, fd, _, _ = run("xi_55 random points %s" % gen, p, m, a, gen, u0, False)
    assert w < TOL            # transfer identity holds at EVERY configuration
    assert wn > 1e-2          # N1: no twist -> must fail
    assert fd > 1e-2          # folding is special to the symmetric configuration
    # N2: wrong tuple on the Fermat side (same curve counts): must fail
    bad = (1, 31, 81, 91, 72, 54); n = 4; worst = 0.0
    for u in (1, 3, 7):
        e = esym(H, m, u, p); lhs = p ** 2 * e[-1] / e[-1].conjugate()
        worst = max(worst, min(abs(lhs - rhs(p, m, bad, sym, dlog, u, tw)) for tw in (True, False)) / p ** 2)
    print("N2 wrong tuple %s: min mismatch %.2e" % (bad, worst)); assert worst > 1e-2
    # second prime for xi_55
    p = 661; g = prim_root(p); z5 = pow(g, (p - 1) // 5, p)
    w, wn, fd, _, _ = run("xi_55 symmetric", p, m, a, [pow(z5, k, p) for k in range(5)] + [0], u0, True)
    assert w < TOL and fd < TOL
    # ---------------- xi_68 ----------------
    m, p, u0 = 204, 409, 53; e68 = (1, 53, 157, 161, 169, 185, 13, 77); g = prim_root(p); z8 = pow(g, (p - 1) // 8, p)
    sym = [pow(z8, k, p) for k in range(8)]
    w, wn, fd, H, dlog = run("xi_68 symmetric (zeta_8^k)", p, m, e68, sym, u0, True)
    assert w < TOL and fd < TOL
    gen = random.sample(range(p), 8)
    w, wn, fd, _, _ = run("xi_68 random points", p, m, e68, gen, u0, False)
    assert w < TOL and wn > 1e-2 and fd > 1e-2
    # N3: symmetric points but exponents NOT in u-orbit order (a transposition): identity (*) still holds
    #     (it is configuration-free) but the fold-invariance must fail.
    swapped = (53, 1) + e68[2:]
    w, wn, fd, _, _ = run("xi_68 symmetric pts, swapped exps", p, m, swapped, sym, u0, False)
    assert w < TOL and fd > 1e-2
    print("ALL CHECKS PASSED (positive identities to < 1e-6 relative; negative controls fail by > 1e-2)")
