# Criterion K: three exponent vectors c1,c2,c3 (a.c = 0 mod m) give a fibration of a quotient X/K
# by surfaces  sum_i kappa_i x^{P_i} = 0  in a 3-torus, P_i = (c1_i,c2_i,c3_i), generic kappa.
# Such a surface is non-degenerate for its Newton polytope N; it has Kodaira dimension -infinity
# (hence is rational or ruled, hence uniruled) iff the Fine interior of N is empty (Batyrev).
# We certify emptiness with finitely many of the defining half-spaces (sound: fewer constraints).
import sys, itertools
import numpy as np
from math import gcd
from uniruled_search import rank
NU=np.array([v for v in itertools.product(range(-2,3),repeat=3) if any(v) and gcd(gcd(abs(v[0]),abs(v[1])),abs(v[2]))==1],dtype=float)
TR=np.array(list(itertools.combinations(range(len(NU)),3)))
MAT=NU[TR]; DET=np.linalg.det(MAT); ok=np.abs(DET)>1e-9
TR=TR[ok]; INV=np.linalg.inv(MAT[ok])
def fine_empty(P):
    H=(P@NU.T).min(axis=0)+1                      # constraints  <x,nu> >= H
    lo=P.min(axis=0); hi=P.max(axis=0)
    box=np.array(list(itertools.product(*[range(int(l),int(h)+1) for l,h in zip(lo,hi)])),dtype=float)
    if ((box@NU.T)>=H-1e-9).all(axis=1).any(): return False     # interior lattice point
    X=np.einsum('tij,tj->ti',INV,H[TR])            # all vertices of the arrangement
    return not ((X@NU.T)>=H-1e-7).all(axis=1).any()
def small_vectors(a,m,bound=7,keep=60):
    a=np.array(a); G=np.array(list(itertools.product(range(bound+1),repeat=6)))
    V=sorted((tuple(v) for v in G[(G@a)%m==0] if v.any()),key=lambda v:(sum(v),max(v)))
    mins=[]
    for v in V:
        if v!=(1,)*6 and not any(all(x<=y for x,y in zip(u,v)) for u in mins): mins.append(v)
        if len(mins)>=keep: break
    return mins
def witness(a,m,keep=60):
    W=small_vectors(a,m,keep=keep)
    for c in itertools.combinations(W,3):
        if rank(list(c)+[(1,)*6])<4: continue
        P=np.array(c,dtype=float).T
        if fine_empty(P): return c
    return None
if __name__=="__main__":
    m=int(sys.argv[1]); a=tuple(map(int,sys.argv[2:8])); print(m,a,witness(a,m),flush=True)
