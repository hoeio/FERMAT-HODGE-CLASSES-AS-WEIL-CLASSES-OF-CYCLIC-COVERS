# The symmetric configuration: five points at the fifth roots of unity with exponents (1,31,81,91,71) mod 110 and the
# point 0 with exponent 55.  If t -> omega t lifts to the curve and acts on Z/110 by 31, the character sums for chi^t
# and chi^{31 t} agree; at a random configuration they do not.
import numpy as np
m=110; p=331
def prim(p):
    for g in range(2,p):
        x=1; ok=True
        for k in range(1,p-1):
            x=x*g%p
            if x==1: ok=False; break
        if ok: return g
g=prim(p); ind=np.zeros(p,dtype=np.int64); x=1
for k in range(p-1): ind[x]=k; x=x*g%p
om=pow(g,(p-1)//5,p)
def S1(pts,ex,t):
    ts=np.arange(p); e=np.zeros(p,dtype=np.int64); ok=np.ones(p,dtype=bool)
    for pj,bj in zip(pts,ex):
        v=(ts-pj)%p; ok&=(v!=0); e=(e+ind[v]*((t*bj)%m))%m
    return np.exp(2j*np.pi*e[ok]/m).sum()+1
ex=[1,31,81,91,71,55]
sym=[pow(om,j,p) for j in range(5)]+[0]
rng=np.random.default_rng(5); rnd=list(rng.choice(p,6,replace=False))
for name,pts in (("symmetric",sym),("random",rnd)):
    print(name,"configuration",[int(v) for v in pts])
    for t in (1,3,7):
        vals=[S1(pts,ex,(t*pow(31,k,m))%m) for k in range(5)]
        print("   t = %d: traces for chi^(t*31^k), k=0..4:"%t,[complex(np.round(v,4)) for v in vals])
