#!/usr/bin/env python3
# Stage 2 for the xi_68 carrier: from the saved histograms (paper/count6.py) build the exact Frobenius polynomial of degree 48 and
# check the certificates of Lemma 6.  Exact arithmetic; Z[zeta_m] is implemented with integer vectors (fast), not SymPy polynomials.
import sys, json, time, itertools
from math import gcd
import numpy as np, sympy as sp
sys.path.insert(0,'paper'); import end_exact as EE
x=EE.x
class FC:                                        # Z[zeta_m] (rational coefficients allowed) as length-phi vectors of Fractions/ints
    def __init__(s,m):
        from fractions import Fraction
        s.m=m; phi=[int(c) for c in sp.Poly(sp.cyclotomic_poly(m,EE.z),EE.z).all_coeffs()][::-1]; s.d=len(phi)-1   # phi[i] = coeff of z^i, monic
        s.zp=[]                                   # zp[j] = z^j mod Phi as vector, j < 2m
        v=[1]+[0]*(s.d-1)
        for j in range(2*m):
            s.zp.append(v[:]); top=v[-1]; v=[0]+v[:-1]
            if top: v=[a-top*phi[i] for i,a in enumerate(v)]
        s.F=Fraction
    def vec(s,h): 
        out=[0]*s.d
        for j,c in enumerate(h):
            if c:
                zj=s.zp[j%s.m]; out=[a+c*b for a,b in zip(out,zj)]
        return out
    def mul(s,a,b):
        prod=[0]*(2*s.d-1)
        for i,ai in enumerate(a):
            if ai:
                for j,bj in enumerate(b):
                    if bj: prod[i+j]+=ai*bj
        out=[0]*s.d
        for k,c in enumerate(prod):
            if c: out=[u+c*w for u,w in zip(out,s.zp[k])]
        return out
    def gal(s,a,t): return s.vec({(i*t)%s.m:0 for i in range(0)}.values()) if False else s._gal(a,t)
    def _gal(s,a,t):
        out=[0]*s.d
        for i,c in enumerate(a):
            if c: out=[u+c*w for u,w in zip(out,s.zp[(i*t)%s.m])]
        return out
    def conj(s,a): return s._gal(a,s.m-1)
    def scal(s,a,q): return [s.F(c)*q for c in a]
    def add(s,a,b): return [u+w for u,w in zip(a,b)]
    def isint(s,a): return all(s.F(c).denominator==1 for c in a)
    def toint(s,a): return [int(s.F(c)) for c in a]
def five_cycle(Gp,y,m,H):
    HH={h%m for h in H}|{(-h)%m for h in H}
    for l in sp.primerange(5,6000):
        if m%l and (l%m) in HH and EE.sqfree_mod(Gp,y,l):
            pat=sorted(f.degree() for f,e in sp.Poly(Gp.as_expr(),y,modulus=l).factor_list()[1])
            if 5 in pat: return l,pat
    return None,None
def build(p):
    from fractions import Fraction as Fr
    D=json.load(open("paper/out/hist6_%d.json"%p)); m=D['m']; H=D['H']; C=FC(m)
    S1,S2,S3=[C.vec(D[k]) for k in ('h1','h2','h3')]
    E1=[-c for c in S1]; E2=C.scal(C.add(C.mul(S1,S1),S2),Fr(1,2))
    E3=C.scal(C.add(C.add(C.mul(C.mul(S1,S1),S1),[3*c for c in C.mul(S1,S2)]),[2*c for c in S3]),Fr(-1,6))
    assert C.isint(E2) and C.isint(E3), "not integral"; E2=C.toint(E2); E3=C.toint(E3)
    for u in H: assert all(C._gal(E,u)==E for E in (E1,E2,E3)), "coefficients not in K"
    assert any(E3)
    cb=C.conj(E3); w=[j for j in range(2*m) if E3==C.mul(C.zp[j%m] if j<m else [-c for c in C.zp[j-m]],cb)]; assert w, "no root of unity with e_3 = w conj(e_3)"
    W=C.zp[w[0]] if w[0]<m else [-c for c in C.zp[w[0]-m]]
    E6=[c*p**3 for c in W]; E5=C.scal(C.mul(E6,C.conj(E1)),Fr(1,p)); E4=C.scal(C.mul(E6,C.conj(E2)),Fr(1,p*p))
    assert C.isint(E4) and C.isint(E5); E4=C.toint(E4); E5=C.toint(E5)
    U=[t for t in range(1,m) if gcd(t,m)==1]; reps=[]; seen=set()
    for t in U:
        if t not in seen: reps.append(t); seen|={(t*h)%m for h in H}
    one=C.zp[0]; Gc=[one]; Es=(E1,E2,E3,E4,E5,E6)
    for t in reps:
        Pt=[one]+[[((-1)**(i+1))*c for c in C._gal(E,t)] for i,E in enumerate(Es)]
        out=[[0]*C.d for _ in range(len(Gc)+6)]
        for i_,gi in enumerate(Gc):
            for j_,pj_ in enumerate(Pt): out[i_+j_]=C.add(out[i_+j_],C.mul(gi,pj_))
        Gc=out
    assert all(not any(c[1:]) for c in Gc), "G not rational"
    build.last=dict(E=Es,C=C,H=H,reps=reps,m=m,p=p)
    return sp.Poly([int(c[0]) for c in Gc],x,domain='ZZ'),H,m
if __name__=="__main__":
    Gs={}; good=[]
    for p in [int(v) for v in sys.argv[1:]]:
        t0=time.time(); G,H,m=build(p); Gs[p]=G; n=G.degree()
        print("xi_68 p=%d | G_p ="%p,[int(c) for c in G.all_coeffs()],"[%.0fs]"%(time.time()-t0),flush=True)
        t0=time.time(); irr=G.is_irreducible; print("   irreducible:",irr,"[%.0fs]"%(time.time()-t0),flush=True)
        t0=time.time(); l2,B=EE.no_root_of_unity_ratio(G) if irr else (None,None); print("   root-of-unity certificate:",l2,B,"[%.0fs]"%(time.time()-t0),flush=True)
        t0=time.time(); Gp,y=EE.realpart(G,p); l5,pat5=five_cycle(Gp,y,m,H); print("   five-cycle:",l5,pat5,"[%.0fs]"%(time.time()-t0),flush=True)
        ok=bool(irr and l2 and l5)
        if ok: good.append(p)
        print("  p = %d | G in Z[x] of degree %d, G(0) = p^%d: %s | (1) irreducible over Q: %s | (2) no root-of-unity ratio: certificate prime l = %s (orders up to %s) | (3) five-cycle: l = %s, pattern of G+ mod l = %s | ALL: %s"%(p,n,n//2,int(G.all_coeffs()[-1])==p**(n//2),irr,l2,B,l5,pat5,ok),flush=True)
    cert=None
    for p,q in itertools.combinations(good,2):
        for l in sp.primerange(5,400):
            if EE.sqfree_mod(Gs[p],x,l) and EE.sqfree_mod(Gs[q],x,l) and EE.pattern(Gs[p],l)!=EE.pattern(Gs[q],l): cert=(p,q,l,EE.pattern(Gs[p],l),EE.pattern(Gs[q],l)); break
        if cert: break
    print("  (4) primes with ALL True:",good,"| non-isomorphism certificate:",cert)
    print("  CONCLUSION End^0(A'_Qbar) = K for xi_68:",bool(cert),flush=True)
