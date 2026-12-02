# Is the sign character of the degree-70 exceptional class a quadratic symbol of a cyclotomic number?
# Fit eps(P) = prod_{k in S} ((1 - z^k)/p) * (2/p)^a (-1/p)^b over GF(2), with z = image of zeta_70 mod P.
import numpy as np
from sympy import primerange, primitive_root, legendre_symbol
m=70; a=(1,20,24,42,61,62); w=3; I,J_,K=16,25,14
rows=[]; 
for p in primerange(2,45000):
    if p%m!=1: continue
    g=primitive_root(p); idx=np.zeros(p,dtype=np.int64)
    pw=np.empty(p-1,dtype=np.int64); x=1
    for k in range(p-1): pw[k]=x; x=x*g%p
    idx[pw]=np.arange(p-1)
    xs=np.arange(1,p); psi=np.exp(2j*np.pi*xs/p)
    Jv=1
    for e in a: Jv*=np.sum(np.exp(2j*np.pi*e*idx[xs]/m)*psi)
    r=int(round(float(np.angle(Jv/float(p)**w)/(2*np.pi)*m)))%m
    eps=0 if (r-I*idx[2]-J_*idx[5]-K*idx[7])%70==0 else 1
    assert (r-I*idx[2]-J_*idx[5]-K*idx[7])%35==0
    row={}
    for sgn,name in ((1,'z'),(-1,'zinv')):
        z=pow(g,((p-1)//m)*sgn%(p-1),p)
        row[name]=[int(idx[(1-pow(z,k,p))%p]%2) for k in range(1,m)]+[int(idx[2]%2),int(idx[p-1]%2),int(idx[3]%2)]
    rows.append((eps,row))
print(len(rows),"primes")
def solve(name):
    A=[r[name]+[e] for e,r in rows]; n=len(A[0])-1; piv=[]; rk=0
    for c in range(n):
        p_=next((i for i in range(rk,len(A)) if A[i][c]),None)
        if p_ is None: continue
        A[rk],A[p_]=A[p_],A[rk]
        for i in range(len(A)):
            if i!=rk and A[i][c]: A[i]=[x^y for x,y in zip(A[i],A[rk])]
        piv.append(c); rk+=1
    consistent=all(not row[-1] for row in A[rk:])
    sol=[piv[i]+1 for i in range(rk) if A[i][-1]] if consistent else None
    return rk,consistent,sol
for name in ('z','zinv'):
    rk,ok,sol=solve(name)
    print(name,": rank",rk,"of",72,"unknowns; consistent with",len(rows),"equations:",ok)
    if ok: print("   eps = product of quadratic symbols of (1 - zeta^k) for k in",[k for k in sol if k<=69],"and extras",[{70:'(2/p)',71:'(-1/p)',72:'(3/p)'}[k] for k in sol if k>69])
