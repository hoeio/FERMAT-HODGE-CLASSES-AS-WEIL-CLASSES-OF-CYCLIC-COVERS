# Degree 220: for the sixfold representatives still outside the lattice, classify every 4|4 splitting.
import itertools
from math import gcd
from collections import Counter
from exceptional import setup
from dissolve import extras
import fano_lp_n as F
m=220
K,L,V=setup(m,extras(m))
for t in range(1,m):
    if gcd(t,m)==1: L.add(V([t*x%m for x in (5,25,45,120,130,165,185,205)]))
tups=[tuple(map(int,l.split())) for l in open('h8_220/all.txt') if l.strip()]
seen=set(); reps=[]
for a in tups:
    key=min(tuple(sorted(t*x%m for x in a)) for t in range(1,m) if gcd(t,m)==1)
    if key not in seen: seen.add(key); reps.append(key)
out=[a for a in reps if not L.contains(V(a))]
vr=V([4*x for x in (2,6,7,17,21,32,41,46,51,52)])
coset=[a for a in out if L.contains([x-y for x,y in zip(V(a),vr)])]
print("outside:",len(out),"in E55 coset:",len(coset),flush=True)
def forms(c): return [t for t in range(1,m) if all(t*x%m for x in c) and sum(t*x%m for x in c)==m]
st=Counter(); best=(0,None); cand=[]
for a in coset:
    for S in itertools.combinations(range(8),4):
        if 0 not in S: continue
        b=[a[i] for i in S]; c=[a[i] for i in range(8) if i not in S]; beta=(-sum(b))%m
        if beta==0: st['beta=0']+=1; continue
        b=tuple(b+[beta]); c=tuple(c+[(m-beta)%m])
        fb,fc=forms(b),forms(c)
        if fb or fc:
            ev=all(t%2==0 for t in fb+fc)
            rep=lambda p: len(set(p))<5
            if ev and all((not f) or rep(p) for f,p in ((fb,b),(fc,c))): st['3-form, all at even multiples, piece has repeated entry']+=1; cand.append((a,b,c,fb,fc))
            elif ev: st['3-form only at even multiples']+=1
            else: st['3-form at an odd multiple']+=1
            continue
        sb,_=F.solve(b,m,8); sc,_=F.solve(c,m,8); st['no 3-form, index<=1']+=1
        if min(sb,sc)>best[0]: best=(min(sb,sc),a,b,c,str(sb),str(sc))
print(dict(st)); print("best no-3-form split:",best); print("involution candidates:",cand[:3])
