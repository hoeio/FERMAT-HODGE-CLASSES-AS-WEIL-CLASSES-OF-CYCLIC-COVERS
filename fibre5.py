# Criterion F5 (threefold fibres with trivial Chow group of points).
# Merge one pair of the six exponents: abar is a 5-tuple and a quotient X/K carrying V(a) is an
# isotrivial family over a curve of the cyclic threefold T(abar): w^m = prod s_j^abar_j on a P^3.
# H^3(T) = sum of V(t*abar) over t with t*abar nowhere zero.  If every such piece has weight 2 or 3
# and is "algebraically of level 1" (isomorphic to H^1(curve)(-1) through the inductive structure),
# then, T having a finite-dimensional motive (Kimura), CH_0(T) = Q.  So CH_0 of the fourfold is
# supported on a curve and Bloch-Srinivas gives the Hodge conjecture for its (2,2)-classes.
import sys, itertools
from math import gcd
def level1(v,m,U):
    for i,j in itertools.combinations(range(5),2):
        if (v[i]+v[j])%m==0: return True                       # type 2: pair + zero-sum triple
    for p in itertools.permutations(range(5)):
        if p[0]>p[1] or p[3]>p[4]: continue
        x=[v[i] for i in p]; s2=(x[0]+x[1])%m; s3=(s2+x[2])%m
        if not (s2 and s3): continue
        cs=[(x[0],x[1],m-s2),(s2,x[2],m-s3),(s3,x[3],x[4])]
        w=[[sum(u*y%m for y in c)//m for u in U] for c in cs]
        for i,j in ((0,1),(0,2),(1,2)):
            if all(a+b==3 for a,b in zip(w[i],w[j])): return True
    return False
def witness(a,m):
    U=[t for t in range(1,m) if gcd(t,m)==1]
    for i,j in itertools.combinations(range(6),2):
        ab=[(a[i]+a[j])%m]+[a[k] for k in range(6) if k not in (i,j)]
        if not all(ab): continue
        good=True; seen=set()
        for t in range(1,m):
            v=tuple(t*x%m for x in ab)
            if 0 in v: continue
            if sum(v)//m not in (2,3): good=False; break
            key=min(tuple(u*x%m for x in v) for u in U)
            if key in seen: continue
            seen.add(key)
            if not level1(v,m,U): good=False; break
        if good: return (a[i],a[j]),tuple(ab)
    return None
if __name__=="__main__":
    m=int(sys.argv[1]); a=tuple(map(int,sys.argv[2:8])); print(m,a,witness(a,m),flush=True)
