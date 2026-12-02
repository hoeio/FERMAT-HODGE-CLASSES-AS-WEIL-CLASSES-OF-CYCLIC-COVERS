# For each genuine rational curve of degree d (default 3) found on the quintic: Jacobian rank deficiency against the number of points of the curve
# that lie in the singular locus of X (where the gradient of F vanishes).  Usage: python3 ratcurves_sing.py seed trials [d]
import numpy as np, sympy as sp, sys
seed=int(sys.argv[1]); trials=int(sys.argv[2]); d=int(sys.argv[3]) if len(sys.argv)>3 else 3
t=sp.symbols('t'); P=sp.symbols('p0:%d'%(5*(d+1))); U=sp.symbols('u0:5')
u=[sum(P[5*k+j]*t**k for k in range(d+1)) for j in range(5)]
Fu=sum(U[j]**3*U[(j+1)%5]**2 for j in range(5)); grad=sp.lambdify(U,[sp.diff(Fu,v) for v in U],'numpy')
F=sp.expand(sum(u[j]**3*u[(j+1)%5]**2 for j in range(5)))
eqs=[sp.Poly(F,t).coeff_monomial(t**k) for k in range(5*d+1)]
J=sp.Matrix(eqs).jacobian(P); fe=sp.lambdify(P,eqs,'numpy'); fJ=sp.lambdify(P,J,'numpy'); n=5*(d+1)
rng=np.random.default_rng(seed)
for trial in range(trials):
    x=rng.normal(size=n)+1j*rng.normal(size=n); x=x/np.linalg.norm(x)*4; ok=False
    for it in range(250):
        r=np.array(fe(*x),dtype=complex)
        if not np.isfinite(r).all(): break
        if np.abs(r).max()<1e-12: ok=True; break
        x=x+np.linalg.lstsq(np.array(fJ(*x),dtype=complex),-r,rcond=None)[0]; x=x/np.linalg.norm(x)*4
    if not ok: continue
    M=x.reshape(d+1,5); sv3=np.linalg.svd(M,compute_uv=False)
    if (sv3>5e-2*sv3[0]).sum()<min(d+1,4) or (np.abs(M).max(axis=0)<1e-6).any(): continue
    roots=[np.roots(M[::-1,j]) for j in range(5)]
    if any(all(np.abs(rr-r).min()<1e-4 for rr in roots[1:]) for r in roots[0]): continue
    sv=np.linalg.svd(np.array(fJ(*x),dtype=complex),compute_uv=False); rank=int((sv>1e-7*sv[0]).sum())
    sing=[]; gv=[]
    for r in np.concatenate(roots):
        p=sum(M[k]*r**k for k in range(d+1)); p=p/np.linalg.norm(p)
        g=float(np.abs(np.array(grad(*p))).max()); gv.append(g)
        if g<1e-3 and all(abs(r-s)>3e-2*max(1,abs(r)) for s in sing): sing.append(r)
    print("degree",d,"curve: rank",rank,"of",5*d+1,"| deficiency",5*d+1-rank,"| points in the singular locus:",len(sing),"| smallest gradients at coordinate points:",["%.0e"%v for v in sorted(gv)[:7]],flush=True)
