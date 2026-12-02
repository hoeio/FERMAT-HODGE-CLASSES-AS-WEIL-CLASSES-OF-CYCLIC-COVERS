# Weil classes for K=Q(sqrt(-55)) and Q(sqrt(-11)) on the level-one piece of the threefold character
# b=(1,16,26,31,36) mod 55 (abelian fourfold with CM by Q(zeta5,sqrt(-11))): are they in the lattice?
from math import gcd
from exceptional import setup
m=55; K,L,V=setup(m)
U=[t for t in range(1,m) if gcd(t,m)==1]
leg=lambda t,p: 1 if pow(t,(p-1)//2,p)==1 else -1
w=lambda b,t: sum(t*x%m for x in b)//m
for b in [(1,16,26,31,36)]+[tuple(sorted(x*s%m for s in (1,16,26,31,36))) for x in (2,3,4,6)]:
    if sum(b)%m: continue
    print("b",b,"weights",sorted({w(b,t) for t in U}))
    for name,H in (("Q(sqrt-11)",[t for t in U if leg(t,11)==1]),("Q(sqrt-55)",[t for t in U if leg(t,5)*leg(t,11)==1])):
        reps={}
        for t in H: reps.setdefault(tuple(sorted(t*x%m for x in b)),t)
        ts=sorted(reps.values())
        hodge=all(sum(w(b,s*t) for t in ts)*2==5*len(ts) for s in U)
        v=[sum(c) for c in zip(*[V([t*x%m for x in b]) for t in ts])]
        print("  ",name,"cosets",ts,"Hodge:",hodge,"zero:",not any(v),"in lattice:",L.contains(v))
