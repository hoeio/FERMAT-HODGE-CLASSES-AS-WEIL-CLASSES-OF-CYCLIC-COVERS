# Numerical Jacobi sums: for a Hodge character a of degree m and a prime p = 1 mod m,
# prod_i g(chi^{a_i}) / p^{w} is a root of unity.  For the exceptional class we look at which one,
# and compare with simple quadratic symbols, to identify the "sign character".
import numpy as np, sys
from sympy import primerange, primitive_root, sqrt_mod, legendre_symbol
m=70; a=(1,20,24,42,61,62); w=3
print("p   70*arg/2pi   (2/p) (3/p)  golden-ratio-is-square  5-is-4th-power  7*: -7 4th power")
for p in primerange(2,3000):
    if p%m!=1: continue
    g=primitive_root(p); idx=np.zeros(p,dtype=np.int64); x=1
    for k in range(p-1): idx[x]=k; x=x*g%p
    xs=np.arange(1,p); psi=np.exp(2j*np.pi*xs/p)
    J=1
    for e in a: J*=np.sum(np.exp(2j*np.pi*e*idx[xs]/m)*psi)
    J/=p**w
    ang=np.angle(J)/(2*np.pi)*m
    r5=sqrt_mod(5,p); phi=(1+r5)*pow(2,-1,p)%p
    q4=lambda u: int(pow(u,(p-1)//4,p)==1) if p%4==1 else -9
    print(p, round(float(ang),3), round(abs(J),6), legendre_symbol(2,p), legendre_symbol(3,p), legendre_symbol(phi,p), q4(5), q4(p-7))

# Fit J(a) = eps(p) * chi(2)^i chi(5)^j chi(7)^k with eps = +-1 and read off eps.
print("\nfitting the explicit part ...")
data=[]
for p in primerange(2,6000):
    if p%m!=1: continue
    g=primitive_root(p); idx=np.zeros(p,dtype=np.int64); x=1
    for k in range(p-1): idx[x]=k; x=x*g%p
    xs=np.arange(1,p); psi=np.exp(2j*np.pi*xs/p)
    J=1
    for e in a: J*=np.sum(np.exp(2j*np.pi*e*idx[xs]/m)*psi)
    r=int(round(float(np.angle(J/p**w)/(2*np.pi)*m)))%m
    r5=sqrt_mod(5,p); phi=(1+r5)*pow(2,-1,p)%p
    rm7=sqrt_mod(p-7,p)
    data.append((p,r,int(idx[2])%m,int(idx[5])%m,int(idx[7])%m,legendre_symbol(2,p),legendre_symbol(3,p),legendre_symbol(phi,p),legendre_symbol((1+rm7)*pow(2,-1,p)%p,p),legendre_symbol(p-1,p)))
sols=[]
for i in range(m):
    for j in range(m):
        for k in range(m):
            if all((r-i*l2-j*l5-k*l7)%35==0 for p,r,l2,l5,l7,*_ in data): sols.append((i,j,k))
print(len(data),"primes; exponent solutions mod 35-ambiguity:",len(sols), sols[:4])
if sols:
    i,j,k=sols[0]
    print("p, eps, (2/p), (3/p), golden ratio, (1+sqrt(-7))/2, (-1/p)")
    for p,r,l2,l5,l7,*sym in data:
        eps=1 if (r-i*l2-j*l5-k*l7)%70==0 else -1
        print(p,eps,*sym)

# Which product of simple symbols equals eps?  (brute force over subsets)
import itertools
from math import gcd
def is4(u,p):
    u%=p
    return 1 if pow(u,(p-1)//gcd(4,p-1),p)==1 else -1
i,j,k=sols[0]
rows=[]
for p,r,l2,l5,l7,*sym in data:
    eps=1 if (r-i*l2-j*l5-k*l7)%70==0 else -1
    r5=sqrt_mod(5,p); phi=(1+r5)*pow(2,-1,p)%p
    cand={'(2/p)':legendre_symbol(2,p),'(-1/p)':legendre_symbol(p-1,p),'(3/p)':legendre_symbol(3,p),
          'golden ratio is a square':legendre_symbol(phi,p),'5 is a 4th power':is4(5,p),'7 is a 4th power':is4(7,p),
          '-7 is a 4th power':is4(-7,p),'2 is a 4th power':is4(2,p),'35 is a 4th power':is4(35,p)}
    rows.append((eps,cand))
names=list(rows[0][1])
hits=[S for n in range(0,5) for S in itertools.combinations(names,n) if all(eps==__import__('math').prod(c[x] for x in S) for eps,c in rows)]
print("\nproducts of symbols reproducing eps on all",len(rows),"primes:",hits if hits else "none among the candidates")
