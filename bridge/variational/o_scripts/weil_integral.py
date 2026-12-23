#!/usr/bin/env python3
"""Integral Weil classes and their intersection numbers on the TRUE lattice of an eightfold.

INPUT (JSON):  {"E": 16x16 integer alternating matrix of the polarization on Lambda = H_1(A,Z) = Z^16,
                "S": 16x16 rational matrix of the action of s = sqrt(D) on Lambda (column vectors),
                "T": 16x16 rational matrix of the action of t = sqrt(-q) on Lambda,
                "D": D, "q": q }            K = Q(s, t), s^2 = D, t^2 = -q  (biquadratic case, q rational)
OUTPUT: the lattice a in K with W_K cap H^4(A,Z) = { w_c : c in a }, in the basis 1,s,t,st; the Gram
matrix of int w_c w_c' theta^4 on a Z-basis of a; its determinant; the values int w_c^4 on that basis;
int theta^8 and the Pfaffian; the normalization-free invariant A^2/(int theta^8 kappa) (must be 8/35).

Integration: H^*(A,Z) = wedge^* Hom(Lambda, Z); the top monomial is oriented so that int theta^8 > 0.
"""
import json, sys
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement as cwr
import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form
from weil_intersections import CMquart, wedge, top2, top3, power

def load(path):
    d = json.load(open(path))
    conv = lambda M: [[F(x) for x in row] for row in M]
    return conv(d["E"]), conv(d["S"]), conv(d["T"]), d["D"], d["q"]

def matmul(A, B): return [[sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
def eye(n): return [[F(int(i == j)) for j in range(n)] for i in range(n)]

def analyse(E, S, T, D, q, label=""):
    n = 16; Kf = CMquart(D, q, 0)
    I = eye(n); ST = matmul(S, T)
    # --- consistency of the input
    assert matmul(S, S) == [[D*x for x in r] for r in I], "S^2 != D"
    assert matmul(T, T) == [[-q*x for x in r] for r in I], "T^2 != -q"
    assert matmul(S, T) == matmul(T, S), "S, T do not commute"
    Et = [list(r) for r in zip(*E)]
    assert all(E[i][j] == -E[j][i] for i in range(n) for j in range(n)), "E not alternating"
    # Rosati: E(Sx,y) = E(x,Sy) (s real), E(Tx,y) = -E(x,Ty) (t imaginary)
    StE = matmul([list(r) for r in zip(*S)], E); ES = matmul(E, S)
    TtE = matmul([list(r) for r in zip(*T)], E); ET = matmul(E, T)
    assert StE == ES, "s is not Rosati-symmetric"
    assert TtE == [[-x for x in r] for r in ET], "t is not Rosati-antisymmetric"
    # --- a K-basis v_1..v_4 inside Lambda, and K-coordinates of every e_k
    mats = [I, S, T, ST]
    def kspan_cols(vs):
        return [[sum(mats[a][i][k]*v[k] for k in range(n)) for i in range(n)] for v in vs for a in range(4)]
    vs = []
    for k in range(n):
        e = [F(int(i == k)) for i in range(n)]
        trial = vs + [e]
        if sp.Matrix(kspan_cols(trial)).rank() == 4*len(trial): vs = trial
        if len(vs) == 4: break
    assert len(vs) == 4
    Mcols = kspan_cols(vs)                                 # 16 columns: (a-th basis elt of K) * v_j
    M = sp.Matrix(Mcols).T                                 # 16 x 16, columns indexed by (j, a)
    Minv = M.inv()
    def kcoords(k):                                        # e_k = sum_j c_j v_j,  c_j in K
        col = Minv[:, k]
        return [tuple(F(int(sp.fraction(col[4*j + a])[0]), int(sp.fraction(col[4*j + a])[1])) for a in range(4)) for j in range(4)]
    KC = [kcoords(k) for k in range(n)]
    zero = (F(0),)*4
    def detK(rows):
        def dt(r, cols):
            if not cols: return Kf.one()
            tot = zero; i = r[0]
            for idx, j in enumerate(cols):
                sub = dt(r[1:], cols[:idx] + cols[idx+1:])
                t = Kf.mul(rows[i][j], sub); sg = 1 if idx % 2 == 0 else -1
                tot = tuple(p + sg*x for p, x in zip(tot, t))
            return tot
        return dt(tuple(range(4)), tuple(range(4)))
    # coefficient of w_c on e_S^* is Tr(c * det_K(KC[S])); record det_K for every 4-subset
    dets = {S_: detK([KC[k] for k in S_]) for S_ in combinations(range(n), 4)}
    basisK = Kf.basis()
    def weil(c): return {S_: F(Kf.trace(Kf.mul(c, d))) for S_, d in dets.items() if Kf.trace(Kf.mul(c, d)) != 0}
    # --- the integral Weil lattice  a = { c : all coefficients of w_c are integers }
    rows = [[F(Kf.trace(Kf.mul(b, d))) for b in basisK] for d in dets.values()]
    den = sp.ilcm(*[r.denominator for row in rows for r in row]) if rows else 1
    R = sp.Matrix([[int(x*den) for x in row] for row in rows if any(row)])
    H = hermite_normal_form(R.T).T                     # rows span the Z-span of the coefficient rows (scaled)
    Hb = sp.Matrix([list(H.row(i)) for i in range(H.rows) if any(H.row(i))])
    assert Hb.rows == 4, Hb.shape
    Rbasis = Hb / den                                  # Z-basis of the row lattice R in Q^4
    abasis = Rbasis.inv()                              # columns: dual lattice  a = {x : Rbasis x in Z^4}
    acols = [[F(int(sp.fraction(abasis[i, j])[0]), int(sp.fraction(abasis[i, j])[1])) for i in range(4)] for j in range(4)]
    wa = [weil(tuple(c)) for c in acols]
    assert all(v.denominator == 1 for w in wa for v in w.values()), "a-basis classes not integral"
    # --- theta from E: theta = sum_{i<j} E_ij e_i^* ^ e_j^*
    th = {(i, j): E[i][j] for i in range(n) for j in range(i+1, n) if E[i][j] != 0}
    t4 = power(th, 4); th8 = top2(t4, t4, n)
    sgn = 1 if th8 > 0 else -1; th8 *= sgn
    pf = sp.Matrix([[int(x) for x in r] for r in E]).det()
    G = [[sgn*top3(wa[i], wa[j], t4, n) for j in range(4)] for i in range(4)]
    quart = [sgn*top2(wedge(w, w), wedge(w, w), n) for w in wa]
    Nm = [Kf.norm(tuple(c)) for c in acols]
    kap = [F(quart[i]) / (24*Nm[i]) for i in range(4) if Nm[i] != 0]
    assert len(set(kap)) == 1
    A11 = G[0][0]
    # normalization-free check with the general formula:  G = A * Tr(c cbar')/2 up to the lattice
    print(f"=== {label} ===")
    print(f"  det E = {pf}  (= Pf^2; Pf = {sp.sqrt(pf)})   int theta^8 = {th8}   int theta^8 / 8! = {F(th8, 40320)}")
    print(f"  integral Weil lattice a (columns, basis 1,s,t,st):")
    for c in acols: print("     ", [str(x) for x in c], "  N(c) =", Kf.norm(tuple(c)))
    print(f"  Gram  int w w' theta^4  on a:  {[[str(x) for x in r] for r in G]}")
    print(f"  det Gram = {sp.Matrix(G).det()}   int w^4 on a-basis = {quart}   kappa = {kap[0]}")
    # invariant: (Tr form scaling) A_0^2 / (theta^8 * kappa) with A_0 the constant in int w_c w_c theta^4 = A_0 Tr(c cbar)/2
    c0 = acols[0]; A0 = F(G[0][0]) * 2 / Kf.trace(Kf.mul(tuple(c0), Kf.conj(tuple(c0))))
    inv = A0**2 / (F(th8) * kap[0]) * F(4)                     # in the model, A (= A0*Tr(1)/2 = 2 A0) gave 8/35
    print(f"  invariant A^2/(int theta^8 * kappa) = {inv}   (must be 8/35 = {F(8,35)})")
    assert inv == F(8, 35)
    return dict(a=acols, gram=G, quart=quart, kappa=kap[0], th8=th8, pf=pf)

def model_input(D=33, q=3, index2=False):
    """synthetic test: Lambda = Z[1,s,t,st]^4, E = Tr(t * phi_hyperbolic); optionally an index-2 sublattice"""
    Kf = CMquart(D, q, 0); n = 16
    def mulmat(g):           # matrix of multiplication by g on K^4 in basis e_j * b_i  (index j*4+i)
        M = [[F(0)]*n for _ in range(n)]
        for j in range(4):
            for i, b in enumerate(Kf.basis()):
                img = Kf.mul(g, b)
                for a in range(4): M[j*4 + a][j*4 + i] = img[a]
        return M
    S = mulmat((F(0), F(1), F(0), F(0))); T = mulmat((F(0), F(0), F(1), F(0)))
    from weil_intersections import WeilData
    W = WeilData(Kf, 4); th = W.theta(Kf.one())
    E = [[F(0)]*n for _ in range(n)]
    for (a, b), v in th.items(): E[a][b] = v; E[b][a] = -v
    if index2:   # change of basis to the sublattice spanned by 2 e_0 and e_1..e_15? must stay K-stable: take 2*Lambda_0 + rest
        P = eye(n)
        for a in range(4): P[a][a] = F(2)     # first K-coordinate scaled by 2: K-stable (it is 2 Z[..] e_0)
        Pinv = sp.Matrix(P).inv()
        conj = lambda X: [[F(int(sp.fraction(x)[0]), int(sp.fraction(x)[1])) for x in row] for row in (Pinv * sp.Matrix(X) * sp.Matrix(P)).tolist()]
        S, T = conj(S), conj(T)
        Pm = sp.Matrix(P); E = [[F(int(x)) for x in row] for row in (Pm.T * sp.Matrix(E) * Pm).tolist()]
    return E, S, T, D, q

if __name__ == '__main__':
    if len(sys.argv) > 1:
        analyse(*load(sys.argv[1]), label=sys.argv[1])
    else:
        r1 = analyse(*model_input(), label="SELF-TEST 1: Z[s,t]^4 with hyperbolic form")
        r2 = analyse(*model_input(index2=True), label="SELF-TEST 2: index-16 sublattice 2Z[s,t] e_0 + ...")
        print("ALL ASSERTIONS PASS")
