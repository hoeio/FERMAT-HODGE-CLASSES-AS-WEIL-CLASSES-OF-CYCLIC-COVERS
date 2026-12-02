# Among mod-2 functionals that vanish on all generators, look for those depending only on gcd(x,m)
# (i.e. on the order of x), and report which separate the exceptional class.
import sys, itertools
from math import gcd
from lattice_check import hodge4
def run(m,targets,npf,std=(3,5,7,11,13,17,19)):
    h=m//2
    orb=set()
    for a in targets: orb|={tuple(sorted(t*x%m for x in a)) for t in range(1,m) if gcd(t,m)==1}
    blocks=[list(b) for b in hodge4(m)]
    for p in std:
        if m%p==0:
            for x in range(1,m):
                blk=[(x+k*m//p)%m for k in range(p)]+[(-p*x)%m]
                if 0 not in blk: blocks.append(blk)
    for l in open(npf):
        v=list(map(int,l.split()))
        if v[0]==m and tuple(v[1:7]) not in orb: blocks.append(v[1:7])
    divs=[d for d in range(1,m) if m%d==0]
    # functional phi_S(b) = #{entries with gcd(x,m) in S} mod 2
    good=[]
    for r in range(1,len(divs)+1):
        for S in itertools.combinations(divs,r):
            Sset=set(S)
            if all(sum(gcd(x,m) in Sset for x in b)%2==0 for b in blocks):
                good.append((S,[sum(gcd(x,m) in Sset for x in a)%2 for a in targets]))
    print("degree",m,": blocks",len(blocks),"| gcd-type parity invariants (set of gcds, value on targets):")
    for S,val in good:
        if any(val): print("   gcd in",S,"-> orders",[m//d for d in S],"values on exceptional classes:",val)
    if not any(any(v) for _,v in good): print("   none separates the targets;",len(good),"invariants vanish on everything")
run(70,[(1,20,24,42,61,62)],'nopair.txt')
run(110,[(1,24,62,71,81,91),(1,31,55,71,81,91)],'d160/nopair.txt')
run(114,[(1,7,78,79,86,91),(1,13,43,72,103,110),(1,13,43,80,102,103)],'d160/nopair.txt')
