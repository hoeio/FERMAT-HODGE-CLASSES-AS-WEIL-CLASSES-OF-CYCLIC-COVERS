# Look for a structured description of the sign character: eps = symbol of a product of at most two
# relative norms  N_H(c) = prod_{k in cH} (1 - zeta^k),  H a subgroup of (Z/70)^*, times (2/p), (-1/p).
import numpy as np, itertools
from math import gcd
from sympy import primerange, primitive_root
m=70; a=(1,20,24,42,61,62); w=3; I,J_,K=16,25,14
E=0; cols=[0]*(m+2); n=0
for p in primerange(2,45000):
    if p%m!=1: continue
    g=primitive_root(p); pw=np.empty(p-1,dtype=np.int64); x=1
    for k in range(p-1): pw[k]=x; x=x*g%p
    idx=np.zeros(p,dtype=np.int64); idx[pw]=np.arange(p-1)
    xs=np.arange(1,p); psi=np.exp(2j*np.pi*xs/p); Jv=1
    for e in a: Jv*=np.sum(np.exp(2j*np.pi*e*idx[xs]/m)*psi)
    r=int(round(float(np.angle(Jv/float(p)**w)/(2*np.pi)*m)))%m
    if (r-I*idx[2]-J_*idx[5]-K*idx[7])%70: E|=1<<n
    z=pow(g,(p-1)//m,p)
    for k in range(1,m):
        if idx[(1-pow(z,k,p))%p]%2: cols[k]|=1<<n
    if idx[2]%2: cols[m]|=1<<n
    if ((p-1)//2)%2: cols[m+1]|=1<<n
    n+=1
U=[t for t in range(1,m) if gcd(t,m)==1]
subs=set()
for gens in itertools.chain(((u,) for u in U),itertools.combinations(U,2)):
    H={1}
    while True:
        H2=H|{h*g_%m for h in H for g_ in gens}
        if H2==H: break
        H=H2
    subs.add(frozenset(H))
cands={}
for H in subs:
    for c in range(1,m):
        orb=frozenset(c*h%m for h in H)
        v=0
        for k in orb: v^=cols[k]
        cands.setdefault(v,(sorted(H),sorted(orb)))
print(n,"primes;",len(subs),"subgroups;",len(cands),"distinct norm symbols")
extras={0:"",cols[m]:"(2/p)",cols[m+1]:"(-1/p)",cols[m]^cols[m+1]:"(2/p)(-1/p)"}
hits=[]
for x,nm in extras.items():
    t=E^x
    if t in cands: hits.append((nm,cands[t]))
    for v,d in cands.items():
        if t^v in cands and v<=t^v: hits.append((nm,d,cands[t^v]))
hits.sort(key=lambda h:sum(len(d[1]) for d in h[1:]))
print("descriptions found:",len(hits))
for h in hits[:4]: print("  extra:",h[0] or "none","| norms over orbits:",[d[1] for d in h[1:]],"| subgroups:",[d[0] for d in h[1:]])
