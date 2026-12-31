"""Self-checks of s_core: invariance of v^dual v and chi under e^gamma, chi formula, rank-one kappa form."""
import random
from s_core import *
random.seed(1)
for D, q in ((21, F(Fr(5, 2), Fr(1, 2))), (33, F(23, 4)), (13, F(Fr(13, 2), Fr(3, 2)))):
    A = Alg(D); isq = A.inv(F(0, 1))
    Mo = Model(D, OF_basis(D), [isq, isq], q); T = TModel(Mo, [isq, isq])
    for _ in range(4):
        a = random.randint(-2, 2); b = Fr(random.randint(-9, 9), random.randint(1, 5))
        m = F(Fr(random.randint(-5, 5), random.randint(1, 4)), Fr(random.randint(-5, 5), random.randint(1, 4)))
        v = T.v(a, b, m)
        assert Mo.chi(v) == T.chi_formula(a, b, m)
        g = {mk: Fr(random.randint(-6, 6), random.randint(1, 6)) for mk in [3, 5, 6, 9, 17, 48, 96, 130, 192]}
        w = rw(expo(g, -1), v)
        assert Mo.chi(w) == Mo.chi(v)
        assert rlin((1, rw(dual(w), w)), (-1, rw(dual(v), v))) == {}
        assert deg(rw(dual(v), v), 2) == {} and deg(rw(dual(v), v), 6) == {}
        if a == 1:   # kappa = e^{-Theta_m} v = (1 - s w1)(1 - s' w2) + C (Theta1 - t w1)(Theta2 - t' w2), s = q+m^2, t = 2m, C = b - Nm m
            k = rw(expo(T.theta(m), -1), v)
            s_ = add(q, A.mul(m, m)); t_ = sc(2, m); C = b - A.nm(m)
            w1 = lin((Fr(1, 2), wedge(A, T.T1, T.T1)))
            e0 = lin((1, {0: ONE}), (-1, fmul(A, s_, w1)))
            e1 = lin((1, T.T1), (-1, fmul(A, t_, w1)))
            pred = rlin((1, Mo.rat(wedge(A, e0, fconj(A, e0)))), (C, Mo.rat(wedge(A, e1, fconj(A, e1)))))
            assert rlin((1, k), (-1, pred)) == {}, "kappa form"
    print("D=%d: X = I Nm q = %s; invariance, chi formula, kappa form: PASS" % (D, T.X))
print("ALL PASS")
