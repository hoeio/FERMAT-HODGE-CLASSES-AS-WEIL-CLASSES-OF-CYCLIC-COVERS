# Degree 204: find the sixfold orbit(s) tool 8 leaves unsettled (coset of E68) and classify every 4|4 splitting.
import itertools, io, contextlib
from math import gcd
from collections import Counter
from exceptional import setup
from dissolve import extras
import split44, verify_models
import fano_lp_n as F
m=204
K,L,V=setup(m,extras(m))
tups=[tuple(map(int,l.split())) for l in open('h8_204/all.txt') if l.strip()]
seen=set(); reps=[]
for a in tups:
    key=min(tuple(sorted(t*x%m for x in a)) for t in range(1,m) if gcd(t,m)==1)
    if key not in seen: seen.add(key); reps.append(key)
out=[a for a in reps if not L.contains(V(a))]
for a in out:
    if L.contains(V(a)): continue
    r=split44.search(m,list(a))
    if r and r[0]>1:
        with contextlib.redirect_stdout(io.StringIO()):
            ok=all(verify_models.check(m,c,[v for v,_ in cols],[q for _,q in cols]) for c,cols in ((r[1],r[5]),(r[2],r[6])))
        if ok:
            for t in range(1,m):
                if gcd(t,m)==1: L.add(V([t*x%m for x in a]))
left=[a for a in out if not L.contains(V(a))]
print("left:",left,flush=True)
def forms(c): return [t for t in range(1,m) if all(t*x%m for x in c) and sum(t*x%m for x in c)==m]
for a in left:
    st=Counter(); best=(0,None)
    for S in itertools.combinations(range(8),4):
        if 0 not in S: continue
        b=[a[i] for i in S]; c=[a[i] for i in range(8) if i not in S]; beta=(-sum(b))%m
        if beta==0: st['beta=0']+=1; continue
        b=tuple(b+[beta]); c=tuple(c+[(m-beta)%m])
        fb,fc=forms(b),forms(c)
        if fb or fc:
            st['3-form at an odd multiple' if any(t%2 for t in fb+fc) else '3-form only at even multiples']+=1
            print("  ",b,c,"forms at",fb,fc); continue
        sb,_=F.solve(b,m,8); sc,_=F.solve(c,m,8); st['no 3-form']+=1
        print("  ",b,c,"no 3-form; indices",sb,sc)
        if min(sb,sc)>best[0]: best=(min(sb,sc),b,c,str(sb),str(sc))
    print(a,dict(st),"best:",best,flush=True)
