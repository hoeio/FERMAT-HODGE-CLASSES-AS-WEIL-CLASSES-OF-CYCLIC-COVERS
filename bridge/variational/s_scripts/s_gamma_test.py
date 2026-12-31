"""positive/negative controls for gamma_exists (exact coset search):
 (+) v = e^{gamma0} w with w integral rank 0, gamma0 random with denominators 2,3  -> must be True
 (-) v with a 6-form shifted by 1/3 chosen so that v^vee v (invariant under e^gamma) is not integral -> must be False"""
import random
from s_search import *
random.seed(7)
A = Alg(21); isq = A.inv(F(0, 1))
T = TModel(Model(21, OF_basis(21), [isq, isq], F(Fr(5, 2), Fr(1, 2))), [isq, isq])
MASK = {k: [m for m in range(256) if bin(m).count("1") == k] for k in (2, 4, 6, 8)}
npos = nneg = 0
for t in range(40):
    w = {}
    for k in (2, 4, 6, 8):
        for m in random.sample(MASK[k], min(4, len(MASK[k]))): w[m] = Fr(random.randint(-3, 3))
    w = {m: c for m, c in w.items() if c}
    w = {m: c for m, c in rlin((1, w), (1, T.theta(ONE))).items() if c}   # nondegenerate degree-2 part
    A2 = deg(w, 2)
    if not isint(A2): continue
    g0 = {m: Fr(random.randint(0, 5), random.choice([2, 3])) for m in random.sample(MASK[2], 5)}
    v = rw(expo(g0, 1), w)
    assert deg(v, 2) == A2
    ok, size = gamma_exists(T, v, A2); assert ok is True, (t, size); npos += 1
    for m6 in MASK[6]:                       # shift a 6-form so that the B-field invariant v^vee v is not integral
        v2 = dict(v); v2[m6] = v2.get(m6, Fr(0)) + Fr(1, 3)
        if not isint(rw(dual(v2), v2)): break
    else: continue
    ok2, _ = gamma_exists(T, v2, A2); assert ok2 is False; nneg += 1
print("gamma_exists controls PASS: %d positive, %d negative" % (npos, nneg))
