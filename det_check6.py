# Numerical test of section 0000000.6: for the five-point curve y^55 = prod (t - p_j)^{b_j} over F_p (p = 1 mod 55),
# the determinant of Frobenius on the chi-eigenpart of H^1 (rank 3) should equal the Jacobi sum of the Fermat character b
# up to a root of unity of order dividing 110 (the root of unity depends on the configuration).
import numpy as np, sys
m=110; p=331; b=[1,31,71,81,91,55]
# primitive root and discrete log
def prim(p):
    for g in range(2,p):
        x=1; ok=True
        for k in range(1,p-1):
            x=x*g%p
            if x==1: ok=False; break
        if ok: return g
g=prim(p); ind=np.zeros(p,dtype=np.int64); x=1
for k in range(p-1): ind[x]=k; x=x*g%p
def chi_pow(vals,k):                      # chi^k of an array of nonzero residues; chi(x) = exp(2 pi i ind(x)/m)
    return np.exp(2j*np.pi*((ind[vals]*k)%m)/m)
zeta_p=np.exp(2j*np.pi*np.arange(p)/p)
def gauss(k):
    xs=np.arange(1,p); return (chi_pow(xs,k)*zeta_p[xs]).sum()
d=next(d for d in range(2,p) if pow(d,(p-1)//2,p)==p-1)      # non-residue: F_{p^2} = F_p[sqrt d]
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
for trial in range(4):
    pts=rng.choice(p,6,replace=False)
    for t_unit in (1,2,3):
        bb=[(t_unit*x)%m for x in b]
        # F_p sum
        ts=np.arange(p); e=np.zeros(p,dtype=np.int64); ok=np.ones(p,dtype=bool)
        for pj,bj in zip(pts,bb):
            v=(ts-pj)%p; ok&=(v!=0); e=(e+ind[v]*bj)%m
        S1=np.exp(2j*np.pi*e[ok]/m).sum()+1
        # F_{p^2} sum: elements x + y sqrt(d); norm of (x - pj + y sqrt d) = (x-pj)^2 - d y^2
        X,Y=np.meshgrid(np.arange(p),np.arange(p),indexing='ij'); e2=np.zeros((p,p),dtype=np.int64); ok2=np.ones((p,p),dtype=bool)
        for pj,bj in zip(pts,bb):
            v=((X-pj)**2-d*Y**2)%p; ok2&=(v!=0); e2=(e2+ind[v]*bj)%m
        S2=np.exp(2j*np.pi*e2[ok2]/m).sum()+1
        e1=-S1; p2=-S2; e2s=(e1*e1-p2)/2; e3=p*p*e2s/np.conj(e2s)
        J=np.prod([gauss(k) for k in bb])/p
        R=e3/J
        print("points",list(pts),"t =",t_unit,"| |e4| / p^2 = %.6f"%(abs(e3)/p**2),"| ratio det/Jacobi: modulus %.6f, 110*arg/(2 pi) = %.5f"%(abs(R),(np.angle(R)*110/(2*np.pi))%110))
