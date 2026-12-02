# Twelfth session: is the E55 character (1,31,71,81,91,55) mod 110 outside the lattice of known algebraic classes?  And the controls.
import sys, numpy as np
from exceptional import setup
from dissolve import extras
def vec(a,m):
    h=m//2; v=np.zeros(h)
    for x in a:
        x%=m
        if x<=h: v[x-1]+=1
        else: v[m-x-1]-=1
    if m%2==0: v[h-1]%=2
    return v
for m,tuples in ((110,[(1,31,71,81,91,55),(2,62,32,52,72,110-0)]),(33,[(1,31,4,25,16,22)]),(39,[(1,7,16,22,34,37)])):
    K,L,V=setup(m,extras(m))
    B=np.array([L.piv[c] for c in sorted(L.piv)],dtype=float); Pinv=np.linalg.pinv(B)
    for a in tuples:
        if any(x%m==0 for x in a): continue
        v=vec(a,m); c=v@Pinv; res=np.abs(c@B-v).max(); frac=np.abs(c-np.round(c)).max()
        print("degree",m,a,"| in the rational span: %s (residual %.1e) | in the lattice: %s (largest fractional part %.3f)"%(res<1e-6,res,res<1e-6 and frac<1e-6,frac),flush=True)
