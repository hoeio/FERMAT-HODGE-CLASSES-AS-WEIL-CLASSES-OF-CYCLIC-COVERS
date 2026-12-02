# Remark rem:genuine recomputed: exact point counts, then 60-digit arithmetic.
import sys,itertools; sys.path.insert(0,'attack3')
import numpy as np, mpmath as mp
from common import *
mp.mp.dps=60
def counts(m,orb,fixed,p):
    N=len(orb)
    fs=[q for q in range(2,p) if (p-1)%q==0 and all(q%r for r in range(2,int(q**.5)+1))]
    g=next(z for z in range(2,p) if all(pow(z,(p-1)//q,p)!=1 for q in fs))
    ind=np.zeros(p,dtype=np.int64); x=1
    for k in range(p-1): ind[x]=k; x=x*g%p
    assert (p-1)%m==0 and (p-1)%N==0
    zN=pow(g,(p-1)//N,p); pts=[pow(zN,k,p) for k in range(N)]+([0] if fixed else []); ex=list(orb)+list(fixed[:1]); inf=1 if sum(ex)%m==0 else 0; assert len(fixed)<=2 and (sum(ex)+sum(fixed[1:]))%m==0
    d=next(d for d in range(2,p) if pow(d,(p-1)//2,p)==p-1)
    ts=np.arange(p); e=np.zeros(p,dtype=np.int64); ok=np.ones(p,dtype=bool)
    for pj,bj in zip(pts,ex):
        v=(ts-pj)%p; ok&=(v!=0); e=(e+ind[v]*bj)%m
    n1=np.bincount(e[ok],minlength=m); n1[0]+=inf
    X,Y=np.meshgrid(np.arange(p),np.arange(p),indexing='ij'); e2=np.zeros((p,p),dtype=np.int64); ok2=np.ones((p,p),dtype=bool)
    for pj,bj in zip(pts,ex):
        v=((X-pj)**2-d*Y*Y)%p; ok2&=(v!=0); e2=(e2+ind[v]*bj)%m
    n2=np.bincount(e2[ok2],minlength=m); n2[0]+=inf
    return [int(x) for x in n1],[int(x) for x in n2]
def roots(m,n1,n2,t,p):
    z=mp.e**(2j*mp.pi/m)
    S1=mp.fsum(n1[k]*z**((t*k)%m) for k in range(m)); S2=mp.fsum(n2[k]*z**((t*k)%m) for k in range(m))
    e1=-S1; e2=(e1*e1+S2)/2; e4=p*p*e2/mp.conj(e2); e3=e4*mp.conj(e1)/p
    r=mp.polyroots([1,-e1,e2,-e3,e4],maxsteps=500,extraprec=300)
    return r,(e1,e2,e3,e4)
def isint(vals,tol=mp.mpf(10)**(-30)):
    c=mp.taylor(lambda T: mp.fprod(T-v for v in vals),0,len(vals))
    return all(abs(x-mp.nint(x.real))<tol for x in c)
def rou_dist(x,Q=600):   # min_q<=Q dist(q*arg(x)/2pi, Z)
    a=mp.arg(x)/(2*mp.pi); return min(abs(q*a-mp.nint(q*a)) for q in range(1,Q+1))
def is_square_in_K(xs):  # xs: values of an algebraic integer of K at the embeddings; square in K iff some sign choice of sqrt gives an integral char poly
    s=[mp.sqrt(x) for x in xs]
    return any(isint([e*v for e,v in zip(sg,s)]) for sg in itertools.product((1,-1),repeat=len(xs)))
