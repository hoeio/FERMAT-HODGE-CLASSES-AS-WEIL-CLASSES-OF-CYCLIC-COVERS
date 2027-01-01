"""Check, on every twisted rank-0 solution coset found by t_rank0_allq.analyse0 (scan lattice families, small m):
 (L1) gamma - s A lies in (1/2N) H^2(Z) for some rational s   (N = exponent of the discriminant group of A = Theta_m)
 (L2) v itself is p-integral at every prime p not dividing 2N
 (L3) theta = I m^2 conj(q) lies in O_F[1/2N]."""
import sys, random, sympy
sys.argv, D, NR = ["x"] + sys.argv[1:], int(sys.argv[1]), int(sys.argv[2])
from t_rank0_allq import *
from t_lefschetz import mat
sys.argv = ["x", str(D), str(NR), "6"]
exec(open("../s_scripts/s_scan.py").read().split("count = 0")[0].replace("{13: 13, 21: 7, 33: 11}", "{5: 5, 13: 13, 21: 7, 33: 11}").replace("qs = {13:", "qs = {5: [], 13:"))
from sympy.matrices.normalforms import smith_normal_form
random.seed(77 + D)
lats = [("base", OF_basis(D))] + [("sup2", superlat(OF_basis(D), u, 2)) for u in random.sample(list(proj_points(2)), NR)] \
     + [("sub2", sublat(OF_basis(D), u, 2)) for u in random.sample(list(proj_points(2)), NR)] \
     + [("sub3", sublat(OF_basis(D), [random.randrange(3) for _ in range(8)], 3)) for _ in range(NR)]
def primes(n): return set(sympy.factorint(n).keys())
ntw = 0; nsol = 0
for cn, cs in (("principal", [isq, isq]), ("Psi2", [isq, ONE])):
    for ln, bas in lats:
        T = TModel(Model(D, bas, cs, ONE), cs)
        om = (Fr(1, 2), Fr(1, 2)) if D % 4 == 1 else (Fr(0), Fr(1))
        cf = saturate([T.theta(ONE), T.theta(om)]); mb = [add(sc(c[0], ONE), sc(c[1], om)) for c in cf]
        for k1, k2 in ((1, 0), (0, 1), (1, 1)):
            m = add(sc(k1, mb[0]), sc(k2, mb[1]))
            try: I, b0, res = analyse0(D, bas, cs, m, bmax_chi=40, cap=600)
            except AssertionError: continue
            ncase = globals().get('ncase', 0) + 1; globals()['ncase'] = ncase
            A2 = T.theta(m); M = mat(A2)
            snf = smith_normal_form(sympy.Matrix(M), domain=sympy.ZZ)
            N = max(abs(int(snf[i, i])) for i in range(8))
            bad = primes(2*N)
            for b, tw, th0, tb, best, g, qq in res:
                nsol += 1; ntw += tw
                # (L1): find s with g - s A2 having denominators | 2N
                k0 = next(iter(A2)); ok1 = False
                for s_try in set([g.get(k0, Fr(0)) / A2[k0] + Fr(j, 2*N*abs(int(A2[k0].numerator))) for j in range(-2*N*abs(int(A2[k0].numerator)), 2*N*abs(int(A2[k0].numerator)) + 1)]):
                    r = rlin((1, g), (-s_try, A2))
                    if all((2*N*c).denominator == 1 for c in r.values()): ok1 = True; break
                assert ok1, ("L1 fails", ln, cn, m, g)
                v = TModel(Model(D, bas, cs, qq), cs).v(0, b, m)
                dens = set()
                for c in v.values(): dens |= primes(c.denominator) if c.denominator > 1 else set()
                assert dens <= bad, ("L2 fails", ln, cn, m, dens, N)
                th = th0
                for x in (A.tr(th), A.nm(th)):
                    assert (primes(x.denominator) if x.denominator > 1 else set()) <= bad, ("L3 fails", th, N)
print("D=%d: %d cases with <= 600 gamma cosets; %d solution cosets (%d twisted) checked; L1, L2, L3 hold on all" % (D, ncase, nsol, ntw))
