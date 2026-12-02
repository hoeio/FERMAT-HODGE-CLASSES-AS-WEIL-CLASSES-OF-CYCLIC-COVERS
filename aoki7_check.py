# Same construction for p=7 on the Fermat sixfold of degree m=7d (needed as an 8-element block):
#   W: e1(y)=e2(y)=e3(y)=0 (y_i=x_i^d, i<7),  x7^7 = eta*x0...x6,  eta^d=-7     (p7 = 7 e7 mod (e1,e2,e3))
import random, sys
from itertools import product, combinations, permutations
from math import gcd, prod
from fractions import Fraction
def e(y,k): return sum(prod(c) for c in combinations(y,k))
# Newton identity check: p7 - 7 e7 vanishes when e1=e2=e3=0 (exact, rational points)
for _ in range(20):
    y=[Fraction(random.randint(-5,5)) for _ in range(4)]
    # choose last three as roots of a cubic so that e1=e2=e3=0?  simpler: verify via Newton recursion
    es=[1]+[Fraction(random.randint(-3,3)) if k>3 else 0 for k in range(1,8)]   # e1=e2=e3=0, e4..e7 random
    p=[0]*8
    for k in range(1,8):
        p[k]=sum((-1)**(i-1)*es[i]*p[k-i] for i in range(1,k))+(-1)**(k-1)*k*es[k]
    assert p[7]==7*es[7]
def c3(d):   # coefficient of h^3 in (1+dh)(1+2dh)(1+3dh)(1+7h)/(1+7dh)
    num=[1]
    for a in (d,2*d,3*d,7):
        num=[ (num[i] if i<len(num) else 0)+a*(num[i-1] if i>=1 else 0) for i in range(len(num)+1)]
    inv=[(-7*d)**i for i in range(4)]
    return sum(num[i]*inv[3-i] for i in range(4))
N=lambda d: 42*d**3*c3(d)-(42*d**3)**2//(7*d)
def mu(n):
    r=1;p=2
    while p*p<=n:
        if n%p==0:
            n//=p
            if n%p==0: return 0
            r=-r
        p+=1
    return -r if n>1 else r
print("m d  nonstandard Hodge chars (unit b)  norm of unit-b part  per standard char")
for d in map(int,sys.argv[1:]):
    m=7*d; U=[t for t in range(1,m) if gcd(t,m)==1]
    bad=cnt=0
    for b in range(1,d):
        if gcd(b,d)!=1: continue
        for k in product(range(7),repeat=6):
            k=k+((-sum(k))%7,)
            a=[(-b+d*ki)%m for ki in k]+[7*b%m]
            if 0 in a or sum(a)!=4*m: continue
            if all(sum(t*v%m for v in a)==4*m for t in U):
                if len(set(k))==7: cnt+=1
                else: bad+=1
    P=sum(mu(f)*f**5*N(d//f) for f in range(1,d+1) if d%f==0)
    print(m,d,bad,P,Fraction(P,cnt) if cnt else "-")
