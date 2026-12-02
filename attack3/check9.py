# Round 6: independent recomputation for thm:end.
#  (A) G_p rebuilt from MY point counts (check4_lib.counts) and 200-digit roots at all embeddings, rounded to Z[x]; compared coefficient by
#      coefficient with paper/end_exact.frobenius.  (B) e_4 checked against the Jacobi-sum formula of thm:frob (no functional equation).
#  (C) irreducibility from factorisation degrees modulo primes (subset sums), not from a factoring routine over Z.
#  (D) no root-of-unity ratio: own exact certificate at a different prime (Python integers, l = 10^9+7) and a 200-digit numerical scan of all
#      n(n-1) ratios against all orders r with phi(r) <= n(n-1).   (E) factorisation patterns quoted in the paper.
import sys,itertools,time; sys.path.insert(0,'attack3'); sys.path.insert(0,'paper')
import mpmath as mp, sympy as sp
from math import gcd
from common import *
import check4_lib as L
import end_exact as EE
mp.mp.dps=200; L.mp.mp.dps=200
x=sp.symbols('x')
def myG(m,u,fixed,p):
    N=order(u,m); orb=[pow(u,k,m) for k in range(N)]; H=set(orb); reps=[]; seen=set()
    for t in units(m):
        c=frozenset(t*h%m for h in H)
        if c not in seen: seen.add(c); reps.append(t)
    n1,n2=L.counts(m,orb,fixed,p); roots=[]; e4s=[]
    for t in reps:
        r,e=L.roots(m,n1,n2,t,p); roots+=list(r); e4s.append((t,e[3]))
    co=mp.taylor(lambda T: mp.fprod(T-v for v in roots),0,len(roots))[::-1]
    assert all(abs(c-mp.nint(c.real))<mp.mpf(10)**-60 for c in co),"coefficients not integral"
    return [int(mp.nint(c.real)) for c in co],roots,e4s,orb
def jacobi_e4(m,orb,fixed,p,t):
    # e_n = (-1)^n J / chi(prod lam_j^{a_j}),  J = prod g(chi^{t a_j})/p,  chi(g)=zeta_m ; symmetric configuration as in check4_lib.counts
    N=len(orb); fs=[q for q in range(2,p) if (p-1)%q==0 and all(q%r for r in range(2,int(q**.5)+1))]
    g=next(w for w in range(2,p) if all(pow(w,(p-1)//q,p)!=1 for q in fs))
    ind={}; y=1
    for k in range(p-1): ind[y]=k; y=y*g%p
    zN=pow(g,(p-1)//N,p); pts=[pow(zN,k,p) for k in range(N)]+([0] if fixed else []); ex=[(t*a)%m for a in list(orb)+list(fixed)]
    z=mp.e**(2j*mp.pi/m); zp=mp.e**(2j*mp.pi/p)
    def gs(b): return mp.fsum(z**((ind[v]*b)%m)*zp**v for v in range(1,p))
    J=mp.fprod(gs(b) for b in ex)/p; lamexp=0
    for j,pj in enumerate(pts):
        den=1
        for k,pk in enumerate(pts):
            if k!=j: den=den*(pj-pk)%p
        lamexp=(lamexp-ind[den]*ex[j])%m
    return J/z**lamexp
def subset_sums(pat):
    S={0}
    for d in pat: S|={s+d for s in S}
    return S
def my_rou_cert(co,l=10**9+7):
    n=len(co)-1; cand=[r for r in range(1,2*(n*(n-1))**2+1) if sp.totient(r)<=n*(n-1)] if n<=16 else None
    R=1
    for r in cand: R=R*r//gcd(R,r)
    # companion (transpose convention of end_exact): first row = -a_{n-1},...,-a_0
    M=[[0]*n for _ in range(n)]
    for j in range(n): M[0][j]=(-co[j+1])%l
    for i in range(1,n): M[i][i-1]=1
    mul=lambda A,B:[[sum(A[i][k]*B[k][j] for k in range(n))%l for j in range(n)] for i in range(n)]
    P=[[int(i==j) for j in range(n)] for i in range(n)]; Q=M; e=R
    while e:
        if e&1: P=mul(P,Q)
        Q=mul(Q,Q); e>>=1
    f=sp.Matrix(P).charpoly(x).as_expr()                       # exact over Z, then reduced mod l
    f=sp.Poly(f,x,modulus=l); return sp.gcd(f,f.diff(x)).degree()==0,max(cand),len(cand)
cases={"(a)":(33,4,[22],(1,4,16,31,25,22)),"(b)":(66,25,[55],(1,25,31,49,37,55)),"(c)":(84,79,[],(1,79,25,43,37,67)),"(d)":(39,29,[],(1,29,22,14,16,35)),"E55":(110,31,[55],(1,31,71,81,91,55))}
todo=[("(a)",331),("(a)",661),("(b)",331),("(b)",661),("(c)",337),("(c)",421),("(d)",79),("(d)",157),("E55",331)]
Gs={}
for name,p in todo:
    T=time.time(); m,u,fx,a=cases[name]
    co,roots,e4s,orb=myG(m,u,fx,p)
    G,nrep,H=EE.frobenius(m,a,p); theirs=[int(c) for c in G.all_coeffs()]
    same=(co==theirs); Gs[(name,p)]=sp.Poly(co,x,domain='ZZ')
    t0,e4=e4s[0]; ej=jacobi_e4(m,orb,fx,p,t0); je=abs(ej-e4)/abs(e4)
    # (C) irreducibility by degrees mod primes
    poss=set(range(len(co))); used=[]
    for l in sp.primerange(3,400):
        f=sp.Poly(co,x,modulus=l)
        if sp.gcd(f,f.diff(x)).degree()>0: continue
        pat=[g.degree() for g,e in f.factor_list()[1]]; new=poss&subset_sums(pat)
        if new!=poss: used.append((l,sorted(pat)))
        poss=new
        if poss=={0,len(co)-1}: break
    irr=(poss=={0,len(co)-1})
    n=len(co)-1
    # (D) numerical scan
    cand=[r for r in range(1,(1051 if n==16 else 4621)) if sp.totient(r)<=n*(n-1)]
    args=[mp.arg(roots[i]/roots[j])/(2*mp.pi) for i in range(n) for j in range(n) if i!=j]
    best=min((abs(r*a_-mp.nint(r*a_)),r) for a_ in args for r in cand)
    cert=my_rou_cert(co) if n==16 else ("skipped (n=32)",)
    print("%s p=%d | degree %d | my G == end_exact G (all coefficients): %s | e4 from functional equation vs Jacobi sum (thm:frob): rel.diff %.0e | irreducible by degree patterns mod l: %s (last primes used %s) | min over ratios, orders r (phi(r)<=%d) of dist(r*arg/2pi,Z): %s at r=%d | own exact certificate mod 10^9+7 (squarefree charpoly of M^R, max r, #r): %s  [%.0fs]"%(
        name,p,n,same,je,irr,used[-2:],n*(n-1),mp.nstr(best[0],3),best[1],cert,time.time()-T),flush=True)
print("\n(E) factorisation patterns quoted in the paper:")
def pat(G,l):
    f=sp.Poly(G.as_expr(),x,modulus=l); assert sp.gcd(f,f.diff(x)).degree()==0,"l divides disc"
    return sorted(g.degree() for g,e in f.factor_list()[1])
for name,p,q,l in (("(a)",331,661,5),("(b)",331,661,7),("(c)",337,421,11),("(d)",79,157,5)):
    print("  ",name,(p,q,l),pat(Gs[(name,p)],l),pat(Gs[(name,q)],l),"different:",pat(Gs[(name,p)],l)!=pat(Gs[(name,q)],l))
