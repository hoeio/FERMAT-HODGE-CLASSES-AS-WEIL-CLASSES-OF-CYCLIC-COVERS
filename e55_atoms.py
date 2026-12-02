# All level-one threefold characters (5-tuples) of degree m whose CM type is the character of Q(sqrt(-55)),
# i.e. whose Hodge structure is that of an elliptic curve with CM by Q(sqrt(-55)).  For each: smallest weight of
# a multiple (duality bound for the Fano LP), then the LP itself.  One uniruled case would settle E55.
import sys, itertools
from math import gcd
from fractions import Fraction as F
from fano_lp_n import solve
m=int(sys.argv[1]); U=[t for t in range(1,m) if gcd(t,m)==1]
leg=lambda t,p: 1 if pow(t,(p-1)//2,p)==1 else -1
chi=lambda t: leg(t,5)*leg(t,11)
cand=[x for x in range(1,m) if (m//gcd(x,m))%55==0]         # entries of order divisible by 55 (necessary, see report)
res={}
for x in cand: res.setdefault(x%m,x)
found=[]
for q in itertools.combinations_with_replacement(cand,4):
    e=(-sum(q))%m
    if e<q[-1] or e not in res: continue
    b=q+(e,)
    s=None; ok=True
    for t in U:
        w=sum(t*x%m for x in b)//m
        if w not in (2,3): ok=False; break
        v=(w==2)==(chi(t)==1)
        if s is None: s=v
        elif s!=v: ok=False; break
    if ok: found.append(b)
print("degree",m,": level-one 5-tuples with CM type chi_{-55}:",len(found),flush=True)
orbs={}
for b in found: orbs.setdefault(min(tuple(sorted(t*x%m for x in b)) for t in U),b)
print("Galois orbits:",len(orbs),flush=True)
win=[]
for b in sorted(orbs):
    mw=min((F(sum(t*x%m for x in b),m),t) for t in range(1,m))
    line="  %s  min weight of a multiple: %s at t=%d"%(b,mw[0],mw[1])
    if mw[0]>1:
        s,cols=solve(b,m,int(sys.argv[2]) if len(sys.argv)>2 else 6)
        line+="  LP sum(q) = %s"%s
        if s>1: win.append((b,s,cols)); line+="   <-- UNIRULED CANDIDATE"
    print(line,flush=True)
print("candidates with sum(q) > 1:",len(win))
for b,s,cols in win: print(b,s,cols)
