# Threefold characters with five entries of exact order f, all in the kernel of the quadratic character of
# discriminant D = -f, and Hodge type equal to that character (an elliptic curve with CM by Q(sqrt D)).
import sys, itertools
from math import gcd
from sympy import jacobi_symbol
def chi(D,t):
    s=1
    while t%2==0: t//=2; s*=(1 if D%8 in (1,7) else -1)
    return s*jacobi_symbol(D%t,t) if t>1 else s
for f in map(int,sys.argv[1:]):
    D=-f; m=f; U=[t for t in range(1,m) if gcd(t,m)==1]; S=[t for t in U if chi(D,t)==1]; Sset=set(S); orbs={}
    for q in itertools.combinations_with_replacement(S,4):
        e=(-sum(q))%m
        if e<q[-1] or e not in Sset: continue
        b=q+(e,); ok=True
        for t in U:
            w=sum(t*x%m for x in b)//m
            if w!=(2 if chi(D,t)==1 else 3): ok=False; break
        if ok: orbs.setdefault(min(tuple(sorted(t*x%m for x in b)) for t in U),b)
    print("discriminant",D,": threefold characters of elliptic type:",len(orbs))
    for b in orbs:
        ws=[(sum(t*x%m for x in b)//m,t) for t in range(1,m) if all(t*x%m for x in b)]
        st=[t for t in U if tuple(sorted(t*x%m for x in b))==tuple(sorted(b))]
        print("   ",b,"| permuted by",st,"| smallest weight of a multiple:",min(ws))
