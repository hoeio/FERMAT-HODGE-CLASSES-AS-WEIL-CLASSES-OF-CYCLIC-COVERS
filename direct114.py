# Robustness for degree 114: how many of the sixfold orbits outside the lattice have their OWN
# two-threefold splitting (without using the lattice to pass from one orbit to another)?
import subprocess, io, contextlib
from math import gcd
from exceptional import setup
from dissolve import extras
import split44, verify_models
m=114
K,L,V=setup(m,extras(m))
tups=[tuple(map(int,l.split())) for l in subprocess.run(['./hodge8',str(m)],capture_output=True,text=True).stdout.strip().split('\n') if l.strip()]
seen=set(); reps=[]
for a in tups:
    key=min(tuple(sorted(t*x%m for x in a)) for t in range(1,m) if gcd(t,m)==1)
    if key not in seen: seen.add(key); reps.append(key)
out=[a for a in reps if not L.contains(V(a))]
ref=V([2*x for x in (1,7,13,22,28,34,40,43,46,51)])
coset=[a for a in out if L.contains([x-y for x,y in zip(V(a),ref)])]
print("orbits outside lattice:",len(out),"| in the coset of E57:",len(coset),flush=True)
direct=[]
for a in coset:
    r=split44.search(m,list(a))
    if r and r[0]>1:
        buf=io.StringIO()
        with contextlib.redirect_stdout(buf):
            ok=all(verify_models.check(m,c,[v for v,_ in cols],[q for _,q in cols]) for c,cols in ((r[1],r[5]),(r[2],r[6])))
        if ok: direct.append(a); print("   direct witness:",a,r[1],r[2],flush=True)
print("orbits in the E57 coset with a direct splitting:",len(direct),"of",len(coset))
