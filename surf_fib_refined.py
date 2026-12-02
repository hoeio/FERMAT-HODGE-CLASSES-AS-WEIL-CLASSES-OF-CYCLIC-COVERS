# Refined fibrewise criterion.  Base character k: the group acting on fibres is mu_d, d = gcd(k, m).
# The open piece restricts to the primitive characters of mu_d.  If no holomorphic 2-form of the fibre has a
# primitive character of mu_d, the piece is carried by curves on the fibres (Lefschetz (1,1) in families).
import itertools, sys
from math import gcd
from k3fib import interior_classes
m=int(sys.argv[1]); b=tuple(map(int,sys.argv[2:7])); forms=[int(x) for x in sys.argv[7].split(',')]
res=[]; seen=set()
for k in range(m):
    d=gcd(k,m)
    if d==1: continue
    pass
    base=[(k*x)%m for x in b]
    for n in itertools.product((-2,-1,0,1),repeat=5):
        s=tuple(base[i]+m*n[i] for i in range(5))
        if sum(s)!=0 or not any(s) or max(abs(v) for v in s)>m: continue
        key=min(s,tuple(-v for v in s))
        if key in seen: continue
        seen.add(key)
        C=interior_classes(m,b,s,nrange=range(-3,5))
        prim=0
        for r in C:
            kk=[q for q in range(m) if all((q*x-ri)%m==0 for x,ri in zip(b,r))]
            if kk and gcd(kk[0],d)==1: prim+=1
        res.append((prim,len(C),d,s,k))
res.sort()
from collections import Counter
print("degree",m,"| fibrations:",len(res),"| (group order d, 2-forms with primitive character): count",sorted({d:min(r[0] for r in res if r[2]==d) for d in {r[2] for r in res}}.items()),"(= minimum number of primitive 2-forms for each d)")
for r in res[:5]: print("   primitive 2-forms:",r[0],"| p_g:",r[1],"| d =",r[2],"| base",r[3])
