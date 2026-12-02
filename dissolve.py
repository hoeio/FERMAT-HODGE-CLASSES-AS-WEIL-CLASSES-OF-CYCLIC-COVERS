# For each degree m0 whose all-dimension index is 2, find an exceptional representative and test
# whether its pull-back to k*m0 (k*m0 <= 260) becomes an integer combination of algebraic blocks:
# Hodge 4-tuples, standard blocks, and all settled Hodge 6-tuples of that degree.
import sys, itertools
from math import gcd
from exceptional import setup, multiset
from lattice_check import Lattice
still_open={110:[(1,24,62,71,81,91),(1,31,55,71,81,91)],114:[(1,7,78,79,86,91),(1,13,43,72,103,110),(1,13,43,80,102,103)],
            220:[(1,62,111,142,162,182),(2,48,124,142,162,182),(2,62,110,142,162,182)],228:[(2,14,156,158,172,182),(2,26,86,144,206,220),(2,26,86,160,204,206)]}
def npfile(m): return 'nopair.txt' if m<=100 else 'd160/nopair.txt' if m<=160 else 'd200/nopair.txt' if m<=200 else 'd230/nopair.txt' if m<=230 else 'd250/nopair.txt' if m<=250 else 'd260/nopair.txt' if m<=260 else 'd280/nopair.txt'
def extras(m):
    import os
    if m>320 and os.path.exists(f'dlp{m}/nopair.txt'):
        return [tuple(map(int,l.split()))[1:7] for l in open(f'dlp{m}/nopair.txt') if l.split()[7]!='0']
    bad=set()
    for a in still_open.get(m,[]): bad|={tuple(sorted(t*x%m for x in a)) for t in range(1,m) if gcd(t,m)==1}
    return [b for b in (tuple(map(int,l.split()))[1:7] for l in open(npfile(m)) if l.startswith(f'{m} ')) if b not in bad]
def exceptional_rep(m0):
    K,L,V=setup(m0,extras(m0))
    for r in (1,2,3):
        for S in itertools.combinations(range(len(K)),r):
            for signs in itertools.product((1,-1),repeat=r-1):
                v=[sum(s*K[i][j] for s,i in zip((1,)+signs,S)) for j in range(len(K[0]))]
                if sum(map(abs,v))%2==0 and not L.contains(v): return multiset(v,m0)
    return None
if __name__=="__main__":
    for m0 in map(int,sys.argv[1:]):
        E=exceptional_rep(m0)
        if E is None: print(m0,"no exceptional class (index 1 with current blocks)",flush=True); continue
        res=[]
        for k in range(2,260//m0+1):
            m=k*m0; K,L,V=setup(m,extras(m))
            res.append((m,L.contains(V([k*x for x in E]))))
        print(m0,"rep",E,"| dissolves in:",[m for m,ok in res if ok],"| stays exceptional in:",[m for m,ok in res if not ok],flush=True)

