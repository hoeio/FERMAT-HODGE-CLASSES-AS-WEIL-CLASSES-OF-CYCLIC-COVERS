# E68 analogue of sym_check.py: eight points at the eighth roots of unity with exponents 53^j mod 204, over F_409.
import numpy as np
m=204; p=409
def prim(p):
    fs=[q for q in range(2,p) if (p-1)%q==0 and all(q%r for r in range(2,int(q**.5)+1))]
    return next(g for g in range(2,p) if all(pow(g,(p-1)//q,p)!=1 for q in fs))
g=prim(p); ind=np.zeros(p,dtype=np.int64); x=1
for k in range(p-1): ind[x]=k; x=x*g%p
z8=pow(g,(p-1)//8,p); ex=[pow(53,j,m) for j in range(8)]; print("exponents",ex,"sum mod 204:",sum(ex)%m)
def S1(pts,t):
    ts=np.arange(p); e=np.zeros(p,dtype=np.int64); ok=np.ones(p,dtype=bool)
    for pj,bj in zip(pts,ex):
        v=(ts-pj)%p; ok&=(v!=0); e=(e+ind[v]*((t*bj)%m)*((p-1)//m))%(p-1)
    return np.exp(2j*np.pi*e[ok]/(p-1)).sum()+1
sym=[pow(z8,j,p) for j in range(8)]; rng=np.random.default_rng(1); rnd=list(rng.choice(p,8,replace=False))
for name,pts in (("symmetric",sym),("random",rnd)):
    for t in (1,5):
        print(name,"t =",t,"traces for chi^(t*53^k), k=0..7:",[complex(np.round(S1(pts,(t*pow(53,k,m))%m),3)) for k in range(8)])
