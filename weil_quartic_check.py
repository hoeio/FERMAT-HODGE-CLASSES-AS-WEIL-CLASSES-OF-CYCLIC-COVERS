# Thirteenth session: for every six-tuple found by weil_quartic.py (one per degree and field) check
#  (a) lattice status (standard lattice / with the project's extra tools), (b) the symmetry test and the pair-product test at
#  three primes p = 1 mod lcm(m, |H|), (c) whether every 1 - zeta^{a_j} is a unit (order of a_j not a prime power).
import numpy as np, itertools
from math import gcd
from exceptional import setup
from dissolve import extras
src=open("weil_genuine.py").read(); src=src[:src.index("for m,a,primes in")]; ns={}; exec(src,ns)
def vec(a,m):
    h=m//2; v=np.zeros(h)
    for x in a:
        x%=m
        if x<=h: v[x-1]+=1
        else: v[m-x-1]-=1
    if m%2==0: v[h-1]%=2
    return v
def inlat(m,a,ex):
    K,L,V=setup(m,ex); B=np.array([L.piv[c] for c in sorted(L.piv)],dtype=float); Pinv=np.linalg.pinv(B)
    v=vec(a,m); c=v@Pinv; return bool(np.abs(c@B-v).max()<1e-6 and np.abs(c-np.round(c)).max()<1e-6)
def isprime(n): return n>1 and all(n%q for q in range(2,int(n**.5)+1))
def ppower(n):
    fs=[q for q in range(2,n+1) if n%q==0 and isprime(q)]; return len(fs)==1
cases=[(25,(1,6,11,16,21,20)),(32,(1,9,17,25,16,28)),(33,(1,4,16,25,31,22)),(39,(1,14,16,22,29,35)),(40,(1,9,17,33,25,35)),
       (48,(1,13,25,37,24,44)),(48,(1,19,25,43,16,40)),(50,(1,11,21,31,41,45)),(60,(1,7,43,49,30,50)),(60,(1,13,37,49,25,55)),
       (60,(1,17,49,53,15,45)),(66,(1,25,31,37,49,55)),(78,(1,29,35,53,55,61)),(78,(1,25,43,49,55,61)),(84,(1,25,37,43,67,79))]
for m,a in cases:
    std=inlat(m,a,[]); ext=inlat(m,a,extras(m))
    U=[t for t in range(1,m) if gcd(t,m)==1]; H=[u for u in U if sorted((u*x)%m for x in a)==sorted(a)]
    units=all(not ppower(m//gcd(x,m)) for x in a)
    L=m*len(H)//gcd(m,len(H)); ps=[p for p in range(L+1,40*L,L) if isprime(p)][:3]
    res=[]
    try:
        for p in ps:
            if p>1500: continue
            N,out=ns['run'](m,a,p); res.append((p,max(s for t,s,w,dd in out)<1e-9,min(dd for t,s,w,dd in out)))
    except Exception as e: res.append(("error",str(e)[:40]))
    print("degree",m,a,"| standard:",std,"| with extras:",ext,"| |H| =",len(H),"| all 1-zeta^a units:",units,"| (p, symmetry ok, min pair distance):",[(p,ok,round(d_,3)) for p,ok,d_ in res] if res and res[0][0]!="error" else res,flush=True)
