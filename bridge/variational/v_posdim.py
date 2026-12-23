#!/usr/bin/env python3
# Line C (positive-dimensional statement).  Written by an AI sub-agent; see positive_dimensional.md.
# Parts A-C are exact integer arithmetic.  Part D is floating point (mpmath) and is a sanity check only.
# Part E is exact (reuses hc/paper/end_exact.py, read-only import).
import sys, os, itertools
from fractions import Fraction as Fr
from math import gcd
def units(m): return [t for t in range(1,m) if gcd(t,m)==1]
def phi(m): return len(units(m))
def order(u,m):
    k,y=1,u%m
    while y!=1: y=y*u%m; k+=1
    return k
def hodge(a,m):
    # CONVENTION: a = (a_0..a_{n+1}), a_j in Z/m nonzero, sum = 0; Hodge character iff for EVERY unit t
    #   sum_j <t a_j/m> = (n+2)/2,   <x> = fractional part in [0,1).
    if any(x%m==0 for x in a) or sum(a)%m: return False
    return all(sum(Fr((t*x)%m,m) for x in a)==Fr(len(a),2) for t in units(m))
def sig(a,m,t):  # (p,q) of the t-eigenspace of H^1 of y^m=prod(x-p_j)^{a_j}: p = sum<t a_j/m> - 1, q = sum<-t a_j/m> - 1
    return (sum(Fr((t*x)%m,m) for x in a)-1, sum(Fr((-t*x)%m,m) for x in a)-1)

print("== A. convention check")
a55=(1,31,81,91,71,55); a68=(1,13,53,77,157,161,169,185); ctrl=(1,1,1,1,1,105); ctrl2=(1,31,81,91,71+2,55-2)
print(" a55 mod 110 Hodge:",hodge(a55,110)," a68 mod 204 Hodge:",hodge(a68,204)," control (1,1,1,1,1,105) mod 110:",hodge(ctrl,110)," control a55 perturbed:",hodge(ctrl2,110))
assert hodge(a55,110) and hodge(a68,204) and not hodge(ctrl,110) and not hodge(ctrl2,110)
ours=[("xi55",110,31,(1,31,81,91,71),(55,)),("(b)",66,25,(1,25,31,49,37),(55,)),("(c)",84,79,(1,79,25,43,37,67),()),("(d)",39,29,(1,29,22,14,16,35),())]
for nm,m,u,orb,fx in ours: assert hodge(orb+fx,m) and sorted((u*x)%m for x in orb)==sorted(orb), nm
print(" our four carriers are Hodge characters, exponents permuted by u: True")

print("\n== B. literal mechanism (a): keep the carrier, add ONE free orbit s*zeta_N^k with exponents b*u^k (and infinity if forced)")
print(" name  m  N  [K:Q] | #b admissible (ext. tuple Hodge, connected) | new K-rank | dim A'_s | dim Weil locus | dim family | examples b")
for nm,m,u,orb,fx in ours:
    N=order(u,m); dK=phi(m)//N; good={}
    for b in range(1,m):
        new=tuple((b*pow(u,k,m))%m for k in range(N)); inf=(-sum(orb+fx+new))%m
        ext=orb+fx+new+((inf,) if inf else ())
        if inf and (inf*u)%m!=inf: continue        # exponent at infinity must be u-fixed (automatic); kept as a guard
        if hodge(ext,m): good.setdefault(len(ext)-2,[]).append(b)
    if not good: print(" %-5s %3d %d  %d | none"%(nm,m,N,dK))
    for r,bs in sorted(good.items()):
        print(" %-5s %3d %d  %d | %3d | %2d | %3d | %3d | 1 | %s"%(nm,m,N,dK,len(bs),r,r*dK//2,(dK//2)*(r//2)**2,bs[:8]))
    print("       old rank 4: dim A' = %d, Weil locus dim = %d.  Parity: 4+N = %d is %s"%(2*dK,(dK//2)*4,4+N,"odd -> needs a branch point at infinity to be balanced" if (4+N)%2 else "even"))

print("\n== C. rank 4 (six branch points) with a faithful rotation of order N and at least one modulus: N in {2,3} only")
print("   6 = N*k + e, k free orbits, e in {0,1,2} fixed branch points; moduli = k + 2 - 3 = k - 1 >= 1 forces (N,k,e) in {(3,2,0),(2,2,2),(2,3,0)}")
def canon(orbs,fx,m,u,N):
    best=None
    for t in units(m):
        key=(tuple(sorted(tuple(sorted((t*o*pow(u,k,m))%m for k in range(N))) for o in orbs)),tuple(sorted((t*f)%m for f in fx)))
        if best is None or key<best: best=key
    return best
found={}
for dK in (4,8):
  for N,k,e in ((3,2,0),(2,2,2),(2,3,0)):
    for m in range(3,400):
        if phi(m)!=dK*N or m%4==2: continue          # m = 2 mod 4 duplicates odd m/2 up to the old part
        for u in units(m):
            if order(u,m)!=N: continue
            H=[pow(u,i,m) for i in range(N)]
            if (m-1) in H: continue                    # K = Q(zeta_m)^<u> must be CM
            if u!=min(x for x in H if order(x,m)==N): continue
            fixed=[c for c in range(1,m) if (c*u)%m==c]
            seen=set()
            for orbs in itertools.combinations_with_replacement(range(1,m),k):
                if any((o*u)%m==o for o in orbs): continue          # free orbits must have full length N
                tot=sum(o*pow(u,i,m) for o in orbs for i in range(N))
                fxs=[()] if e==0 else [(c,(-tot-c)%m) for c in fixed if (-tot-c)%m in fixed]
                for fx in fxs:
                    a=tuple((o*pow(u,i,m))%m for o in orbs for i in range(N))+fx
                    if len(a)!=6 or not hodge(a,m): continue
                    g=m
                    for x in a: g=gcd(g,x)
                    if g!=1: continue
                    c=canon(orbs,fx,m,u,N)
                    if c in seen: continue
                    seen.add(c); simple=sorted(a)==sorted((-x)%m for x in a)
                    found.setdefault((dK,m,u,N,k,e),[]).append((a,simple))
print(" [K:Q]  m   u  N  k e | moduli | dim Weil locus | #families (up to units) | #non-simple | first examples (S = simple tuple, closed under a -> -a)")
for (dK,m,u,N,k,e),L in sorted(found.items()):
    ns=[a for a,s in L if not s]
    ex=", ".join("%s%s"%(a,"S" if s else "") for a,s in (L[:2]+[(a,False) for a in ns[:2]]))
    print("  %d   %3d %3d  %d  %d %d |  %d  |  %2d  | %3d | %3d | %s"%(dK,m,u,N,k,e,k-1,(dK//2)*4,len(L),len(ns),ex))
print(" fields of our eightfolds:  (c) Q(sqrt21,sqrt-3) = Q(zeta_21)^<4>;  (d) = Q(zeta_13)^<3>;  (b) Q(sqrt33,sqrt-3) needs 11 | m, phi(m) in {8,12}: impossible")
print(" octic K, rank 4 (dim 16, locus dim 16): rows with [K:Q]=8 above; xi55's field Q(zeta_5,sqrt-11) needs 55 | m, phi(m) in {16,24}: impossible")

if "--fast" in sys.argv: sys.exit()
print("\n== D. (float) the period of the folded family moves: m=13, tuple (1,3,9 | 12,10,4), points zeta_3^k and s*zeta_3^k")
import mpmath as mp
mp.mp.dps=30
def plucker(pts,al,m):
    # 2x4 period matrix of the forms t^i prod (t-p_j)^(-al_j/m) dt, i=0,1, on the chain of segments pts[0]-pts[1]-...-pts[4];
    # endpoint singularities removed by x = u^m; branch = continuous along each segment, locally constant in the parameters.
    def seg(a,b,i):
        d=pts[b]-pts[a]
        def f(x,xa,xb):   # integrand without the two endpoint factors; xa = x^(-al_a/m) part handled by substitution
            t=pts[a]+x*d; v=t**i
            for j in range(len(pts)):
                if j in (a,b): continue
                v*= (pts[a]-pts[j])**(-mp.mpf(al[j])/m) * (1+x*d/(pts[a]-pts[j]))**(-mp.mpf(al[j])/m)
            return v
        c=d**(1-mp.mpf(al[a])/m)*(-d)**(-mp.mpf(al[b])/m)
        left =mp.quad(lambda w: f(w**m/2,0,0)*(1-w**m/2)**(-mp.mpf(al[b])/m)*m*w**(m-1-al[a])*mp.mpf(2)**(mp.mpf(al[a])/m-1),[0,1])
        right=mp.quad(lambda w: f(1-w**m/2,0,0)*(1-w**m/2)**(-mp.mpf(al[a])/m)*m*w**(m-1-al[b])*mp.mpf(2)**(mp.mpf(al[b])/m-1),[0,1])
        return c*(left+right)
    M=[[seg(j,j+1,i) for j in range(4)] for i in range(2)]
    P={(i,j):M[0][i]*M[1][j]-M[0][j]*M[1][i] for i in range(4) for j in range(i+1,4)}
    return [P[k]/P[(0,1)] for k in sorted(P) if k!=(0,1)]
w=mp.exp(2j*mp.pi/3)
def cfg(s,lam=1): return [lam*w**2,lam*w,lam*1,lam*s,lam*s*w,lam*s*w**2], [9,3,1,12,10,4]   # chain w^2 - w - 1 - s - s*w ; last point free
r0=plucker(*cfg(mp.mpf(2)),13); r1=plucker(*cfg(mp.mpf('2.2')),13); rc=plucker(*cfg(mp.mpf(2),mp.mpf('1.1')),13)
print(" Pluecker ratios at s=2  :",[mp.nstr(v,8) for v in r0])
print(" Pluecker ratios at s=2.2:",[mp.nstr(v,8) for v in r1])
print(" max |difference| s=2 vs s=2.2: %s   (control: all six points scaled by 1.1, must be 0: %s)"%(mp.nstr(max(abs(x-y) for x,y in zip(r0,r1)),5),mp.nstr(max(abs(x-y) for x,y in zip(r0,rc)),5)))

print("\n== E. (exact) Frobenius polynomial of the folded fibre A'_s at s=2, to see whether it is simple")
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","paper"))
import numpy as np, sympy as sp, end_exact as EE
def frob(m,u,N,orbs,s,p):
    H=[pow(u,i,m) for i in range(N)]; assert (p-1)%m==0 and (p-1)%N==0
    fs=sp.primefactors(p-1); gp=next(g for g in range(2,p) if all(pow(g,(p-1)//q,p)!=1 for q in fs))
    ind=np.zeros(p,dtype=np.int64); y=1
    for k in range(p-1): ind[y]=k; y=y*gp%p
    d=next(d for d in range(2,p) if pow(d,(p-1)//2,p)==p-1); zN=pow(gp,(p-1)//N,p)
    pts=[]; ex=[]
    for o,sc in zip(orbs,(1,s)):
        for k in range(N): pts.append(sc*pow(zN,k,p)%p); ex.append(o*pow(u,k,m)%m)
    assert len(set(pts))==len(pts)==6 and sum(ex)%m==0
    ts=np.arange(p); e=np.zeros(p,dtype=np.int64); ok=np.ones(p,dtype=bool)
    for pj,bj in zip(pts,ex):
        v=(ts-pj)%p; ok&=(v!=0); e=(e+ind[v]*bj)%m
    h1=np.bincount(e[ok],minlength=m); h1[0]+=1
    X,Y=np.meshgrid(np.arange(p),np.arange(p),indexing='ij'); e2=np.zeros((p,p),dtype=np.int64); ok2=np.ones((p,p),dtype=bool)
    for pj,bj in zip(pts,ex):
        v=((X-pj)**2-d*Y**2)%p; ok2&=(v!=0); e2=(e2+ind[v]*bj)%m
    h2=np.bincount(e2[ok2],minlength=m); h2[0]+=1
    C=EE.Cyc(m); z=EE.z; S1=C.from_hist(h1); S2=C.from_hist(h2)
    E1=-S1; E2=(C.mul(S1,S1)+S2)*sp.Rational(1,2)
    for h in H: assert C.gal(E1,h)==E1 and C.gal(E2,h)==E2, "coefficients not in K"
    wl=[j for j in range(2*m) if E2==C.mul(C.zeta(j) if j<m else -C.zeta(j-m),C.conj(E2))]; assert wl and not E2.is_zero
    W=C.zeta(wl[0]) if wl[0]<m else -C.zeta(wl[0]-m); E4=W*p*p; E3=C.mul(E4,C.conj(E1))*sp.Rational(1,p)
    reps=[]; seen=set()
    for t in units(m):
        if t not in seen: reps.append(t); seen|={(t*h)%m for h in H}
    one=C.zeta(0); Gc=[one]
    for t in reps:
        c=[C.gal(E,t) for E in (E1,E2,E3,E4)]; Pt=[one,-c[0],c[1],-c[2],c[3]]
        out=[sp.Poly(0,z,domain='QQ')]*(len(Gc)+4)
        for i_,gi in enumerate(Gc):
            for j_,pj_ in enumerate(Pt): out[i_+j_]=out[i_+j_]+C.mul(gi,pj_)
        Gc=out
    assert all(c.degree()<=0 for c in Gc)
    co=[c.all_coeffs()[0] if not c.is_zero else sp.Integer(0) for c in Gc]
    return sp.Poly([int(v) for v in co],EE.x,domain='ZZ')
for nm,m,u,N,orbs,primes in (("m=13 (1,3,9|12,10,4)",13,3,3,(1,12),(79,157)),("m=21 (see C)",21,4,3,None,(43,127))):
    if orbs is None:
        L=found.get((4,21,4,3,2,0),[]); ns=[a for a,s in L if not s] or [a for a,s in L]
        if not ns: print(" m=21: no family"); continue
        orbs=(ns[0][0],ns[0][3]); nm="m=21 %s"%(ns[0],)
    Gs=[]
    for p in primes:
        G=frob(m,u,N,orbs,2,p); irr=G.is_irreducible; l,B=EE.no_root_of_unity_ratio(G) if irr else (None,None); Gs.append(G)
        print(" %s s=2 p=%d: deg G = %d, irreducible over Q: %s, no root-of-unity ratio (certificate prime): %s"%(nm,p,G.degree(),irr,l))
        if not irr: print("    factor degrees:",sorted(f.degree() for f,e in G.factor_list()[1] for _ in range(e)))
    cert=None
    for l in sp.primerange(5,400):
        if EE.sqfree_mod(Gs[0],EE.x,l) and EE.sqfree_mod(Gs[1],EE.x,l) and EE.pattern(Gs[0],l)!=EE.pattern(Gs[1],l): cert=(l,EE.pattern(Gs[0],l),EE.pattern(Gs[1],l)); break
    print("    Q(pi_p) not isomorphic to Q(pi_q) certificate (l, patterns):",cert)
