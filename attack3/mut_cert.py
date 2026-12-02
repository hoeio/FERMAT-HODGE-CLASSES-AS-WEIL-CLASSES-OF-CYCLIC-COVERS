# Explicit certificates for Theorem (examples): write the class [a] in G_m = Z[Z/m \ 0]/([x]+[-x]) as a signed sum of
# Hodge four-tuples (classes of type (1,1) on Fermat surfaces of degree m).  Then a is algebraic by the Lefschetz theorem,
# the inductive structure and the cancellation lemma.  Search: depth-first, each step uses a four-tuple that cancels at
# least two terms of the current multiset.
import sys, itertools
from math import gcd
from collections import Counter
def norm(c,m):                 # reduce a signed multiset modulo [x]+[-x] = 0 and 2[m/2] = 0
    out=Counter()
    for x,k in c.items():
        x%=m
        if x==0: continue
        if 2*x==m: out[x]=(out[x]+k)%2; continue
        if x>m-x: out[m-x]-=k
        else: out[x]+=k
    return Counter({x:k for x,k in out.items() if k})
def size(c): return sum(abs(k) for k in c.values())
def hodge4(m):
    U=[t for t in range(1,m) if gcd(t,m)==1]; res=[]
    for x in range(1,m):
        for y in range(x,m):
            for z in range(y,m):
                w=(-x-y-z)%m
                if w<z or w==0: continue
                b=(x,y,z,w)
                if all(sum((t*v)%m for v in b)==2*m for t in U): res.append(b)
    return res
def search(m,a,maxdepth=4):
    H4=hodge4(m); vecs=[(b,norm(Counter(b),m)) for b in H4]
    vecs=[(b,v) for b,v in vecs if size(v)==4]                      # drop four-tuples that are themselves pairs
    target=norm(Counter(a),m)
    best=[None]
    def dfs(cur,used,depth):
        if size(cur)==0: best[0]=list(used); return True
        if depth==0: return False
        cands=[]
        for b,v in vecs:
            for sgn in (1,-1):
                nxt=norm(Counter({x:cur.get(x,0)-sgn*v.get(x,0) for x in set(cur)|set(v)}),m)
                if size(nxt)<=size(cur)-0 and size(nxt)<size(cur)+4-3: cands.append((size(nxt),sgn,b,nxt))
        cands.sort(key=lambda t:t[0])
        for sz,sgn,b,nxt in cands[:40]:
            if dfs(nxt,used+[(sgn,b)],depth-1): return True
        return False
    for dmax in range(1,maxdepth+1):
        if dfs(target,[],dmax): return best[0]
    return None
for m,a in ((66,(1,25,31,37,49,56)),(84,(1,25,37,43,67,79)),(78,(1,29,35,53,55,61)),(39,(1,14,16,22,29,35)),(126,(1,65,67,71,79,95))):
    cert=search(m,a)
    if cert is None: print("degree",m,a,": no certificate of depth <= 4 found"); continue
    chk=Counter(a)
    tot=Counter()
    for sgn,b in cert:
        for x in b: tot[x]+=sgn
    ok=(norm(Counter({x:chk.get(x,0)-tot.get(x,0) for x in set(chk)|set(tot)}),m)==Counter())
    print("degree",m,a,"= "+" ".join(("+" if s>0 else "-")+str(b) for s,b in cert),"| identity in G_m verified:",ok,flush=True)
