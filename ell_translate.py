# Is the threefold of character b (degree m) covered by a toric family of elliptic curves on which a chosen
# element h of the diagonal group (one that fixes the holomorphic 3-forms) acts as a translation?
# A toric curve family = five lattice points p_i in Z^2 (the five monomials restricted to a subtorus coset).
# The curve in the threefold has character lattice M' = M0 + Z*w, M0 = span of differences, w = (1/m) sum b_i p_i.
# Genus = number of interior M'-points of the hull.  Need genus 1 and [M':M0] divisible by ord (2 for m=68, 11 for m=55):
# then the cyclic group of order [M':M0] acts on the elliptic curve by translations, and x ~ h.x in CH_0.
import sys, itertools
from fractions import Fraction as F
from math import gcd
m=int(sys.argv[1]); b=tuple(map(int,sys.argv[2:7])); need=int(sys.argv[7]); R=int(sys.argv[8]) if len(sys.argv)>8 else 3
pts=[(x,y) for x in range(R+1) for y in range(R+1)]
def hull(P):
    P=sorted(set(P))
    def cross(o,a,c): return (a[0]-o[0])*(c[1]-o[1])-(a[1]-o[1])*(c[0]-o[0])
    lo=[]
    for p in P:
        while len(lo)>=2 and cross(lo[-2],lo[-1],p)<=0: lo.pop()
        lo.append(p)
    up=[]
    for p in reversed(P):
        while len(up)>=2 and cross(up[-2],up[-1],p)<=0: up.pop()
        up.append(p)
    return lo[:-1]+up[:-1]
def strictly_inside(H,q):
    n=len(H)
    for i in range(n):
        a=H[i]; c=H[(i+1)%n]
        if (c[0]-a[0])*(q[1]-a[1])-(c[1]-a[1])*(q[0]-a[0])<=0: return False
    return True
found=[]; ncfg=0
for S in itertools.combinations(pts,5):
    H=hull(S)
    if len(H)<3: continue
    D=[(p[0]-S[0][0],p[1]-S[0][1]) for p in S[1:]]
    g=0
    for u,v in itertools.combinations(D,2): g=gcd(g,abs(u[0]*v[1]-u[1]*v[0]))
    if g!=1: continue                                   # differences generate Z^2
    IZ=[q for q in pts if strictly_inside(H,q)]
    if len(IZ)>1: continue
    for perm in itertools.permutations(range(5)):
        ncfg+=1
        wx=sum(b[perm[i]]*S[i][0] for i in range(5)); wy=sum(b[perm[i]]*S[i][1] for i in range(5))
        d=m//gcd(m,gcd(wx,wy))
        if d%need: continue
        # interior points of the hull in M' = Z^2 + Z*(wx,wy)/m
        cnt=0
        for k in range(d):
            fx=F(k*wx%m,m); fy=F(k*wy%m,m)
            for ix in range(-1,R+1):
                for iy in range(-1,R+1):
                    if strictly_inside(H,(ix+fx,iy+fy)): cnt+=1
            if cnt>1: break
        if cnt==1: found.append((S,perm,d))
print("degree",m,"b",b,"| configurations tested:",ncfg,"| elliptic families with a translation group of order divisible by",need,":",len(found))
for f in found[:10]: print("   points",f[0],"assigned to entries",[b[i] for i in f[1]],"cover degree",f[2])
