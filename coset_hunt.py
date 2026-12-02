# In degree M = 35k: find Hodge 6-tuples b with (i) a uniruled-quotient witness and
# (ii) [b] = k*E35 modulo the lattice of already-algebraic blocks.  Either one settles E35.
import sys
from math import gcd
import uniruled2 as u
from uniruled_search import canon
from exceptional import setup
E35=(1,3,8,16,23,28,30,31)
M=int(sys.argv[1]); k=M//35; d=sys.argv[2]
unex={}
for l in open(d+'/unexplained.txt'):
    v=list(map(int,l.split())); unex.setdefault(canon(tuple(v[1:7]),M),0)
bad={tuple(sorted(t*x%M for x in a)) for a in unex for t in range(1,M) if gcd(t,M)==1}
extra=[tuple(map(int,l.split()))[1:7] for l in open(d+'/nopair.txt')]
extra=[b for b in extra if b not in bad]
K,L,V=setup(M,extra)
vE=V([k*x for x in E35])
print("degree",M,"unexplained orbits:",len(unex),"| k*E35 already in lattice:",L.contains(vE),flush=True)
for a in unex:
    inL=L.contains(V(a)); coset=L.contains([x-y for x,y in zip(V(a),vE)])
    w=u.witness(a,M,budget=60000)
    print(a,"in L" if inL else ("EXCEPTIONAL COSET" if coset else "other coset"),"| witness:",w,flush=True)
