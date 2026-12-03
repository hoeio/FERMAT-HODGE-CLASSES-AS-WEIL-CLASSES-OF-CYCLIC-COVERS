#!/usr/bin/env python3
# Rank-6 version of hodge_group.py for the xi_68 carrier: certificates (N) and (S) giving multiplicative rank 5r+1 (r = [K+:Q] = 4)
# of the Frobenius eigenvalues, the maximum for a subgroup of G_m * Res_{K+/Q} SU_K(6).  Exact arithmetic.
import sys
from math import gcd
import sympy as sp
sys.path.insert(0,'paper'); import end6_stage2 as S2
x=S2.x
def ev(E,root,mod): return sum(int(c)*pow(root,i,mod) for i,c in enumerate(E))%mod
def vp(n,p,k):
    if n==0: return None
    v=0
    while n%p==0 and v<k: n//=p; v+=1
    return v
def slopes(vals,n):
    pts=dict((i,v) for i,v in enumerate(vals) if v is not None); out=[]; cur=0
    while cur<n:
        best=None
        for i,v in pts.items():
            if i>cur:
                s=sp.Rational(v-pts[cur],i-cur)
                if best is None or s<best[0] or (s==best[0] and i>best[1]): best=(s,i)
        out+=[best[0]]*(best[1]-cur); cur=best[1]
    return out
p=int(sys.argv[1]) if len(sys.argv)>1 else 409
G,H,m=S2.build(p); L=S2.build.last; E=L['E']; reps=L['reps']; r=len(reps)//2; n=len(E)
U=[t for t in range(1,m) if gcd(t,m)==1]; k=10; mod=p**k
g0=next(w for w in range(2,p) if all(pow(w,(p-1)//q,p)!=1 for q in sp.primefactors(p-1)))
zeta=pow(pow(g0,(p-1)//m,mod),p**(k-1),mod); assert pow(zeta,m,mod)==1
okN=True; sl={}
for t in reps:
    vals=[0]+[vp(ev(e,pow(zeta,t,mod),mod),p,k) for e in E]; assert all(v is None or v<k for v in vals)
    s=slopes(vals,n); sl[t]=s; okN&=(len(set(s))>1 and sum(s)==n//2)
Hs=set(H); cls=lambda t: min((t*h)%m for h in Hs); need={cls(g) for g in U}-{cls(1),cls(m-1)}; cert={}
def lcm(a,b): return a*b//gcd(a,b)
for l in sp.primerange(m+1,200000):
    if l%m!=1 or not need-set(cert): continue
    gl=next(w for w in range(2,l) if all(pow(w,(l-1)//q,l)!=1 for q in sp.primefactors(l-1))); zl=pow(gl,(l-1)//m,l); d={}
    for t in U:
        if cls(t)!=t: continue
        co=[1]+[((-1)**(i+1))*ev(e,pow(zl,t,l),l)%l for i,e in enumerate(E)]
        f=sp.Poly(co,x,modulus=l)
        if sp.gcd(f,f.diff(x)).degree()!=0: d[t]=None; continue
        o=1
        for fac,ex in f.factor_list()[1]: o=lcm(o,fac.degree())
        d[t]=o
    for g in need-set(cert):
        for t in d:
            t2=cls(t*g)
            if d[t] is not None and d.get(t2) is not None and d[t]!=d[t2]: cert[g]=(l,t,t2,d[t],d[t2]); break
okS=(need==set(cert))
print("xi_68 m=%d p=%d | r=[K+:Q]=%d, rank over K = %d | (N) p-adic valuations of the roots of P^tau at tau in %s: %s : non-constant at every tau: %s | (S) (l, tau, gamma*tau, orders of Frobenius): %s : all found: %s | multiplicative rank of the Frobenius eigenvalues = (n-1)r+1 = %d: %s"%(m,p,r,n,reps,[tuple(str(v) for v in sl[t]) for t in reps],okN,cert,okS,(n-1)*r+1,okN and okS))
