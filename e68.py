# E68 through the E55 lens: the threefold character b=(1,9,13,49,64) of degree 68.
from math import gcd
import itertools
from exceptional import setup
from dissolve import extras
from sixfold_ref import REF
from sympy import jacobi_symbol
m=68; b=(1,9,13,49,64); U=[t for t in range(1,m) if gcd(t,m)==1]
w=lambda t: sum(t*x%m for x in b)//m
print("sum mod 68:",sum(b)%m,"| weights:",sorted({w(t) for t in U}))
for D in (-4,-17*4,-17,17,-8,8):
    try:
        if all((w(t)==w(1))==(jacobi_symbol(D%t,t)==1) for t in U): print("type = Kronecker character of discriminant",D)
    except Exception: pass
stab=[t for t in U if tuple(sorted(t*x%m for x in b))==tuple(sorted(b))]
print("multipliers permuting b:",stab)
print("multiples of weight 1 (non-zero entries):",[(t,tuple(t*x%m for x in b)) for t in range(1,m) if all(t*x%m for x in b) and w(t)==1])
K,L,V=setup(m,extras(m)); ref=REF[m]
seen=set(); rows=[]
for t in U:
    key=tuple(sorted(t*x%m for x in b))
    if key in seen: continue
    seen.add(key)
    if w(t)!=w(1):
        v=[x+y for x,y in zip(V(b),V([t*x%m for x in b]))]
        inl=L.contains(v); eq=L.contains([x-y for x,y in zip(v,V(ref))])
        rows.append((t,inl,eq,t%4,jacobi_symbol(t%17,17)))
print("V(b)xV(tb):  t, in lattice, equals E68 mod lattice, t mod 4, (t/17)")
for r in rows: print("   ",r)
# small invariant monomials
vs=[v for v in itertools.product(range(8),repeat=5) if 0<sum(v)<=7 and sum(x*y for x,y in zip(v,b))%m==0 and sum(1 for x in v if x)<=2]
print("invariant monomials with <=2 variables, degree <=7:",vs)
