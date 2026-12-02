# Reduction S (stable decomposition).  If a ⊔ (pairs x,-x) splits into blocks that are each
# known-algebraic Hodge characters (4-blocks: Hodge on the Fermat surface, Lefschetz;
# 6-blocks: already settled characters on the fourfold), then V(a) is algebraic: the product
# class is algebraic on a higher Fermat variety and V(a) is recovered by a correspondence.
# Shapes tried:  (2|4) -> 4-block + 6-block,  (3|3) -> 6-block + 6-block,  (2|2|2) -> three 4-blocks.
# Iterated to a fixpoint (newly settled characters become 6-blocks).
import sys, re, ast, itertools
from math import gcd
from functools import reduce
from collections import defaultdict
neg=lambda E,m: tuple(sorted(m-x for x in E))
def orbit(a,m): return {tuple(sorted(t*x%m for x in a)) for t in range(1,m) if gcd(t,m)==1}

rows=defaultdict(list)
for l in open('orbits2.txt'):
    m=int(l.split()[0]); a=ast.literal_eval(re.search(r'\(.*?\)',l).group()); n=int(re.search(r'multisets=(\d+)',l).group(1)); st=l.split()[8]
    if st=='OPEN' and m%5==0 and reduce(gcd,a+(m,))==1 and m//5 not in (2,6,12):
        d=m//5
        for i in range(6):   # Hasse-Davenport shape (x,x+d,..,x+4d,-5x): settled by the cycle W_d (aoki_check.py)
            o=[a[k] for k in range(6) if k!=i]
            if len(set(o))==5 and len({v%d for v in o})==1 and (a[i]+5*o[0])%m==0: st='aoki-cycle'
    rows[m].append([a,n,st])
nopair=defaultdict(list)
for l in open('nopair.txt'):
    v=list(map(int,l.split())); nopair[v[0]].append(tuple(v[1:7]))

OPEN={}   # m -> set of open multisets
for m0,reps in {70:[(1,20,24,42,61,62)],110:[(1,24,62,71,81,91),(1,31,55,71,81,91)],114:[(1,7,78,79,86,91),(1,13,43,72,103,110),(1,13,43,80,102,103)],140:[(2,40,48,84,122,124)]}.items():
    OPEN[m0]=set().union(*[orbit(a,m0) for a in reps])
log=open('orbits3.txt','w')
for m in sorted(rows):
    U=[t for t in range(1,m) if gcd(t,m)==1]
    # inherit from lower degree for imprimitive characters
    for r in rows[m]:
        g=reduce(gcd,r[0]+(m,))
        if g>1 and r[2]=='OPEN' and tuple(x//g for x in r[0]) not in OPEN.get(m//g,set()):
            r[2]='inherited'
    op=set()
    for a,n,st in rows[m]:
        if st=='OPEN': op|=orbit(a,m)
    # 4-blocks
    ext2=defaultdict(set)
    for a0 in range(1,m):
        for a1 in range(a0,m):
            for a2 in range(a1,m):
                a3=2*m-a0-a1-a2
                if a3<a2 or a3>=m: continue
                b=(a0,a1,a2,a3)
                if all(sum(t*x%m for x in b)==2*m for t in U):
                    for i,j in itertools.combinations(range(4),2):
                        ext2[tuple(sorted((b[i],b[j])))].add(tuple(sorted(b[k] for k in range(4) if k not in (i,j))))
    changed=True
    while changed:
        changed=False
        e4=defaultdict(set); e3=defaultdict(set)
        for b in nopair[m]:
            if b in op: continue
            for S in itertools.combinations(range(6),4):
                e4[tuple(b[i] for i in S)].add(tuple(b[i] for i in range(6) if i not in S))
            for S in itertools.combinations(range(6),3):
                e3[tuple(b[i] for i in S)].add(tuple(b[i] for i in range(6) if i not in S))
        for r in rows[m]:
            a,n,st=r[:3]
            if st!='OPEN': continue
            w=None
            for S in itertools.combinations(range(6),2):          # (2|4)
                A1=tuple(a[i] for i in S); A2=tuple(a[i] for i in range(6) if i not in S)
                for E in ext2.get(A1,()):
                    if neg(E,m) in e4.get(A2,()): w=("2|4",A1+E,A2+neg(E,m)); break
                if w: break
            if not w:
                for S in itertools.combinations(range(6),3):      # (3|3)
                    A1=tuple(a[i] for i in S); A2=tuple(a[i] for i in range(6) if i not in S)
                    for E in e3.get(A1,()):
                        if neg(E,m) in e3.get(A2,()): w=("3|3",A1+E,A2+neg(E,m)); break
                    if w: break
            if not w:                                              # (2|2|2)
                idx=list(range(6))
                for p in itertools.permutations(idx):
                    if p[0]>p[1] or p[2]>p[3] or p[4]>p[5] or not p[0]<p[2]<p[4]: continue
                    A=[tuple(sorted((a[p[2*i]],a[p[2*i+1]]))) for i in range(3)]
                    for E1 in ext2.get(A[0],()):
                        for E2 in ext2.get(A[1],()):
                            for i in (0,1):
                                for j in (0,1):
                                    if (E1[i]+E2[j])%m==0:
                                        E3=tuple(sorted((m-E1[1-i],m-E2[1-j])))
                                        if E3 in ext2.get(A[2],()): w=("2|2|2",A[0]+E1,A[1]+E2,A[2]+E3)
                    if w: break
            if w:
                r[2]='stable'; r.append(w); op-=orbit(a,m); changed=True
    OPEN[m]=op
    for r in rows[m]: log.write(f"{m} {r[0]} multisets={r[1]} {r[2]} {r[3] if len(r)>3 else ''}\n")
    c=defaultdict(int)
    for a,n,st in (x[:3] for x in rows[m]): c[st]+=n
    print(m,dict(c),flush=True)
