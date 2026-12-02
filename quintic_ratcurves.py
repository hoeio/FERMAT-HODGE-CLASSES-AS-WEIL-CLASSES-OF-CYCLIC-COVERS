# Rational curves of degree d on the cyclic quintic: 5(d+1) unknowns, 5d+1 equations, gauge 4.  Isolated <=> rank 5d+1.
# For rank-deficient non-degenerate solutions, try to continue along the extra kernel direction; a real family moves.
import numpy as np, sympy as sp, sys, itertools
d=int(sys.argv[1]); seed=int(sys.argv[2]); trials=int(sys.argv[3])
t=sp.symbols('t'); P=sp.symbols('p0:%d'%(5*(d+1)))
u=[sum(P[5*k+j]*t**k for k in range(d+1)) for j in range(5)]
F=sp.expand(sum(u[j]**3*u[(j+1)%5]**2 for j in range(5)))
eqs=[sp.Poly(F,t).coeff_monomial(t**k) for k in range(5*d+1)]
J=sp.Matrix(eqs).jacobian(P); fe=sp.lambdify(P,eqs,'numpy'); fJ=sp.lambdify(P,J,'numpy')
n=5*(d+1); full=5*d+1
def newton(x,norm=True,its=250):
    for it in range(its):
        r=np.array(fe(*x),dtype=complex)
        if not np.isfinite(r).all(): return x,False
        if np.abs(r).max()<1e-12: return x,True
        x=x+np.linalg.lstsq(np.array(fJ(*x),dtype=complex),-r,rcond=None)[0]
        if norm: x=x/np.linalg.norm(x)*4
    return x,False
def sample(x):
    M=x.reshape(d+1,5); ts=np.exp(2j*np.pi*np.arange(40)/40)*1.3
    pts=np.array([sum(M[k]*tt**k for k in range(d+1)) for tt in ts]); return pts/np.linalg.norm(pts,axis=1)[:,None]
def curve_dist(x,y):                 # max over sample points of y of the distance to the curve x (dense sample)
    M=x.reshape(d+1,5); ts=np.concatenate([np.exp(2j*np.pi*np.arange(400)/400)*r for r in (0.2,0.6,1.0,1.3,1.8,3.0,8.0)])
    px=np.array([sum(M[k]*tt**k for k in range(d+1)) for tt in ts]); px=px/np.linalg.norm(px,axis=1)[:,None]
    py=sample(y); G=np.abs(py.conj()@px.T); return float(np.sqrt(np.maximum(0,1-G.max(axis=1)**2)).max())
rng=np.random.default_rng(seed); from collections import Counter
stat=Counter(); fam=[]
for trial in range(trials):
    x=rng.normal(size=n)+1j*rng.normal(size=n); x=x/np.linalg.norm(x)*4
    x,ok=newton(x)
    if not ok: continue
    M=x.reshape(d+1,5); sv3=np.linalg.svd(M,compute_uv=False)
    if (sv3>5e-2*sv3[0]).sum()<min(d+1,5) or (np.abs(M).max(axis=0)<1e-6).any(): stat['degenerate or in a coordinate hyperplane']+=1; continue
    # the d+1 coefficient polynomials must have no common root (else the degree drops)
    roots=[np.roots(M[::-1,j]) for j in range(5)]
    if any(all(np.abs(rr-r).min()<1e-4 for rr in roots[1:]) for r in roots[0]): stat['degree drops']+=1; continue
    Jm=np.array(fJ(*x),dtype=complex); sv=np.linalg.svd(Jm,compute_uv=False); rank=int((sv>1e-7*sv[0]).sum())
    stat['rank %d of %d'%(rank,full)]+=1
    if rank<full:
        _,s,vh=np.linalg.svd(Jm); ker=vh[rank:].conj()
        best=0.0
        for k in ker:
            for eps in (2e-2,-2e-2):
                y,ok2=newton(x+eps*k*np.linalg.norm(x),norm=False,its=80)
                if ok2: best=max(best,curve_dist(x,y))
        fam.append((rank,best))
print("degree",d,"| converged curves:",sum(stat.values()))
for k,v in sorted(stat.items()): print("   ",k,":",v)
if fam: print("    rank-deficient curves: largest displacement after continuation:",sorted("%.1e"%b for _,b in fam)[-8:])
