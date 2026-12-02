# Lines on the cyclic quintic X: F = sum_j u_j^3 u_{j+1}^2 = 0 in P^4 (the minimal quotient carrying b, degree 55).
# A line u = (s, t, a s+d t, b s+e t, c s+f t): F restricted is a binary quintic, 6 coefficients, 6 unknowns.
# Newton from random complex starts; at each solution the corank of the Jacobian (>=1 means a family or a multiple line).
import numpy as np, sympy as sp, sys
s,t=sp.symbols('s t'); P=sp.symbols('a b c d e f')
a,b,c,d,e,f=P
import itertools
perm=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else [0,1,2,3,4]   # which coordinates are (s,t,...)
u=[None]*5
vals=[s,t,a*s+d*t,b*s+e*t,c*s+f*t]
for k,i in enumerate(perm): u[i]=vals[k]
Fq=sp.expand(sum(u[j]**3*u[(j+1)%5]**2 for j in range(5)))
eqs=[sp.Poly(Fq,s,t).coeff_monomial(s**(5-k)*t**k) for k in range(6)]
J=sp.Matrix(eqs).jacobian(P)
fe=sp.lambdify(P,eqs,'numpy'); fJ=sp.lambdify(P,J,'numpy')
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
sols=[]
for trial in range(4000):
    x=(rng.normal(size=6)+1j*rng.normal(size=6))*rng.choice([0.3,1,3])
    ok=False
    for it in range(80):
        r=np.array(fe(*x),dtype=complex); 
        if not np.isfinite(r).all() or np.abs(x).max()>1e4: break
        if np.abs(r).max()<1e-13: ok=True; break
        Jm=np.array(fJ(*x),dtype=complex)
        try: dx=np.linalg.lstsq(Jm,-r,rcond=None)[0]
        except Exception: break
        x=x+dx
    if ok:
        sv=np.linalg.svd(np.array(fJ(*x),dtype=complex),compute_uv=False)
        sols.append((x,int((sv<1e-6*sv[0]).sum()),sv[-2:]))
print("converged:",len(sols),"of 4000")
from collections import Counter
print("corank of Jacobian at solutions:",Counter(c for _,c,_ in sols))
# distinct solutions
D=[]
for x,cr,sv in sols:
    if not any(np.abs(x-y).max()<1e-6 for y,_ in D): D.append((x,cr))
print("distinct solutions:",len(D),"| by corank:",Counter(c for _,c in D))
np.save('quintic_lines_%s.npy'%(sys.argv[1] if len(sys.argv)>1 else '0'),np.array([x for x,_ in D]))
for x,cr in D[:6]: print(cr,np.round(x,4))
