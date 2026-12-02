# Tool 7 (cubic eightfolds).  The Klein-type cubic
#     x0^2 x1 + x1^2 x2 + x2^2 x3 + x3^2 x4 + x4^2 x0  +  y0^2 y1 + y1^2 y2 + y2^2 y3 + y3^2 y0  +  z^3 = 0
# in P^9 is smooth, and its diagonal symmetry group has exponent 165 = 3*5*11.  Cubic eightfolds have
# CH_0, CH_1, CH_2 = Q (Esnault-Levine-Viehweg), so their (4,4)-classes are algebraic.
# Which Hodge 10-tuples of degree 165 live on it, and is one of them the exceptional class E55?
import itertools
from math import gcd
from exceptional import setup
M=165; U=[t for t in range(1,M) if gcd(t,M)==1]
l5=[pow(16,j,33) for j in range(5)]; l4=[pow(7,j,15) for j in range(4)]
assert all((2*l5[(j+1)%5]+l5[j])%33==0 for j in range(5)) and all((2*l4[(j+1)%4]+l4[j])%15==0 for j in range(4))
chars=[]
for t in range(33):
    for s in range(15):
        for u in range(3):
            b=[5*(t*x%33) for x in l5]+[11*(s*x%15) for x in l4]+[55*u]
            if 0 in [x%M for x in b] or sum(b)%M: continue
            b=[x%M for x in b]
            if all(sum(v*x%M for x in b)==5*M for v in U): chars.append(tuple(b))
print("Hodge characters on the cubic eightfold:",len(chars))
expl=[tuple(map(int,l.split()))[1:7] for l in open('dlp165/nopair.txt')]      # all Hodge 6-tuples of degree 165 are settled
K,L,V=setup(M,expl)
E55=[3*x for x in (2,6,7,17,21,32,41,46,51,52)]; vE=V(E55)
print("3*E55 in lattice of known blocks:",L.contains(vE))
out=[b for b in chars if not L.contains(V(b))]
print("cubic characters outside the lattice:",len(out))
eq=[b for b in out if L.contains([x-y for x,y in zip(V(b),vE)])]
print("of which equivalent to E55:",len(eq), eq[:2])
