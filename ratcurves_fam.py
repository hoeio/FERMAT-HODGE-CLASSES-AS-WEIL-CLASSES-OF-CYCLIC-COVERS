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
        # gauge directions: scaling, t->t+e, t->(1+e)t, t->t/(1+e t)
        g=[x.copy()]
        Mk=M
        g.append(np.array([ (k+1)*Mk[k+1] if k<d else 0*Mk[0] for k in range(d+1)]).reshape(-1))
        g.append(np.array([ k*Mk[k] for k in range(d+1)]).reshape(-1))
        g.append(np.array([ (d-k+1)*Mk[k-1] if k>0 else 0*Mk[0] for k in range(d+1)]).reshape(-1))
        Gm=np.array(g); gres=np.abs(Jm@Gm.T).max()
        Q,_=np.linalg.qr(Gm.T)
        _,s_,vh=np.linalg.svd(Jm); ker=vh[rank:].conj()
        ker=ker-(ker@Q.conj())@Q.T; svk=np.linalg.svd(ker,compute_uv=False); extra=int((svk>1e-6).sum())
        U,_,_=np.linalg.svd(ker.T,full_matrices=False); dirs=U[:,:extra].T
        def proj(z):
            q,_=np.linalg.qr(z.reshape(d+1,5).T); return q@q.conj().T
        P0=proj(x); best=0.0; conv=0
        def hitpts(z):
            Mz=z.reshape(d+1,5); out=[]
            for j in range(5):
                for r in np.roots(Mz[::-1,j]):
                    p=sum(Mz[k]*r**k for k in range(d+1)); out.append(p/np.linalg.norm(p))
            return np.array(out)
        H0=hitpts(x)
        def hitdist(z):
            G=np.abs(hitpts(z).conj()@H0.T); return float(np.sqrt(np.maximum(0,1-G.max(axis=1)**2)).max())
        h0=np.linalg.svd(M)[2][-1].conj(); h0=h0/h0[np.argmax(np.abs(h0))]
        print("   start: sing.values",np.round(sv3/sv3[0],3),"| hyperplane",np.round(h0,3),"| roots of u_j(t):",[np.round(np.roots(M[::-1,j]),2) for j in range(5)],flush=True)
        for k in dirs:
            for eps in (1e-2,3e-2,-3e-2,6e-2,1e-1,-1e-1):
                y,ok2=newton(x+eps*k*np.linalg.norm(x),norm=False,its=200)
                if ok2:
                    conv+=1; best=max(best,float(np.linalg.norm(proj(y)-P0)))
                    My=y.reshape(d+1,5); svy=np.linalg.svd(My,compute_uv=False); hy=np.linalg.svd(My)[2][-1].conj(); hy=hy/hy[np.argmax(np.abs(hy))]
                    ry=[np.roots(My[::-1,j]) for j in range(5)]; drop=any(all(np.abs(rr-r).min()<1e-4 for rr in ry[1:]) for r in ry[0])
                    print("      eps %+.2f: coordinate-hyperplane points moved %.1e |"%(eps,hitdist(y)),"sing.values",np.round(svy/svy[0],3),"degree drops",drop,"| hyperplane",np.round(hy,3),flush=True)
        # predictor-corrector with the gauge fixed and the step along the kernel direction imposed
        Qg=Q; nx=np.linalg.norm(x)
        for k in dirs:
            for eps in (1e-2,3e-2,1e-1):
                y=x+eps*nx*k; res=1.0
                for it in range(600):
                    r=np.concatenate([np.array(fe(*y),dtype=complex), Qg.conj().T@(y-x), [k.conj()@(y-x)-eps*nx]])
                    A=np.vstack([np.array(fJ(*y),dtype=complex), Qg.conj().T, k.conj()[None,:]])
                    y=y+np.linalg.lstsq(A,-r,rcond=None)[0]
                res=float(np.abs(np.array(fe(*y),dtype=complex)).max())
                My=y.reshape(d+1,5); svy=np.linalg.svd(My,compute_uv=False); ry=[np.roots(My[::-1,j]) for j in range(5)]
                drop=any(all(np.abs(rr-r_).min()<1e-4 for rr in ry[1:]) for r_ in ry[0])
                print("      imposed step %.0e: residual of the equations %.1e | hyperplane points moved %.1e | smallest singular value %.3f | degree drops %s"%(eps,res,hitdist(y),svy[-1]/svy[0],drop),flush=True)
        def pairtest(z):
            Mz=z.reshape(d+1,5); ts=np.exp(2j*np.pi*np.arange(17)/17)*1.1
            pts=np.array([sum(Mz[k]*tt**k for k in range(d+1)) for tt in ts])
            mon=np.array([pts[:,j]**3*pts[:,(j+1)%5]**2 for j in range(5)]); sc=np.abs(mon).max()
            return min((float(np.abs(mon[i]+mon[j]).max()/sc),i,j) for i in range(5) for j in range(i+1,5))
        print("   two-monomial test on the cubic (relative size of M_i+M_j, i, j):",pairtest(x),flush=True)
        fam.append((rank,best)); print("   cubic: rank",rank,"gauge residual %.1e"%gres,"extra kernel",extra,"continuations converged",conv,"of",4*extra,"span moved %.2e"%best,flush=True)
print("degree",d,"| converged curves:",sum(stat.values()))
for k,v in sorted(stat.items()): print("   ",k,":",v)
if fam: print("    rank-deficient curves: largest displacement after continuation:",sorted("%.1e"%b for _,b in fam)[-8:])
