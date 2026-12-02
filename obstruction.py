# Find a parity functional phi: Z[Z/m\0] -> Z/2 with phi([x]) = phi([-x]) (so it factors through G_m mod 2),
# phi = 0 on every Hodge 4-tuple, every standard block and every Hodge 6-tuple outside the target orbit,
# and phi(target) = 1.  Such a phi is a checkable certificate that the target is not a combination
# (with any integer coefficients) of those blocks.
import sys
from math import gcd
from lattice_check import hodge4
m=int(sys.argv[1]); a=tuple(map(int,sys.argv[2:8])); npf=sys.argv[8]
h=m//2
def vec(b):                      # mod 2: [x] and [-x] have the same parity coordinate
    v=0
    for x in b:
        x%=m; k=min(x,m-x); v^=1<<(k-1)
    return v
orb={tuple(sorted(t*x%m for x in a)) for t in range(1,m) if gcd(t,m)==1}
gens=[vec(b) for b in hodge4(m)]
for p in (3,5,7,11,13,17,19):
    if m%p==0:
        for x in range(1,m):
            blk=[(x+k*m//p)%m for k in range(p)]+[(-p*x)%m]
            if 0 not in blk: gens.append(vec(blk))
for l in open(npf):
    v=list(map(int,l.split()))
    if v[0]==m and tuple(v[1:7]) not in orb: gens.append(vec(v[1:7]))
# Gaussian elimination over F_2, tracking nothing: we need phi in the annihilator of span(gens) with phi(a)=1
basis={}
def reduce(v):
    while v:
        hb=v.bit_length()-1
        if hb not in basis: return v
        v^=basis[hb]
    return 0
for g in gens:
    r=reduce(g)
    if r: basis[r.bit_length()-1]=r
t=reduce(vec(a))
print("generators:",len(gens),"rank mod 2:",len(basis),"of",h,"| target in span mod 2:",t==0)
if t:
    # build phi: choose phi(e_k)=1 for k = leading bit of reduced target, 0 on other free coordinates, solve for pivots
    lead=t.bit_length()-1
    phi=[0]*h; phi[lead]=1
    for hb in sorted(basis):       # ascending: each basis vector has leading bit hb, lower bits already assigned
        v=basis[hb]; s=0
        for k in range(hb):
            if v>>k&1: s^=phi[k]
        phi[hb]=s                  # make phi(v)=0
    assert all(sum(phi[k] for k in range(h) if g>>k&1)%2==0 for g in gens)
    assert sum(phi[k] for k in range(h) if vec(a)>>k&1)%2==1
    print("phi (as list over x=1..%d):"%h,phi)
    open(f"phi_{m}.txt","w").write(" ".join(map(str,phi)))
