#!/usr/bin/env python3
# Exact determination of End^0(A') for the examples of thm:ex.  Everything here is exact integer / finite-field
# arithmetic (no floating point is used for any conclusion; one float line is printed as a sanity check only).
#
# For a prime p = 1 mod m, at the symmetric configuration over F_p:
#   S_1, S_2  = character sums over F_p, F_{p^2}, as elements of Z[zeta_m] (histograms of discrete logarithms);
#   e_1=-S_1, e_2=(S_1^2+S_2)/2, e_4 = p^2*w with w a root of unity verified EXACTLY through e_2 = w*conj(e_2), e_3 = e_4*conj(e_1)/p;
#   P = x^4-e_1x^3+e_2x^2-e_3x+e_4 in O_K[x];  G = product of the four Galois conjugates of P, in Z[x]  (= char. poly of Frobenius on H^1(A')).
# Certificates:
#   (1) G irreducible over Q;
#   (2) a prime l such that charpoly((companion of G)^R) is squarefree mod l, R = lcm{r : phi(r) <= 240}: no ratio of two roots of G is a root of unity;
#   (3) the degree-8 real polynomial G+ (G(x) = x^8 G+(x+p/x)) factors over K+ into two quartics whose cubic resolvent is irreducible over K+:
#       Gal = S_4 or A_4, so K(pi)/K has no proper intermediate field;
#   (4) for two primes p,q: a prime l not dividing disc(G_p)disc(G_q) at which G_p, G_q have different factorisation patterns: Q(pi_p), Q(pi_q) not isomorphic.
import sys, itertools
from math import gcd
import numpy as np
import sympy as sp
x=sp.symbols('x'); z=sp.symbols('z')
def order(u,m):
    k=1;y=u
    while y!=1: y=y*u%m;k+=1
    return k
class Cyc:                     # Z[zeta_m] as integer coefficient lists modulo Phi_m
    def __init__(s,m): s.m=m; s.phi=sp.Poly(sp.cyclotomic_poly(m,z),z,domain='ZZ'); s.d=s.phi.degree()
    def red(s,P): return sp.Poly(P,z,domain='QQ').rem(sp.Poly(s.phi,z,domain='QQ'))
    def from_hist(s,h): return s.red(sp.Poly(sum(int(c)*z**j for j,c in enumerate(h)),z))
    def mul(s,a,b): return s.red(a*b)
    def gal(s,a,t): return s.red(sp.Poly(a.as_expr().subs(z,z**t),z))
    def conj(s,a): return s.gal(a,s.m-1)
    def zeta(s,j): return s.red(sp.Poly(z**(j%s.m),z))
def frobenius(m,a,p):
    U=[t for t in range(1,m) if gcd(t,m)==1]; H=[u for u in U if sorted((u*y)%m for y in a)==sorted(a)]
    g=[h for h in H if order(h,m)==len(H)][0]; N=len(H); assert (m-1) not in H
    free=[y for y in a if (y*g)%m!=y]; fixed=[y for y in a if (y*g)%m==y]
    orb=[(free[0]*pow(g,k,m))%m for k in range(N)]; assert sorted(orb)==sorted(free) and len(fixed)<=1 and (p-1)%m==0 and (p-1)%N==0
    fs=[q for q in range(2,p) if (p-1)%q==0 and all(q%r for r in range(2,int(q**.5)+1))]
    gp=next(w for w in range(2,p) if all(pow(w,(p-1)//q,p)!=1 for q in fs))
    ind=np.zeros(p,dtype=np.int64); y=1
    for k in range(p-1): ind[y]=k; y=y*gp%p
    d=next(d for d in range(2,p) if pow(d,(p-1)//2,p)==p-1); zN=pow(gp,(p-1)//N,p)
    pts=[pow(zN,k,p) for k in range(N)]+([0] if fixed else []); ex=orb+fixed; assert sum(ex)%m==0 and len(set(pts))==len(pts)
    ts=np.arange(p); e=np.zeros(p,dtype=np.int64); ok=np.ones(p,dtype=bool)
    for pj,bj in zip(pts,ex):
        v=(ts-pj)%p; ok&=(v!=0); e=(e+ind[v]*bj)%m
    h1=np.bincount(e[ok],minlength=m); h1[0]+=1                       # point at infinity: chi(f(inf)) = 1
    X,Y=np.meshgrid(np.arange(p),np.arange(p),indexing='ij'); e2=np.zeros((p,p),dtype=np.int64); ok2=np.ones((p,p),dtype=bool)
    for pj,bj in zip(pts,ex):
        v=((X-pj)**2-d*Y**2)%p; ok2&=(v!=0); e2=(e2+ind[v]*bj)%m
    h2=np.bincount(e2[ok2],minlength=m); h2[0]+=1
    C=Cyc(m); S1=C.from_hist(h1); S2=C.from_hist(h2)
    E1=-S1; E2=(C.mul(S1,S1)+S2)*sp.Rational(1,2)
    assert all(c.q==1 for c in E2.all_coeffs()), "e_2 not integral"
    for u in H: assert C.gal(E1,u)==E1 and C.gal(E2,u)==E2, "coefficients not in K"
    w=[j for j in range(2*m) if E2==C.mul(C.zeta(j) if j<m else -C.zeta(j-m),C.conj(E2))]
    assert len(w)>=1 and not E2.is_zero, "no root of unity with e_2 = w conj(e_2)"
    W=C.zeta(w[0]) if w[0]<m else -C.zeta(w[0]-m)
    for u in H: assert C.gal(W,u)==W
    E4=W*p*p; E3=C.mul(E4,C.conj(E1))*sp.Rational(1,p)
    assert all(c.q==1 for c in E3.all_coeffs()), "e_3 not integral"
    reps=[]; seen=set()
    for t in U:
        if t not in seen: reps.append(t); seen|={(t*h)%m for h in H}
    assert len(reps)*N==len(U)
    one=C.zeta(0); Gc=[one]                                   # coefficients in Z[zeta_m], highest degree first
    for t in reps:
        c=[C.gal(E,t) for E in (E1,E2,E3,E4)]; Pt=[one,-c[0],c[1],-c[2],c[3]]
        out=[sp.Poly(0,z,domain='QQ')]*(len(Gc)+4)
        for i_,gi in enumerate(Gc):
            for j_,pj_ in enumerate(Pt): out[i_+j_]=out[i_+j_]+C.mul(gi,pj_)
        Gc=out
    assert all(c.degree()<=0 for c in Gc), "G not rational"
    co=[c.all_coeffs()[0] if not c.is_zero else sp.Integer(0) for c in Gc]; assert all(sp.Rational(v).q==1 for v in co)
    G=sp.Poly([int(v) for v in co],x,domain='ZZ'); assert G.degree()==4*len(reps)
    frobenius.last=dict(E=(E1,E2,E3,E4),C=C,H=H,reps=reps,m=m,p=p,N=N)      # exact data for other scripts (does not affect the output)
    return G,len(reps),H
def mm(A,B,l): return (A@B)%l                # entries < l < 2^26, so sums of <= 64 products stay below 2^63
def charpoly_mod(M,l):                       # Faddeev-LeVerrier modulo a prime l > size
    n=M.shape[0]; I=np.eye(n,dtype=np.int64); c=[1]; Mk=I.copy()
    for k in range(1,n+1):
        AM=mm(M,Mk,l); tr=int(np.trace(AM))%l; ck=(-tr*pow(k,-1,l))%l; c.append(ck)
        Mk=(AM+ck*I)%l
    return c
def matpow(M,R,l):
    Rm=np.eye(M.shape[0],dtype=np.int64)
    while R:
        if R&1: Rm=mm(Rm,M,l)
        M=mm(M,M,l); R>>=1
    return Rm
def no_root_of_unity_ratio(G):
    n=G.degree(); co=[int(c) for c in G.all_coeffs()]; assert n<=64
    bound=n*(n-1); lim=2*bound*bound+1       # phi(r) >= sqrt(r/2), so phi(r) <= bound implies r <= 2*bound^2: the scan below is complete
    phi=np.arange(lim+1,dtype=np.int64)
    for q in range(2,lim+1):
        if phi[q]==q: phi[q::q]-=phi[q::q]//q
    cand=[int(r) for r in np.nonzero(phi[1:]<=bound)[0]+1]; B=max(cand)
    R=1
    for r in cand: R=R*r//gcd(R,r)
    for l in sp.primerange(6*10**7,6*10**7+4000):
        M=np.zeros((n,n),dtype=np.int64)
        for i in range(1,n): M[i,i-1]=1
        for i in range(n): M[i,n-1]=(-co[n-i])%l
        c=charpoly_mod(matpow(M,R,l),l)
        f=sp.Poly(c,x,modulus=l)
        if sp.gcd(f,f.diff(x)).degree()==0: return l,B
    return None,B
def realpart(G,p):                           # G(x) = x^n G+(x+p/x), n = deg G / 2; exact, by peeling off leading terms
    n=G.degree()//2; y=sp.symbols('y'); rem=sp.Poly(G.as_expr(),x,domain='ZZ'); co=[]
    for i in range(n,-1,-1):                 # term c_i x^(n-i) (x^2+p)^i has leading monomial x^(n+i)
        c=rem.coeff_monomial(x**(n+i)); co.append(c); rem=rem-sp.Poly(c*x**(n-i)*(x*x+p)**i,x,domain='ZZ')
    assert rem.is_zero, "G is not of the form x^n G+(x+p/x)"
    return sp.Poly(sum(c*y**i for c,i in zip(co,range(n,-1,-1))),y,domain='ZZ'),y
def three_cycle(Gp,y,m,H):                   # a prime l, totally split in K+, not dividing disc(G+), with a factor of degree 3 of G+ mod l
    HH={h%m for h in H}|{(-h)%m for h in H}
    for l in sp.primerange(5,3000):
        if m%l and (l%m) in HH and sqfree_mod(Gp,y,l):
            pat=sorted(f.degree() for f,e in sp.Poly(Gp.as_expr(),y,modulus=l).factor_list()[1])
            if 3 in pat: return l,pat
    return None,None
def sqfree_mod(P,v,l):                       # for monic P in Z[v]: l does not divide disc(P)  <=>  P mod l is squarefree
    f=sp.Poly(P.as_expr(),v,modulus=l); return sp.gcd(f,f.diff(v)).degree()==0
def pattern(G,l): return sorted(f.degree() for f,e in sp.Poly(G.as_expr(),x,modulus=l).factor_list()[1] for _ in range(e))
def analyse(name,m,a,primes,D=None):
    print("==",name,"m =",m,"a =",a,"" if D is None else "| K+ = Q(sqrt %d)"%D)
    Gs={}; good=[]
    for p in primes:
        G,r,H=frobenius(m,a,p); Gs[p]=G; n=G.degree()
        rts=np.roots([int(c) for c in G.all_coeffs()]); weil=float(np.abs(np.abs(rts)/p**.5-1).max())
        irr=G.is_irreducible
        l,B=no_root_of_unity_ratio(G) if irr else (None,None)
        Gp,y=realpart(G,p)
        l3,pat3=three_cycle(Gp,y,m,H)        # (3): a 3-cycle in the Galois group of the quartic over K+, hence S_4 or A_4
        s4=None
        if D is not None:                    # second proof of (3) when K+ is quadratic: cubic resolvent irreducible over K+
            fac=sp.factor_list(Gp.as_expr(),y,extension=sp.sqrt(D))[1]
            if sorted(sp.Poly(f,y).degree() for f,e in fac)==[4,4]:
                Q=sp.Poly(fac[0][0],y).monic(); c3,c2,c1,c0=Q.all_coeffs()[1:]
                res=sp.Poly(y**3-c2*y**2+(c3*c1-4*c0)*y-(c3**2*c0-4*c2*c0+c1**2),y)
                s4=sorted(sp.Poly(f,y).degree() for f,e in sp.factor_list(res.as_expr(),y,extension=sp.sqrt(D))[1])==[3]
                sq=sp.sqrt(D); resc=sp.Poly(sp.expand(res.as_expr().subs(sq,-sq)),y); nrm=sp.Poly(sp.expand(res.as_expr()*resc.as_expr()),y,domain='QQ')
                s4=s4 and min(sp.Poly(f,y).degree() for f,e in sp.factor_list(nrm.as_expr(),y)[1])>=3
        ok=bool(irr and l and l3 and (s4 is not False))
        if ok: good.append(p)
        print("  p = %d | G in Z[x] of degree %d, G(0) = p^%d: %s | (sanity, float) max ||root|/sqrt p - 1| = %.0e | (1) irreducible over Q: %s | (2) no root-of-unity ratio: certificate prime l = %s (orders up to %s) | (3) three-cycle: l = %s, pattern of G+ mod l = %s; resolvent irreducible over K+: %s | ALL: %s"%(p,n,n//2,int(G.all_coeffs()[-1])==p**(n//2),weil,irr,l,B,l3,pat3,s4,ok),flush=True)
    cert=None
    for p,q in itertools.combinations(good,2):
        for l in sp.primerange(5,400):
            if sqfree_mod(Gs[p],x,l) and sqfree_mod(Gs[q],x,l) and pattern(Gs[p],l)!=pattern(Gs[q],l): cert=(p,q,l,pattern(Gs[p],l),pattern(Gs[q],l)); break
        if cert: break
    print("  (4) primes with ALL True:",good,"| non-isomorphism certificate (p, q, l, pattern of G_p mod l, pattern of G_q mod l):",cert)
    print("  CONCLUSION End^0(A'_Qbar) = K for %s: %s"%(name,bool(cert)),flush=True)
    return bool(cert)
if __name__=="__main__":
    cases=[("(a)",33,(1,4,16,31,25,22),(331,661,991),33),("(b)",66,(1,25,31,49,37,55),(331,661,991),33),
           ("(c)",84,(1,79,25,43,37,67),(337,421,673),21),("(d)",39,(1,29,22,14,16,35),(79,157,313),13),
           ("E55",110,(1,31,71,81,91,55),(331,661,991),None)]
    sel=sys.argv[1:] or [c[0] for c in cases]
    res=[analyse(*c) for c in cases if c[0] in sel]
    print("SUMMARY End^0 = K proved in all selected cases:",all(res))
