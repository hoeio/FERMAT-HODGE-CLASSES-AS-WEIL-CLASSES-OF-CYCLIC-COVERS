# Tool 8 (sixfold classes via two uniruled threefolds).
# An 8-tuple a split as b' ⊔ c' (four entries each, beta = -sum(b') != 0) identifies V(a) with
# V(b)⊗V(c), b = (b',beta), c = (c',-beta) characters of Fermat threefolds.  If both minimal
# threefold quotients are uniruled, then H^3 of each is supported on a divisor through an algebraic
# correspondence (Bloch-Srinivas), so the Hodge class comes from a (1,1)-class on a product of two
# surfaces and is algebraic (Lefschetz).  Uniruledness is tested by the weighted Fano criterion.
import sys, itertools, subprocess
from math import gcd
import fano_lp_n as F
def wmin(c,m): 
    ws=[sum(t*x%m for x in c)//m for t in range(1,m) if all(t*x%m for x in c)]
    return min(ws) if ws else None
def search(m,a):
    best=None
    for S in itertools.combinations(range(8),4):
        if 0 not in S: continue
        b=[a[i] for i in S]; c=[a[i] for i in range(8) if i not in S]
        beta=(-sum(b))%m
        if beta==0: continue
        b=tuple(b+[beta]); c=tuple(c+[(m-beta)%m])
        if wmin(b,m)==1 or wmin(c,m)==1: continue          # holomorphic 3-form: not uniruled
        sb,cb=F.solve(b,m,10); sc,cc=F.solve(c,m,10)
        tag="BOTH FANO" if sb>1 and sc>1 else ""
        if best is None or min(sb,sc)>best[0]: best=(min(sb,sc),b,c,sb,sc,cb,cc)
        if tag: return best
    return best
if __name__=="__main__":
    m=int(sys.argv[1]); reps=[eval(l)[1] for l in subprocess.run(['python3','exceptional.py',str(m)],capture_output=True,text=True).stdout.strip().split('\n')]
    for a in reps:
        if len(a)!=8: continue
        r=search(m,a)
        if r is None: print(m,a,"every split has a holomorphic 3-form"); continue
        print(m,a,"best split:",r[1],r[2],"indices",r[3],r[4],"=",round(float(r[3]),3),round(float(r[4]),3),"BOTH FANO" if r[0]>1 else "",flush=True)
        if r[0]>1:
            print("    model b:",r[5]); print("    model c:",r[6]); break
