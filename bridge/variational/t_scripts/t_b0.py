"""b-lattice of rank 0: smallest b0 > 0 with b0 Theta1Theta2 in H^4(Z) + Theta_m ^ H^2(Q); report min I*b0^2 (chi >= 4 I b^2)"""
import sys, random, sympy
sys.argv, D, NR = ["x"] + sys.argv[1:], int(sys.argv[1]), int(sys.argv[2])
from t_rank0_allq import *
from t_lefschetz import mat
sys.argv = ["x", str(D), str(NR), "6"]
exec(open("../s_scripts/s_scan.py").read().split("count = 0")[0].replace("{13: 13, 21: 7, 33: 11}", "{5: 5, 13: 13, 21: 7, 33: 11}").replace("qs = {13:", "qs = {5: [], 13:"))
random.seed(99 + D)
lats = [("base", OF_basis(D))] + [("sup2", superlat(OF_basis(D), u, 2)) for u in random.sample(list(proj_points(2)), NR)] \
     + [("sub2", sublat(OF_basis(D), u, 2)) for u in random.sample(list(proj_points(2)), NR)] \
     + [("sup%d" % RAM, superlat(OF_basis(D), [random.randrange(RAM) for _ in range(8)], RAM)) for _ in range(NR)]
out = []
for cn, cs in (("principal", [isq, isq]), ("Psi2", [isq, ONE])):
    for ln, bas in lats:
        T = TModel(Model(D, bas, cs, ONE), cs)
        om = (Fr(1, 2), Fr(1, 2)) if D % 4 == 1 else (Fr(0), Fr(1))
        cf = saturate([T.theta(ONE), T.theta(om)]); mb = [add(sc(c[0], ONE), sc(c[1], om)) for c in cf]
        for k1, k2 in ((1, 0), (0, 1), (1, 1), (1, -1), (2, 1)):
            m = add(sc(k1, mb[0]), sc(k2, mb[1]))
            if A.nm(m) == 0: continue
            A2 = T.theta(m); I = abs(mat(A2).det())**Fr(1, 2)
            vecs = [T.Mo.t1t2] + [rw({mg: Fr(1)}, A2) for mg in MASKS2]
            b0 = None
            for c in saturate(vecs):
                if c[0] != 0: b0 = abs(c[0]) if b0 is None else Fr(sympy.gcd(sympy.Rational(b0), sympy.Rational(abs(c[0]))))
            out.append((I*b0*b0, I, b0, cn, ln, m))
out.sort(key=lambda x: x[0])
print("D=%d: %d cases; smallest I*b0^2:" % (D, len(out)), [(str(x[0]), str(x[1]), str(x[2])) for x in out[:6]])
print("  unimodular (I=1) cases: %d, min I*b0^2 there: %s" % (sum(1 for x in out if x[1] == 1), min([x[0] for x in out if x[1] == 1] or [None])))
