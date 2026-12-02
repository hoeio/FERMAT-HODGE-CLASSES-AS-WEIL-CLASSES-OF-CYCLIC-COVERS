# Tool 7b: Hodge classes on abelian varieties of dimension <= DIM, built from level-one atoms that are
# known to come from H^1 (curve characters, and threefold characters with uniruled quotient).
# Four distinct eigen-lines in atoms' abelian varieties of total dimension <= DIM whose types add up to a
# constant give a Hodge class in H^4 of an abelian variety of dimension <= DIM; algebraic for DIM <= 4 (Markman).
import sys, itertools
from math import gcd
from collections import Counter
from exceptional import setup
from dissolve import extras
import fano_lp_n as FL
from sixfold_ref import REF
m=int(sys.argv[1]); DIM=int(sys.argv[2]) if len(sys.argv)>2 else 4
U=[t for t in range(1,m) if gcd(t,m)==1]; idx={t:i for i,t in enumerate(U)}
ref=REF.get(m)
if ref is None:
    for m0 in REF:
        if m%m0==0: ref=tuple((m//m0)*x for x in REF[m0]); break
def orbsize(f): return len({tuple(f[idx[s*t%m]] for t in U) for s in U})
def wmin(c):
    ws=[sum(t*x%m for x in c)//m for t in range(1,m) if all(t*x%m for x in c)]
    return min(ws) if ws else 2
types={}
for x in range(1,m):
    for y in range(x,m):
        z=(-x-y)%m
        if z<y or z==0: continue
        f=tuple((t*x%m+t*y%m+t*z%m)//m-1 for t in U)
        if f not in types: types[f]=(x,y,z)
ncurve=len(types); cache={}
for a in range(1,m):
  for b in range(a,m):
    for c in range(b,m):
      s3=a+b+c
      for d in range(c,m):
        e=(-s3-d)%m
        if e<d or e==0: continue
        f=[]
        for t in U:
            w=(t*a%m+t*b%m+t*c%m+t*d%m+t*e%m)//m
            if w!=2 and w!=3: f=None; break
            f.append(w-2)
        if not f: continue
        f=tuple(f)
        if f in types: continue
        tup=(a,b,c,d,e); key=min(tuple(sorted(t*x%m for x in tup)) for t in U)
        if key not in cache: cache[key]=(wmin(key)>1 and FL.solve(key,m,8)[0]>1) if orbsize(f)<=2*DIM else None
        if cache[key]: types[f]=tup
small=[f for f in types if orbsize(f)<=2*DIM]
orb={}
for f in small:
    O=frozenset(tuple(f[idx[s*t%m]] for t in U) for s in U); orb[f]=(min(O),len(O)//2)
print(m,"lines in abelian varieties of dim <=",DIM,":",len(small),Counter((orb[f][1],len(types[f])) for f in small),flush=True)
K,L,V=setup(m,extras(m)); n=0; out=[]
for q in itertools.combinations(small,4):
    dims={orb[f][0]:orb[f][1] for f in q}
    if sum(dims.values())>DIM: continue
    if any(a+b+c+d!=2 for a,b,c,d in zip(*q)): continue
    n+=1
    v=[sum(c) for c in zip(*[V(types[f]) for f in q])]
    if not L.contains(v): out.append([types[f] for f in q]); L.add(v)
print(m,"Hodge 4-configurations:",n,"| outside the lattice:",len(out))
for o in out[:6]: print("   OUTSIDE",o)
print(m,"reference exceptional class in lattice after:",L.contains(V(ref)) if ref else None,flush=True)
