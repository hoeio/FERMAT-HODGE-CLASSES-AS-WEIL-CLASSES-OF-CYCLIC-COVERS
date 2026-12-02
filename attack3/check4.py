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
    zN=pow(g,(p-1)//N,p); pts=[pow(zN,k,p) for k in range(N)]+([0] if fixed else []); ex=list(orb)+list(fixed); assert sum(ex)%m==0 and len(fixed)<=1
    d=next(d for d in range(2,p) if pow(d,(p-1)//2,p)==p-1)
    ts=np.arange(p); e=np.zeros(p,dtype=np.int64); ok=np.ones(p,dtype=bool)
    for pj,bj in zip(pts,ex):
        v=(ts-pj)%p; ok&=(v!=0); e=(e+ind[v]*bj)%m
    n1=np.bincount(e[ok],minlength=m); n1[0]+=1
    X,Y=np.meshgrid(np.arange(p),np.arange(p),indexing='ij'); e2=np.zeros((p,p),dtype=np.int64); ok2=np.ones((p,p),dtype=bool)
    for pj,bj in zip(pts,ex):
        v=((X-pj)**2-d*Y*Y)%p; ok2&=(v!=0); e2=(e2+ind[v]*bj)%m
    n2=np.bincount(e2[ok2],minlength=m); n2[0]+=1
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
cases=[("(a) 33",33,4,22,(331,661,991)),("(b) 66",66,25,55,(331,661,991)),("(c) 84",84,79,None,(337,421,673)),("(d) 39",39,29,None,(79,157,313)),
       ("ctl 25",25,6,20,(101,151,251))]
discs={}
for name,m,u,b0,ps in cases:
    N=order(u,m); orb=[pow(u,k,m) for k in range(N)]; H=set(orb); U=units(m)
    reps=[]; seen=set()
    for t in U:
        c=frozenset(t*h%m for h in H)
        if c not in seen: seen.add(c); reps.append(t)
    for p in ps:
        n1,n2=counts(m,orb,[b0] if b0 else [],p)
        R=[]; E=[]
        for t in reps:
            r,e=roots(m,n1,n2,t,p); R.append(r); E.append(e)
        absdev=max(abs(abs(a)/mp.sqrt(p)-1) for r in R for a in r)
        # trace constant on H-cosets (symmetry) :
        z=mp.e**(2j*mp.pi/m); sym=max(abs(mp.fsum(n1[k]*(z**((t*h*k)%m)-z**((t*k)%m)) for k in range(m))) for t in reps for h in H)
        pair=min(rou_dist(r[i]*r[j]/p) for r in R for i,j in itertools.combinations(range(4),2))
        pair2m=min(abs(v-mp.nint(v)) for r in R for i,j in itertools.combinations(range(4),2) for v in [mp.arg(r[i]*r[j]/p)*m/mp.pi])
        ratio=min(rou_dist(r[i]/r[j]) for r in R for i,j in itertools.combinations(range(4),2))
        cross=min(rou_dist(R[0][i]/R[k][j]) for k in range(1,4) for i in range(4) for j in range(4))
        tr=[e[0] for e in E]; trd=min(abs(tr[i]-tr[j]) for i,j in itertools.combinations(range(4),2))
        lin=sum(isint([R[k][i[k]] for k in range(4)]) for i in itertools.product(range(4),repeat=4))
        prs=list(itertools.combinations(range(4),2))
        quad=sum(isint([R[k][i[k][0]]+R[k][i[k][1]] for k in range(4)]) and isint([R[k][i[k][0]]*R[k][i[k][1]] for k in range(4)]) for i in itertools.product(prs,repeat=4))
        discs[(name,p)]=[mp.fprod((r[i]-r[j])**2 for i,j in itertools.combinations(range(4),2)) for r in R]
        print("%s p=%d | max||a|/sqrt p-1|=%.0e symmetry defect %.0e | pair product: dist to (2m)-th roots (paper's measure) %.2e, any order<=600 %.2e | same-embedding ratio %.2e | cross-embedding ratio %.2e | min |tr_i-tr_j| %.3f | K-rational roots %d, quadratic factors over K %d"%(
            name,p,absdev,sym,pair2m,pair,ratio,cross,trd,lin,quad),flush=True)
print("\nsquare class of disc(P_p) in K: is disc_p*disc_q a square in K? (and is disc_p itself a square)")
for name,m,u,b0,ps in cases:
    print(" ",name,"disc_p square in K:",[is_square_in_K(discs[(name,p)]) for p in ps],
          "| disc_p*disc_q square in K:",[(p,q,is_square_in_K([x*y for x,y in zip(discs[(name,p)],discs[(name,q)])])) for p,q in itertools.combinations(ps,2)])
