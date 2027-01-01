"""Theorem B checks (rank 0, b != 0).  Only the degree-4 condition  b Theta1Theta2 in H^4(Z) + A ^ H^2(Q)  is used,
so the checks run on b0 = generator of the admissible b (computed exactly, as in t_b0.py), in the
normalisation m = 1 (Psi -> m Psi, so Theta1Theta2 -> Nm(m) Theta1Theta2 and b -> b/Nm(m); I b^2 is unchanged).
 (B1) every prime p with v_p(disc F) odd, p not in {2,3}, p not dividing 2N:  v_p(I b0^2) >= 1
 (B2) A unimodular (N = 1):  b0 in (1/2)Z  and  b0 in (p/2)Z for each such p
 (B3) the F-structured form 2N Z = 2N w4 - A ^ (N Lambda_A w4) is integral, for w4 = b0 Theta1Theta2 - gamma A
      (gamma a solution of the degree-4 condition)."""
import sys, random, sympy
sys.argv, D, NR = ["x"] + sys.argv[1:], int(sys.argv[1]), int(sys.argv[2])
from t_rank0_allq import *
from t_lefschetz import mat, Lam
from sympy.matrices.normalforms import smith_normal_form
sys.argv = ["x", str(D), str(NR), "6"]
RAMD = {2: 2, 3: 3, 5: 5, 6: 3, 13: 13, 21: 7, 33: 11}
exec(open("../s_scripts/s_scan.py").read().split("count = 0")[0].replace("RAM = {13: 13, 21: 7, 33: 11}[D]", "RAM = %d" % RAMD[D]).replace("qs = {13:", "qs = {%d: [], 13:" % D) if D not in (13, 21, 33) else open("../s_scripts/s_scan.py").read().split("count = 0")[0])
disc = D if D % 4 == 1 else 4*D
badp = [p for p, e in sympy.factorint(disc).items() if e % 2 == 1 and p > 3]
random.seed(99 + D)
lats = [("base", OF_basis(D))] + [("sup2", superlat(OF_basis(D), u, 2)) for u in random.sample(list(proj_points(2)), NR)] \
     + [("sub2", sublat(OF_basis(D), u, 2)) for u in random.sample(list(proj_points(2)), NR)] \
     + [("supR", superlat(OF_basis(D), [random.randrange(RAM) for _ in range(8)], RAM)) for _ in range(NR)]
om = (Fr(1, 2), Fr(1, 2)) if D % 4 == 1 else (Fr(0), Fr(1))
ncase = nb1 = nuni = nb3 = 0; uni_b0 = []; ib2 = []
def vp(x, p):
    x = Fr(x); return sympy.multiplicity(p, x.numerator) - sympy.multiplicity(p, x.denominator) if x else 99
for cn, cs in (("principal", [isq, isq]), ("Psi2", [isq, ONE])):
    for ln, bas in lats:
        T = TModel(Model(D, bas, cs, ONE), cs)
        cf = saturate([T.theta(ONE), T.theta(om)]); mb = [add(sc(c[0], ONE), sc(c[1], om)) for c in cf]
        for k1, k2 in ((1, 0), (0, 1), (1, 1), (1, -1), (2, 1)):
            m = add(sc(k1, mb[0]), sc(k2, mb[1]))
            if A.nm(m) == 0: continue
            A2 = T.theta(m); M = mat(A2); I = abs(M.det())**Fr(1, 2)
            snf = smith_normal_form(sympy.Matrix(M), domain=sympy.ZZ); N = max(abs(int(snf[i, i])) for i in range(8))
            vecs = [T.Mo.t1t2] + [rw({mg: Fr(1)}, A2) for mg in MASKS2]
            b0 = None
            for c in saturate(vecs):
                if c[0] != 0: b0 = abs(c[0]) if b0 is None else Fr(sympy.gcd(sympy.Rational(b0), sympy.Rational(abs(c[0]))))
            ncase += 1
            nm = abs(A.nm(m)); X12 = {k: c*A.nm(m) for k, c in T.Mo.t1t2.items()}   # Theta'_1 Theta'_2 for Psi' = m Psi
            b0 = b0 / nm                                                              # b in the normalisation m = 1
            ib2.append((I*b0*b0, N))
            for p in badp:
                if (2*N) % p: assert vp(I*b0*b0, p) >= 1, ("B1", ln, cn, m, p, I, b0, N); nb1 += 1
            if N == 1:
                nuni += 1; uni_b0.append(b0)
                assert (2*b0).denominator == 1, ("B2 half", b0)
                for p in badp: assert (2*b0/p).denominator == 1, ("B2 p", b0, p)
            if ncase % 7 == 0:        # (B3) on a sample: an explicit gamma for b = b0
                v4 = {k: c*b0 for k, c in X12.items()}
                rows = [[0]*28 for _ in range(70)]
                for j, mg in enumerate(MASKS2):
                    for mk, c in rw({mg: Fr(1)}, A2).items(): rows[MASKS4.index(mk)][j] = int(c)
                sol = snf_solve(rows, [v4.get(mk, Fr(0)) for mk in MASKS4]); assert sol is not None
                g = {MASKS2[i]: Fr(int(sympy.Rational(sol[0][i]).p), int(sympy.Rational(sol[0][i]).q)) for i in range(28) if sol[0][i] != 0}
                w4 = rlin((1, v4), (-1, rw(g, A2))); assert isint(w4)
                Zf = rlin((2*N, w4), (-N, rw(A2, Lam(A2, w4))))
                assert isint(Zf), "B3 integral"
                c = Lam(A2, g).get(0, Fr(0)); e = b0 - c/2
                assert Zf == {k: x for k, x in rlin((2*N*b0, X12), (-2*N*e, rw(A2, A2))).items() if x}, "B3 shape"
                nb3 += 1
ib2.sort(key=lambda t: t[0])
print("D=%d: min I*b0^2 = %s (N=%d); min over N=1: %s" % (D, ib2[0][0], ib2[0][1], min([x for x, n in ib2 if n == 1], default=None)))
print("D=%d (disc %d, primes used %s): %d cases; B1 checked %d times; %d unimodular cases, b0 there: %s; B3 on %d samples: PASS" % (D, disc, badp, ncase, nb1, nuni, sorted(set(uni_b0)), nb3))
