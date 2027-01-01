"""Checks for Theorem U (A = Theta_1 unimodular, rank 0, m = 1, b = 0), on every unimodular case of the t_b0 families:
 (U1) {gamma : gamma ^ A in H^4(Z)} = H^2(Z) + Z A/2          (SNF: exactly 2 cosets, the nonzero one is A/2)
 (U2) S_u(x, xi) = int u ^ i_x A ^ xi :  S_{v6} = theta (F-multiplication),  S_{A^3/8} = -(3/4) id
 (U3) e^{-A/2} v integral  <=>  theta - 3/4 in End(Lambda) cap F   and  Tr q in 1/2 + Z  (tested on a grid of q)"""
import sys, random, sympy
sys.argv, D = ["x"] + sys.argv[1:], int(sys.argv[1])
from t_rank0_allq import *
from t_lefschetz import mat
from t_explore import contract, integ
sys.argv = ["x", str(D), "20", "6"]
exec(open("../s_scripts/s_scan.py").read().split("count = 0")[0].replace("{13: 13, 21: 7, 33: 11}", "{5: 5, 13: 13, 21: 7, 33: 11}").replace("qs = {13:", "qs = {5: [], 13:"))
random.seed(99 + D)
lats = [("base", OF_basis(D))] + [("sup2", superlat(OF_basis(D), u, 2)) for u in random.sample(list(proj_points(2)), 20)] \
     + [("sub2", sublat(OF_basis(D), u, 2)) for u in random.sample(list(proj_points(2)), 20)] \
     + [("sup%d" % RAM, superlat(OF_basis(D), [random.randrange(RAM) for _ in range(8)], RAM)) for _ in range(20)]
om = (Fr(1, 2), Fr(1, 2)) if D % 4 == 1 else (Fr(0), Fr(1))
def S(Mo, A2, u):
    return sympy.Matrix([[integ(Mo, rw(u, rw(contract(j, A2), {1 << k: Fr(1)}))) for k in range(8)] for j in range(8)])
def mult_matrix(bas, th):
    """matrix of multiplication by th in F on Lambda, in the basis bas (rows = images), rational"""
    cols = [coords(bas, tuple(A.mul(th, x) for x in bas[j])) for j in range(8)]
    return sympy.Matrix(cols)
def coords(bas, v):
    M = sympy.Matrix([[sympy.Rational(bas[j][k][e]) for j in range(8)] for k in range(4) for e in range(2)])
    rhs = sympy.Matrix([sympy.Rational(v[k][e]) for k in range(4) for e in range(2)])
    return list(M.solve(rhs))
def in_End(bas, th): return all(x.q == 1 for x in mult_matrix(bas, th))
n = 0
for cn, cs in (("principal", [isq, isq]), ("Psi2", [isq, ONE])):
    for ln, bas in lats:
        T = TModel(Model(D, bas, cs, ONE), cs)
        cf = saturate([T.theta(ONE), T.theta(om)]); mb = [add(sc(c[0], ONE), sc(c[1], om)) for c in cf]
        for k1, k2 in ((1, 0), (0, 1), (1, 1), (1, -1), (2, 1)):
            m = add(sc(k1, mb[0]), sc(k2, mb[1]))
            if A.nm(m) == 0: continue
            A2 = T.theta(m)
            if abs(mat(A2).det()) != 1: continue
            n += 1
            # (U1)
            gs = gamma_cosets(T, {}, A2)
            half = {k: c/2 for k, c in A2.items()}
            assert len(gs) == 2 and any(isint(rlin((1, g), (-1, half))) for g in gs), ("U1", ln, cn, m)
            # normalise m = 1: Psi' = m Psi
            cs2 = [A.mul(m, c) for c in cs]
            Itmp = Model(D, bas, cs2, ONE).I
            ths = [F(Fr(3, 4)), F(Fr(7, 4)), add(F(Fr(3, 4)), om), add(F(Fr(11, 4)), om), add(F(Fr(3, 4)), sc(Fr(1, 2), om)), F(Fr(1, 4)), F(Fr(5, 4)), add(F(Fr(19, 4)), sc(2, om))]
            qlist = [A.conj(sc(Fr(1) / Itmp, t)) for t in ths] + [F(Fr(random.randint(1, 30), random.choice([1, 2, 4, 8])), Fr(random.randint(-6, 6), random.choice([1, 2, 4]))) for _ in range(12)]
            npos = 0
            for q in qlist:
                Mo = Model(D, bas, cs2, q); T2 = TModel(Mo, cs2)
                assert T2.theta(ONE) == A2
                th = A.mul((Mo.I, Fr(0)), A.conj(q))
                v = T2.v(0, 0, ONE); v6 = deg(v, 6)
                # (U2)
                A3 = rw(A2, rw(A2, A2))
                assert S(Mo, A2, v6) == mult_matrix(bas, th), "U2 v6"
                assert S(Mo, A2, {k: c/8 for k, c in A3.items()}) == sympy.Rational(-3, 4)*sympy.eye(8), ("U2 A3", S(Mo, A2, {k: c/8 for k, c in A3.items()})[0, 0])
                # (U3)
                lhs = isint(rw(expo(half, -1), v))
                rhs = in_End(bas, add(th, F(Fr(-3, 4)))) and (A.tr(q) - Fr(1, 2)).denominator == 1
                assert lhs == rhs, ("U3", ln, cn, m, q, lhs, rhs)
                npos += lhs
            assert npos >= 1, "no positive case"
            tot_pos = globals().get("tot_pos", 0) + npos; globals()["tot_pos"] = tot_pos
print("D=%d: %d unimodular cases; U1, U2, U3 hold (20 q each, %d twisted-integral positives)" % (D, n, tot_pos))
