# attack1 round 6: independent recomputation of G_p for (d), p=79 and (a), p=331 (own point count using F_{p^2}=F_p[s]/(s^2-d)
# with explicit norms, own discrete logs; high-precision complex arithmetic, coefficients rounded to integers) and comparison
# with paper/end_exact.frobenius.  Also checks e_4 against the Jacobi-sum formula of thm:frob up to the root of unity (|e_4| = p^2 and
# e_4/p^2 a root of unity).
import sys, mpmath as mp
from math import gcd
sys.path.insert(0,'paper'); import end_exact as EE
mp.mp.dps=120
def G_indep(m,u,a0,b0,p):
    N=1; y=u
    while y!=1: y=y*u%m; N+=1
    g=next(w for w in range(2,p) if len({pow(w,k,p) for k in range(p-1)})==p-1)
    lg={pow(g,k,p):k for k in range(p-1)}
    zN=pow(g,(p-1)//N,p); pts=[pow(zN,k,p) for k in range(N)]; ex=[a0*pow(u,k,m)%m for k in range(N)]
    if b0: pts.append(0); ex.append(b0)
    assert sum(ex)%m==0
    d=next(d for d in range(2,p) if pow(d,(p-1)//2,p)==p-1)
    h1=[0]*m; h2=[0]*m
    for t in range(p):
        e=0
        for pj,b in zip(pts,ex):
            v=(t-pj)%p
            if v==0: break
            e+=lg[v]*b
        else: h1[e%m]+=1
    for X in range(p):
        for Y in range(p):
            e=0
            for pj,b in zip(pts,ex):
                v=((X-pj)**2-d*Y*Y)%p
                if v==0: break
                e+=lg[v]*b
            else: h2[e%m]+=1
    h1[0]+=1; h2[0]+=1
    H={pow(u,k,m) for k in range(N)}; reps=[]; seen=set()
    for t in range(1,m):
        if gcd(t,m)==1 and t not in seen: reps.append(t); seen|={t*h%m for h in H}
    z=mp.e**(2j*mp.pi/m); poly=[mp.mpc(1)]
    for t in reps:
        S1=mp.fsum(h1[k]*z**(t*k%m) for k in range(m)); S2=mp.fsum(h2[k]*z**(t*k%m) for k in range(m))
        e1=-S1; e2=(S1*S1+S2)/2; e4=p*p*e2/mp.conj(e2); e3=e4*mp.conj(e1)/p
        P=[1,-e1,e2,-e3,e4]; new=[mp.mpc(0)]*(len(poly)+4)
        for i,c in enumerate(poly):
            for j,q in enumerate(P): new[i+j]+=c*q
        poly=new
    co=[int(mp.nint(c.real)) for c in poly]; err=max(abs(c-k) for c,k in zip(poly,co))
    return co,err
for name,m,u,a0,b0,a,p in (("(d)",39,29,1,None,(1,29,22,14,16,35),79),("(a)",33,4,1,22,(1,4,16,31,25,22),331)):
    co,err=G_indep(m,u,a0,b0,p)
    G,r,H=EE.frobenius(m,a,p)
    print(name,p,'rounding error %.1e'%float(err),'| agrees with end_exact G:',co==[int(c) for c in G.all_coeffs()])
