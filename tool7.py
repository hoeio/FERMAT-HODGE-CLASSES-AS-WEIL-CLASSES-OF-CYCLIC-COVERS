# Tool 7: unglued pairs of level-one atoms.
# Atoms: curve characters (3-tuples) and threefold characters (5-tuples, weights in {2,3}) whose minimal quotient
# is uniruled (Farkas certificate sum(q) > 1 for the Fine interior being empty).  H^1 of a curve, and H^3 of a
# uniruled threefold, come from H^1 of curves/surfaces by algebraic correspondences.  If two atoms have the same
# Hodge type, V(a) (x) V(-a') is a Hodge class that comes from a (1,1)-class on a product of two surfaces:
# algebraic.  Lattice generator: [a] - [a'].   (The sixfold tool only used pairs glued along one entry.)
import sys, itertools
from math import gcd
from exceptional import setup
from dissolve import extras
import fano_lp_n as FL
from sixfold_ref import REF
m=int(sys.argv[1]); bound=int(sys.argv[2]) if len(sys.argv)>2 else 8
U=[t for t in range(1,m) if gcd(t,m)==1]; idx={t:i for i,t in enumerate(U)}
K,L,V=setup(m,extras(m))
ref=REF.get(m)
if ref is None:
    for m0 in REF:
        if m%m0==0: ref=tuple((m//m0)*x for x in REF[m0]); break
print(m,"reference exceptional class in lattice before:",L.contains(V(ref)) if ref else None,flush=True)
curves={}
for x in range(1,m):
    for y in range(x,m):
        z=(-x-y)%m
        if z<y or z==0: continue
        curves.setdefault(tuple((t*x%m+t*y%m+t*z%m)//m-1 for t in U),[]).append((x,y,z))
three={}
for a in range(1,m):
  for b in range(a,m):
    for c in range(b,m):
      s3=a+b+c
      for d in range(c,m):
        e=(-s3-d)%m
        if e<d or e==0: continue
        tup=(a,b,c,d,e); f=[]
        for t in U:
            w=(t*a%m+t*b%m+t*c%m+t*d%m+t*e%m)//m
            if w!=2 and w!=3: f=None; break
            f.append(w-2)
        if f: three.setdefault(tuple(f),[]).append(tup)
print(m,"curve types:",len(curves),"| level-one threefold types:",len(three),"tuples:",sum(map(len,three.values())),flush=True)
def allmult_min(c):                      # smallest weight over all multiples (zero entries allowed): duality bound for sum(q)
    ws=[sum(t*x%m for x in c)//m for t in range(1,m) if all(t*x%m for x in c)]
    return min(ws) if ws else 2
cache={}
def uniruled(c):
    key=min(tuple(sorted(t*x%m for x in c)) for t in U)
    if key not in cache:
        if allmult_min(key)<=1: cache[key]=False
        else:
            s,cols=FL.solve(key,m,bound); cache[key]=(s>1)
    return cache[key]
added=0; nuni=0; used=[]
for f,tl in three.items():
    good=[c for c in tl if uniruled(c)]
    nuni+=len(good)
    atoms=[('C',c) for c in curves.get(f,[])[:1]]+[('T',c) for c in good]
    if len(atoms)<2: continue
    base=V(atoms[0][1])
    for kind,c in atoms[1:]:
        v=[x-y for x,y in zip(V(c),base)]
        if not L.contains(v):
            L.add(v); added+=1; used.append((atoms[0],(kind,c)))
print(m,"uniruled level-one threefold characters:",nuni,"| new lattice generators (not already in L):",added,flush=True)
for u in used[:8]: print("   new:",u)
print(m,"reference exceptional class in lattice after:",L.contains(V(ref)) if ref else None,flush=True)
