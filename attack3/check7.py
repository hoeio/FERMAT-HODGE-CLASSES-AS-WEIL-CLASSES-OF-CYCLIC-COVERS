# Round 2: the "controls" sentence of rem:genuine (degrees 25, 32, 50, 48: a pair product is p times a root of unity at every prime tried), 60 digits.
# Two fixed exponents (degrees 32, 48): the second sits at infinity, the cover is ramified there.
import sys,itertools; sys.path.insert(0,'attack3')
import numpy as np, mpmath as mp
from common import *
import check4_lib as L
for name,m,u,fixed,ps in (("ctl 25",25,6,[20],(101,151,251)),("ctl 50",50,11,[45],(101,151,251)),("ctl 32",32,9,[16,28],(97,193,257)),("ctl 48",48,13,[24,44],(97,193,241)),
                          ("ctl 48b (1,19,25,43,16,40)",48,19,[16,40],(97,193,241)),("(a) 33 sanity",33,4,[22],(331,))):
    N=order(u,m); orb=[pow(u,k,m) for k in range(N)]; assert is_hodge(tuple(orb)+tuple(fixed),m)
    H=set(orb); reps=[]; seen=set()
    for t in units(m):
        c=frozenset(t*h%m for h in H)
        if c not in seen: seen.add(c); reps.append(t)
    for p in ps:
        n1,n2=L.counts(m,orb,fixed,p); R=[L.roots(m,n1,n2,t,p)[0] for t in reps]
        dev=max(abs(abs(a)/mp.sqrt(p)-1) for r in R for a in r)
        pair=min(L.rou_dist(r[i]*r[j]/p) for r in R for i,j in itertools.combinations(range(4),2))
        worst_emb=max(min(L.rou_dist(r[i]*r[j]/p) for i,j in itertools.combinations(range(4),2)) for r in R)
        print("%s p=%d | ||a|/sqrt p -1| %.0e | pair product p*root of unity (order<=600): best over embeddings %.1e, worst embedding %.1e"%(name,p,dev,pair,worst_emb),flush=True)
