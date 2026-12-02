# Does the Jacobian of the symmetric five-point curve y^55 = prod (t - omega^j)^{b_j}, b = (1,26,16,31,36), contain the elliptic
# curve with CM by Q(sqrt -55)?  If so, on each unit eigen-part (rank 3) one Frobenius eigenvalue alpha satisfies:
# alpha^4 / pi0 is a root of unity, where (pi0) = P^4 for a prime P of Q(sqrt -55) above p (class number 4).
import numpy as np, itertools
m=55; b=[1,26,16,31,36]
def run(p):
    fs=[q for q in range(2,p) if (p-1)%q==0 and all(q%r for r in range(2,int(q**.5)+1))]
    g=next(g for g in range(2,p) if all(pow(g,(p-1)//q,p)!=1 for q in fs))
    ind=np.zeros(p,dtype=np.int64); x=1
    for k in range(p-1): ind[x]=k; x=x*g%p
    om=pow(g,(p-1)//5,p); d=next(d for d in range(2,p) if pow(d,(p-1)//2,p)==p-1)
    pts=[pow(om,j,p) for j in range(5)]
    # pi0: x^2 + 55 y^2 = 4 p^4 with p not dividing y  (generator of P^4); also smaller powers
    sols=[]
    for h in (1,2,4):
        N=4*p**h; y=1
        while 55*y*y<=N:
            r=N-55*y*y; xx=int(round(r**0.5))
            if xx*xx==r and (h==1 or y%p or xx%p): sols.append((h,xx,y))
            y+=1
        if sols: break
    if not sols: print("p =",p,": -55 is not a square mod p or no generator found; skipped"); return
    h,xx,yy=sols[0]; pi0=(xx+1j*yy*55**0.5)/2
    for t in (1,2,3):
        ex=[(t*x)%m for x in b]
        ts=np.arange(p); e=np.zeros(p,dtype=np.int64); ok=np.ones(p,dtype=bool)
        for pj,bj in zip(pts,ex):
            v=(ts-pj)%p; ok&=(v!=0); e=(e+ind[v]*bj*((p-1)//m))%(p-1)
        S1=np.exp(2j*np.pi*e[ok]/(p-1)).sum()+1
        X,Y=np.meshgrid(np.arange(p),np.arange(p),indexing='ij'); e2=np.zeros((p,p),dtype=np.int64); ok2=np.ones((p,p),dtype=bool)
        for pj,bj in zip(pts,ex):
            v=((X-pj)**2-d*Y**2)%p; ok2&=(v!=0); e2=(e2+ind[v]*bj*((p-1)//m))%(p-1)
        S2=np.exp(2j*np.pi*e2[ok2]/(p-1)).sum()+1
        e1=-S1; e2s=(e1*e1+S2)/2; e3=p*e2s/np.conj(e1)
        al=np.roots([1,-e1,e2s,-e3])
        res=[]
        for a in al:
            for q in (pi0,np.conj(pi0)):
                w=a**h/q; res.append(((np.angle(w)*220/(2*np.pi))%220))
        print("p =",p,"(P^%d principal, x=%d, y=%d)"%(h,xx,yy),"t =",t,"| |alpha|/sqrt p",np.round(np.abs(al)/p**.5,4),"| 220*arg(alpha^h/pi0 or conj)/(2 pi):",np.round(res,3))
for p in (331,661,991):
    run(p)
