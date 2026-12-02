# Field of definition of the isolated lines: refine one line per orbit to 50 digits, identify the invariant d*e^2.
import numpy as np, sympy as sp, mpmath as mp
mp.mp.dps=120
s,t=sp.symbols('s t'); P=sp.symbols('a b c d e f'); a,b,c,d,e,f=P
u=[s,t,a*s+d*t,b*s+e*t,c*s+f*t]
Fq=sp.expand(sum(u[j]**3*u[(j+1)%5]**2 for j in range(5)))
eqs=[sp.Poly(Fq,s,t).coeff_monomial(s**(5-k)*t**k) for k in range(6)]
J=sp.Matrix(eqs).jacobian(P); fe=sp.lambdify(P,eqs,'numpy'); fJ=sp.lambdify(P,J,'numpy')
fem=sp.lambdify(P,eqs,'mpmath'); fJm=sp.lambdify(P,J,'mpmath')
rng=np.random.default_rng(5); reps={}
for trial in range(5000):
    x=(rng.normal(size=6)+1j*rng.normal(size=6))*rng.choice([0.3,1,3]); ok=False
    for it in range(60):
        r=np.array(fe(*x),dtype=complex)
        if not np.isfinite(r).all() or np.abs(x).max()>1e4: break
        if np.abs(r).max()<1e-13: ok=True; break
        x=x+np.linalg.lstsq(np.array(fJ(*x),dtype=complex),-r,rcond=None)[0]
    if not ok or np.abs(x).min()<1e-6: continue
    sv=np.linalg.svd(np.array(fJ(*x),dtype=complex),compute_uv=False)
    if sv[-1]<1e-6*sv[0]: continue
    reps.setdefault(round((x[3]*x[4]**2).real,5),x)
vals=[]
for k,x in sorted(reps.items()):
    X=mp.matrix([mp.mpc(v) for v in x])
    for it in range(10):
        X=X-mp.lu_solve(mp.matrix(fJm(*X)),mp.matrix(fem(*X)))
    v=(X[3]*X[4]**2); vals.append(v.real)
    pol=None
    for dg in (5,10,20):
        pol=mp.findpoly(v.real,dg,maxcoeff=10**(6 if dg<20 else 8),tol=mp.mpf(10)**-(40 if dg<20 else 90),maxsteps=60000)
        if pol: break
    print("d*e^2 = %s   imag %.1e   polynomial:"%(mp.nstr(v.real,25),abs(v.imag)),pol)
print("orbits:",len(vals)); 
import itertools
es=[sum(mp.fprod(c) for c in itertools.combinations(vals,k)) for k in range(1,len(vals)+1)]
print("elementary symmetric functions:",[mp.nstr(x,20) for x in es])
