# Same analysis for the degree-33 class, as a control: it dissolves in degree 66, so its sign
# character should be an ordinary quadratic symbol of 2 (up to symbols already present in degree 33).
import numpy as np, itertools
from sympy import primerange, primitive_root
m=33; a=(1,4,16,22,25,31); w=3
data=[]
for p in primerange(2,30000):
    if p%(2*m)!=1: continue
    g=primitive_root(p); pw=np.empty(p-1,dtype=np.int64); x=1
    for k in range(p-1): pw[k]=x; x=x*g%p
    idx=np.zeros(p,dtype=np.int64); idx[pw]=np.arange(p-1)
    xs=np.arange(1,p); psi=np.exp(2j*np.pi*xs/p); Jv=1
    for e in a: Jv*=np.sum(np.exp(2j*np.pi*e*idx[xs]/m)*psi)
    r=int(round(float(np.angle(Jv/float(p)**w)/(2*np.pi)*2*m)))%(2*m)      # in units of 1/66
    z=pow(g,(p-1)//m,p)
    data.append((r,int(idx[3]),int(idx[11]),int(idx[2]),[int(idx[(1-pow(z,k,p))%p]%2) for k in range(1,m)]))
print(len(data),"primes p = 1 mod 66")
sols=[(i,j) for i in range(m) for j in range(m) if all((r-2*i*l3-2*j*l11)%33==0 for r,l3,l11,l2,_ in data)]
print("explicit-part exponents:",sols[:3])
i,j=sols[0]
eps=[((r-2*i*l3-2*j*l11)%66)//33 for r,l3,l11,l2,_ in data]
print("eps == (2/p) on all primes:",all(e==l2%2 for e,(r,l3,l11,l2,_) in zip(eps,data)), "| eps trivial:",not any(eps))
from sympy import legendre_symbol
ps=[p for p in primerange(2,30000) if p%(2*m)==1]
for name,f in (("(-1/p)",lambda p,d: (p-1)//2%2),("(2/p)(-1/p)",lambda p,d:(d[3]+(p-1)//2)%2)):
    print("eps ==",name,":",all(e==f(p,d) for e,p,d in zip(eps,ps,data)))
# cyclotomic fit over GF(2)
A=[d[4]+[d[3]%2,(p-1)//2%2,e] for e,p,d in zip(eps,ps,data)]; n=len(A[0])-1; rk=0; piv=[]
for c in range(n):
    q=next((t for t in range(rk,len(A)) if A[t][c]),None)
    if q is None: continue
    A[rk],A[q]=A[q],A[rk]
    for t in range(len(A)):
        if t!=rk and A[t][c]: A[t]=[x^y for x,y in zip(A[t],A[rk])]
    piv.append(c); rk+=1
ok=all(not row[-1] for row in A[rk:])
print("cyclotomic fit: rank",rk,"consistent:",ok, "solution k's:",[piv[t]+1 for t in range(rk) if A[t][-1]] if ok else None,"(33 = (2/p), 34 = (-1/p))")
