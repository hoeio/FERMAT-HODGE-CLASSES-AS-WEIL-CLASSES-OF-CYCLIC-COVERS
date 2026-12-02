# Are the rank-deficient conics on the cyclic quintic members of genuine one-parameter families?
import numpy as np, sympy as sp, itertools
t=sp.symbols('t'); P=sp.symbols('a0:5 b0:5 c0:5')
u=[P[j]+P[5+j]*t+P[10+j]*t**2 for j in range(5)]
F=sp.expand(sum(u[j]**3*u[(j+1)%5]**2 for j in range(5)))
eqs=[sp.Poly(F,t).coeff_monomial(t**k) for k in range(11)]
J=sp.Matrix(eqs).jacobian(P); fe=sp.lambdify(P,eqs,'numpy'); fJ=sp.lambdify(P,J,'numpy')
def plucker(x):
    M=x.reshape(3,5); p=np.array([np.linalg.det(M[:,list(c)]) for c in itertools.combinations(range(5),3)])
    return p/np.linalg.norm(p)
def pdist(p,q): return np.sqrt(max(0,1-abs(np.vdot(p,q))**2))
def gauge(x):                         # tangent vectors of scaling and of t -> (alpha t + beta)/(gamma t + 1)
    M=x.reshape(3,5); A,B,C=M
    g=[x.copy(), np.concatenate([0*A,A,2*B])*0+np.concatenate([B,2*C,0*C]), np.concatenate([0*A,B,2*C]), np.concatenate([0*A,A,B])*0+np.concatenate([0*A,0*A,0*A])]
    # translation t->t+e: A+B(t+e)+C(t+e)^2 : dA=B, dB=2C ; dilation: dB=B, dC=2C ; inversion-type: u(t/(1+e t))(1+e t)^2: dA=0,dB=A... 
    g[3]=np.concatenate([0*A,2*A,B])
    return np.array(g)
def newton(x):
    for it in range(60):
        r=np.array(fe(*x),dtype=complex)
        if np.abs(r).max()<1e-13: return x,True
        x=x+np.linalg.lstsq(np.array(fJ(*x),dtype=complex),-r,rcond=None)[0]
    return x,False
E=np.load('conic_examples.npy'); L=[(0,2,3),(1,3,4),(2,4,0),(3,0,1),(4,1,2)]
for x in E:
    x,ok=newton(x)
    Jm=np.array(fJ(*x),dtype=complex); sv=np.linalg.svd(Jm,compute_uv=False); rank=int((sv>1e-7*sv[0]).sum())
    if rank>=11 or not ok: continue
    _,s,vh=np.linalg.svd(Jm); ker=vh[rank:].conj()           # kernel (15-rank dimensional)
    G=gauge(x); Q,_=np.linalg.qr(G.T)                        # orthonormal gauge directions
    extra=[k-Q@(Q.conj().T@k) for k in ker]; extra=sorted(extra,key=lambda v:-np.linalg.norm(v))
    d=extra[0]/np.linalg.norm(extra[0]); p0=plucker(x)
    moved=[]
    for eps in (1e-2,3e-2):
        y,ok2=newton(x+eps*d*np.linalg.norm(x))
        moved.append((ok2,pdist(p0,plucker(y))))
    M=x.reshape(3,5)
    # does the plane of the conic contain a singular line L_j = {u_j=u_{j+2}=u_{j+3}=0}?  (rank of the three columns < ... )
    contains=[j for j,(a,b,c) in enumerate(L) if np.linalg.matrix_rank(M[:,[a,b,c]],tol=1e-6)<=1]
    meets=[j for j,(a,b,c) in enumerate(L) if np.linalg.matrix_rank(M[:,[a,b,c]],tol=1e-6)<=2]
    print("rank",rank,"| plane contains singular line:",contains,"| plane meets singular lines:",meets,"| continuation (converged, plane moved):",[(o,"%.1e"%m) for o,m in moved])
