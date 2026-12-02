# For an unexplained Hodge character a on the degree-m Fermat fourfold, search for a quotient
# X/K carrying V(a) that is covered by lines.  Criterion U_k:
#   k linearly independent c_1..c_k in Z^6_{>=0} with a.c_j = 0 mod m and entrywise sum <= k-1
#   (<= k-2 if (1,..,1) lies in their span).
# Columns c_j are exponent vectors of k variables of a Delsarte polynomial; fixing the other
# variables gives an affine hypersurface of degree <= k-1 in A^k, which is covered by lines.
# Then X/K is uniruled and Conte-Murre gives the Hodge conjecture for its (2,2)-classes.
import sys, itertools
from math import gcd
from fractions import Fraction
import numpy as np

def rank(vs):
    M=[[Fraction(x) for x in v] for v in vs]; r=0
    for c in range(6):
        p=next((i for i in range(r,len(M)) if M[i][c]),None)
        if p is None: continue
        M[r],M[p]=M[p],M[r]
        for i in range(len(M)):
            if i!=r and M[i][c]:
                f=M[i][c]/M[r][c]; M[i]=[x-f*y for x,y in zip(M[i],M[r])]
        r+=1
    return r

GRID={b:np.array(list(itertools.product(range(b+1),repeat=6))) for b in (1,2,3,4)}
def witness(a,m,budget=200000):
    a=np.array(a)
    for k in (2,3,4,5,6):
        b=min(k-1,4); G=GRID[b]
        V=[tuple(v) for v in G[(G@a)%m==0] if v.any()]
        V.sort(key=sum)
        nodes=[0]
        def dfs(start,chosen,tot):
            if len(chosen)==k:
                if rank(chosen)<k: return None
                ones_in=rank(chosen+[(1,)*6])==k
                if max(tot)<=(k-2 if ones_in else k-1): return list(chosen)
                return None
            for i in range(start,len(V)):
                nodes[0]+=1
                if nodes[0]>budget: return None
                t=[x+y for x,y in zip(tot,V[i])]
                if max(t)>b: continue
                if rank(chosen+[V[i]])<len(chosen)+1: continue
                r=dfs(i+1,chosen+[V[i]],t)
                if r: return r
            return None
        r=dfs(0,[],[0]*6)
        if r: return k,r
    return None

def canon(a,m):
    return min(tuple(sorted(t*x%m for x in a)) for t in range(1,m) if gcd(t,m)==1)

if __name__=="__main__":
    orbits={}
    for line in open(sys.argv[1]):
        v=list(map(int,line.split())); m,a,hd=v[0],v[1:7],v[7]
        orbits.setdefault((m,canon(a,m)),[0,hd])[0]+=1
    out=open(sys.argv[2],"w")
    summ={}
    for (m,a),(n,hd) in sorted(orbits.items()):
        w=witness(a,m)
        aoki=hd and (m//5)%2==1
        status="uniruled-quotient" if w else ("aoki-cycle" if aoki else "OPEN")
        s=summ.setdefault(m,{"uniruled-quotient":0,"aoki-cycle":0,"OPEN":0}); s[status]+=n
        out.write(f"{m} {a} multisets={n} {status} {w if w else ''}\n"); out.flush()
    print("m  uniruled-quotient  aoki-cycle  OPEN   (counts of multisets)")
    for m,s in sorted(summ.items()): print(m,s["uniruled-quotient"],s["aoki-cycle"],s["OPEN"])
