# Referee check of C1: (a) divided-difference identity incl. a point at infinity, (b) Frobenius determinant identity
# with e_n computed HONESTLY from point counts over F_p .. F_{p^n} (no duality shortcut), different primes/moduli.
import sympy as sp, cmath, itertools, random
from math import gcd, pi
def identity(n):
    t=sp.symbols('t1:%d'%(n+1)); p=sp.symbols('p0:%d'%(n+2))
    M=[sp.prod([t[i]-p[j] for i in range(n)])/sp.prod([p[j]-p[k] for k in range(n+2) if k!=j]) for j in range(n+2)]
    full=sp.simplify(sp.together(sum(M)))
    # last point at infinity: sum over the n+1 finite ones equals (-1)^n
    Mi=[sp.prod([t[i]-p[j] for i in range(n)])/sp.prod([p[j]-p[k] for k in range(n+1) if k!=j]) for j in range(n+1)]
    return full, sp.simplify(sp.together(sum(Mi)))
for n in (2,3,4): print("n =",n,"sum M_j (all finite) =",identity(n)[0],"| sum over finite when one point is at infinity =",identity(n)[1])

def field(p,r):
    # F_{p^r} as ints in base p; returns exp table of a generator and log dict
    q=p**r
    def dig(x): return [(x//p**i)%p for i in range(r)]
    def und(d): return sum(c*p**i for i,c in enumerate(d))
    def mul(a,b,f):
        A=dig(a);B=dig(b);c=[0]*(2*r-1)
        for i in range(r):
            for j in range(r): c[i+j]=(c[i+j]+A[i]*B[j])%p
        for k in range(2*r-2,r-1,-1):
            if c[k]:
                for i in range(r): c[k-r+i]=(c[k-r+i]-c[k]*f[i])%p
                c[k]=0
        return und(c[:r])
    if r==1:
        fs=[s for s in range(2,p) if (p-1)%s==0]
        g=next(z for z in range(2,p) if all(pow(z,(p-1)//s,p)!=1 for s in fs))
        ex=[pow(g,k,p) for k in range(p-1)]; return ex,{v:k for k,v in enumerate(ex)}
    rnd=random.Random(1)
    while True:
        f=[rnd.randrange(p) for _ in range(r)]          # x^r + sum f_i x^i
        g=rnd.randrange(p,q); ex=[1]; x=g
        while x!=1 and len(ex)<q: ex.append(x); x=mul(x,g,f)
        if len(ex)==q-1 and len(set(ex))==q-1: return ex,{v:k for k,v in enumerate(ex)}
def test(m,p,a,pts,inf=False):
    # a: exponents at pts (finite, in F_p); if inf, a has one more entry: exponent at infinity (not used in f)
    n=len(a)-2; assert sum(a)%m==0 and all(x%m for x in a) and (p-1)%m==0
    ex1,lg1=field(p,1); zeta=cmath.exp(2j*pi/m); chi=lambda x: zeta**(lg1[x%p]%m)        # chi(g0)=zeta_m... order m since m|(p-1)
    chi=lambda x: cmath.exp(2j*pi*lg1[x%p]/m*1.0*1) if False else cmath.exp(2j*pi*(lg1[x%p]*((p-1)//m)%(p-1))/(p-1))
    afin=a[:-1] if inf else a
    P=[]
    for r in range(1,n+1):
        ex,lg=field(p,r); q=p**r
        c=ex[(q-1)//(p-1)] if r>1 else ex[1]; Lc=lg1[c]
        S=0
        for t in range(q):
            e=0;ok=True
            for pj,aj in zip(pts,afin):
                v=t-t%p+((t%p-pj)%p)
                if v==0: ok=False;break
                e+=aj*lg[v]
            if ok: S+=cmath.exp(2j*pi*((e*Lc*((p-1)//m))%(p-1))/(p-1))
        if not inf: S+=1
        P.append(-S)
    e=[1]
    for k in range(1,n+1): e.append(sum((-1)**(i-1)*e[k-i]*P[i-1] for i in range(1,k+1))/k)
    en=e[n]
    gs=lambda b: sum(chi(x)**b*cmath.exp(2j*pi*x/p) for x in range(1,p))
    J=1
    for b in a: J*=gs(b)
    J/=p
    lam=[pow(int(sp.prod([(pts[j]-pts[k]) for k in range(len(pts)) if k!=j]))%p,-1,p) if False else pow(int(sp.prod([(pts[j]-pts[k]) for k in range(len(pts)) if k!=j]))%p,p-2,p) for j in range(len(pts))]
    tw=1
    for l,b in zip(lam,afin): tw*=chi(l)**b
    if inf: tw*=chi((-1)**(n+1))**a[-1]
    rhs=(-1)**n*tw*en
    return abs(J-rhs),abs(en),abs(abs(en)-p**(n/2))
rnd=random.Random(7)
for m,p,a,inf in ((5,11,(1,1,1,2),False),(5,11,(1,1,1,1,2,4),False),(5,11,(1,2,3,4,1,4),False),(7,29,(1,2,4,3,4),False),(6,13,(1,1,1,2,3,4),False),
                  (6,7,(1,5,2,4,3,3),False),(4,13,(1,1,1,2,3),False),(5,11,(1,1,2,3,3),True),(7,29,(1,2,3,3,5),True),(6,13,(1,2,3,5,5,2),True),(3,7,(1,1,2,2,1,2),False),(3,7,(1,1,1,1,2),True)):
    for trial in range(2):
        pts=rnd.sample(range(p),len(a)-(1 if inf else 0))
        d,ab,w=test(m,p,a,pts,inf)
        print("m=%d p=%d a=%s inf=%s pts=%s | |J - (-1)^n chi(prod lam^a) e_n| = %.1e  (|e_n|=%.3f, weight defect %.1e)"%(m,p,a,inf,pts,d,ab,w))
