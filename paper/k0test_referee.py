# Is the trace of Frobenius on the K-eigenpart contained in an imaginary quadratic subfield K0 of K?
# (would be forced if A' ~ A0 (x)_{K0} K).  Traces e1(tH) for the 4 cosets; K0-rationality <=> e1(tH)=e1(g tH) for g != 1,-1 in U/H.
import numpy as np, cmath
from math import gcd
def order(x,m):
    k=1;y=x
    while y!=1: y=y*x%m;k+=1
    return k
def traces(m,a,p):
    U=[t for t in range(1,m) if gcd(t,m)==1]; H=[u for u in U if sorted((u*x)%m for x in a)==sorted(a)]
    g=[h for h in H if order(h,m)==len(H)][0]; N=len(H)
    free=[x for x in a if (x*g)%m!=x]; fixed=[x for x in a if (x*g)%m==x]
    orb=[(free[0]*pow(g,k,m))%m for k in range(N)]
    fs=[q for q in range(2,p) if (p-1)%q==0 and all(q%r for r in range(2,int(q**.5)+1))]
    gp=next(z for z in range(2,p) if all(pow(z,(p-1)//q,p)!=1 for q in fs))
    ind=np.zeros(p,dtype=np.int64); x=1
    for k in range(p-1): ind[x]=k; x=x*gp%p
    zN=pow(gp,(p-1)//N,p)
    pts=[pow(zN,k,p) for k in range(N)]+([0] if fixed else []); ex=orb+fixed[:1]; assert sum(ex)%m==0
    ts=np.arange(p); e=np.zeros(p,dtype=np.int64); ok=np.ones(p,dtype=bool)
    for pj,bj in zip(pts,ex):
        v=(ts-pj)%p; ok&=(v!=0); e=(e+(ind[v]%m)*bj)%m
    n1=np.bincount(e[ok],minlength=m); n1[0]+=1
    out={}
    seen=set()
    for t in U:
        cos=frozenset((t*h)%m for h in H)
        if cos in seen: continue
        seen.add(cos)
        out[min(cos)]=-sum(int(n1[k])*cmath.exp(2j*cmath.pi*((t*k)%m)/m) for k in range(m))
    return out
for m,a,primes in ((33,(1,4,16,25,31,22),(331,661)),(66,(1,25,31,37,49,55),(331,661)),(84,(1,25,37,43,67,79),(337,421))):
    for p in primes:
        tr=traces(m,a,p)
        print(m,p,{k:(round(v.real,4),round(v.imag,4)) for k,v in tr.items()})
