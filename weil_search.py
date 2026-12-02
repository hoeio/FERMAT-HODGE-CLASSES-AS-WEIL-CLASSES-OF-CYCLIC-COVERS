# Criterion W (abelian fourfolds).  A triple d (d0+d1+d2 = 0 mod m) is an eigen-line V(d) in H^1 of
# the Fermat curve; its CM type is the function t -> <t d> on units.  Lines with the same CM type lie
# in isogenous simple factors of the Jacobian; a simple factor has dimension (#translates of the type)/2.
# If four DISTINCT eigen-lines lie in an abelian variety A of dimension <= 4 and their weights add up
# to 6 for every unit t, then v1^v2^v3^v4 is a Hodge class in H^4(A); it is algebraic by the Hodge
# conjecture for abelian varieties of dimension <= 4 (dimension 4: Markman).  Via the sum map A^4 -> A,
# eigen-projection and the inductive structure, the Fermat class with lattice element [d1]+..+[d4]
# is then algebraic.  We look for such an element outside the lattice L(m) of known blocks.
import sys, itertools
from math import gcd
from collections import defaultdict
from exceptional import setup
m=int(sys.argv[1]); target=tuple(map(int,sys.argv[2:8])) if len(sys.argv)>2 else None
U=[t for t in range(1,m) if gcd(t,m)==1]; idx={t:i for i,t in enumerate(U)}
types={}                                   # type function -> representative triple
for x in range(1,m):
    for y in range(x,m):
        z=(-x-y)%m
        if z<y or z==0: continue
        f=tuple((t*x%m+t*y%m+t*z%m)//m for t in U)
        types.setdefault(f,(x,y,z))
def translate(f,s): return tuple(f[idx[s*t%m]] for t in U)
orb={}                                     # type -> canonical orbit id, orbit size
for f in types:
    if f in orb: continue
    O={translate(f,s) for s in U}
    for g in O: orb[g]=(min(O),len(O))
small=[f for f in types if f in orb and orb[f][1]<=8]
print("degree",m,": eigen-lines in simple factors of dimension <= 4:",len(small),
      "; factor dimensions:",sorted({orb[f][1]//2 for f in small}),flush=True)
extra=[]
if target:
    bad={tuple(sorted(t*x%m for x in target)) for t in U}
    extra=[b for b in (tuple(map(int,l.split()))[1:7] for l in open('nopair.txt') if l.startswith(f'{m} ')) if b not in bad]
K,L,V=setup(m,extra)
found=None; n=0
for q in itertools.combinations(small,4):
    dims={}
    for f in q: dims[orb[f][0]]=orb[f][1]//2
    if sum(dims.values())>4: continue
    if any(a+b+c+d!=6 for a,b,c,d in zip(*q)): continue
    n+=1
    v=[sum(V(types[f])[i] for f in q) for i in range(m//2)]
    if not L.contains(v):
        found=(q,[types[f] for f in q],dims); break
print("Hodge 4-configurations examined:",n)
if found:
    print("OUTSIDE the lattice:",found[1],"factor dims",list(found[2].values()))
    if target:
        vt=V(target); diff=[a-b for a,b in zip(vt,[sum(V(d)[i] for d in found[1]) for i in range(m//2)])]
        print("target - this element in lattice:",L.contains(diff))
else: print("all such configurations are already in the lattice")
