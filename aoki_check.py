# Check of the cycle W_d on the Fermat fourfold of degree m=5d:
#   W: e1(y)=e2(y)=0 (y_i=x_i^d, i<5),  x5^5 = eta*x0x1x2x3x4,  eta^d=-5
# 1) W lies in X (Newton identity p5 = 5 e5 mod (e1,e2))
# 2) which Hodge characters are trivial on Stab_G(W)
# 3) self-intersection vs (deg W)^2/deg X
import random, cmath
from itertools import product, combinations
from math import gcd, prod

def e(y,k): return sum(prod(c) for c in combinations(y,k))
for _ in range(100):  # Newton identity in 5 variables, exact integers
    y=[random.randint(-9,9) for _ in range(5)]
    e1,e2,e3,e4,e5=(e(y,k) for k in range(1,6))
    assert sum(v**5 for v in y)==e1**5-5*e1**3*e2+5*e1*e2**2+5*e1**2*e3-5*e2*e3-5*e1*e4+5*e5
# numeric point of W for d=5: solve e1=e2=0 for y3,y4 given y0..y2, then check Fermat equation
d=5; y=[complex(random.gauss(0,1),random.gauss(0,1)) for _ in range(3)]
s=-sum(y); q=-(e(y,2)+s*sum(y))            # y3+y4=s, y3*y4=q
r=cmath.sqrt(s*s-4*q); y+= [(s+r)/2,(s-r)/2]
assert abs(e(y,1))<1e-9 and abs(e(y,2))<1e-9
x=[v**(1/d) for v in y]; x5=((-5)**(1/d+0j)*prod(x))**(1/5)
print("W in X, residual:", abs(sum(v**(5*d) for v in x)+x5**(5*d)))

print("m  d  chars_trivial_on_Stab  Hodge  standard  nonstandard_Hodge  primitive_norm  norm_per_std_char")
for d in range(2,21):
    m=5*d; U=[t for t in range(1,m) if gcd(t,m)==1]
    hod=std=n=0
    for b in range(1,d):
        if (5*b)%m==0: continue
        for k in product(range(5),repeat=5):
            if sum(k)%5: continue
            a=[(-b+d*ki)%m for ki in k]+[5*b%m]
            if 0 in a: continue
            n+=1
            if all(sum(t*v%m for v in a)==3*m for t in U):
                hod+=1; std+=len(set(k))==5
    prim=10*d*d*(12*d*d-10*d)-(10*d*d)**2//(5*d)   # W.W - (degW)^2/degX
    print(m,d,n,hod,std,hod-std,prim, prim/std if std and hod==std else "-")

# --- even d: separate the unit-b part by pushing W_d forward to W_{d/f} (Moebius inversion) ---
print("\nm  d  nonstandard Hodge chars with gcd(b,d)=1   norm of unit-b part   per character")
N=lambda d: 120*d**3*(d-1)
def mu(n):
    r=1; p=2
    while p*p<=n:
        if n%p==0:
            n//=p
            if n%p==0: return 0
            r=-r
        p+=1
    return -r if n>1 else r
for d in range(2,21):
    m=5*d; U=[t for t in range(1,m) if gcd(t,m)==1]
    bad=cnt=0
    for b in range(1,d):
        if gcd(b,d)!=1: continue
        for k in product(range(5),repeat=5):
            if sum(k)%5: continue
            a=[(-b+d*ki)%m for ki in k]+[5*b%m]
            if 0 in a: continue
            if all(sum(t*v%m for v in a)==3*m for t in U):
                if len(set(k))==5: cnt+=1
                else: bad+=1
    P=sum(mu(f)*f**3*N(d//f) for f in range(1,d+1) if d%f==0)
    print(m,d,bad,P,P/cnt if cnt else "-")
