# Which relations of degree 78 produce the twin's gluing class?  L0 = lattice of the standard blocks only
# (x, x+m/p, ..., -p x) for p | m (p = 2 gives the duplication 4-tuples).  Then add Hodge 4-tuples one by one.
from math import gcd
from lattice_check import Lattice, vec, hodge4
from index_check import primes
m=78; h=m//2
V=lambda b:(vec(b,m)[1:]+[0]*h)[:h]
L0=Lattice(h); e=[0]*h; e[h-1]=2; L0.add(e)
for p in primes(m):
    for x in range(1,m):
        blk=[(x+k*m//p)%m for k in range(p)]+[(-p*x)%m]
        if 0 not in blk: L0.add(V(blk))
b=(1,16,22); cls=[2*x%m for x in b]+[2*7*x%m for x in b]
print("twin class",sorted(cls),"in lattice of standard blocks (p=2,3,13):",L0.contains(V(cls)))
exc=[q for q in hodge4(m) if not L0.contains(V(q))]
U=[t for t in range(1,m) if gcd(t,m)==1]
orbs={min(tuple(sorted(t*x%m for x in q)) for t in U) for q in exc}
print("Hodge 4-tuples of degree 78 outside the standard lattice:",len(exc),"in",len(orbs),"Galois orbits:",sorted(orbs)[:12])
L1=Lattice(h); [L1.add(v) for v in L0.piv.values()]
for q in sorted(orbs):
    for t in U: L1.add(V([t*x%m for x in q]))
    print("  after adding the orbit of",q,": twin class in lattice:",L1.contains(V(cls)))
    if L1.contains(V(cls)): break
# control: with [39] itself and all 4-tuples containing 39 or a zero-sum pair added, but not the orbit of (1,32,61,62)
L2=Lattice(h); [L2.add(v) for v in L0.piv.values()]; e=[0]*h; e[h-1]=1; L2.add(e)
rest=[q for q in exc if min(tuple(sorted(t*x%m for x in q)) for t in U)!=(1,32,61,62)]
for q in rest: L2.add(V(q))
print("with every other Hodge 4-tuple of degree 78 (", len(rest),") but not that orbit: twin class in lattice:",L2.contains(V(cls)))
print("orbit of (1,32,61,62) has",len({tuple(sorted(t*x%m for x in (1,32,61,62))) for t in U}),"elements; weights:",{sum(t*x%m for x in (1,32,61,62))//m for t in U})
