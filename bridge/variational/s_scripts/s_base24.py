"""base lattices, q = eps, chi <= 24: all ranks, and the skipped case a = 0, m = 0 (v = b Theta1Theta2).
For a = m = 0 the lowest-degree part of e^{-gamma} v is v itself, so twisted-integral <=> v integral (untwisted)."""
from s_search import *
for D, q, CH in ((21, F(Fr(5, 2), Fr(1, 2)), 24), (33, F(23, 4), 24)):
    A = Alg(D); isq = A.inv(F(0, 1)); T = TModel(Model(D, OF_basis(D), [isq, isq], q), [isq, isq])
    f, info = search(T, CH)
    b0 = abs(saturate([T.Mo.t1t2])[0][0])
    print("D=%d min chi (m!=0 or a>0) = %s; a=m=0 min chi = %s; info %s" % (D, min(x[3] for x in f), 4*T.Mo.I*b0*b0, info))
    assert not info["undecided"] and "rank>=2 not excluded" not in info and 2 in info["rank>=2 vv-checked"]
