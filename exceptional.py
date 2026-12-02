# Short representatives of the exceptional coset H(m)/L(m) (when the index is 2).
import sys, itertools
from math import gcd
from lattice_check import Lattice, vec, hodge4
from index_check import int_kernel, primes
def setup(m, extra=()):
    h=m//2; n=h
    U=[t for t in range(1,h+1) if gcd(t,m)==1]
    K=int_kernel([[2*(t*x%m)-m for t in U] for x in range(1,n+1)])
    V=lambda b:(vec(b,m)[1:]+[0]*n)[:n]
    def mk():
        L=Lattice(n)
        if m%2==0: e=[0]*n; e[h-1]=2; L.add(e)
        return L
    L=mk()
    for b in hodge4(m): L.add(V(b))
    for p in primes(m):
        if p==2: continue
        for x in range(1,m):
            blk=[(x+k*m//p)%m for k in range(p)]+[(-p*x)%m]
            if 0 not in blk: L.add(V(blk))
    for b in extra: L.add(V(b))
    return K,L,V
def multiset(v,m):
    out=[]
    for i,c in enumerate(v):
        x=i+1; out+= [x]*c if c>0 else [m-x]*(-c)
    return sorted(out)
if __name__=="__main__":
    m=int(sys.argv[1]); K,L,V=setup(m)
    # LLL-free: try small combinations of kernel basis vectors, keep shortest even-length ones outside L
    best=[]
    for r in (1,2,3):
        for S in itertools.combinations(range(len(K)),r):
            for signs in itertools.product((1,-1),repeat=r-1):
                v=[sum(s*K[i][j] for s,i in zip((1,)+signs,S)) for j in range(len(K[0]))]
                if sum(map(abs,v))%2==0 and not L.contains(L.reduce(v)) and not L.contains(v):
                    best.append((sum(map(abs,v)),multiset(v,m)))
    best.sort()
    for b in best[:6]: print(b)
