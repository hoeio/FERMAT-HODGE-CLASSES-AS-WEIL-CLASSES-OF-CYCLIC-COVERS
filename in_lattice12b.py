import sys, numpy as np, time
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
m=int(sys.argv[1]); a=tuple(int(x) for x in sys.argv[2].split(','))
t0=time.time(); K,L,V=setup(m,extras(m))
B=np.array([L.piv[c] for c in sorted(L.piv)],dtype=float); Pinv=np.linalg.pinv(B)
v=vec(a,m); c=v@Pinv; res=np.abs(c@B-v).max(); frac=np.abs(c-np.round(c)).max()
print("degree",m,a,"| in the rational span:",bool(res<1e-6),"| in the lattice:",bool(res<1e-6 and frac<1e-6),"| largest fractional part %.3f"%frac,"| %.0f s"%(time.time()-t0))
