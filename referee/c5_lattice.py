# Referee C5: exact (integer) membership of the six-tuples in the lattice of exceptional.setup(m,[]), and which generators are needed.
import sys, itertools; sys.path.insert(0,'..')
from math import gcd
from lattice_check import Lattice, vec, hodge4
def primes(n): return [p for p in range(2,n+1) if n%p==0 and all(p%q for q in range(2,p))]
def build(m,ps):
    h=m//2; L=Lattice(h+1)
    if m%2==0: e=[0]*(h+1); e[h]=2; L.add(e)
    for b in hodge4(m): L.add(vec(b,m))
    for p in ps:
        for x in range(1,m):
            blk=[(x+k*m//p)%m for k in range(p)]+[(-p*x)%m]
            if 0 not in blk: L.add(vec(blk,m))
    return L
for m,a in ((33,(1,4,16,25,31,22)),(66,(1,25,31,37,49,55)),(84,(1,25,37,43,67,79)),(39,(1,14,16,22,29,35)),(78,(1,29,35,53,55,61)),(78,(1,25,43,49,55,61)),(126,(1,65,67,71,79,95)),(110,(1,31,71,81,91,55))):
    U=[t for t in range(1,m) if gcd(t,m)==1]
    assert all(sum(t*x%m for x in a)==3*m for t in U)
    odd=[p for p in primes(m) if p>2]
    res=[("surfaces only",build(m,[]).contains(vec(a,m)))]
    for p in odd: res.append(("+p=%d blocks"%p,build(m,[p]).contains(vec(a,m))))
    res.append(("all",build(m,odd).contains(vec(a,m))))
    zs=[S for r in (2,3) for S in itertools.combinations(range(6),r) if sum(a[i] for i in S)%m==0]
    print(m,a,res,"| zero-sum pairs/triples:",[tuple(a[i] for i in S) for S in zs])
