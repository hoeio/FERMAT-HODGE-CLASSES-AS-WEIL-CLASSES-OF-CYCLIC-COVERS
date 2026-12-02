# The sign of E68 = [b]+[5b], b=(1,9,13,49,64) mod 68, as a class-group character of Q(sqrt(-17)):
# p = 1 mod 68 is x^2+17y^2 (principal) or 2x^2+2xy+9y^2 (the class of order 2).
import itertools, numpy as np
from sympy import primerange, primitive_root
m=68; b=(1,9,13,49,64); a=b+tuple(5*x%m for x in b)
def principal(p):
    y=0
    while 17*y*y<=p:
        d=p-17*y*y; s=int(round(d**.5))
        if s*s==d: return 1
        y+=1
    return 0
rows=[]
for p in primerange(2,40000):
    if p%m!=1: continue
    g=primitive_root(p); pw=np.empty(p-1,dtype=np.int64); x=1
    for k in range(p-1): pw[k]=x; x=x*g%p
    idx=np.zeros(p,dtype=np.int64); idx[pw]=np.arange(p-1)
    xs=np.arange(1,p); psi=np.exp(2j*np.pi*xs/p); Jv=1
    for e in a: Jv*=np.sum(np.exp(2j*np.pi*e*idx[xs]/m)*psi)
    r=int(round(float(np.angle(Jv/float(p)**5)/(2*np.pi)*m)))%m
    rows.append((r,[int(idx[2])%m,int(idx[17])%m],principal(p)))
R=np.array([d[0] for d in rows]); Lg=np.array([d[1] for d in rows]); P=np.array([d[2] for d in rows])
print(len(rows),"primes; principal:",int(P.sum()))
hits=[]
for ex in itertools.product(range(m),repeat=2):
    res=(R-Lg@np.array(ex))%m
    if (res%34==0).all():
        eps=(res//34)%2
        for usep,c0 in itertools.product((0,1),repeat=2):
            if ((eps+usep*P+c0)%2==0).all(): hits.append((ex,usep,c0))
for h in hits: print("  fit: exponents of chi(2),chi(17) =",h[0],"| uses the class character:",bool(h[1]),"| constant sign:",h[2])
if not hits: print("  no fit")
# diagnosis: fit modulo 17 first, then look at the remaining 4th root of unity
sols=[ex for ex in itertools.product(range(17),repeat=2) if ((R-Lg@np.array(ex))%17==0).all()]
print("solutions mod 17:",sols)
if sols:
    ex=sols[0]
    best=None
    for e2,e17 in itertools.product(range(4),repeat=2):
        exx=np.array([(ex[0]+17*e2*13)%68 if False else 0,0])
        # choose lifts: exponent = ex mod 17, and e mod 4
        from sympy.ntheory.modular import crt
        E=[int(crt([17,4],[ex[0],e2])[0]),int(crt([17,4],[ex[1],e17])[0])]
        res=(R-Lg@np.array(E))%68
        q=(res//17)%4
        from collections import Counter
        tab=Counter(zip(q.tolist(),P.tolist()))
        print("  lifts",E,"-> (4th-root exponent, principal) counts:",dict(sorted(tab.items())))
