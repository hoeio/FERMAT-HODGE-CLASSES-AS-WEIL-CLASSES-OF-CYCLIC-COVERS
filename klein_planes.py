# Planes on the Klein cubic fourfold  K: x0^2 x1 + x1^2 x2 + x2^2 x3 + x3^2 x4 + x4^2 x0 + x5^3 = 0
# (the quotient carrying the degree-33 exceptional class (1,4,16,25,31,22)).  A plane: three coordinates free,
# the other three linear in them: 9 unknowns, 10 equations (coefficients of a ternary cubic).  Overdetermined.
import numpy as np, sympy as sp, itertools, sys
X=sp.symbols('x0:6'); F=sum(X[i]**2*X[(i+1)%5] for i in range(5))+X[5]**3
s,t,r=sp.symbols('s t r'); P=sp.symbols('a0:9')
rng=np.random.default_rng(0); total=[]
for free in itertools.combinations(range(6),3):
    dep=[i for i in range(6) if i not in free]
    sub={X[free[0]]:s,X[free[1]]:t,X[free[2]]:r}
    for k,i in enumerate(dep): sub[X[i]]=P[3*k]*s+P[3*k+1]*t+P[3*k+2]*r
    G=sp.Poly(sp.expand(F.subs(sub)),s,t,r)
    eqs=[G.coeff_monomial(m) for m in itertools.combinations_with_replacement((s,t,r),3) for m in [sp.Mul(*m)]]
    J=sp.Matrix(eqs).jacobian(P); fe=sp.lambdify(P,eqs,'numpy'); fJ=sp.lambdify(P,J,'numpy')
    sols=[]
    for trial in range(400):
        x=(rng.normal(size=9)+1j*rng.normal(size=9))*rng.choice([0.3,1,2]); ok=False
        for it in range(100):
            rr=np.array(fe(*x),dtype=complex)
            if not np.isfinite(rr).all() or np.abs(x).max()>1e3: break
            if np.abs(rr).max()<1e-12: ok=True; break
            x=x+np.linalg.lstsq(np.array(fJ(*x),dtype=complex),-rr,rcond=None)[0]
        if ok and not any(np.abs(x-y).max()<1e-6 for y in sols): sols.append(x)
    total.append((free,len(sols)))
    if sols and len(total)<=3: print("chart",free,"planes found:",len(sols),"e.g.",np.round(sols[0],3))
print("planes found per chart:",total)
