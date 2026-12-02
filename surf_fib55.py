# Toric surface fibrations of the degree-68 threefold on which the involution acts fibrewise (base character even),
# with the geometric genus of the fibre and the action of the involution on its 2-forms.
import itertools, numpy as np
from math import gcd
from k3fib import interior_classes
m=55; b=(1,16,26,31,36); res=[]; seen=set()
for k in range(0,m,11):
    base=[(k*x)%m for x in b]
    for n in itertools.product((-2,-1,0,1),repeat=5):
        s=tuple(base[i]+m*n[i] for i in range(5))
        if sum(s)!=0 or not any(s) or max(abs(v) for v in s)>m: continue
        key=min(s,tuple(-v for v in s))
        if key in seen: continue
        seen.add(key)
        C=interior_classes(m,b,s,nrange=range(-3,5))
        # character index k' of each interior class: r = k'*b mod 68
        ks=[]
        for r in C:
            kk=[q for q in range(m) if all((q*x-ri)%m==0 for x,ri in zip(b,r))]
            ks.append(kk[0] if kk else None)
        odd=sum(1 for q in ks if q is not None and q%11!=0)
        res.append((len(C),odd,s,k))
res.sort()
print("fibrations tried:",len(res))
from collections import Counter
print("(p_g of fibre, number of 2-forms on which the order-11 automorphism is non-trivial): count",sorted(Counter((r[0],r[1]) for r in res).items())[:12])
for r in res[:6]: print("   p_g =",r[0],"| non-invariant 2-forms:",r[1],"| base direction",r[2],"character",r[3])
