# attack1 round 6: independent test of e_3 (obtained in the paper from the functional equation) by an honest point count over
# F_{p^3}, case (d), p = 79:  S_3 = -(e1^3 - 3 e1 e2 + 3 e3)  must hold at every embedding.  F_{p^3} = F_p[s]/(s^3 - r), r a non-cube.
import numpy as np, mpmath as mp
from math import gcd
mp.mp.dps=60
m,u,p=39,29,79; N=6
g=next(w for w in range(2,p) if len({pow(w,k,p) for k in range(p-1)})==p-1)
lg=np.zeros(p,dtype=np.int64)
for k in range(p-1): lg[pow(g,k,p)]=k
zN=pow(g,(p-1)//N,p); pts=[pow(zN,k,p) for k in range(N)]; ex=[pow(u,k,m) for k in range(N)]; assert sum(ex)%m==0
d=next(d for d in range(2,p) if pow(d,(p-1)//2,p)==p-1); r=next(r for r in range(2,p) if pow(r,(p-1)//3,p)!=1)
def hist(norms):
    e=np.zeros(norms[0].shape,dtype=np.int64); ok=np.ones(norms[0].shape,bool)
    for v,b in zip(norms,ex): ok&=(v!=0); e+=lg[v]*b
    h=np.bincount((e[ok]%m).ravel(),minlength=m); h[0]+=1; return [int(x) for x in h]
t=np.arange(p); h1=hist([(t-c)%p for c in pts])
X,Y=np.meshgrid(t,t,indexing='ij'); h2=hist([((X-c)**2-d*Y*Y)%p for c in pts])
A,B,C=np.meshgrid(t,t,t,indexing='ij'); h3=hist([(((A-c)**3+r*B**3+r*r*C**3-3*r*(A-c)*B*C)%p) for c in pts])
z=mp.e**(2j*mp.pi/m); worst=0
for k in [k for k in range(1,m) if gcd(k,m)==1]:
    S=[mp.fsum(h[j]*z**(k*j%m) for j in range(m)) for h in (h1,h2,h3)]
    e1=-S[0]; e2=(S[0]**2+S[1])/2; e4=p*p*e2/mp.conj(e2); e3=e4*mp.conj(e1)/p
    worst=max(worst,abs(S[2]+(e1**3-3*e1*e2+3*e3)))
print('max over all 24 units of |S_3 + p_3(e1,e2,e3)| =',mp.nstr(worst,5),'(S_3 is of size ~ %d)'%(4*p**1.5))
