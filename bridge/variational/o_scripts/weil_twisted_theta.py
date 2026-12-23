#!/usr/bin/env python3
"""Test a prediction of the by-hand proof (o_weil_intersection.md section 7).

The proof decomposes H^1 (x) C over the embeddings of K.  It predicts that for theta_u with u in K^+
    int w_c ^ w_c' ^ theta_u^4  =  const * Tr_{K/Q}( (u')^4 * c * bar c' )
where u' is the Galois conjugate of u in the real quadratic field K^+.  The reason: the complement of
the pair (sigma, sigma-bar) is the OTHER real place, and theta_u restricted there scales by that
place's value of u.  This is a non-trivial test, because for u = 1 the twist is invisible.
"""
from fractions import Fraction as F
from weil_intersections import CMquart, WeilData, top3, power, kcomb

Kf = CMquart(33, 3, 0); W = WeilData(Kf, 4); N = W.N
wb = [W.weil(c) for c in Kf.basis()]
for (u0, u1) in [(1, 1), (2, -1), (5, 1)]:
    u  = (F(u0), F(u1), F(0), F(0))
    up = (F(u0), F(-u1), F(0), F(0))                  # Galois conjugate in K^+
    T  = power(W.theta(u), 4)
    G  = [[top3(wb[i], wb[j], T, N) for j in range(4)] for i in range(4)]
    up4 = Kf.mul(Kf.mul(up, up), Kf.mul(up, up))
    P  = [[Kf.trace(Kf.mul(up4, Kf.mul(bi, Kf.conj(bj)))) for bj in Kf.basis()] for bi in Kf.basis()]
    # find the constant from a nonzero entry, then check every entry
    i0, j0 = next((i, j) for i in range(4) for j in range(4) if P[i][j] != 0)
    k = F(G[i0][j0]) / P[i0][j0]
    ok = all(F(G[i][j]) == k * P[i][j] for i in range(4) for j in range(4))
    print(f"u = {u0} + {u1} s :  Gram = const * Tr((u')^4 c cbar') ?  {'YES' if ok else 'NO'}   const = {k}")
    assert ok
print("ALL ASSERTIONS PASS")
