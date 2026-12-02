# Thirteenth session: every exceptional Fermat class already proved algebraic by the project's extra tools (cubic models,
# uniruled quotients, glued curve characters) gives, by section 0000000.6, an algebraic Weil class for a CM field on an
# abelian variety; the symmetric configuration compresses it to the fixed field of the cyclic stabiliser of the exponents.
# This lists them: degree, tuple, d, stabiliser, field degree, carrier dimension.
import sys
from math import gcd
from dissolve import extras
def order(x,m):
    k=1;y=x
    while y!=1: y=y*x%m;k+=1
    return k
rows=[]
for m in range(12,int(sys.argv[1])+1):
    try: ex=extras(m)
    except Exception as e: continue
    if not ex: continue
    U=[t for t in range(1,m) if gcd(t,m)==1]
    best=None
    for a in ex:
        if sum(a)%m or any(x%m==0 for x in a): continue
        from functools import reduce
        if reduce(gcd,list(a)+[m])!=1 or len(set(a))!=len(a): continue      # primitive tuples with distinct entries only
        H=[u for u in U if sorted((u*x)%m for x in a)==sorted(x%m for x in a)]
        cyc=max(order(h,m) for h in H)==len(H)
        if cyc and len(H)>1:
            g_=[h for h in H if order(h,m)==len(H)][0]
            orb_ok=all(len({(x*pow(g_,k,m))%m for k in range(len(H))}) in (1,len(H)) for x in a)
            if not orb_ok: cyc=False
        if not cyc: H=[1]                       # only cyclic stabilisers are realised by a symmetric configuration here
        d=len(a)-2; deg=len(U)//len(H)
        key=(d*deg//2,deg)
        if best is None or key<best[0]: best=(key,a,d,len(H),deg)
    if best: rows.append((m,len(ex))+best[1:])
print("degree | extra classes | example tuple with the largest cyclic symmetry | d | |H| | field degree | carrier dimension")
for m,n,a,d,h,deg in rows:
    if h>1: print(m,"|",n,"|",a,"|",d,"|",h,"|",deg,"|",d*deg//2)
