# Lines on the Klein cubic K: sum x_j^2 x_{j+1} = 0 and the map mu: line -> configuration of its five points on x_j = 0.
# Chart: A = (1,0,a2,a3,a4), B = (0,1,b2,b3,b4), points A + s B.  s_0 = infinity, s_1 = 0, s_j = -a_j/b_j (j = 2,3,4);
# invariants rho = s_3/s_2, sigma = s_4/s_2.  R = ramification curve of mu on the Fano surface: det [J_F ; d log rho ; d log sigma] = 0.
# A curve contracted by mu lies in R and has d mu (tangent of R) = 0.   Usage: python3 klein_mu.py seed trials
import sympy as sp, numpy as np, sys
seed=int(sys.argv[1]); trials=int(sys.argv[2])
a2,a3,a4,b2,b3,b4,s=sp.symbols('a2 a3 a4 b2 b3 b4 s'); Z=[a2,a3,a4,b2,b3,b4]
A=[1,0,a2,a3,a4]; B=[0,1,b2,b3,b4]; x=[A[j]+s*B[j] for j in range(5)]
F=sp.Poly(sp.expand(sum(x[j]**2*x[(j+1)%5] for j in range(5))),s)
eqs=[F.coeff_monomial(s**k) for k in range(4)]
JF=sp.Matrix(eqs).jacobian(Z)
lr=sp.log(a3)-sp.log(b3)-sp.log(a2)+sp.log(b2); ls=sp.log(a4)-sp.log(b4)-sp.log(a2)+sp.log(b2)
D=sp.Matrix([[sp.diff(lr,z) for z in Z],[sp.diff(ls,z) for z in Z]])*(a2*a3*a4*b2*b3*b4)
M=JF.col_join(D.applyfunc(sp.expand)); phi5=sp.expand(M.det(method='berkowitz'))
Phi=eqs+[phi5]; JPhi=sp.Matrix(Phi).jacobian(Z)
fP=sp.lambdify(Z,Phi,'numpy'); fJ=sp.lambdify(Z,JPhi,'numpy'); fD=sp.lambdify(Z,D,'numpy'); fJF=sp.lambdify(Z,JF,'numpy')
rng=np.random.default_rng(seed); out=[]
for tr in range(trials):
    z=rng.normal(size=6)+1j*rng.normal(size=6); ok=False
    for it in range(200):
        r=np.array(fP(*z),dtype=complex)
        if not np.isfinite(r).all() or np.abs(z).max()>1e3: break
        if np.abs(r).max()<1e-11: ok=True; break
        z=z+np.linalg.lstsq(np.array(fJ(*z),dtype=complex),-r,rcond=None)[0]
    if not ok or np.abs(z).min()<1e-3: continue
    sv=np.linalg.svd(np.array(fJF(*z),dtype=complex),compute_uv=False)
    if sv[-1]<1e-6*sv[0]: continue                      # singular point of the equations of F
    Jm=np.array(fJ(*z),dtype=complex); u,sg,vh=np.linalg.svd(Jm)
    if sg[-1]<1e-8*sg[0]: tag='R singular here'
    else: tag=''
    v=vh[-1].conj(); Dm=np.array(fD(*z),dtype=complex)
    kerF=np.linalg.svd(np.array(fJF(*z),dtype=complex))[2][4:].conj()
    dmu_rank=np.linalg.svd(Dm@kerF.T,compute_uv=False)
    al=np.linalg.norm(Dm@v)/(np.linalg.norm(Dm)*np.linalg.norm(v))
    rho=(z[1]/z[4])/(z[0]/z[3]); sig=(z[2]/z[5])/(z[0]/z[3])
    # imposed-step test: is there a curve of lines through z with the same (rho, sigma)?
    lrho=sp.lambdify(Z,[a3*b2-rho_s*b3*a2, a4*b2-sig_s*b4*a2] ,'numpy') if False else None
    def G(y): return np.concatenate([np.array(fP(*y),dtype=complex)[:4],[y[1]*y[3]-rho*y[4]*y[0], y[2]*y[3]-sig*y[5]*y[0]]])
    def JG(y):
        J4=np.array(fJF(*y),dtype=complex)
        r1=np.array([-rho*y[4],y[3],0,y[1],-rho*y[0],0],dtype=complex); r2=np.array([-sig*y[5],0,y[3],y[2],0,-sig*y[0]],dtype=complex)
        return np.vstack([J4,r1,r2])
    res=[]
    for eps in (0.03,0.1,0.3):
        y=z+eps*np.linalg.norm(z)*v
        for it in range(80):
            r=np.concatenate([G(y),[v.conj()@(y-z)-eps*np.linalg.norm(z)]]); Am=np.vstack([JG(y),v.conj()[None,:]])
            y=y+np.linalg.lstsq(Am,-r,rcond=None)[0]
        res.append(float(np.abs(G(y)).max()))
    out.append((al,rho,sig,dmu_rank[0],tag,res,z))

print("points found on the ramification curve R:",len(out))
from collections import Counter
cls=Counter((round(o[1].real,3),round(o[1].imag,3),round(o[2].real,3),round(o[2].imag,3)) for o in out)
print("distinct (rho, sigma) and how many lines found with each:")
for k,v in cls.most_common(): print("   rho = %g%+gi  sigma = %g%+gi : %d"%(k+(v,)))
print("relative d mu along R: max",max(o[0] for o in out))
print("imposed-step residuals (steps 0.03, 0.1, 0.3), worst over all points:",np.max(np.array([o[5] for o in out]),axis=0))
np.save('klein_mu_pts_%d.npy'%seed,np.array([np.concatenate([o[6],[o[1],o[2]]]) for o in out]))
