#!/usr/bin/env python3
"""Is the image Z of Sym^2(W_K) in H^8 the sum of the subfield determinant spaces
   W_L = wedge^8_L H_1  (Q-dim 2 each)  over the three quadratic subfields L of K = Q(sqrt33, sqrt-3)?
   L = Q(sqrt-3), Q(sqrt-11) = Q(sqrt-99): imaginary, so W_L is a space of Weil classes of (A', L);
   L = K^+ = Q(sqrt33): real, so W_L should be Lefschetz (powers of the eigen-divisors).
   Here det_L is the L-determinant of 8 vectors of H_1 = K^4 = L^8, and w^L_c = Tr_{L/Q}(c det_L)."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement as cwr
import sympy as sp
from weil_intersections import CMquart, WeilData, wedge
from weil_middle_gram import mono

Kf = CMquart(33, 3, 0); W = WeilData(Kf, 4); N = W.N
th = [W.theta(u) for u in Kf.plus_basis()]; wb = [W.weil(c) for c in Kf.basis()]
Z = [wedge(wb[i], wb[j]) for i, j in cwr(range(4), 2)]
U = [mono(th, (a, 4 - a)) for a in range(5)]

class Quad:
    """L = Q(r), r^2 = D; elements (a, b) = a + b r"""
    def __init__(s, D): s.D = F(D)
    def mul(s, x, y): return (x[0]*y[0] + s.D*x[1]*y[1], x[0]*y[1] + x[1]*y[0])
    def inv(s, x):
        n = x[0]**2 - s.D*x[1]**2; return (x[0]/n, -x[1]/n)
    def sub(s, x, y): return (x[0]-y[0], x[1]-y[1])
    def tr(s, x): return 2*x[0]
Z0 = (F(0), F(0))
def to_L(name, c):
    """K-element (c0,c1,c2,c3) in basis 1,s,t,st  ->  (alpha, beta) in L^2 with c = alpha + beta*g"""
    c0, c1, c2, c3 = c
    if name == 'Q(sqrt-3)':  return ((c0, c2), (c1, c3))           # r = t,  g = s
    if name == 'Q(sqrt33)':  return ((c0, c1), (c2, c3))           # r = s,  g = t
    if name == 'Q(sqrt-99)': return ((c0, c3), (c1, c2/33))        # r = st, g = s   (t = r s / 33)
def detL(L, M):
    M = [row[:] for row in M]; n = len(M); d = (F(1), F(0))
    for c in range(n):
        p = next((i for i in range(c, n) if M[i][c] != Z0), None)
        if p is None: return Z0
        if p != c: M[c], M[p] = M[p], M[c]; d = (-d[0], -d[1])
        d = L.mul(d, M[c][c]); iv = L.inv(M[c][c])
        for i in range(c+1, n):
            if M[i][c] == Z0: continue
            f = L.mul(M[i][c], iv)
            M[i] = [L.sub(M[i][j], L.mul(f, M[c][j])) for j in range(n)]
    return d
def weilL(name, D, cL):
    L = Quad(D); f = {}
    vecL = []
    for k in range(N):                       # Q-basis vector k of K^4 as a vector in L^8
        v = W.qb(k); row = []
        for comp in v:
            a, b = to_L(name, comp); row += [a, b]
        vecL.append(row)
    for S in combinations(range(N), 8):
        M = [vecL[k] for k in S]             # rows = vectors; det of 8x8 over L
        val = L.tr(L.mul(cL, detL(L, M)))
        if val: f[S] = F(val)
    return f
def rank(forms):
    keys = sorted(set().union(*[g.keys() for g in forms]))
    return sp.Matrix([[g.get(k, 0) for g in forms] for k in keys]).rank()
rZ, rU, rUZ = rank(Z), rank(U), rank(U + Z)
print(f"rank Z = {rZ}, rank U = {rU}, rank U+Z = {rUZ}")
WL = {}
for name, D in [('Q(sqrt-3)', -3), ('Q(sqrt-99)', -99), ('Q(sqrt33)', 33)]:
    WL[name] = [weilL(name, D, (F(1), F(0))), weilL(name, D, (F(0), F(1)))]
    r_self = rank(WL[name]); rz = rank(Z + WL[name]); ru = rank(U + WL[name])
    print(f"  W_L for L = {name:11s}: rank {r_self};  rank(Z + W_L) = {rz} (= {rZ} iff W_L in Z);"
          f"  rank(U + W_L) = {ru} (= {rU} iff W_L Lefschetz)")
    assert r_self == 2 and rz == rZ
    assert (ru == rU) == (D > 0)
tot = rank(sum(WL.values(), []))
print(f"rank of W_Q(sqrt-3) + W_Q(sqrt-11) + W_Q(sqrt33) = {tot}   (= rank Z = {rZ} iff they span Z)")
assert tot == rZ == 6
print("ALL ASSERTIONS PASS:  image of Sym^2(W_K) in H^8  =  W_Q(sqrt-3) (+) W_Q(sqrt-11) (+) W_K+,")
print("                      the last Lefschetz, the first two genuine Weil classes of (A', L)")
