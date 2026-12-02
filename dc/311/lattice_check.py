# Reduction L (lattice form of stable decomposition, with cancellation).
# In G_m = Z[Z/m \ 0] / ([x]+[-x]), if [a] is an INTEGER combination of classes of
# known-algebraic Hodge blocks, then a ⊔ B' ⊔ pairs = ⊔ B_j for algebraic blocks B', B_j,
# so V(a)⊗V(B') is algebraic and V(a) is recovered by pairing with the algebraic class in V(-B').
import sys, itertools
from math import gcd
def vec(b,m):
    h=m//2; v=[0]*(h+1)
    for x in b:
        if x<=h: v[x]+=1
        else: v[m-x]-=1
    if m%2==0: v[h]%=2        # [m/2] is 2-torsion
    return v
class Lattice:                 # integer row echelon basis
    def __init__(s,n,tors=None): s.n=n; s.piv={}; s.tors=tors
    def reduce(s,v):
        v=list(v)
        for c in range(s.n):
            if v[c] and c in s.piv:
                p=s.piv[c]; q=v[c]//p[c]
                if q: v=[x-q*y for x,y in zip(v,p)]
        return v
    def add(s,v):
        v=list(v)
        for c in range(s.n):
            while v[c] and c in s.piv:
                p=s.piv[c]
                if abs(v[c])<abs(p[c]): s.piv[c],v=v,p; p=s.piv[c]
                q=v[c]//p[c]; v=[x-q*y for x,y in zip(v,p)]
            if v[c]:
                s.piv[c]=v; return
    def contains(s,v):
        v=list(v)
        for c in range(s.n):
            if v[c]:
                if c not in s.piv or v[c]%s.piv[c][c]: return False
                q=v[c]//s.piv[c][c]; v=[x-q*y for x,y in zip(v,s.piv[c])]
        return True
def hodge4(m):
    U=[t for t in range(1,m) if gcd(t,m)==1]
    for a0 in range(1,m):
        for a1 in range(a0,m):
            for a2 in range(a1,m):
                a3=2*m-a0-a1-a2
                if a2<=a3<m and all(sum(t*x%m for x in (a0,a1,a2,a3))==2*m for t in U): yield (a0,a1,a2,a3)
if __name__=="__main__":
    m=int(sys.argv[1]); target=tuple(map(int,sys.argv[2:8]))
    orb={tuple(sorted(t*x%m for x in target)) for t in range(1,m) if gcd(t,m)==1}
    h=m//2; L=Lattice(h+1)
    if m%2==0: e=[0]*(h+1); e[h]=2; L.add(e)
    for b in hodge4(m): L.add(vec(b,m))
    print("target in span of surface blocks alone:",L.contains(vec(target,m)))
    n=0
    for l in open('nopair.txt'):
        v=list(map(int,l.split()))
        if v[0]==m and tuple(v[1:7]) not in orb: L.add(vec(v[1:7],m)); n+=1
    print("after adding",n,"settled fourfold blocks:",L.contains(vec(target,m)))
