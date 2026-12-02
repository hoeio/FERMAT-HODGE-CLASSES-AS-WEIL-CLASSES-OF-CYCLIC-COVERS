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
