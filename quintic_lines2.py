# Look at the degenerate solutions (corank >= 2) of the line equations on the cyclic quintic: which families are they?
import numpy as np, sympy as sp
s,t=sp.symbols('s t'); P=sp.symbols('a b c d e f'); a,b,c,d,e,f=P
u=[s,t,a*s+d*t,b*s+e*t,c*s+f*t]
Fq=sp.expand(sum(u[j]**3*u[(j+1)%5]**2 for j in range(5)))
eqs=[sp.Poly(Fq,s,t).coeff_monomial(s**(5-k)*t**k) for k in range(6)]
J=sp.Matrix(eqs).jacobian(P); fe=sp.lambdify(P,eqs,'numpy'); fJ=sp.lambdify(P,J,'numpy')
rng=np.random.default_rng(7); from collections import Counter
pat=Counter(); ex={}
for trial in range(6000):
    x=(rng.normal(size=6)+1j*rng.normal(size=6))*rng.choice([0.3,1,3]); ok=False
    for it in range(80):
        r=np.array(fe(*x),dtype=complex)
        if not np.isfinite(r).all() or np.abs(x).max()>1e4: break
        if np.abs(r).max()<1e-13: ok=True; break
        x=x+np.linalg.lstsq(np.array(fJ(*x),dtype=complex),-r,rcond=None)[0]
    if not ok: continue
    sv=np.linalg.svd(np.array(fJ(*x),dtype=complex),compute_uv=False); cr=int((sv<1e-6*sv[0]).sum())
    z=''.join('0' if abs(v)<1e-7 else '*' for v in x)
    pat[(cr,z)]+=1; ex.setdefault((cr,z),x)
for k,v in sorted(pat.items()): print("corank",k[0],"zero pattern (a b c d e f)",k[1],"count",v,"e.g.",np.round(ex[k],3))
