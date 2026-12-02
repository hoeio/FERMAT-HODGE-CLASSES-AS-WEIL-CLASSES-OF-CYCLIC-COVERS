# Isolated lines on the cyclic quintic: invariants under the diagonal group mu_55 (weights (1,26,16,31,36)):
# with u2 = a u0 + d u1, u3 = b u0 + e u1, u4 = c u0 + f u1 the products d*f and d*e^2 are invariant.
import numpy as np, sympy as sp
s,t=sp.symbols('s t'); P=sp.symbols('a b c d e f'); a,b,c,d,e,f=P
u=[s,t,a*s+d*t,b*s+e*t,c*s+f*t]
Fq=sp.expand(sum(u[j]**3*u[(j+1)%5]**2 for j in range(5)))
eqs=[sp.Poly(Fq,s,t).coeff_monomial(s**(5-k)*t**k) for k in range(6)]
J=sp.Matrix(eqs).jacobian(P); fe=sp.lambdify(P,eqs,'numpy'); fJ=sp.lambdify(P,J,'numpy')
rng=np.random.default_rng(11); inv=[]
for trial in range(12000):
    x=(rng.normal(size=6)+1j*rng.normal(size=6))*rng.choice([0.3,1,3]); ok=False
    for it in range(60):
        r=np.array(fe(*x),dtype=complex)
        if not np.isfinite(r).all() or np.abs(x).max()>1e4: break
        if np.abs(r).max()<1e-13: ok=True; break
        x=x+np.linalg.lstsq(np.array(fJ(*x),dtype=complex),-r,rcond=None)[0]
    if not ok or np.abs(x).min()<1e-6: continue
    sv=np.linalg.svd(np.array(fJ(*x),dtype=complex),compute_uv=False)
    if sv[-1]<1e-6*sv[0]: continue
    inv.append((x[3]*x[5],x[3]*x[4]**2))
D=[]
for v in inv:
    for w in D:
        if abs(v[0]-w[0][0])<1e-7 and abs(v[1]-w[0][1])<1e-7: w[1]+=1; break
    else: D.append([v,1])
print("isolated reduced lines hit:",len(inv),"| distinct mu_55-orbits (by invariants):",len(D))
for v,n in sorted(D,key=lambda z:(round(z[0][0].real,6),round(z[0][0].imag,6))): print("  d*f = %.8f%+.8fi   d*e^2 = %.8f%+.8fi   hits %d"%(v[0].real,v[0].imag,v[1].real,v[1].imag,n))
vals=np.array([v[0] for v,_ in D]); print("power sums of d*f over orbits:",[np.round(np.sum(vals**k),6) for k in (1,2,3)])
