# E69 = 12-tuple.  Splittings into a zero-sum 7-subset and a zero-sum 5-subset, both level one.
# 5-part: threefold character, uniruled?  7-part: fivefold character; does it have a cubic model (then CH_0 = CH_1 trivial
# by Esnault-Levine-Viehweg and its H^5 piece comes from H^1 of curves)?
import itertools, sys
from math import gcd
import fano_lp_n as FL
m=69; al=(1,4,13,16,25,31,49,52,55,58,64,46); U=[t for t in range(1,m) if gcd(t,m)==1]
def wts(c): return sorted({sum(t*x%m for x in c)//m for t in U})
def cubic_cert(a):
    n=len(a)
    cols=[c for c in itertools.product(range(4),repeat=n) if 0<sum(c) and sum(x*y for x,y in zip(c,a))%m==0]
    return cols
n=0
for S in itertools.combinations(range(12),5):
    five=tuple(al[i] for i in S); seven=tuple(al[i] for i in range(12) if i not in S)
    if sum(five)%m: continue
    n+=1
    w5=wts(five); w7=wts(seven)
    lp=FL.solve(five,m,6)[0] if w5 in ([2,3],[2],[3]) else None
    cols=cubic_cert(seven)
    print(five,"weights",w5,"LP",lp,"|",seven,"weights",w7,"| columns with entries<=3 orthogonal to it:",len(cols),"of degree 3:",sum(1 for c in cols if sum(c)==3))
print("zero-sum 5|7 splittings:",n)
