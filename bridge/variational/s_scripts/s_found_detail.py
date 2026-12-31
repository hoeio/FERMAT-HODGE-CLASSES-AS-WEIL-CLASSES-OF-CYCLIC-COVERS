"""for the classes found at the window edge, report whether they are untwisted (v integral) or need gamma != 0"""
from s_search import *
for D, q, CH in ((5, ONE, 8), (21, F(Fr(5, 2), Fr(1, 2)), 20), (33, F(23, 4), 24)):
    A = Alg(D); isq = A.inv(F(0, 1)); T = TModel(Model(D, OF_basis(D), [isq, isq], q), [isq, isq])
    f, _ = search(T, CH)
    for r, m, b, chi in f:
        v = T.v(1 if r == "rank1" else 0, b, m)
        print("D=%d %s chi=%s m=%s b=%s untwisted=%s" % (D, r, chi, m, b, isint(v)))
