# Tool 7: smooth cubic hypersurfaces of Klein/Fermat/chain type in P^7 (sixfolds) and P^9 (eightfolds).
# Esnault-Levine-Viehweg: a cubic in P^n has CH_l = Q for l <= floor(n/3) - 1, so (Bloch-Srinivas,
# Laterveer, Paranjape) Hodge classes of degree 2p are algebraic for p <= floor(n/3) + 1:
# cubic sixfolds (p=3) and cubic eightfolds (p=4) qualify.
# Enumerate the Hodge characters living on such a cubic and compare with an exceptional class.
import sys, itertools
import sympy as sp
from math import gcd
from exceptional import setup
def block(kind,n):
    E=sp.zeros(n,n)
    for i in range(n):
        if kind=='loop': E[i,i]=2; E[i,(i+1)%n]=1
        else:                                   # chain x1^2 x2 + ... + x_{n-1}^2 x_n + x_n^3
            if i<n-1: E[i,i]=2; E[i,i+1]=1
            else: E[i,i]=3
    return E
def characters(blocks,M):
    E=sp.diag(*[block(k,n) for k,n in blocks]); n=E.shape[0]
    G=(M*E.inv())
    assert all(x.is_integer for x in G), "M not a multiple of the exponent"
    gens=[tuple(int(x)%M for x in G.row(i)) for i in range(n)]
    seen={tuple([0]*n)}; frontier=list(seen)
    while frontier:
        new=[]
        for a in frontier:
            for g in gens:
                b=tuple((x+y)%M for x,y in zip(a,g))
                if b not in seen: seen.add(b); new.append(b)
        frontier=new
    U=[t for t in range(1,M) if gcd(t,M)==1]
    return [a for a in seen if all(a) and sum(a)%M==0 and all(2*sum(t*x%M for x in a)==n*M for t in U)]
def run(M,blocks,ref,k,npf):
    ch=characters(blocks,M)
    extra=[tuple(map(int,l.split()))[1:7] for l in open(npf) if l.startswith(f'{M} ')]
    K,L,V=setup(M,extra)
    vr=V([k*x for x in ref])
    out=[a for a in ch if not L.contains(V(a))]
    eq=[a for a in out if L.contains([x-y for x,y in zip(V(a),vr)])]
    print("degree",M,"cubic",blocks,": Hodge characters",len(ch),"| outside lattice",len(out),"| reference outside lattice:",not L.contains(vr),"| EQUIVALENT TO REFERENCE:",len(eq),eq[:1],flush=True)
if __name__=="__main__":
    which=sys.argv[1]
    if which=='44':
        run(132,[('loop',5),('chain',3)],(2,3,7,11,31,39,40,43),3,'d160/nopair.txt')
    if which=='51':
        for bl in ([('loop',8),('loop',2)],[('loop',8),('chain',1),('chain',1)],[('loop',8),('chain',2)]):
            try: run(255,bl,(1,4,7,19,24,34,37,40,43,46),5,'d260/nopair.txt')
            except AssertionError as e: print(bl,e,flush=True)
