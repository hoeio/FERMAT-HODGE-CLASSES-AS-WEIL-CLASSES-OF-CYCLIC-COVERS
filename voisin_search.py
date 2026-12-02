# Voisin-type search (see REPORT 0000.4b), restricted version: N = 2*m0, a = a settled Hodge 6-tuple of degree N
# in any order, b' = a conjugate of the pull-back of the open threefold character, v = (b',0) - a mod N with
# total degree N.  Purity: every character t*a + k*v with non-zero entries has weight 3.
import sys, itertools, numpy as np
from math import gcd
from dissolve import extras
m0=int(sys.argv[1]); b=tuple(map(int,sys.argv[2:7])); N=2*m0; limit=int(sys.argv[7]) if len(sys.argv)>7 else 10**9
U=[t for t in range(1,N) if gcd(t,N)==1]; U0=[t for t in range(1,m0) if gcd(t,m0)==1]
Bp=np.array(sorted({tuple(2*t*x%N for x in b) for t in U0}),dtype=np.int64)          # conjugates of the pull-back, fixed order
Bp=np.concatenate([Bp,np.zeros((len(Bp),1),dtype=np.int64)],axis=1)                    # (nb,6)
perms=np.array(list(itertools.permutations(range(6))),dtype=np.int64)
A_list=sorted(set(extras(N)))[:limit]
# add fully decomposable classes (three zero-sum pairs), a sample
import random; random.seed(1)
for _ in range(4000):
    x,y,z=random.sample(range(1,N),3); A_list.append((x,N-x,y,N-y,z,N-z))
ks=np.arange(2,N,dtype=np.int64)
stage=[0,0,0]; hits=[]
for a in A_list:
    A=np.array(a,dtype=np.int64)[perms]                       # (720,6)
    V=(Bp[None,:,:]-A[:,None,:])%N                            # (720,nb,6)
    ok=(V.sum(axis=2)==N)&(V[:,:,5]>=1)&((V>0).sum(axis=2)>=4)
    idx=np.argwhere(ok); stage[0]+=len(idx)
    for pi,bi in idx:
        aa=A[pi]; v=V[pi,bi]
        C=(aa[None,:]+ks[:,None]*v[None,:])%N                 # t = 1
        nz=(C>0).all(axis=1)
        if not ((C.sum(axis=1)==3*N)|~nz).all(): continue
        stage[1]+=1; good=True
        for t in U[1:]:
            C=(t*aa[None,:]+np.arange(0,N)[:,None]*v[None,:])%N
            nz=(C>0).all(axis=1)
            if not ((C.sum(axis=1)==3*N)|~nz).all(): good=False; break
        if good: stage[2]+=1; hits.append((tuple(aa),tuple(v)))
print("degree",N,"| algebraic 6-tuples tried:",len(A_list),"| (a,v) pairs with deg v = N and >= 4 variables:",stage[0],
      "| pure for t=1:",stage[1],"| pure for all t:",stage[2])
for h in hits[:10]: print("   a =",h[0]," v =",h[1])
