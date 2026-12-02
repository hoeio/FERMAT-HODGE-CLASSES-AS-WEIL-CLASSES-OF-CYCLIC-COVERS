# Exact form of the determinant identity (twelfth session).  With lam_j = 1/prod_{k != j}(p_j - p_k):
#   Jacobi sum  prod_j g(chi^{a_j}) / p  =  (-1)^n * chi(prod_j lam_j^{a_j}) * e_n,
# e_n = determinant of Frobenius on the chi-part of H^1 of the (n+2)-point curve (n = 3: five points; n = 4: six points).
# This follows from the explicit map of verify12.py and the bijection between F_p-points of Sym^n P^1 and of P^n.
import numpy as np, sys
def setup(p):
    fs=[q for q in range(2,p) if (p-1)%q==0 and all(q%r for r in range(2,int(q**.5)+1))]
    g=next(g for g in range(2,p) if all(pow(g,(p-1)//q,p)!=1 for q in fs))
    ind=np.zeros(p,dtype=np.int64); x=1
    for k in range(p-1): ind[x]=k; x=x*g%p
    d=next(d for d in range(2,p) if pow(d,(p-1)//2,p)==p-1)
    return ind,d
def check(m,a,p,pts,t):
    ind,d=setup(p); n=len(a)-2; c=(p-1)//m; ex=[(t*x)%m for x in a]
    chi=lambda v,k: np.exp(2j*np.pi*((ind[v]*k*c)%(p-1))/(p-1))
    ts=np.arange(p); e=np.zeros(p,dtype=np.int64); ok=np.ones(p,dtype=bool)
    for pj,bj in zip(pts,ex):
        v=(ts-pj)%p; ok&=(v!=0); e=(e+ind[v]*bj*c)%(p-1)
    S1=np.exp(2j*np.pi*e[ok]/(p-1)).sum()+1
    X,Y=np.meshgrid(np.arange(p),np.arange(p),indexing='ij'); e2=np.zeros((p,p),dtype=np.int64); ok2=np.ones((p,p),dtype=bool)
    for pj,bj in zip(pts,ex):
        v=((X-pj)**2-d*Y**2)%p; ok2&=(v!=0); e2=(e2+ind[v]*bj*c)%(p-1)
    S2=np.exp(2j*np.pi*e2[ok2]/(p-1)).sum()+1
    e1=-S1; e2s=(e1*e1+S2)/2
    en = p*e2s/np.conj(e1) if n==3 else p*p*e2s/np.conj(e2s)
    xs=np.arange(1,p); zp=np.exp(2j*np.pi*xs/p)
    J=np.prod([(chi(xs,k)*zp).sum() for k in ex])/p
    lamexp=0
    for j,pj in enumerate(pts):
        den=1
        for k,pk in enumerate(pts):
            if k!=j: den=den*(pj-pk)%p
        lamexp=(lamexp-ind[den]*ex[j]*c)%(p-1)          # chi(lam_j^{a_j}), lam_j = 1/den
    pred=(-1)**n*np.exp(2j*np.pi*lamexp/(p-1))*en
    return abs(J-pred)/abs(J)
rng=np.random.default_rng(7); worst=0; cnt=0
for m,a,p,units in ((55,(1,26,16,31,36),331,(1,2,3,7)),(110,(1,31,71,81,91,55),331,(1,3,7,9)),(33,(1,31,4,25,16,22),331,(1,2,5)),(55,(1,26,16,31,36),661,(1,2))):
    for trial in range(3):
        pts=[int(v) for v in rng.choice(p,len(a),replace=False)]
        for t in units:
            r=check(m,a,p,pts,t); worst=max(worst,r); cnt+=1
    print("degree",m,"p =",p,": relative error of the exact identity, worst so far %.2e"%worst,"(cases so far: %d)"%cnt,flush=True)
