"""integral bilinear pieces P_ij(x,xi) = int w_i ^ i_x w_j ^ xi (i+j = 8) for w = e^{-g} v, v rank 0 in B:
which integer combinations are independent of g?"""
from t_explore import *
import sympy
MASK2 = [x for x in range(256) if bin(x).count("1") == 2]
def P(Mo, w, i, j):
    wi, wj = deg(w, i), deg(w, j)
    return [[integ(Mo, rw(wi, rw(contract(jj, wj), {1 << k: Fr(1)}))) for k in range(8)] for jj in range(8)]
pairs = [(2, 6), (4, 4), (6, 2)]
for trial in range(3):
    b = Fr(random.randint(-5, 5), random.randint(1, 4)); m = (Fr(random.randint(-5, 5), 2), Fr(random.randint(-3, 3), 2))
    v = T.v(0, b, m)
    rows = []
    for _ in range(3):
        g = {mk: Fr(random.randint(-3, 3), random.randint(1, 3)) for mk in random.sample(MASK2, 8)}
        w = rw(expo(g, -1), v)
        rows.append([sympy.Matrix(P(Mo, w, i, j)) - sympy.Matrix(P(Mo, v, i, j)) for i, j in pairs])
    # find (c1,c2,c3) with sum c_k * delta_k = 0 for all g
    eqs = []
    for r in rows:
        for e in range(64):
            eqs.append([r[k][e] for k in range(3)])
    ns = sympy.Matrix(eqs).nullspace()
    print("b=%s m=%s: invariant combinations of (P26, P44, P62):" % (b, m), [list(x.T) for x in ns])
    for x in ns:
        Mv = sum((x[k]*sympy.Matrix(P(Mo, v, *pairs[k])) for k in range(3)), sympy.zeros(8))
        print("   value on v:", Mv[0, 0], "diagonal?", Mv.is_diagonal(), " row0:", list(Mv.row(0)))
