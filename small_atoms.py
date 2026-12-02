# All threefold characters (5-tuples) of degree m whose Hodge type is a quadratic character (elliptic type),
# with the smallest weight of a multiple with non-zero entries (1 = holomorphic 3-form) and the Fano LP value.
import sys
from math import gcd
import fano_lp_n as FL
m=int(sys.argv[1]); U=[t for t in range(1,m) if gcd(t,m)==1]; idx={t:i for i,t in enumerate(U)}
found={}
for a in range(1,m):
  for b in range(a,m):
    for c in range(b,m):
      for d in range(c,m):
        e=(-a-b-c-d)%m
        if e<d or e==0: continue
        f=[]
        for t in U:
            w=(t*a%m+t*b%m+t*c%m+t*d%m+t*e%m)//m
            if w!=2 and w!=3: f=None; break
            f.append(w-2)
        if not f: continue
        f=tuple(f)
        if len({tuple(f[idx[s*t%m]] for t in U) for s in U})<=8 and len({tuple(f[idx[s*t%m]] for t in U) for s in U})>2:
            tup=(a,b,c,d,e); key=min(tuple(sorted(t*x%m for x in tup)) for t in U)
            found.setdefault(key,sorted(t for t in U if f[idx[t]]==f[0])[:6])
for key,ker in sorted(found.items()):
    ws=[sum(t*x%m for x in key)//m for t in range(1,m) if all(t*x%m for x in key)]
    g=gcd(m,*key) if False else __import__('functools').reduce(gcd,key+(m,))
    print(m,key,"gcd",g,"| type kernel starts",ker,"| min weight",min(ws),"| LP",FL.solve(key,m,8)[0] if min(ws)>1 else "-")
print(m,"orbits with abelian variety of dimension 2..4:",len(found))
