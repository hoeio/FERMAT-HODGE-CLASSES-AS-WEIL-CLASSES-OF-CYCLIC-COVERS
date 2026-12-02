# Surface-by-surface splittings of the open sixfold classes: 8-tuple = s + s', two 4-tuples each summing to 0.
# V(a) = V(s) (x) V(s').  If both quotient surfaces are K3 surfaces (p_g = 1, Kodaira dimension 0) the class is a
# Hodge morphism between the transcendental lattices of two K3 surfaces: algebraic when it is (a combination of)
# rational Hodge isometries (Mukai, Nikulin, Buskin, Huybrechts).
import sys, itertools
from math import gcd
from collections import Counter
from exceptional import setup
from dissolve import extras
import fano_lp_n as F
m=int(sys.argv[1]); mode=sys.argv[2]
K,L,V=setup(m,extras(m)); U=[t for t in range(1,m) if gcd(t,m)==1]
if mode=='55':
    for t in U: L.add(V([t*x%m for x in (5,25,45,120,130,165,185,205)])) if m==220 else None
    vr=V([(m//55)*x for x in (2,6,7,17,21,32,41,46,51,52)])
else:
    vr=V([(m//68)*x for x in (3,7,8,12,15,23,35,55,59,62,63,66)])
tups=[tuple(map(int,l.split())) for l in open('h8_%d/all.txt'%m) if l.strip()]
seen=set(); reps=[]
for a in tups:
    key=min(tuple(sorted(t*x%m for x in a)) for t in U)
    if key not in seen: seen.add(key); reps.append(key)
coset=[a for a in reps if not L.contains(V(a)) and L.contains([x-y for x,y in zip(V(a),vr)])]
print("degree",m,"open 8-tuple orbits in the coset:",len(coset),flush=True)
def info(s):
    mult=[k for k in range(1,m) if all(k*x%m for x in s)]
    w={k:sum(k*x%m for x in s)//m for k in mult}
    pg=sum(1 for k in mult if w[k]==1)
    wu=Counter(w[t] for t in U)
    lp=F.solve(tuple(s),m,6)[0]
    return pg,dict(sorted(wu.items())),str(lp)
n=0
for a in coset:
    for S in itertools.combinations(range(8),4):
        if 0 not in S: continue
        s=[a[i] for i in S]; s2=[a[i] for i in range(8) if i not in S]
        if sum(s)%m: continue
        n+=1; i1=info(s); i2=info(s2)
        print("  ",tuple(s),"p_g=%d weights on units %s LP=%s"%i1,"|",tuple(s2),"p_g=%d weights on units %s LP=%s"%i2)
print("surface-by-surface splittings:",n)
