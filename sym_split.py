# At the symmetric configuration: Frobenius eigenvalues on the rank-4 chi-part of H^1.  If the part split into two pieces of
# signature (1,1) whose determinants are divisor classes, two pairs of eigenvalues would multiply to p times a root of unity.
import numpy as np, sys, itertools
m=110
def run(p,pts_fn,label):
    def prim(p):
        for g in range(2,p):
            if all(pow(g,(p-1)//q,p)!=1 for q in set(f for f in range(2,p) if (p-1)%f==0 and all(f%r for r in range(2,int(f**.5)+1)))): return g
    g=prim(p); ind=np.zeros(p,dtype=np.int64); x=1
    for k in range(p-1): ind[x]=k; x=x*g%p
    om=pow(g,(p-1)//5,p); d=next(d for d in range(2,p) if pow(d,(p-1)//2,p)==p-1)
    pts=pts_fn(p,om); ex=[1,31,81,91,71,55]
    for t in (1,3):
        ts=np.arange(p); e=np.zeros(p,dtype=np.int64); ok=np.ones(p,dtype=bool)
        for pj,bj in zip(pts,ex):
            v=(ts-pj)%p; ok&=(v!=0); e=(e+ind[v]*((t*bj)%m)*((p-1)//m))%(p-1)
        S1=np.exp(2j*np.pi*e[ok]/(p-1)).sum()+1
        X,Y=np.meshgrid(np.arange(p),np.arange(p),indexing='ij'); e2=np.zeros((p,p),dtype=np.int64); ok2=np.ones((p,p),dtype=bool)
        for pj,bj in zip(pts,ex):
            v=((X-pj)**2-d*Y**2)%p; ok2&=(v!=0); e2=(e2+ind[v]*((t*bj)%m)*((p-1)//m))%(p-1)
        S2=np.exp(2j*np.pi*e2[ok2]/(p-1)).sum()+1
        e1=-S1; e2s=(e1*e1+S2)/2; e4=p*p*e2s/np.conj(e2s); e3=e4*np.conj(e1)/p
        al=np.roots([1,-e1,e2s,-e3,e4])
        pr=[]
        for i,j in itertools.combinations(range(4),2):
            w=al[i]*al[j]/p; pr.append(((np.angle(w)*220/(2*np.pi))%220, abs(w)))
        print(label,"p =",p,"t =",t,"| |eigenvalues|/sqrt p:",np.round(np.abs(al)/p**.5,5),"| 220*arg(a_i a_j / p)/(2 pi) for the six pairs:",np.round([x[0] for x in pr],3))
sym=lambda p,om:[pow(om,j,p) for j in range(5)]+[0]
for p in (331,661,991):
    run(p,sym,"symmetric")
rng=np.random.default_rng(3)
run(331,lambda p,om:list(rng.choice(p,6,replace=False)),"random   ")
