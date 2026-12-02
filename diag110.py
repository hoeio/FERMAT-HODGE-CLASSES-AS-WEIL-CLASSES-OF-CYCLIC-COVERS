# Why does the two-threefold tool fail for the degree-110 sixfold representatives of E55?
import itertools
from math import gcd
from exceptional import setup
from dissolve import extras
import fano_lp_n as F
m=110
K,L,V=setup(m,extras(m))
tups=[tuple(map(int,l.split())) for l in open('h8_110.txt') if l.strip()]
seen=set(); reps=[]
for a in tups:
    key=min(tuple(sorted(t*x%m for x in a)) for t in range(1,m) if gcd(t,m)==1)
    if key not in seen: seen.add(key); reps.append(key)
out=[a for a in reps if not L.contains(V(a))]
def wmin(c):
    ws=[sum(t*x%m for x in c)//m for t in range(1,m) if all(t*x%m for x in c)]
    return min(ws) if ws else 9
stats={"splits":0,"three-form":0,"lp<=1":0}
best=(0,None)
for a in out:
    for S in itertools.combinations(range(8),4):
        if 0 not in S: continue
        b=[a[i] for i in S]; c=[a[i] for i in range(8) if i not in S]; beta=(-sum(b))%m
        if beta==0: continue
        b=tuple(b+[beta]); c=tuple(c+[(m-beta)%m]); stats["splits"]+=1
        if wmin(b)==1 or wmin(c)==1: stats["three-form"]+=1; continue
        sb,_=F.solve(b,m,10); sc,_=F.solve(c,m,10); stats["lp<=1"]+=1
        if min(sb,sc)>best[0]: best=(min(sb,sc),a,b,c,sb,sc)
print("orbits outside lattice:",len(out),stats)
print("best split found:",best)
