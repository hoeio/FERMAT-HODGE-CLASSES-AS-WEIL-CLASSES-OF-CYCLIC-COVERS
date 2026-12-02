# E68 twin check: Frobenius on b=(1,9,13,49,64) mod 68 should be a Hecke character of Q(sqrt(-17)).
import numpy as np, cmath
from sympy import primerange, primitive_root
from collections import Counter
m=68; b=(1,9,13,49,64); M=68; D=17
def reps(n):
    out=[]; Y=0
    while D*Y*Y<=n:
        d=n-D*Y*Y; s=int(round(d**.5))
        if s*s==d: out.append((s,Y))
        Y+=1
    return out
stat=Counter(); bad=0
for p in primerange(2,40000):
    if p%m!=1: continue
    g=primitive_root(p); pw=np.empty(p-1,dtype=np.int64); x=1
    for k in range(p-1): pw[k]=x; x=x*g%p
    idx=np.zeros(p,dtype=np.int64); idx[pw]=np.arange(p-1)
    xs=np.arange(1,p); psi=np.exp(2j*np.pi*xs/p); J=1
    for e in b: J*=np.sum(np.exp(2j*np.pi*e*idx[xs]/m)*psi)
    J/=p**2; done=False
    for k in (1,2):
        for X,Y in reps(p**k):
            if k>1 and X%p==0 and Y%p==0: continue
            for sg in (1,-1):
                q=(J**k)/complex(X,sg*Y*D**.5); ph=cmath.phase(q)/(2*cmath.pi)*M
                if abs(ph-round(ph))+abs(abs(q)-1)<1e-6: done=True
        if done: stat[k]+=1; break
    if not done: bad+=1
print("degree 68: primes",sum(stat.values())+bad,"| Frobenius^k in Q(sqrt-17) up to a root of unity, smallest k:",dict(stat),"| fails:",bad)
