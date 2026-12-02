# Sign character of a Hodge 6-tuple a of degree m (general version of sign_units.py).
import sys, itertools, numpy as np
from math import gcd
from sympy import primerange, primitive_root, primefactors
m=int(sys.argv[1]); a=tuple(map(int,sys.argv[2:8])); bound=int(sys.argv[8]) if len(sys.argv)>8 else 40000
qs=primefactors(m); w=3; data=[]
for p in primerange(2,bound):
    if p%m!=1 or p%2==0: continue
    g=primitive_root(p); pw=np.empty(p-1,dtype=np.int64); x=1
    for k in range(p-1): pw[k]=x; x=x*g%p
    idx=np.zeros(p,dtype=np.int64); idx[pw]=np.arange(p-1)
    xs=np.arange(1,p); psi=np.exp(2j*np.pi*xs/p); Jv=1
    for e in a: Jv*=np.sum(np.exp(2j*np.pi*e*idx[xs]/m)*psi)
    M=m if m%2==0 else 2*m
    r=int(round(float(np.angle(Jv/float(p)**w)/(2*np.pi)*M)))%M
    z=pow(g,(p-1)//m,p)
    data.append((p,r,[int(idx[q])%M for q in qs],[int(idx[(1-pow(z,k,p))%p]%2) for k in range(1,m)]+[int(idx[2]%2),((p-1)//2)%2]))
M=m if m%2==0 else 2*m; half=M//2; step=M//m
R=np.array([d[1] for d in data]); Lg=np.array([d[2] for d in data])
sol=None
for ex in itertools.product(range(m),repeat=len(qs)):
    if ((R-step*(Lg@np.array(ex)))%half==0).all(): sol=ex; break
print(len(data),"primes; explicit part exponents for",qs,":",sol)
eps=[int(((r-step*sum(e*l for e,l in zip(sol,lg)))%M)//half) for p,r,lg,_ in data]
A=[d[3]+[e] for d,e in zip(data,eps)]; n=len(A[0])-1; rk=0; piv=[]
for c in range(n):
    q=next((t for t in range(rk,len(A)) if A[t][c]),None)
    if q is None: continue
    A[rk],A[q]=A[q],A[rk]
    for t in range(len(A)):
        if t!=rk and A[t][c]: A[t]=[x^y for x,y in zip(A[t],A[rk])]
    piv.append(c); rk+=1
ok=all(not row[-1] for row in A[rk:])
print("eps trivial:",not any(eps),"| cyclotomic fit rank",rk,"consistent:",ok,"| k's:",[piv[t]+1 for t in range(rk) if A[t][-1]] if ok else None,f"({m} = (2/p), {m+1} = (-1/p))")
# Is the Jacobi sum "elementary": J/p^w = chi(q1)^e1 ... chi(qr)^er * chi(-1)^c exactly?
# (Exponents are only determined up to quarter/half periods, so try all such shifts.)
q=4 if M%4==0 else 2
chim1=np.array([((d[0]-1)//m)%2 for d in data])
hit=[]
for delta in itertools.product(range(q),repeat=len(qs)):
    ex=np.array(sol)*step+np.array(delta)*(M//q)
    for c in (0,1):
        if ((R-Lg@ex-half*c*chim1)%M==0).all(): hit.append((tuple(int(v)%M for v in ex),c))
print("elementary description chi(q)^e chi(-1)^c:",hit[:2] if hit else "NONE -> genuinely exceptional sign")
