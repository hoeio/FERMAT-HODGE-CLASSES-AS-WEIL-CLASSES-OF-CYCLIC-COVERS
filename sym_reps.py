# Twelfth session: representatives of the open class that are unions of orbits of a cyclic subgroup H of (Z/m)^*
# (plus elements fixed by H).  Such a tuple has a symmetric configuration with symmetry group H, and the carrier of the class
# shrinks to the fixed field of H:  dimension d * phi(m) / (2 |H|),  d = (number of entries) - 2.
import sys, itertools, numpy as np
from math import gcd
from exceptional import setup
from dissolve import extras
def vec(a,m):
    h=m//2; v=np.zeros(h)
    for x in a:
        x%=m
        if x<=h: v[x-1]+=1
        else: v[m-x-1]-=1
    if m%2==0: v[h-1]%=2
    return v
m=int(sys.argv[1]); maxorb=int(sys.argv[2])
U=[t for t in range(1,m) if gcd(t,m)==1]
K,L,V=setup(m,extras(m)); B=np.array([L.piv[c] for c in sorted(L.piv)],dtype=float); Pinv=np.linalg.pinv(B)
def status(a):
    v=vec(a,m); c=v@Pinv; res=np.abs(c@B-v).max(); frac=np.abs(c-np.round(c)).max()
    return ('span' if res<1e-6 else 'no'), round(float(frac),3)
def order(x):
    k=1;y=x
    while y!=1: y=y*x%m;k+=1
    return k
gens={}
for u in U:
    H=tuple(sorted({pow(u,k,m) for k in range(order(u))}))
    gens[H]=u
rows=[]
for H,u in gens.items():
    if len(H)<5: continue
    orbs={tuple(sorted({(x*h)%m for h in H})) for x in range(1,m)}
    free=[o for o in orbs if len(o)==len(H)]; fixed=[o[0] for o in orbs if len(o)==1]
    for r in range(1,maxorb+1):
        for comb in itertools.combinations(free,r):
            for nf in range(0,min(2,len(fixed))+1):
                for fx in itertools.combinations(fixed,nf):
                    a=tuple(x for o in comb for x in o)+fx
                    if sum(a)%m or len(a)%2: continue
                    n=len(a)-2
                    if not all(sum((t*x)%m for x in a)//m==n//2+1 for t in U): continue
                    st,frac=status(a)
                    if st=='span' and abs(frac-0.5)<1e-3:
                        rows.append((len(U)//len(H),n,len(H),u,a))
rows.sort()
print("degree",m,": orbit-union Hodge tuples outside the lattice (fractional part 1/2):",len(rows))
seen=set()
for deg,n,h,u,a in rows:
    if (deg,n,h) in seen: continue
    seen.add((deg,n,h)); print("   field degree",deg,"| d =",n,"| |H| =",h,"(generator %d)"%u,"| carrier dimension",n*deg//2,"| example",a if len(a)<=14 else str(a[:14])+"...")
