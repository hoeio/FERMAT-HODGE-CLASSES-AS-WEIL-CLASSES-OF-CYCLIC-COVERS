# (1) Theorem thm:frob by honest counting: e_n = coefficient of T^n of L_c(T) = sum over effective divisors of degree n of chi(f(D)),
#     enumerated as (monic polynomials of degree j<=n over F_q) x (multiplicity n-j at infinity, chi(f(inf))=1). No functional equation.
# (2) the matrix (eq:KY): sign-definite signature and exact determinant sign, 40 digits.
import sys,itertools,random; sys.path.insert(0,'attack3')
import numpy as np, mpmath as mp
from common import *
def frob(m,a,q,pts,t=1):
    n=len(a)-2; assert (q-1)%m==0 and sum(a)%m==0 and len(set(pts))==len(a)
    fs=[r for r in range(2,q) if (q-1)%r==0]
    g=next(z for z in range(2,q) if all(pow(z,(q-1)//r,q)!=1 for r in fs))
    ind=np.zeros(q,dtype=np.int64); x=1
    for k in range(q-1): ind[x]=k; x=x*g%q
    c=(q-1)//m; ex=[(t*x)%m for x in a]
    en=0j
    for j in range(n+1):
        # all monic polys of degree j: coefficient arrays
        cnt=q**j; idx=np.arange(cnt,dtype=np.int64)
        coef=[(idx//q**i)%q for i in range(j)]            # c_0..c_{j-1}
        e=np.zeros(cnt,dtype=np.int64); ok=np.ones(cnt,dtype=bool)
        for pj,bj in zip(pts,ex):
            v=np.ones(cnt,dtype=np.int64)                 # Horner, monic
            for i in range(j-1,-1,-1): v=(v*pj+coef[i])%q
            if j%2: v=(-v)%q                              # prod (x - p) over roots x = (-1)^j P(p)
            ok&=(v!=0); e=(e+ind[v]*bj)%m
        h=np.bincount(e[ok],minlength=m)
        en+=sum(int(h[k])*np.exp(2j*np.pi*k*1.0/m) for k in range(m))   # chi(g)=zeta_m
    chi=lambda v,k: np.exp(2j*np.pi*((ind[v%q]*k)%m)/m)
    xs=np.arange(1,q); J=np.prod([(chi(xs,k)*np.exp(2j*np.pi*xs/q)).sum() for k in ex])/q
    tw=1
    for j,pj in enumerate(pts):
        den=1
        for k,pk in enumerate(pts):
            if k!=j: den=den*(pj-pk)%q
        tw*=chi(pow(den,q-2,q),ex[j])
    en=(-1)**n*en      # L_c(T)=sum (-1)^k e_k T^k: e_n = (-1)^n * (coefficient of T^n)
    rhs=(-1)**n*tw*en
    return abs(J-rhs)/abs(J),abs(J)
rnd=random.Random(2026)
for m,a,q,ts in ((33,(1,4,16,31,25,22),67,(1,)),(7,(1,2,4,3,4),29,(1,3)),(55,(1,26,16,31,36),331,(1,3)),(110,(1,31,71,81,91,55),331,())):
    for t in ts:
        pts=rnd.sample(range(q),len(a)); r,J=frob(m,a,q,pts,t)
        print("thm:frob honest: m=%d q=%d t=%d pts=%s rel.err=%.1e |J|=%.3f (q^(n/2)=%.3f)"%(m,q,t,pts,r,J,q**((len(a)-2)/2)),flush=True)
# symmetric configuration too (m=33,q=67 has 5th roots? 66%5!=0 -> skip)
# ---- KY matrix
mp.mp.dps=40
def KY(c):
    n=len(c)-1; A=mp.zeros(n)
    for j in range(n):
        A[j,j]=-(c[j]*c[j+1]-1)/((c[j]-1)*(c[j+1]-1))
        if j+1<n: A[j,j+1]=1/(c[j+1]-1); A[j+1,j]=c[j+1]/(c[j+1]-1)
    return A
def kycheck(m,a,t):
    n=len(a)-2; c=[mp.e**(2j*mp.pi*((t*x)%m)/m) for x in a[:-1]]
    A=KY(c); H=1j*A; herm=max(abs(H[i,j]-mp.conj(H[j,i])) for i in range(n) for j in range(n))
    ev=mp.eigh((H+H.H)/2,eigvals_only=True); pos=sum(1 for v in ev if v>mp.mpf(10)**-20); neg=sum(1 for v in ev if v<-mp.mpf(10)**-20)
    h10=weight(a,m,t)-1
    d=mp.det(A); pred=(1-mp.fprod(c))/mp.fprod(1-x for x in c)
    sgn=+1 if abs(d-pred)<mp.mpf(10)**-25*abs(pred) else (-1 if abs(d+pred)<mp.mpf(10)**-25*abs(pred) else 0)
    return herm,pos,neg,h10,sgn
for name,m,a in (("E55",110,(1,31,71,81,91,55)),("degree 33",33,(1,31,4,25,16,22)),("E68",204,(1,13,53,77,157,161,169,185)),
                 ("E55 threefold",55,(1,26,16,31,36)),("E69",69,(1,4,13,16,25,31,49,52,55,58,64,46))):
    res=[kycheck(m,a,t) for t in units(m)]
    print("KY %-14s units %d | max hermitian defect %.0e | pos==h10 & neg==h01 at every unit: %s | pos==h01 at every unit: %s | det = sign*(1-prod c)/prod(1-c), signs seen %s (n=%d)"%(
        name,len(res),max(r[0] for r in res),all(r[1]==r[3] and r[2]==len(a)-2-r[3] for r in res),all(r[2]==r[3] for r in res),sorted({r[4] for r in res}),len(a)-2))
# does the result depend on which exponent is put at infinity / on the order of the real points?  (paper: p_0<...<p_n real, p_{n+1}=infinity)
a=(1,26,16,31,36); m=55
for perm in ((0,1,2,3,4),(4,3,2,1,0),(2,0,4,1,3),(1,2,3,4,0)):
    b=tuple(a[i] for i in perm); res=[kycheck(m,b,t) for t in units(m)]
    print("   threefold piece, order",b,": pos==h10 everywhere:",all(r[1]==r[3] for r in res),"| det signs",sorted({r[4] for r in res}))
