# Lattice (non-)membership claims and Prop count(a), exact.
import sys,itertools,collections,time; sys.path.insert(0,'attack3')
from common import *
b=(1,26,16,31,36)
print("weights of tb, t=1..54:",collections.Counter(sum(t*x%55 for x in b)//55 for t in range(1,55)),"| t with weight 1:",[t for t in range(1,55) if sum(t*x%55 for x in b)==55])
T=time.time()
def report(m,items,hd=True):
    S=Lat(m//2,m); 
    for s in surface_hodge(m):
        v=gvec(s,m)
        if any(v): S.add(v)
    L=std_lattice(m) if hd else S
    print("m=%d rank(surface)=%d rank(std)=%d of %d  pivots!=1: surf %s std %s  [%.0fs]"%(m,len(S.piv),len(L.piv),m//2,sorted(v[c] for c,v in S.piv.items() if v[c]!=1),sorted(v[c] for c,v in L.piv.items() if v[c]!=1),time.time()-T))
    for name,a in items:
        v=gvec(a,m); print("   %-28s hodge=%s in surface lattice: %s | in standard lattice (surf+HD): %s | 2x in std: %s"%(name,is_hodge(a,m) if len(a)%2==0 else 'n/a',S.contains(v),L.contains(v),L.contains([2*x for x in v])))
    return S,L
a55=(1,31,71,81,91,55)
S110,L110=report(110,[("a55",a55),("a55-2b-24b",None)][:1])
v=[x-y-z for x,y,z in zip(gvec(a55,110),gvec([2*x for x in b],110),gvec([24*x for x in b],110))]; v[-1]%=2
print("   Prop elliptic(b): [a55]-[2b]-[24b] in surface lattice of degree 110:",S110.contains(v))
report(33,[("deg33 (a)",(1,4,16,31,25,22))])
S66,L66=report(66,[("2*(a) in 66",tuple(2*x for x in (1,4,16,31,25,22))),("(b)",(1,25,31,49,37,55))])
report(84,[("(c)",(1,79,25,43,37,67))])
report(39,[("(d)",(1,29,22,14,16,35)),("39 ctl (1,7,16,22,34,37)",(1,7,16,22,34,37))])
report(78,[("78a",(1,29,35,53,55,61)),("78b",(1,25,43,49,55,61))])
report(126,[("126",(1,65,67,71,79,95))])
report(69,[("E69",(1,4,13,16,25,31,49,52,55,58,64,46))])
S204,L204=report(204,[("E68",(1,13,53,77,157,161,169,185))])
b68=(1,9,13,49,64)
v=[x-y-z for x,y,z in zip(gvec((1,13,53,77,157,161,169,185),204),gvec([3*x for x in b68],204),gvec([15*x for x in b68],204))]; v[-1]%=2
print("   E68 analogue of (b): [a68]-[3b]-[15b] in surface lattice of degree 204:",S204.contains(v), "| weights 3b,15b in deg 204:",weight([3*x for x in b68],204,1),weight([15*x for x in b68],204,1))
# ---- Prop count (a)
m=110; U=units(m); L=L110
subs={}
for u in U:
    H=tuple(sorted({pow(u,k,m) for k in range(order(u,m))})); subs[H]=u
cnt=collections.Counter(); out=[]
for H in subs:
    if len(H)<5: continue
    orbs={tuple(sorted({x*h%m for h in H})) for x in range(1,m)}
    free=sorted(o for o in orbs if len(o)==len(H)); fixed=sorted(o[0] for o in orbs if len(o)==1)
    for r in range(1,4):
        for comb in itertools.combinations(free,r):
            for nf in range(3):
                for fx in itertools.combinations(fixed,nf):
                    a=tuple(x for o in comb for x in o)+fx
                    if len(a)%2 or not is_hodge(a,m): continue
                    inL=L.contains(gvec(a,m)); cnt[(len(H),inL)]+=1
                    if not inL: out.append((len(H),a))
print("\nProp count(a): candidates by (|H|, in Lambda):",dict(cnt))
print(" outside:",len(out),"distinct multisets:",len({tuple(sorted(a)) for h,a in out}),"by length:",collections.Counter(len(a) for h,a in out))
from functools import reduce
prim=[a for h,a in out if reduce(gcd,a+(m,))==1]
nopair=[a for h,a in out if not any((m-x) in a for x in a)]
print(" primitive (gcd(a,m)=1):",len(prim),"| with no pair (x,-x) inside:",len(nopair),"| primitive and no pair:",len([a for a in prim if a in nopair]),collections.Counter(len(a) for a in prim if a in nopair))
six=sorted(tuple(sorted(a)) for h,a in out if len(a)==6); mult=sorted({tuple(sorted(t*x%m for x in a55)) for t in U})
print(" six-tuples outside:",len(six),"= unit multiples of a55:",six==mult,"(number of multiples: %d)"%len(mult))
# variants a reader might mean: repeated orbits / repeated fixed points allowed
a55=(1,31,71,81,91,55); v55=gvec(a55,m)
import numpy as _np
c0=sum(1 for h,a in out if L.contains([x-y for x,y in zip(gvec(a,m),v55)]))
print("CONGRUENT to a55 mod Lambda:",c0,"of",len(out))
