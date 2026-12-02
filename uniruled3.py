# Weighted version of the uniruled-quotient criterion.
# Slice in k variables with positive weights w_1..w_k: if every monomial has weighted degree <= d
# and the general degree-d hypersurface in P(1,w_1,..,w_k) is a (quasi-smooth) Fano variety, the
# slice is uniruled by specialisation.  Families used (all standard Fano families):
#   double covers   w=(1,..,1,e), d=2e, e<=k-1      triple covers  w=(1,..,1,e), d=3e, 2e<k
#   w=(1,..,1,2,3), d=6
# As before we skip configurations whose span contains (1,..,1).
import sys, itertools
import numpy as np
from uniruled_search import rank
def patterns():
    for k in (3,4,5):
        for e in range(2,k): yield k,[1]*(k-1)+[e],2*e
        for e in range(2,k):
            if 2*e<k: yield k,[1]*(k-1)+[e],3*e
        yield k,[1]*(k-2)+[2,3],6
def witness(a,m,budget=300000):
    a=np.array(a); cache={}
    def vecs(b):
        if b not in cache:
            G=np.array(list(itertools.product(range(b+1),repeat=6)))
            cache[b]=sorted((tuple(v) for v in G[(G@a)%m==0] if v.any()),key=sum)
        return cache[b]
    for k,w,d in patterns():
        nodes=[0]
        def dfs(j,start,chosen,tot):
            if j==k:
                return list(chosen) if rank(chosen)==k and rank(chosen+[(1,)*6])==k+1 else None
            V=vecs(d//w[j]); s0=start if j>0 and w[j]==w[j-1] else 0
            for i in range(s0,len(V)):
                nodes[0]+=1
                if nodes[0]>budget: return None
                t=[x+w[j]*y for x,y in zip(tot,V[i])]
                if max(t)>d or rank(chosen+[V[i]])<len(chosen)+1: continue
                r=dfs(j+1,i+1,chosen+[V[i]],t)
                if r: return r
            return None
        # heavy variables first (strongest pruning)
        w=w[::-1]
        r=dfs(0,0,[],[0]*6)
        if r: return k,w,d,r
    return None
if __name__=="__main__":
    m=int(sys.argv[1]); a=tuple(map(int,sys.argv[2:8])); print(m,a,witness(a,m))
