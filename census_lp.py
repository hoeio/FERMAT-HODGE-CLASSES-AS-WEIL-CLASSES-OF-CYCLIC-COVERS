# For a degree M: list classically-unexplained Hodge 6-tuples (orbit reps) and their best Fano index.
import sys, subprocess, os
from math import gcd
import fano_lp as f
from uniruled_search import canon
M=int(sys.argv[1]); d=f"dlp{M}"; os.makedirs(d,exist_ok=True)
subprocess.run(["./fermat_hodge",str(M),str(M),f"{d}/unexplained.txt",f"{d}/nopair.txt"],stdout=open(f"{d}/res.csv","w"),check=True)
reps={}
for l in open(f"{d}/unexplained.txt"):
    v=list(map(int,l.split())); reps.setdefault(canon(tuple(v[1:7]),M),0)
print("degree",M,"unexplained orbits:",len(reps),flush=True)
for a in reps:
    h40=sum(1 for t in range(1,M) if all(t*x%M for x in a) and sum(t*x%M for x in a)==M)
    if h40: continue
    s,cols,y=f.solve(a,M,8)
    if s>1: print("  FANO",a,"sum(q) =",s,[c for c,_ in cols],[str(q) for _,q in cols],flush=True)
print("done",M,flush=True)
