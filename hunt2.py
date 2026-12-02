# In degree M = k*m0: find Hodge 6-tuples with a weighted Fano model (sum q > 1) that are equivalent,
# modulo classically algebraic blocks, to the pull-back of the exceptional class of degree m0.
import sys, subprocess, os
from math import gcd
import fano_lp as f
from uniruled_search import canon
from exceptional import setup
REF={44:(3,7,11,18,23,35,39,40),52:(1,5,9,12,37,45,49,50),51:(1,4,7,19,24,34,37,40,43,46),55:(2,6,7,17,21,32,41,46,51,52),57:(1,7,13,22,28,34,40,43,46,51)}
M=int(sys.argv[1]); m0=int(sys.argv[2]); k=M//m0; d=f"dlp{M}"; os.makedirs(d,exist_ok=True)
if not os.path.exists(f"{d}/nopair.txt"):
    subprocess.run(["./fermat_hodge",str(M),str(M),f"{d}/unexplained.txt",f"{d}/nopair.txt"],stdout=open(f"{d}/res.csv","w"),check=True)
reps={}
for l in open(f"{d}/unexplained.txt"):
    v=list(map(int,l.split())); reps.setdefault(canon(tuple(v[1:7]),M),0)
print("degree",M,"unexplained orbits:",len(reps),flush=True)
expl=[tuple(map(int,l.split()))[1:7] for l in open(f'{d}/nopair.txt') if l.split()[7]!='0']
K,L,V=setup(M,expl); vr=V([k*x for x in REF[m0]])
print("reference outside classical lattice:",not L.contains(vr),flush=True)
for a in reps:
    if not L.contains([x-y for x,y in zip(V(a),vr)]): continue
    h40=sum(1 for t in range(1,M) if all(t*x%M for x in a) and sum(t*x%M for x in a)==M)
    s,cols,y=f.solve(a,M,8)
    print("  EQUIVALENT 6-tuple",a,"h40 =",h40,"sum(q) =",s,"FANO" if s>1 else "",[c for c,_ in cols] if s>1 else "",flush=True)
print("done",M,flush=True)
