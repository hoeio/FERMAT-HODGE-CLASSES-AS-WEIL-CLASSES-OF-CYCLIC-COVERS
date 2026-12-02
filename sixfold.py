# Sixfold census for a degree m whose all-dimension index was 2:
#   enumerate all pair-free Hodge 8-tuples, find those outside the lattice of known blocks,
#   try tool 8 on them (two uniruled threefold pieces), and report whether the exceptional class is reached.
import sys, subprocess, itertools
from math import gcd
from exceptional import setup, multiset
from dissolve import extras
import split44, verify_models
from fractions import Fraction as F
m=int(sys.argv[1]); m0=int(sys.argv[2]) if len(sys.argv)>2 else None
REF={51:(1,4,7,19,24,34,37,40,43,46),55:(2,6,7,17,21,32,41,46,51,52),57:(1,7,13,22,28,34,40,43,46,51),65:(8,9,13,14,15,20,23,28,33,34,48,49,53,54,59,60),68:(3,7,8,12,15,23,35,55,59,62,63,66),69:(5,8,11,14,17,20,23,44,47,53,54,56,65,66),76:(3,4,7,11,15,18,19,26,39,59,63,64,67,68,71,74),77:(3,5,12,13,24,27,34,38,40,45,47,56,62,68,69,73),85:(2,4,7,9,12,14,17,19,24,29,40,52,55,57,65,69,72,74,75,77,80,82),87:(3,7,12,16,19,24,25,28,31,43,45,58,60,61,64,67,70,76,79,82),91:(6,9,11,13,14,16,18,27,32,37,39,44,48,53,55,58,65,70,74,76,79,81,83,84),92:(3,7,10,11,12,19,23,30,31,47,70,71,75,79,83,84,86,87),93:(5,6,12,17,20,21,23,24,29,32,47,65,68,71,74,78,80,83,86,89),95:(10,12,17,19,20,22,24,29,30,32,34,39,49,57,62,67,69,70,72,74,77,79,87,89)}
K,L,V=setup(m,extras(m))
# an exceptional representative (any length)
E=None
for r in (1,2,3):
    for S in itertools.combinations(range(len(K)),r):
        for signs in itertools.product((1,-1),repeat=r-1):
            v=[sum(s*K[i][j] for s,i in zip((1,)+signs,S)) for j in range(len(K[0]))]
            if sum(map(abs,v))%2==0 and not L.contains(v): E=v; break
        if E: break
    if E: break
if E is None: print(m,"index already 1"); sys.exit()
import os
out=open(f'h8_{m}/all.txt').read().strip().split('\n') if os.path.exists(f'h8_{m}/all.txt') else subprocess.run(['./hodge8',str(m)],capture_output=True,text=True).stdout.strip().split('\n')
tups=[tuple(map(int,l.split())) for l in out if l.strip()]
seen=set(); reps=[]
for a in tups:
    key=min(tuple(sorted(t*x%m for x in a)) for t in range(1,m) if gcd(t,m)==1)
    if key not in seen: seen.add(key); reps.append(key)
outside=[a for a in reps if not L.contains(V(a))]
print(m,"pair-free Hodge 8-tuples:",len(tups),"orbits:",len(reps),"outside the lattice:",len(outside),flush=True)
settled=0
import io, contextlib
for a in outside:
    if L.contains(V(a)): settled+=1; continue          # became reachable through earlier additions
    r=split44.search(m,list(a))
    if r and r[0]>1:
        buf=io.StringIO()
        with contextlib.redirect_stdout(buf):
            ok=all(verify_models.check(m,c,[v for v,_ in cols],[q for _,q in cols]) for c,cols in ((r[1],r[5]),(r[2],r[6])))
        print("   ",a,"split",r[1],r[2],"indices",r[3],r[4],"| model checks:",ok,flush=True)
        if ok:
            settled+=1
            for t in range(1,m):
                if gcd(t,m)==1: L.add(V([t*x%m for x in a]))
print(m,"8-tuples settled by tool 8 (directly or through the lattice):",settled,"of",len(outside),"| exceptional class now in lattice:",L.contains(E),flush=True)
if m0:
    k=m//m0; vr=V([k*x for x in REF[m0]])
    print(m,"PULL-BACK OF THE DEGREE-%d EXCEPTIONAL CLASS NOW IN LATTICE:"%m0,L.contains(vr),flush=True)
