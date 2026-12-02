#!/usr/bin/env python3
# Rank-6 analogue of end_exact.py: the symmetric eight-point carrier of xi_68, a_68 = (1,13,53,77,157,161,169,185) mod 204,
# u = 53 of order 8, K = Q(zeta_204)^<53> (octic).  Exact arithmetic; point counts over F_p, F_{p^2} (numpy) and F_{p^3} (paper/count3.c).
import sys, subprocess, itertools, os
from math import gcd
import numpy as np, sympy as sp
sys.path.insert(0,'paper'); import end_exact as EE
x=EE.x; z=EE.z
def frobenius6(m,a,p,procs=12):
    U=[t for t in range(1,m) if gcd(t,m)==1]; H=[u for u in U if sorted((u*y)%m for y in a)==sorted(a)]
    g=[h for h in H if EE.order(h,m)==len(H)][0]; N=len(H); assert (m-1) not in H and N==len(a) and (p-1)%m==0 and (p-1)%N==0 and p%3==1
    orb=[pow(g,k,m) for k in range(N)]; assert sorted(orb)==sorted(a) and sum(orb)%m==0
    gp=next(w for w in range(2,p) if all(pow(w,(p-1)//q,p)!=1 for q in sp.primefactors(p-1)))
    ind=np.zeros(p,dtype=np.int64); y=1
    for k in range(p-1): ind[y]=k; y=y*gp%p
    zN=pow(gp,(p-1)//N,p); pts=[pow(zN,k,p) for k in range(N)]
    ts=np.arange(p); e=np.zeros(p,dtype=np.int64); ok=np.ones(p,dtype=bool)
    for pj,bj in zip(pts,orb):
        v=(ts-pj)%p; ok&=(v!=0); e=(e+ind[v]*bj)%m
    h1=np.bincount(e[ok],minlength=m); h1[0]+=1
    d=next(d for d in range(2,p) if pow(d,(p-1)//2,p)==p-1); h2=np.zeros(m,dtype=np.int64)
    for X0 in range(0,p,512):                                   # F_{p^2} in chunks
        X,Y=np.meshgrid(np.arange(X0,min(p,X0+512)),np.arange(p),indexing='ij'); e2=np.zeros(X.shape,dtype=np.int64); ok2=np.ones(X.shape,dtype=bool)
        for pj,bj in zip(pts,orb):
            v=((X-pj)**2-d*Y**2)%p; ok2&=(v!=0); e2=(e2+ind[v]*bj)%m
        h2+=np.bincount(e2[ok2],minlength=m)
    h2[0]+=1
    s=next(s for s in range(2,p) if pow(s,(p-1)//3,p)!=1)       # F_{p^3} = F_p[theta]/(theta^3 - s)
    cuts=[p*i//procs for i in range(procs+1)]; jobs=[]
    for i in range(procs):
        jobs.append(subprocess.Popen(["paper/count3",str(p),str(m),str(s),str(N)]+[str(c) for c in pts]+[str(b) for b in orb]+[str(gp),str(cuts[i]),str(cuts[i+1])],stdout=subprocess.PIPE,text=True))
    h3=np.zeros(m,dtype=object)
    for j in jobs:
        out=j.communicate()[0].split(); assert len(out)==m and j.returncode==0
        h3+=np.array([int(v) for v in out],dtype=object)
    h3[0]+=1; assert int(sum(h3))==p**3+1-N and int(sum(h2))==p*p+1-N and int(sum(h1))==p+1-N
    C=EE.Cyc(m); S1,S2,S3=[C.from_hist(h) for h in (h1,h2,h3)]
    # L = exp(sum S_k T^k/k) = sum (-1)^k e_k T^k
    E1=-S1; E2=(C.mul(S1,S1)+S2)*sp.Rational(1,2)
    E3=-(C.mul(C.mul(S1,S1),S1)+3*C.mul(S1,S2)+2*S3)*sp.Rational(1,6)
    for E in (E2,E3): assert all(c.q==1 for c in E.all_coeffs()), "not integral"
    for u in H: assert all(C.gal(E,u)==E for E in (E1,E2,E3)), "coefficients not in K"
    assert not E3.is_zero
    w=[j for j in range(2*m) if E3==C.mul(C.zeta(j) if j<m else -C.zeta(j-m),C.conj(E3))]; assert len(w)>=1, "no root of unity with e_3 = w conj(e_3)"
    W=C.zeta(w[0]) if w[0]<m else -C.zeta(w[0]-m)
    E6=W*p**3; E5=C.mul(E6,C.conj(E1))*sp.Rational(1,p); E4=C.mul(E6,C.conj(E2))*sp.Rational(1,p*p)
    for E in (E4,E5): assert all(c.q==1 for c in E.all_coeffs()), "not integral"
    reps=[]; seen=set()
    for t in U:
        if t not in seen: reps.append(t); seen|={(t*h)%m for h in H}
    one=C.zeta(0); Gc=[one]; Es=(E1,E2,E3,E4,E5,E6)
    for t in reps:
        c=[C.gal(E,t) for E in Es]; Pt=[one]+[((-1)**(i+1))*ci for i,ci in enumerate(c)]
        out=[sp.Poly(0,z,domain='QQ')]*(len(Gc)+6)
        for i_,gi in enumerate(Gc):
            for j_,pj_ in enumerate(Pt): out[i_+j_]=out[i_+j_]+C.mul(gi,pj_)
        Gc=out
    assert all(c.degree()<=0 for c in Gc), "G not rational"
    G=sp.Poly([int(c.all_coeffs()[0]) if not c.is_zero else 0 for c in Gc],x,domain='ZZ'); assert G.degree()==6*len(reps)
    frobenius6.last=dict(E=Es,C=C,H=H,reps=reps,m=m,p=p,N=N)
    return G,len(reps),H
def five_cycle(Gp,y,m,H):              # a prime l totally split in K+, G+ squarefree mod l, with an irreducible factor of degree 5
    HH={h%m for h in H}|{(-h)%m for h in H}
    for l in sp.primerange(5,6000):
        if m%l and (l%m) in HH and EE.sqfree_mod(Gp,y,l):
            pat=sorted(f.degree() for f,e in sp.Poly(Gp.as_expr(),y,modulus=l).factor_list()[1])
            if 5 in pat: return l,pat
    return None,None
if __name__=="__main__":
    m=204; a=(1,13,53,77,157,161,169,185); Gs={}; good=[]
    for p in [int(v) for v in sys.argv[1:]] or [409,2857]:
        G,r,H=frobenius6(m,a,p); Gs[p]=G; n=G.degree()
        print("xi_68 p=%d | G_p ="%p,[int(c) for c in G.all_coeffs()],flush=True)
        rts=np.roots([float(c) for c in G.all_coeffs()]); weil=float(np.abs(np.abs(rts)/p**.5-1).max())
        irr=G.is_irreducible
        l2,B=EE.no_root_of_unity_ratio(G) if irr else (None,None)
        Gp,y=EE.realpart(G,p); l5,pat5=five_cycle(Gp,y,m,H)
        ok=bool(irr and l2 and l5)
        if ok: good.append(p)
        print("  p = %d | G in Z[x] of degree %d, G(0) = p^%d: %s | (sanity, float) max ||root|/sqrt p - 1| = %.0e | (1) irreducible over Q: %s | (2) no root-of-unity ratio: certificate prime l = %s (orders up to %s) | (3) five-cycle: l = %s, pattern of G+ mod l = %s | ALL: %s"%(p,n,n//2,int(G.all_coeffs()[-1])==p**(n//2),weil,irr,l2,B,l5,pat5,ok),flush=True)
    cert=None
    for p,q in itertools.combinations(good,2):
        for l in sp.primerange(5,400):
            if EE.sqfree_mod(Gs[p],x,l) and EE.sqfree_mod(Gs[q],x,l) and EE.pattern(Gs[p],l)!=EE.pattern(Gs[q],l): cert=(p,q,l,EE.pattern(Gs[p],l),EE.pattern(Gs[q],l)); break
        if cert: break
    print("  (4) primes with ALL True:",good,"| non-isomorphism certificate:",cert)
    print("  CONCLUSION End^0(A'_Qbar) = K for xi_68:",bool(cert))
