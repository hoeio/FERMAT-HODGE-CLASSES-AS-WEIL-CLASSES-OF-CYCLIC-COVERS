# Toric K3 fibrations of the degree-55 threefold (quintic model): base directions s in the character lattice
# (s = k*b + 55*n, sum 0) whose fibre polytope has exactly one interior lattice point.
import itertools, numpy as np, sys
from math import gcd
from k3fib import interior_classes
m=int(sys.argv[1]); b=tuple(map(int,sys.argv[2:7])); found=[]; tried=0
seen=set()
for k in range(m):
    base=[(k*x)%m for x in b]
    for n in itertools.product((-2,-1,0,1),repeat=5):
        s=tuple(base[i]+m*n[i] for i in range(5))
        if sum(s)!=0 or not any(s): continue
        g=0
        for v in s: g=gcd(g,abs(v))
        if max(abs(v) for v in s)>m: continue
        key=min(s,tuple(-v for v in s))
        if key in seen: continue
        seen.add(key); tried+=1
        C=interior_classes(m,b,s,nrange=range(-3,5))
        if len(C)==1: found.append((s,k))
print("degree",m,"| base directions tried:",tried,"| fibrations with fibres of geometric genus 1:",len(found))
for s,k in found[:20]: print("   s =",s,"(character multiple k = %d;"%k,"fixed by the order-11 subgroup:",k%11==0 if m==55 else k%2==0,")")
