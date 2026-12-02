# sizes of simple factors of Fermat-curve Jacobians: for each curve character, the number of translates of its CM type
import sys
from math import gcd
from collections import Counter
m=int(sys.argv[1]); U=[t for t in range(1,m) if gcd(t,m)==1]; idx={t:i for i,t in enumerate(U)}
types={}
for x in range(1,m):
    for y in range(x,m):
        z=(-x-y)%m
        if z<y or z==0: continue
        types.setdefault(tuple((t*x%m+t*y%m+t*z%m)//m for t in U),[]).append((x,y,z))
c=Counter(); ex={}
for f,l in types.items():
    n=len({tuple(f[idx[s*t%m]] for t in U) for s in U}); c[n//2]+=1; ex.setdefault(n//2,[]).append(l[0])
for d in sorted(c): print(m,"dim",d,"types",c[d],ex[d][:6])
