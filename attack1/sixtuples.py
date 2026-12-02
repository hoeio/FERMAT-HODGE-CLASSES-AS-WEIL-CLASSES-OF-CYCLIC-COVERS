# attack1 round 2: enumeration after thm:ex (one free unit orbit of a cyclic index-4 subgroup, N>=4, plus 6-N fixed exponents)
from math import gcd
from fractions import Fraction
from itertools import combinations
def units(m): return [t for t in range(1,m) if gcd(t,m)==1]
def hodge(a,m):
    return sum(a)%m==0 and all(sum(Fraction(t*x%m,m) for x in a)==3 for t in units(m))
tot={}; allS=set()
for m in range(3,400):
    U=units(m); phi=len(U)
    if phi%4 or not 4<=phi//4<=6: continue
    N=phi//4; found=set()
    for u in U:
        H=set(); x=1
        while x not in H: H.add(x); x=x*u%m
        if len(H)!=N: continue
        fix=[x for x in range(1,m) if all(x*h%m==x for h in H)]
        for e in U:
            orb=sorted({e*h%m for h in H})
            for F in combinations(fix,6-N):
                a=tuple(sorted(orb+list(F)))
                if len(set(a))==6 and hodge(a,m): found.add(a)
    if found: tot[m]=len(found)
print(tot, sum(tot.values()))
# breakdown: is -1 in H ?  count per degree with -1 not in H
tot2={}
for m in range(3,100):
    U=units(m); phi=len(U)
    if phi%4 or not 4<=phi//4<=6: continue
    N=phi//4; found=set()
    for u in U:
        H=set(); x=1
        while x not in H: H.add(x); x=x*u%m
        if len(H)!=N or (m-1) in H: continue
        fix=[x for x in range(1,m) if all(x*h%m==x for h in H)]
        for e in U:
            orb=sorted({e*h%m for h in H})
            for F in combinations(fix,6-N):
                a=tuple(sorted(orb+list(F)))
                if len(set(a))==6 and hodge(a,m): found.add(a)
    if found: tot2[m]=len(found)
print('-1 not in H:',tot2,sum(tot2.values()))
