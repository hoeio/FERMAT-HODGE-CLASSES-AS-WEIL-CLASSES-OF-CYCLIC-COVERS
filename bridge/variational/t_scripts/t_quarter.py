"""rank 0, m = 1, b = 0 on the principal lattice (A = Theta_1 unimodular): try q with theta = I conj(q) not in O_F"""
import sys; sys.path.insert(0, "../s_scripts")
from s_search import *
for D in (21, 5, 13, 33):
    A = Alg(D); isq = A.inv(F(0, 1))
    om = (Fr(1, 2), Fr(1, 2)) if D % 4 == 1 else (Fr(0), Fr(1))
    for th in [F(Fr(1, 4)), F(Fr(3, 4)), F(Fr(1, 2)), F(Fr(5, 4)), add(F(Fr(1, 4)), om), add(F(Fr(3, 4)), om), F(Fr(1, 8)), F(Fr(1, 3))]:
        if not (A.tr(th) > 0 and A.nm(th) > 0): continue
        T0 = TModel(Model(D, OF_basis(D), [isq, isq], ONE), [isq, isq]); I = T0.Mo.I
        q = A.conj(sc(Fr(1) / I, th))
        T = TModel(Model(D, OF_basis(D), [isq, isq], q), [isq, isq])
        for b in (Fr(0), Fr(1, 2), Fr(1)):
            v = T.v(0, b, ONE); A2 = T.theta(ONE)
            if not isint(A2): print("Theta_1 not integral"); break
            ok, size = gamma_exists(T, v, A2)
            print("D=%d theta=%s q=%s b=%s chi=%s twisted-integral=%s (cosets %s)" % (D, th, q, b, T.Mo.chi(v), ok, size))
