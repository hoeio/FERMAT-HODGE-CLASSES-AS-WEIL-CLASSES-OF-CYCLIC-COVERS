# Twin of sign55.py: the degree-39 class (1,16,22,7,34,37), algebraic by Lefschetz (1,1).
# Is its sign also the class-group character of its field, Q(sqrt(-39))?
import itertools, numpy as np
from sympy import primerange, primitive_root
m=39; a=(1,16,22,7,34,37); M=78; D=39
def principal(p):
    Y=0
    while D*Y*Y<=4*p:
        d=4*p-D*Y*Y; s=int(round(d**.5))
        if s*s==d and (s-Y)%2==0: return 1
        Y+=1
    return 0
rows=[]
for p in primerange(2,14000):
    if p%m!=1: continue
    g=primitive_root(p); pw=np.empty(p-1,dtype=np.int64); x=1
    for k in range(p-1): pw[k]=x; x=x*g%p
    idx=np.zeros(p,dtype=np.int64); idx[pw]=np.arange(p-1)
    xs=np.arange(1,p); psi=np.exp(2j*np.pi*xs/p); Jv=1
    for e in a: Jv*=np.sum(np.exp(2j*np.pi*e*idx[xs]/m)*psi)
    r=int(round(float(np.angle(Jv/float(p)**3)/(2*np.pi)*M)))%M
    rows.append((p,r,[int(idx[q])%M for q in (3,13)],principal(p),int(idx[2]%2),((p-1)//2)%2))
R=np.array([d[1] for d in rows]); Lg=np.array([d[2] for d in rows])
P=np.array([d[3] for d in rows]); T=np.array([d[4] for d in rows]); N=np.array([d[5] for d in rows])
print(len(rows),"primes; principal:",int(P.sum()))
hits=[]
for ex in itertools.product(range(m),repeat=2):
    res=(R-2*(Lg@np.array(ex)))%M
    if (res%39==0).all():
        eps=(res//39)%2
        for usep,c2,c1,c0 in itertools.product((0,1),repeat=4):
            if ((eps+usep*P+c2*T+c1*N+c0)%2==0).all(): hits.append((ex,usep,c2,c1,c0))
for h in hits: print("  fit: exponents of chi(3),chi(13) =",h[0],"| uses class character:",bool(h[1]),"| (2/p),(-1/p),const:",h[2:])
if not hits: print("  no fit")
