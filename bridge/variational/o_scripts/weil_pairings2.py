#!/usr/bin/env python3
"""Part II: the quartic form on W, and the full Gram of H^4_flat x H^12_flat.

Continues weil_intersections.py.  Claims tested, all normalization-free except where a single overall
constant is factored out:
  (Q1) int w_c^4 = 4! * N_{K/Q}(c) * kappa          -- the quartic form on W IS the norm form of K
  (Q2) int w_c ^ (any degree-6 monomial in NS) = 0  -- W is orthogonal to the whole divisor subring
  (Q3) hence H^4_flat = Sym^2(NS) _|_ W is an orthogonal splitting for the top pairing, and the
       image of Sym^6(NS) in H^12 has rank 3 = dim Sym^2(NS), not 7.
"""
from fractions import Fraction as F
import random, time
from weil_intersections import (CMquad, CMquart, WeilData, wedge, top2, top3, power, kcomb)

def mono(forms, exps):
    r = {(): F(1)}
    for f, e in zip(forms, exps):
        for _ in range(e): r = wedge(r, f)
    return r

def report(Kf, n, label):
    W = WeilData(Kf, n); N = W.N; d = Kf.d
    print(f"\n=== {label}: K = {Kf.name}, n = {n}, N = {N}, dim A = {N//2} ===")
    ths = [W.theta(u) for u in Kf.plus_basis()]          # a Q-basis of NS (x) Q
    wb  = [W.weil(c) for c in Kf.basis()]                # a Q-basis of W_K
    names_ns = ['th1', 'ths'][:len(ths)]
    names_w  = ['w_1', 'w_s', 'w_t', 'w_st'][:d]

    # ---- (Q1) the quartic form on W
    print("  (Q1) quartic form  int w_c^4   vs   4! * N_(K/Q)(c):")
    kappa = None; ok = True
    for co in [(1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1),(1,1,0,0),(1,0,1,0),(2,-1,1,3),(1,2,-3,1)][:8]:
        co = co[:d]
        if len(co) < d: continue
        c = kcomb(Kf, co, Kf.basis())
        wc = W.weil(c)
        if not wc: print(f"      c={co}: w_c = 0"); continue
        sq = wedge(wc, wc)
        if 2*n == N:   val = top2(wc, wc, N); power_lab = 2
        elif 4*n == N: val = top2(sq, sq, N); power_lab = 4
        else:          val = None; power_lab = None
        nm = Kf.norm(c)
        if val is None: continue
        import math
        fct = math.factorial(d)
        if nm != 0:
            k = F(val, 1) / (fct * nm)
            if kappa is None: kappa = k
            ok &= (k == kappa)
            print(f"      c={co}: int w_c^{power_lab} = {val},  N(c) = {nm},  "
                  f"int / ({d}! N(c)) = {k}")
        else:
            print(f"      c={co}: int w_c^{power_lab} = {val},  N(c) = 0  -> must vanish: "
                  f"{'OK' if val == 0 else 'FAIL'}")
            ok &= (val == 0)
    print(f"      --> quartic form is exactly {d}! * kappa * N_(K/Q) with kappa = {kappa}: "
          f"{'CONFIRMED' if ok else 'FAILED'}")
    assert ok

    # ---- (Q2) W against every degree-(N-n)/2 monomial in NS
    k6 = (N - n)//2
    print(f"  (Q2) int w ^ (monomials of degree {k6} in NS):")
    allzero = True
    exps = [(a, k6-a) for a in range(k6+1)] if len(ths) == 2 else [(k6,)]
    for e in exps:
        M = mono(ths, e)
        vals = [top2(w, M, N) for w in wb]
        allzero &= all(v == 0 for v in vals)
        print(f"      th1^{e[0]}"+(f" ths^{e[1]}" if len(e)>1 else "")+f" : {[str(v) for v in vals]}")
    print(f"      --> W is orthogonal to the whole degree-{k6} part of the divisor subring: "
          f"{'CONFIRMED' if allzero else 'FAILED'}")
    assert allzero

    # ---- (Q3) rank of Sym^{k6}(NS) -> H^{2 k6}, via its pairing with Sym^2(NS) in H^4
    if len(ths) == 2 and n == 4:
        deg2 = [(2,0),(1,1),(0,2)]
        M2 = [mono(ths, e) for e in deg2]
        M6 = [mono(ths, e) for e in exps]
        A = [[top2(m6, m2, N) for m2 in M2] for m6 in M6]
        r = matrank(A)
        print(f"  (Q3) pairing matrix Sym^{k6}(NS) x Sym^2(NS) -> Q has rank {r}")
        print(f"       (dim Sym^2 = 3, dim H^4_flat = 7 = 3 + 4, dim H^{2*k6}_flat = 7, "
              f"so rank 3 is forced by Poincare duality + (Q2))")
        # and the W-block, from part I
        G = [[top3(wb[i], wb[j], power(ths[0], (N-2*n)//2), N) for j in range(d)] for i in range(d)]
        print(f"  (Q3) W x W.theta^{(N-2*n)//2} block, as ratios to the (1,1) entry:")
        base = G[0][0]
        print("       ", [[str(F(G[i][j], 1)/base) for j in range(d)] for i in range(d)])

def matrank(A):
    M = [[F(x) for x in row] for row in A]; r = 0
    for c in range(len(M[0])):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        pv = M[r][c]; M[r] = [x/pv for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f0 = M[i][c]; M[i] = [a - f0*b for a, b in zip(M[i], M[r])]
        r += 1
    return r

if __name__ == '__main__':
    t0 = time.time(); random.seed(1)
    report(CMquad(1), 4, "CONTROL (Weil abelian fourfold)")
    report(CMquart(33, 3, 0), 4, "TARGET (quartic eightfold)")
    print(f"\nALL ASSERTIONS PASS   [{time.time()-t0:.1f}s]")
