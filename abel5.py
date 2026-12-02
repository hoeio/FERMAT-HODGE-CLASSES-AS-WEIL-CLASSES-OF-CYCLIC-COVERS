# Abelian-variety tool with threefold atoms.  Atoms: curve characters (3-tuples) and level-one threefold
# characters (5-tuples, weights in {2,3}).  Each has a CM type on the units; translates of a type span a
# simple CM abelian variety of dimension (#translates)/2.  Four distinct lines inside abelian varieties of
# total dimension <= DIM whose types sum to a constant give a Hodge class in H^4 of an abelian variety of
# dimension <= DIM (Hodge conjecture known for DIM <= 4, Markman).  Is its lattice element outside L?
import sys, itertools
from math import gcd
from exceptional import setup
m=int(sys.argv[1]); DIM=int(sys.argv[2]) if len(sys.argv)>2 else 4
U=[t for t in range(1,m) if gcd(t,m)==1]; idx={t:i for i,t in enumerate(U)}
types={}
for x in range(1,m):
    for y in range(x,m):
        z=(-x-y)%m
        if z<y or z==0: continue
        f=tuple((t*x%m+t*y%m+t*z%m)//m-1 for t in U); types.setdefault(f,(x,y,z))
n5=0
for a in range(1,m):
  for b in range(a,m):
    for c in range(b,m):
      for d in range(c,m):
        e=(-a-b-c-d)%m
        if e<d or e==0: continue
        tup=(a,b,c,d,e); ok=True; f=[]
        for t in U:
            w=sum(t*x%m for x in tup)//m
            if w not in (2,3): ok=False; break
            f.append(w-2)
        if ok: n5+=1; types.setdefault(tuple(f),tup)
def orbit(f): return {tuple(f[idx[s*t%m]] for t in U) for s in U}
orb={}
for f in types:
    if f not in orb:
        O=orbit(f)
        for g in O: orb[g]=(min(O),len(O))
small=[f for f in types if orb[f][1]<=2*DIM]
from collections import Counter
print("degree",m,"level-one 5-tuples",n5,"| lines in factors of dim <=",DIM,":",len(small),
      Counter((orb[f][1]//2,len(types[f])) for f in small),flush=True)
openorb=set()
for l in open('orbits3.txt'):
    pass
extra=[]
import re,ast
bad=set()
for l in open('orbits3.txt'):
    if ' OPEN' in l and int(l.split()[0])==m:
        a=ast.literal_eval(re.search(r'\(.*?\)',l).group()); bad|={tuple(sorted(t*x%m for x in a)) for t in U}
for fn in ('nopair.txt','d160/nopair.txt'):
    try:
        for l in open(fn):
            v=tuple(map(int,l.split()))
            if v[0]==m and v[1:7] not in bad: extra.append(v[1:7])
    except IOError: pass
print("settled 6-tuples added:",len(extra),"open orbits excluded:",len(bad),flush=True)
K,L,V=setup(m,extra)
n=0; out=[]
for q in itertools.combinations(small,4):
    dims={orb[f][0]:orb[f][1]//2 for f in q}
    if sum(dims.values())>DIM: continue
    if any(a+b+c+d!=2 for a,b,c,d in zip(*q)): continue
    n+=1
    v=[sum(V(types[f])[i] for f in q) for i in range(m//2)]
    if not L.contains(v): out.append(([types[f] for f in q],sorted(dims.values())))
print("Hodge 4-configurations:",n,"outside lattice:",len(out))
for o in out[:20]: print("  OUTSIDE",o)
