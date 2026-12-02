# Frobenius on the level-one piece V(b), b=(1,16,26,31,36) mod 55, of H^3: is it a Hecke character of Q(sqrt(-55))?
# For p = 1 mod 55 with p = x^2+xy+14y^2, pi = x + y(1+sqrt(-55))/2.  Claim: J(b)/p = (root of unity) * pi or its conjugate.
# For p in the non-principal class, 4p = X^2 + 55 Y^2 has no solution; then J(b)^2/p^2 = root of unity * generator of P^2.
import numpy as np, cmath
from sympy import primerange, primitive_root
m=55; b=(1,16,26,31,36); M=110
def reps(n):                      # all (X,Y), X,Y>0 same parity, with X^2+55Y^2 = 4n
    out=[]; Y=0
    while 55*Y*Y<=4*n:
        d=4*n-55*Y*Y; s=int(round(d**.5))
        if s*s==d and (s-Y)%2==0: out.append((s,Y))
        Y+=1
    return out
good=bad=0; rows=[]
for p in primerange(2,60000):
    if p%m!=1: continue
    g=primitive_root(p); pw=np.empty(p-1,dtype=np.int64); x=1
    for k in range(p-1): pw[k]=x; x=x*g%p
    idx=np.zeros(p,dtype=np.int64); idx[pw]=np.arange(p-1)
    xs=np.arange(1,p); psi=np.exp(2j*np.pi*xs/p); J=1
    for e in b: J*=np.sum(np.exp(2j*np.pi*e*idx[xs]/m)*psi)
    J/=p**2                        # 5 Gauss sums, |J| = p^{5/2}; expect J/p^2 = unit * pi, |pi| = sqrt p
    r1=reps(p); k=1
    if not r1: r1=reps(p*p); k=2   # non-principal: compare squares
    best=None
    for X,Y in r1:
        if k==2 and X%p==0 and Y%p==0: continue
        for sg in (1,-1):
            pi=complex(X,sg*Y*55**.5)/2
            q=(J**k)/pi; ph=cmath.phase(q)/(2*cmath.pi)*M
            err=abs(ph-round(ph))+abs(abs(q)-1)
            if best is None or err<best[0]: best=(err,int(round(ph))%M,X,sg*Y,k)
    if best[0]<1e-6: good+=1
    else: bad+=1
    rows.append((p,)+best)
print("primes:",len(rows),"| J(b)/p^2 is (root of unity) x (element of norm p in Q(sqrt-55)):",good,"| fails:",bad)
for r in rows[:8]: print("  p=%d err=%.1e root=zeta110^%d  pi=(%d%+d sqrt-55)/2  power=%d"%r)
