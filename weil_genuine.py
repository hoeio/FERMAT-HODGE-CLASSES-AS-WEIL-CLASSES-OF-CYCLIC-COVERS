# Thirteenth session: for a Hodge six-tuple a mod m with cyclic stabiliser H (one free orbit, the rest fixed by H), build the
# symmetric configuration over F_p and test (i) traces constant on H-cosets, (ii) whether two Frobenius eigenvalues of the
# rank-4 part multiply to p times a root of unity (if never: the Weil class is not a product of divisor classes there).
import numpy as np, itertools, sys
from math import gcd
def order(x,m):
    k=1;y=x
    while y!=1: y=y*x%m;k+=1
    return k
def run(m,a,p):
    U=[t for t in range(1,m) if gcd(t,m)==1]; H=[u for u in U if sorted((u*x)%m for x in a)==sorted(a)]
    g=[h for h in H if order(h,m)==len(H)][0]; N=len(H)
    free=[x for x in a if (x*g)%m!=x]; fixed=[x for x in a if (x*g)%m==x]
    x0=free[0]; orb=[(x0*pow(g,k,m))%m for k in range(N)]; assert sorted(orb)==sorted(free) and len(fixed)<=2
    fs=[q for q in range(2,p) if (p-1)%q==0 and all(q%r for r in range(2,int(q**.5)+1))]
    gp=next(z for z in range(2,p) if all(pow(z,(p-1)//q,p)!=1 for q in fs))
    ind=np.zeros(p,dtype=np.int64); x=1
    for k in range(p-1): ind[x]=k; x=x*gp%p
    d=next(d for d in range(2,p) if pow(d,(p-1)//2,p)==p-1); zN=pow(gp,(p-1)//N,p); c=(p-1)//m
    pts=[pow(zN,k,p) for k in range(N)]+([0] if fixed else []); ex=orb+fixed[:1]      # a second fixed exponent sits at infinity
    def S1(t):
        ts=np.arange(p); e=np.zeros(p,dtype=np.int64); ok=np.ones(p,dtype=bool)
        for pj,bj in zip(pts,ex):
            v=(ts-pj)%p; ok&=(v!=0); e=(e+ind[v]*((t*bj)%m)*c)%(p-1)
        return np.exp(2j*np.pi*e[ok]/(p-1)).sum()+(1 if sum(ex)%m==0 else 0)
    out=[]
    for t in [u for u in U if u in (1,5,7,11,13)][:3]:
        tr=[S1((t*pow(g,k,m))%m) for k in range(N)]
        X,Y=np.meshgrid(np.arange(p),np.arange(p),indexing='ij'); e2=np.zeros((p,p),dtype=np.int64); ok2=np.ones((p,p),dtype=bool)
        for pj,bj in zip(pts,ex):
            v=((X-pj)**2-d*Y**2)%p; ok2&=(v!=0); e2=(e2+ind[v]*((t*bj)%m)*c)%(p-1)
        S2=np.exp(2j*np.pi*e2[ok2]/(p-1)).sum()+(1 if sum(ex)%m==0 else 0)
        e1=-tr[0]; e2s=(e1*e1+S2)/2; e4=p*p*e2s/np.conj(e2s); e3=e4*np.conj(e1)/p
        al=np.roots([1,-e1,e2s,-e3,e4])
        dist=sorted(min(v%1,1-v%1) for v in [np.angle(al[i]*al[j]/p)*(2*m)/(2*np.pi) for i,j in itertools.combinations(range(4),2)])
        out.append((t,float(np.ptp(np.abs(np.array(tr)-tr[0]))),float(np.abs(np.abs(al)/p**.5-1).max()),round(dist[0],4)))
    return N,out
for m,a,primes in ((33,(1,31,4,25,16,22),(331,661)),(66,(1,25,31,37,49,55),(331,661)),(78,(1,25,43,49,55,61),(79,157,313)),(84,(1,25,37,43,67,79),(337,421))):
    for p in primes:
        N,out=run(m,a,p)
        print("degree",m,"|H| =",N,"p =",p,"| per unit t: (t, trace spread on H-cosets, | |alpha|/sqrt p - 1 |, smallest distance of a pair product to p*root of unity):",[(t,"%.0e"%s,"%.0e"%w,dd) for t,s,w,dd in out])
