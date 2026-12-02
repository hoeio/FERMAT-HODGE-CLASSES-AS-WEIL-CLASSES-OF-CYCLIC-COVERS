# Leoni's weighted Esnault-Levine-Viehweg theorem for the open sixfold classes.
# For a sixfold, CH_0 = CH_1 = Q gives the Hodge conjecture in degree (3,3).  Leoni: quasi-smooth weighted hypersurface
# of degree d with weights w (smooth cover f(t^w)=0): CH_l = Q if C(d+l, l+1) <= sum(w) - 1.   l = 1: d(d+1)/2 <= sum(w) - 1.
# Fano LP gives the largest sum(q) = sum(w)/d over all weighted models of the quotient; smallest weight of a multiple bounds it.
import sys
from fractions import Fraction as F
import fano_lp_n as FL
from math import gcd
from functools import reduce
cases=[(204,(1,13,53,77,157,161,169,185))]
import itertools
for m,a in cases:
    mw=min((F(sum(t*x%m for x in a),m),t) for t in range(1,m) if all(t*x%m for x in a))
    s,cols=FL.solve(a,m,4)
    den=reduce(lambda x,y:x*y//gcd(x,y),[q.denominator for v,q in cols]); w=[int(q*den) for v,q in cols]
    print("degree",m,a,"| smallest weight of a multiple:",mw[0],"at",mw[1],"| LP sum(q) =",s,"| model degree",den,"weights",w,"sum",sum(w),"| Leoni l=1 needs",den*(den+1)//2,"<=",sum(w)-1)
    for v,q in cols: print("     ",v,q)
