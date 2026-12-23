#!/usr/bin/env python3
"""Part III: the COMPLETE intersection form on the flat (= generic-Hodge) classes of the quartic
eightfold, in the degrees chi(v,v) needs -- H^4 x H^12 and the middle H^8 x H^8.

Spanning sets (Q-bases of NS (x) Q = K^+ given by theta_1, theta_s; of W_K = K by w_1, w_s, w_t, w_st):
  H^4  : theta-monomials of degree 2 (3)  +  w_i (4)                            -> expect rank 7
  H^8  : theta-monomials of degree 4 (5)  +  w_i * theta-mon deg 2 (12)  +  w_i w_j (10)  -> expect 13
  H^12 : theta-monomials of degree 6 (7)  +  w_i * theta-mon deg 4 (20)         -> expect rank 7
The expected ranks are the flat Hodge numbers 1,2,7,8,13,8,7,2,1 computed independently by Weyl
integration in flat_hodge_ring.py, so each rank here is a cross-check of that table by a completely
different method (exterior algebra over Q, no representation theory).
"""
from fractions import Fraction as F
from itertools import combinations_with_replacement as cwr
import time
from weil_intersections import CMquart, WeilData, wedge, top2, power

def mono(fs, e):
    r = {(): F(1)}
    for f, k in zip(fs, e):
        for _ in range(k): r = wedge(r, f)
    return r

def rank_and_gram(rows, cols, N):
    G = [[top2(a, b, N) for b in cols] for a in rows]
    return G, matrank(G)

def matrank(A):
    if not A or not A[0]: return 0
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
        if r == len(M): break
    return r

if __name__ == '__main__':
    t0 = time.time()
    Kf = CMquart(33, 3, 0); n = 4
    W = WeilData(Kf, n); N = W.N
    th = [W.theta(u) for u in Kf.plus_basis()]
    wb = [W.weil(c) for c in Kf.basis()]
    wn = ['w1', 'ws', 'wt', 'wst']
    def thmon(k): return [(mono(th, (a, k-a)), f"t1^{a}ts^{k-a}") for a in range(k+1)]
    print(f"K = {Kf.name}, dim A = {N//2};  theta has {len(th[0])}/{len(th[1])} terms, "
          f"Weil forms {[len(w) for w in wb]}")

    # ---------- H^4 x H^12 ----------
    H4  = [(m, s) for m, s in thmon(2)] + [(wb[i], wn[i]) for i in range(4)]
    H12 = [(m, s) for m, s in thmon(6)] + \
          [(wedge(wb[i], m), f"{wn[i]}*{s}") for i in range(4) for m, s in thmon(4)]
    G, r = rank_and_gram([h[0] for h in H4], [h[0] for h in H12], N)
    print(f"\nH^4 ({len(H4)} spanning) x H^12 ({len(H12)} spanning): rank = {r}   "
          f"[flat Hodge number h^4 = h^12 = 7 -> {'MATCHES' if r == 7 else 'MISMATCH'}]")
    assert r == 7
    # the orthogonal splitting
    blk = [[G[i][j] for j in range(7)] for i in range(3)]
    print("  Sym^2(NS) x Sym^6(NS) block (3 x 7), rank", matrank(blk))
    blkW = [[G[3+i][j] for j in range(7)] for i in range(4)]
    print("  W x Sym^6(NS) block (4 x 7):", 'all zero' if all(v == 0 for row in blkW for v in row)
          else 'NONZERO -- the splitting claim fails')
    assert all(v == 0 for row in blkW for v in row)

    # ---------- H^8 x H^8, the middle ----------
    H8 = [(m, s) for m, s in thmon(4)] + \
         [(wedge(wb[i], m), f"{wn[i]}*{s}") for i in range(4) for m, s in thmon(2)] + \
         [(wedge(wb[i], wb[j]), f"{wn[i]}{wn[j]}") for i, j in cwr(range(4), 2)]
    print(f"\nH^8: {len(H8)} spanning classes (5 theta-monomials + 12 w*theta^2 + 10 w.w)")
    G8, r8 = rank_and_gram([h[0] for h in H8], [h[0] for h in H8], N)
    print(f"  rank of the middle intersection form on them = {r8}   "
          f"[flat Hodge number h^8 = 13 -> {'MATCHES' if r8 == 13 else 'MISMATCH'}]")
    assert r8 == 13
    # block structure
    idx_t  = list(range(0, 5)); idx_wt = list(range(5, 17)); idx_ww = list(range(17, 27))
    def blkrank(I, J): return matrank([[G8[i][j] for j in J] for i in I])
    def blkzero(I, J): return all(G8[i][j] == 0 for i in I for j in J)
    print(f"  block ranks:  (theta^4,theta^4) {blkrank(idx_t,idx_t)}   "
          f"(theta^4, w.theta^2) {'0 (orthogonal)' if blkzero(idx_t,idx_wt) else blkrank(idx_t,idx_wt)}   "
          f"(theta^4, w.w) {blkrank(idx_t,idx_ww)}")
    print(f"                (w.theta^2, w.theta^2) {blkrank(idx_wt,idx_wt)}   "
          f"(w.theta^2, w.w) {'0 (orthogonal)' if blkzero(idx_wt,idx_ww) else blkrank(idx_wt,idx_ww)}   "
          f"(w.w, w.w) {blkrank(idx_ww,idx_ww)}")
    # the 4 x 4 form on w_i theta_1^2, in ratios -- this is the one chi(v,v) sees quadratically
    base = G8[5][5]
    sub = [[F(G8[5+3*i][5+3*j], 1)/base for j in range(4)] for i in range(4)]
    print("  the form  (w_i t1^2, w_j t1^2) |-> int w_i w_j theta_1^4,  as ratios:")
    for row in sub: print("      ", [str(v) for v in row])
    print("  [= Tr_(K/Q)(c cbar)/2 on the basis 1, s, t, st of K, i.e. diag(1,33,3,99)]")
    assert [ [sub[i][j] for j in range(4)] for i in range(4)] == \
           [[F(1),F(0),F(0),F(0)],[F(0),F(33),F(0),F(0)],[F(0),F(0),F(3),F(0)],[F(0),F(0),F(0),F(99)]]
    print(f"\nALL ASSERTIONS PASS   [{time.time()-t0:.1f}s]")
