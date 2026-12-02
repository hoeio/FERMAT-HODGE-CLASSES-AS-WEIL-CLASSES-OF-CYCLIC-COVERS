# Thirteenth session: do the compressed carriers have complex multiplication by a larger field?
# P_p = characteristic polynomial of Frobenius on the rank-4 part, over K.  With e_4 = det, the number
#   y_p = p^6 disc(P_p) / e_4^3   is real at every embedding, so it lies in the real subfield K+,
# and N_{K/Q}(disc P_p) = N_{K+/Q}(y_p)^2 always (a first version of this script tested exactly that, which is vacuous).
# If A' had CM by one field L of degree 4 over K, disc(P_p) would stay in one square class of K, and then
# Y_p Y_q = N_{K+/Q}(y_p) N_{K+/Q}(y_q) would be a rational square up to a fixed finite set of factors.  Non-squares for
# most pairs are evidence against CM by a single field.
import numpy as np, mpmath as mp, itertools, sys
from math import gcd, isqrt
mp.mp.dps=140
def order(x,m):
    k=1;y=x
    while y!=1: y=y*x%m;k+=1
    return k
def normdisc(m,a,p):
    U=[t for t in range(1,m) if gcd(t,m)==1]; H=[u for u in U if sorted((u*x)%m for x in a)==sorted(a)]
    g=[h for h in H if order(h,m)==len(H)][0]; N=len(H)
    free=[x for x in a if (x*g)%m!=x]; fixed=[x for x in a if (x*g)%m==x]
    orb=[(free[0]*pow(g,k,m))%m for k in range(N)]
    fs=[q for q in range(2,p) if (p-1)%q==0 and all(q%r for r in range(2,int(q**.5)+1))]
    gp=next(z for z in range(2,p) if all(pow(z,(p-1)//q,p)!=1 for q in fs))
    ind=np.zeros(p,dtype=np.int64); x=1
    for k in range(p-1): ind[x]=k; x=x*gp%p
    d=next(d for d in range(2,p) if pow(d,(p-1)//2,p)==p-1); zN=pow(gp,(p-1)//N,p); c=(p-1)//m
    pts=[pow(zN,k,p) for k in range(N)]+([0] if fixed else []); ex=orb+fixed[:1]; assert sum(ex)%m==0
    ts=np.arange(p); e=np.zeros(p,dtype=np.int64); ok=np.ones(p,dtype=bool)
    for pj,bj in zip(pts,ex):
        v=(ts-pj)%p; ok&=(v!=0); e=(e+(ind[v]%m)*bj)%m
    n1=np.bincount(e[ok],minlength=m); n1[0]+=1                       # the point at infinity
    X,Y=np.meshgrid(np.arange(p),np.arange(p),indexing='ij'); e2=np.zeros((p,p),dtype=np.int64); ok2=np.ones((p,p),dtype=bool)
    for pj,bj in zip(pts,ex):
        v=((X-pj)**2-d*Y**2)%p; ok2&=(v!=0); e2=(e2+(ind[v]%m)*bj)%m
    n2=np.bincount(e2[ok2],minlength=m); n2[0]+=1
    zeta=mp.e**(2j*mp.pi/m); reps=[]; seen=set()
    for t in U:
        cos=frozenset((t*h)%m for h in H)
        if cos not in seen: seen.add(cos); reps.append(t)
    Nd=mp.mpf(1); done=set()
    for t in reps:
        if (m-t)%m in done or any(((m-t)*h)%m in done for h in H): continue
        done.add(t)
        S1=mp.fsum(int(n1[k])*zeta**((t*k)%m) for k in range(m)); S2=mp.fsum(int(n2[k])*zeta**((t*k)%m) for k in range(m))
        e1=-S1; e2s=(e1*e1+S2)/2; e4=p*p*e2s/mp.conj(e2s); e3=e4*mp.conj(e1)/p
        r=mp.polyroots([1,-e1,e2s,-e3,e4],maxsteps=200,extraprec=400)
        disc=mp.fprod((r[i]-r[j])**2 for i,j in itertools.combinations(range(4),2)); y=p**6*disc/e4**3
        assert abs(y.imag)<mp.mpf(10)**(-60)*abs(y.real)+mp.mpf(10)**(-60); Nd*=y.real
    return Nd,len(done)
for name,m,a,primes in (("degree 33",33,(1,4,16,25,31,22),(331,661,991,1321)),("degree 84",84,(1,25,37,43,67,79),(337,421,673,757)),
                        ("E55 carrier",110,(1,31,81,91,71,55),(331,661,991)),("degree 25 (control: extra endomorphisms)",25,(1,6,11,16,21,20),(101,151,251))):
    vals=[]
    for p in primes:
        Nd,k=normdisc(m,a,p); iv=int(mp.nint(Nd.real)); vals.append((p,iv,float(abs(Nd-iv))))
    print(name,"| real places of K+:",k,"| Y_p =",[v[1] for v in vals] if abs(vals[0][1])<10**40 else "(large)","| distance from an integer:",["%.0e"%v[2] for v in vals])
    for (p,x,_),(q,y,_) in itertools.combinations(vals,2):
        prod=x*y; sq = prod>0 and isqrt(prod)**2==prod; sq = sq or (prod<0 and isqrt(-prod)**2==-prod)
        print("    p = %d, q = %d: Y_p Y_q is plus or minus a rational square: %s"%(p,q,sq))
