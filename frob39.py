# Twin check: the curve character (1,16,22) of degree 39.  Is Frobenius a Hecke character of Q(sqrt(-39))?
import numpy as np, cmath
from sympy import primerange, primitive_root
m=39; b=(1,16,22); M=78; D=39
def reps(n):
    out=[]; Y=0
    while D*Y*Y<=4*n:
        d=4*n-D*Y*Y; s=int(round(d**.5))
        if s*s==d and (s-Y)%2==0: out.append((s,Y))
        Y+=1
    return out
from collections import Counter
stat=Counter(); bad=0
for p in primerange(2,12000):
    if p%m!=1: continue
    g=primitive_root(p); pw=np.empty(p-1,dtype=np.int64); x=1
    for k in range(p-1): pw[k]=x; x=x*g%p
    idx=np.zeros(p,dtype=np.int64); idx[pw]=np.arange(p-1)
    xs=np.arange(1,p); psi=np.exp(2j*np.pi*xs/p); J=1
    for e in b: J*=np.sum(np.exp(2j*np.pi*e*idx[xs]/m)*psi)
    J/=p                                   # three Gauss sums: |J| = p^{3/2}, expect J/p = unit * pi
    done=False
    for k in (1,2,4):
        for X,Y in reps(p**k):
            if k>1 and X%p==0 and Y%p==0: continue
            for sg in (1,-1):
                q=(J**k)/(complex(X,sg*Y*D**.5)/2); ph=cmath.phase(q)/(2*cmath.pi)*M
                if abs(ph-round(ph))+abs(abs(q)-1)<1e-6: done=True
        if done: stat[k]+=1; break
    if not done: bad+=1
print("degree 39: primes",sum(stat.values())+bad,"| Frobenius^k in Q(sqrt-39) up to a root of unity, smallest k:",dict(stat),"| fails:",bad)
