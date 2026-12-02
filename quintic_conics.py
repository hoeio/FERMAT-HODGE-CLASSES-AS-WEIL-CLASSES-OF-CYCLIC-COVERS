# Conics on the cyclic quintic X: sum u_j^3 u_{j+1}^2 = 0.  u(t) = A + B t + C t^2, 15 unknowns, 11 equations
# (coefficients of t^0..t^10), gauge of dimension 4 (PGL2 and scaling).  Expected: isolated conics, Jacobian rank 11.
# A family of conics would show as rank < 11 at a genuine (non-degenerate, non-toric) conic.
import numpy as np, sympy as sp, sys
t=sp.symbols('t'); P=sp.symbols('a0:5 b0:5 c0:5')
u=[P[j]+P[5+j]*t+P[10+j]*t**2 for j in range(5)]
F=sp.expand(sum(u[j]**3*u[(j+1)%5]**2 for j in range(5)))
eqs=[sp.Poly(F,t).coeff_monomial(t**k) for k in range(11)]
J=sp.Matrix(eqs).jacobian(P); fe=sp.lambdify(P,eqs,'numpy'); fJ=sp.lambdify(P,J,'numpy')
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0); from collections import Counter
stat=Counter(); ex={}; good=[]
for trial in range(int(sys.argv[2]) if len(sys.argv)>2 else 3000):
    x=(rng.normal(size=15)+1j*rng.normal(size=15)); x=x/np.linalg.norm(x)*4; ok=False
    for it in range(200):
        r=np.array(fe(*x),dtype=complex)
        if not np.isfinite(r).all() or np.abs(x).max()>1e3: break
        if np.abs(r).max()<1e-12: ok=True; break
        dx=np.linalg.lstsq(np.array(fJ(*x),dtype=complex),-r,rcond=None)[0]
        x=x+dx; x=x/np.linalg.norm(x)*4
    if not ok: continue
    M=x.reshape(3,5); sv3=np.linalg.svd(M,compute_uv=False)
    span=int((sv3>5e-2*sv3[0]).sum())                       # 3 = genuine conic, 2 = lies in a line
    mins=np.sort(np.abs(M).max(axis=0))
    zero=int((np.abs(M).max(axis=0)<1e-6).sum())            # coordinates identically zero
    sv=np.linalg.svd(np.array(fJ(*x),dtype=complex),compute_uv=False); rank=int((sv>1e-7*sv[0]).sum())
    stat[(span,zero,rank)]+=1; ex.setdefault((span,zero,rank),x)
    if span==3 and zero==0: good.append(x)
print("converged:",sum(stat.values()))
for k,v in sorted(stat.items()): print("  span",k[0],"| zero coordinates",k[1],"| Jacobian rank",k[2],"(11 = isolated) | count",v)
np.save('conic_examples.npy',np.array(good))
