# Toric fibrations of the threefold of character b (degree m) by surfaces, with base monomial x^s.
# Lattice points of the simplex: r/m with r = k*b + m*n, sum r = m.  Fibre polytope = projection along s.
# Count interior lattice points of the projection (= p_g of the fibre): classes of r mod s with r + lam*s > 0 for some real lam.
import sys, itertools, numpy as np
from math import gcd
def interior_classes(m,b,s,nrange=range(-4,6)):
    b=np.array(b); s=np.array(s)
    N=np.array(list(itertools.product(nrange,repeat=5)),dtype=np.int64)
    out=set()
    piv=int(np.argmax(np.abs(s)))
    for k in range(m):
        base=(k*b)%m
        R=base[None,:]+m*N
        R=R[R.sum(axis=1)==m]
        if not len(R): continue
        lo=np.full(len(R),-np.inf); hi=np.full(len(R),np.inf); ok=np.ones(len(R),bool)
        for i in range(5):
            if s[i]>0: lo=np.maximum(lo,-R[:,i]/s[i])
            elif s[i]<0: hi=np.minimum(hi,R[:,i]/(-s[i]))
            else: ok&=(R[:,i]>0)
        ok&=(lo<hi-1e-12)
        for r in R[ok]:
            j=r[piv]//s[piv]; rr=r-j*s
            out.add(tuple(int(v) for v in rr))
    return out
if __name__=="__main__":
    m=68; b=(1,9,13,49,64)
    r16=np.array([16*x%m for x in b]); r32=np.array([32*x%m for x in b]); s=r32-r16
    print("3-form points:",r16,r32,"base direction s =",s)
    C=interior_classes(m,b,s)
    print("interior lattice points of the fibre polytope (p_g of the fibre):",len(C)); 
    for c in sorted(C)[:10]: print("   ",c)
