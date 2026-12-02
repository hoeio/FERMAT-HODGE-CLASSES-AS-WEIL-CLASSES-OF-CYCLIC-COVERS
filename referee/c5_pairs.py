# Referee C5: own Frobenius computation at the symmetric configuration; pair products tested against roots of unity of
# order dividing 2m*k for k<=12 (the project's test only allows order | 2m).
import numpy as np, itertools
from math import gcd, pi
def isprime(n): return n>1 and all(n%q for q in range(2,int(n**.5)+1))
def frob(m,orb,fixed0,p,t):
    N=len(orb); fs=[q for q in range(2,p) if (p-1)%q==0 and isprime(q)]
    g=next(z for z in range(2,p) if all(pow(z,(p-1)//q,p)!=1 for q in fs))
    lg=np.zeros(p,dtype=np.int64); x=1
    for k in range(p-1): lg[x]=k; x=x*g%p
    w=pow(g,(p-1)//N,p); pts=[pow(w,k,p) for k in range(N)]; ex=list(orb)
    if fixed0 is not None: pts.append(0); ex.append(fixed0)
    assert sum(ex)%m==0
    d=next(d for d in range(2,p) if pow(d,(p-1)//2,p)==p-1)
    X,Y=np.meshgrid(np.arange(p),np.arange(p),indexing='ij')
    def S(norms):
        e=np.zeros(norms[0].shape,dtype=np.int64); ok=np.ones(norms[0].shape,bool)
        for v,b in zip(norms,ex): ok&=(v!=0); e+=lg[v]*((t*b)%m)
        return np.exp(2j*pi*((e[ok]%m))/m).sum()+1
    ts=np.arange(p)
    S1=S([(ts-pj)%p for pj in pts]); S2=S([((X-pj)**2-d*Y*Y)%p for pj in pts])
    p1=-S1; p2=-S2; e1=p1; e2=(e1*p1-p2)/2
    if abs(e2)<1e-6: return None
    e4=p*p*e2/np.conj(e2); e3=e4*np.conj(e1)/p
    return np.roots([1,-e1,e2,-e3,e4])
def test(name,m,u,N,fixed0,primes):
    orb=[pow(u,k,m) for k in range(N)]
    for p in primes:
        out=[]
        for t in [t for t in range(1,m) if gcd(t,m)==1][:4]:
            al=frob(m,orb,fixed0,p,t)
            if al is None: out.append((t,"e2=0")); continue
            wdef=np.abs(np.abs(al)/p**.5-1).max(); best=(9,0)
            for i,j in itertools.combinations(range(4),2):
                th=np.angle(al[i]*al[j]/p)/(2*pi)
                for k in range(1,13):
                    v=th*2*m*k; dist=abs(v-round(v))
                    if dist<best[0]: best=(dist,k)
            out.append((t,"|a|def %.0e"%wdef,"min dist %.1e (k=%d)"%best))
        print(name,"p =",p,out,flush=True)
test("deg33",33,4,5,22,(331,661,1321)); test("66",66,25,5,55,(331,661)); test("84",84,67,6,None,(337,421,673))
test("39",39,29,6,None,(79,157,313)); test("78cyc",78,29,6,None,(79,157,313)); test("78biq",78,43,6,None,(79,157,313))
test("126",126,65,6,None,(127,379,631)); test("E55",110,31,5,55,(331,661))
