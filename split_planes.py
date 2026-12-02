# E55 reformulation test: on the Calabi-Yau double cover y^2 = f, f = sum x_i^3 x_{i+1}^7 (i mod 5),
# look for planes in P^4 on which f is a perfect square (then the plane splits in the cover).
# Candidates: planes spanned by eigenvectors of the order-5 symmetries (5-cycle twisted by diagonal elements).
import numpy as np, itertools
rng=np.random.default_rng(1)
def f(x): return sum(x[i]**3*x[(i+1)%5]**7 for i in range(5))
z=np.exp(2j*np.pi/5); P=np.roll(np.eye(5),1,axis=0)
def is_square_on(vecs):
    # restrict f to a random line in the span; a binary decic is a square iff its roots pair up
    worst=0
    for _ in range(3):
        A=sum((rng.normal()+1j*rng.normal())*v for v in vecs); B=sum((rng.normal()+1j*rng.normal())*v for v in vecs)
        ts=np.exp(2j*np.pi*np.arange(11)/11); vals=[f(A+t*B) for t in ts]
        co=np.fft.fft(vals)/11                      # coefficients of the degree-10 polynomial in t
        if np.max(np.abs(co))<1e-9: return 'ZERO'
        r=np.roots(co[::-1]) if abs(co[10])>1e-12 else None
        if r is None: return 'deg<10'
        r=sorted(r,key=lambda c:(round(c.real,4),round(c.imag,4)))
        d=[min(abs(r[i]-r[k]) for k in range(10) if k!=i) for i in range(10)]
        worst=max(worst,max(d))
    return worst
out=[]
for j in range(5):
    D=np.diag([z**(-j*i) for i in range(5)]); Mx=P@D
    x=rng.normal(size=5)+1j*rng.normal(size=5)
    ratio=f(Mx@x)/f(x); w,V=np.linalg.eig(Mx)
    for S in itertools.combinations(range(5),3):
        res=is_square_on([V[:,s] for s in S])
        out.append((res if isinstance(res,str) else round(float(res),5),j,S))
    for S in itertools.combinations(range(5),2):   # lines, for information
        pass
    print("twist",j,"f(Mx)/f(x)=",np.round(ratio,3),"eig",np.round(np.angle(w)/(2*np.pi)*5,2))
for o in sorted(out,key=str)[:60]: print(o)
