"""Lambda_A = contraction with the bivector A^{-1}.  Check on the principal lattice (A = Theta_1 unimodular):
  Lambda_A(A) = n0, Lambda_A(Theta1Theta2) = c A, and Lambda_A(g ^ A) = k g + <A^{-1},g> A  for random g,
  and the integrality of Lambda_A on integral forms when A is unimodular."""
import sys, random, sympy
sys.path.insert(0, "../s_scripts")
from s_search import *
from t_explore import contract
def mat(A2):
    M = sympy.zeros(8)
    for mk, c in A2.items():
        j, k = [i for i in range(8) if mk >> i & 1]
        M[j, k] = c; M[k, j] = -c
    return M
def Lam(A2, x):
    Mi = mat(A2).inv()
    out = {}
    for j in range(8):
        for k in range(j+1, 8):
            if Mi[j, k] == 0: continue
            y = contract(j, contract(k, x))
            for mk, c in y.items(): out[mk] = out.get(mk, Fr(0)) + Fr(int(sympy.Rational(Mi[j, k]).p), int(sympy.Rational(Mi[j, k]).q))*c
    return {m: c for m, c in out.items() if c}
if __name__ == "__main__":
    random.seed(2)
    for D in (21, 5, 13):
        A = Alg(D); isq = A.inv(F(0, 1)); T = TModel(Model(D, OF_basis(D), [isq, isq], ONE), [isq, isq])
        A2 = T.theta(ONE); t12 = T.Mo.t1t2
        assert abs(mat(A2).det()) == 1
        lA = Lam(A2, A2); lt = Lam(A2, t12)
        rat = set(lt.get(k, 0) / A2[k] for k in A2) | set(lt.get(k, 0) for k in lt if k not in A2)
        print("D=%d Lambda(A) = %s ; Lambda(Theta1Theta2) / A = %s" % (D, lA, rat))
        for _ in range(3):
            g = {mk: Fr(random.randint(-3, 3), random.randint(1, 3)) for mk in random.sample(MASKS2, 7)}
            lg = Lam(A2, rw(g, A2)); pair = Lam(A2, g).get(0, Fr(0))
            res = rlin((1, lg), (-2, g), (-pair, A2))
            print("   Lambda(g A) - 2 g - <A^-1,g> A =", res)
        # integrality of Lambda_A on an integral 4-form basis
        ok = all(isint(Lam(A2, {mk: Fr(1)})) for mk in MASKS4)
        print("   Lambda_A maps H^4(Z) into H^2(Z):", ok)
