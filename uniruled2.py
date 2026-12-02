# Stronger form of the uniruled-quotient criterion.
# Any hypersurface of degree <= k in P^k is uniruled (lines/conics on the general one + specialisation).
# So: k independent exponent vectors c_j >= 0 with a.c_j = 0 mod m and entrywise sum <= k suffice,
# provided the scaling orbits are not inside the slices ((1,..,1) not in the span).
# If (1,..,1) is in the span we only accept the honestly homogeneous case: all entries of the sum
# equal to d <= k-1 (degree d hypersurface in P^{k-1}).
import sys, itertools
import numpy as np
from uniruled_search import rank
GRID={b:np.array(list(itertools.product(range(b+1),repeat=6))) for b in (2,3,4,5)}
def witness(a,m,budget=400000):
    a=np.array(a)
    for k in (2,3,4,5,6):
        b=min(k,5); G=GRID[b]
        V=[tuple(v) for v in G[(G@a)%m==0] if v.any()]
        V.sort(key=sum); nodes=[0]
        def dfs(start,chosen,tot):
            if len(chosen)==k:
                if rank(chosen+[(1,)*6])==k:
                    return list(chosen) if len(set(tot))==1 and tot[0]<=k-1 else None
                return list(chosen)
            for i in range(start,len(V)):
                nodes[0]+=1
                if nodes[0]>budget: return None
                t=[x+y for x,y in zip(tot,V[i])]
                if max(t)>b: continue
                if rank(chosen+[V[i]])<len(chosen)+1: continue
                r=dfs(i+1,chosen+[V[i]],t)
                if r: return r
            return None
        r=dfs(0,[],[0]*6)
        if r: return k,r
    return None
if __name__=="__main__":
    m=int(sys.argv[1]); a=tuple(map(int,sys.argv[2:8])); print(m,a,witness(a,m))
