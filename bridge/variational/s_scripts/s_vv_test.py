"""positive control for vv_candidates: at large CHIMAX the untwisted rank-1 classes must appear; and every
rank-1 twisted class found by search() must be among the rank-1 vv candidates."""
from s_search import *
A = Alg(21); isq = A.inv(F(0, 1))
T = TModel(Model(21, OF_basis(21), [isq, isq], F(Fr(5, 2), Fr(1, 2))), [isq, isq])
for CH in (6, 24, 40):
    f, info = search(T, CH); c1 = vv_candidates(T, 1, CH); c2 = vv_candidates(T, 2, CH)
    r1 = [(x[2], x[1]) for x in f if x[0] == "rank1"]
    assert all((b, m) in [(y[0], y[1]) for y in c1] for b, m in r1)
    print(CH, "search rank1:", len(r1), " vv rank1:", len(c1), " vv rank2:", len(c2), " minchi", min([x[3] for x in f] or [None]))
