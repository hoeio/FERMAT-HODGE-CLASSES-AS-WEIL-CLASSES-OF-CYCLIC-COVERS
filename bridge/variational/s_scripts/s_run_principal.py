"""Twisted search on the base lattices of p_scan.py (principal and the second polarization), all q of p_scan."""
import sys
from s_search import *
D = int(sys.argv[1]); CH = int(sys.argv[2]) if len(sys.argv) > 2 else 6
A = Alg(D); isq = A.inv(F(0, 1))
qs = {13: [("q=(13+3s)/2", F(Fr(13, 2), Fr(3, 2)))],
      21: [("q=3", F(3)), ("q=eps", F(Fr(5, 2), Fr(1, 2)))],
      33: [("q=3", F(3)), ("q=eps", F(23, 4))]}[D]
for qn, q in qs:
    for cn, cs in (("principal", [isq, isq]), ("Psi=x1y1/s+x2y2", [isq, ONE])):
        T = TModel(Model(D, OF_basis(D), cs, q), cs)
        found, info = search(T, CH)
        print("D=%d %-16s %-9s X=%-6s found(chi<=%d)=%s info=%s" % (D, cn, qn, T.X, CH, found, info)); sys.stdout.flush()
