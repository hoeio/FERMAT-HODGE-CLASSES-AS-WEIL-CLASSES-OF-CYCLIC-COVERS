"""comparison with rStation forum post 67 (F = Q(sqrt5), principal lattice, q = 1): twisted classes with chi <= 12"""
from s_search import *
A = Alg(5); isq = A.inv(F(0, 1))
for q in (ONE, F(Fr(3, 2), Fr(1, 2))):
    T = TModel(Model(5, OF_basis(5), [isq, isq], q), [isq, isq])
    f, info = search(T, 12)
    print("q =", q, "X =", T.X, "found:", sorted(set((x[3], x[0]) for x in f)), "info:", {k: v for k, v in info.items() if k != "undecided"}, "undecided:", len(info["undecided"]))
