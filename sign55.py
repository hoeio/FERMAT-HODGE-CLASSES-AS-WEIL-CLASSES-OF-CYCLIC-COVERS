# Is the exceptional sign of the degree-110 class the class-group character of Q(sqrt(-55))?
# For p = 1 mod 110, p is represented by x^2+xy+14y^2 (principal) or 4x^2+3xy+4y^2 (order 2 class).
import sys, itertools, numpy as np
from sympy import primerange, primitive_root
m=110; a=(1,31,55,71,81,91); bound=int(sys.argv[1]) if len(sys.argv)>1 else 30000
def principal(p):
    for y in range(0,int((4*p/55)**.5)+2):
        d=4*p-55*y*y            # (2x+y)^2 = 4p - 55y^2
        if d<0: break
        s=int(round(d**.5))
        if s*s==d and (s-y)%2==0: return 1
    return 0
rows=[]
for p in primerange(2,bound):
    if p%m!=1: continue
    g=primitive_root(p); pw=np.empty(p-1,dtype=np.int64); x=1
    for k in range(p-1): pw[k]=x; x=x*g%p
    idx=np.zeros(p,dtype=np.int64); idx[pw]=np.arange(p-1)
    xs=np.arange(1,p); psi=np.exp(2j*np.pi*xs/p); Jv=1
    for e in a: Jv*=np.sum(np.exp(2j*np.pi*e*idx[xs]/m)*psi)
    r=int(round(float(np.angle(Jv/float(p)**3)/(2*np.pi)*m)))%m
    rows.append((p,r,[int(idx[q])%m for q in (2,5,11)],principal(p),int(idx[2]%2),((p-1)//2)%2))
R=np.array([d[1] for d in rows]); Lg=np.array([d[2] for d in rows])
P=np.array([d[3] for d in rows]); T=np.array([d[4] for d in rows]); N=np.array([d[5] for d in rows])
print(len(rows),"primes; principal form represents",int(P.sum()))
hits=[]
for ex in itertools.product(range(m),repeat=3):
    res=(R-Lg@np.array(ex))%m
    if (res%55==0).all():
        eps=(res//55)%2
        for c2,c1,c0 in itertools.product((0,1),repeat=3):
            if ((eps+P+c2*T+c1*N+c0)%2==0).all(): hits.append((ex,c2,c1,c0))
print("fits  J/p^3 = chi(2)^e2 chi(5)^e5 chi(11)^e11 * (-1)^[non-principal] * (2/p)^c2 * (-1/p)^c1 * (-1)^c0 :")
for h in hits: print("  exponents",h[0],"c2,c1,c0 =",h[1:])
if not hits: print("  none")
