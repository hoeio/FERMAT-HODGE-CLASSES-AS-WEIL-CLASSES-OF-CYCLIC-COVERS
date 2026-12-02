# Long shot: Levenberg-Marquardt search for a plane P^2 -> P^4 on which f = sum x_i^3 x_{i+1}^7 is the square of a quintic.
# Unknowns: plane (6 complex numbers, chart [I; A]) and quintic h (21 coefficients). 90 point conditions.
import numpy as np, itertools, sys
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
def f(X): return sum(X[i]**3*X[(i+1)%5]**7 for i in range(5))
mon=[(a,b,5-a-b) for a in range(6) for b in range(6-a)]
pts=rng.normal(size=(90,3))+1j*rng.normal(size=(90,3)); pts/=np.linalg.norm(pts,axis=1)[:,None]
Mh=np.array([[p[0]**a*p[1]**b*p[2]**c for (a,b,c) in mon] for p in pts])
def res(u):
    A=u[:6].reshape(2,3); X=np.vstack([pts.T, A@pts.T])
    return f(X)-(Mh@u[6:])**2
def jac(u,r0,eps=1e-7):
    J=np.empty((len(r0),len(u)),dtype=complex)
    for k in range(len(u)):
        v=u.copy(); v[k]+=eps; J[:,k]=(res(v)-r0)/eps
    return J
best=(1e9,1e9,None)
for trial in range(int(sys.argv[2]) if len(sys.argv)>2 else 150):
    u=(rng.normal(size=27)+1j*rng.normal(size=27))*0.7; lam=1e-2; r=res(u); n=np.linalg.norm(r)
    for it in range(80):
        J=jac(u,r); H=J.conj().T@J; g=J.conj().T@r
        try: du=np.linalg.solve(H+lam*np.diag(np.diag(H).real+1e-12),-g)
        except np.linalg.LinAlgError: break
        r2=res(u+du); n2=np.linalg.norm(r2)
        if n2<n: u,r,n,lam=u+du,r2,n2,lam/3
        else: lam*=4
        if n<1e-11 or lam>1e12: break
    scale=np.linalg.norm(Mh@u[6:])**2+1e-30
    if n<best[1]: best=(n/scale,n,u.copy())
print("smallest absolute residual over restarts:",best[1],"(relative",best[0],") max|plane coeff|",float(np.max(np.abs(best[2][:6]))))
