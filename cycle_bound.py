# Lower bound for the degree of any equation of a cycle representing E55 on the Fermat fourfold of degree 110.
# If Z is an algebraic surface on X and P a polynomial of degree e vanishing on Z, then for every Q
#   int_Z res(P Q Omega / F^3) = 0.
# On monomials the integral is (non-zero constant) x (component of [Z] on the eigenline of that monomial) when the
# exponent vector +1 is a Hodge character, and 0 otherwise.  Consequence (see report): if [Z] has a non-zero component
# on the E55 orbit {t a}, every monomial x^alpha of P either divides no x^(t a - 1), or
#   e >= (1/2) * min over Hodge characters c' != t a of || t a - c' ||_1 .
import sys, itertools, numpy as np
from math import gcd
m=int(sys.argv[1]); a=tuple(map(int,sys.argv[2:8])); E=int(sys.argv[8]) if len(sys.argv)>8 else 8
U=np.array([t for t in range(1,m) if gcd(t,m)==1],dtype=np.int64)
rng=np.arange(-E,E+1,dtype=np.int64)
G=np.array(np.meshgrid(*[rng]*5,indexing='ij')).reshape(5,-1).T
G=np.concatenate([G,-G.sum(axis=1,keepdims=True)],axis=1)
G=G[(np.abs(G).sum(axis=1)<=2*E)&(np.abs(G).sum(axis=1)>0)]
print("perturbations with half-norm <=",E,":",len(G),flush=True)
best={}
for t in U:
    c=np.array([t*x%m for x in a],dtype=np.int64)
    C=c[None,:]+G
    ok=((C>=1)&(C<=m-1)).all(axis=1); C=C[ok]; Gk=G[ok]
    for u in U:
        C_u=(C*u)%m
        keep=(C_u.sum(axis=1)==3*m)
        C=C[keep]; Gk=Gk[keep]
        if not len(C): break
    if len(C):
        h=np.abs(Gk).sum(axis=1)//2; i=int(np.argmin(h)); best[int(t)]=(int(h[i]),tuple(int(v) for v in C[i]))
vals=sorted(set(v[0] for v in best.values()))
print("units t with a Hodge character within half-distance",E,":",len(best),"of",len(U))
if best:
    D=min(v[0] for v in best.values()); tt=[t for t,v in best.items() if v[0]==D][:3]
    print("minimum half-distance D =",D,"e.g. t =",tt[0],": t*a =",tuple(tt[0]*x%m for x in a),"-> nearest Hodge character",best[tt[0]][1])
else: print("no other Hodge character within half-distance",E,"of any conjugate: D >",E)
