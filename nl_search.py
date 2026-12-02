# Voisin-type mechanism in Fermat terms (REPORT, ninth session).
# Fermat fourfold Y of degree N in x0..x5; X = {x5 = 0} is the Fermat threefold.  Lam = group of characters generated
# by a Hodge 6-tuple a and beta = (b,0), b the open threefold character.  K = common kernel.  Family: K-invariant
# hypersurfaces sum x_i^N + sum s_u x^u with x5 | x^u (so X stays fixed).  W = Y_s/K.
#   D5  = number of such monomials (characters in Lam with residues summing to N, r5 >= 1, not in the Jacobian ideal)
#   N4  = number of characters in Lam of weight 4 with non-zero entries  (= h^{1,3}(W))
# First-order Hodge locus of the class of a (all conjugates): one linear equation per weight-4 character c,
# involving s_u for u = c - t*a.  "good" directions: u with t*a + u = t''*beta (variation lands in the open piece).
# Report: dimension of the tangent space, whether equations are independent (then the locus is smooth of that
# dimension), and whether some tangent vector has a non-zero good component.
import sys, itertools, random, numpy as np
from math import gcd
from fractions import Fraction as F
def analyse(N,a,b,rng,need_lp=True):
    beta=tuple(b)+(0,)
    U=[t for t in range(1,N) if gcd(t,N)==1]
    Lam=set()
    for i in range(N):
        for j in range(N):
            Lam.add(tuple((i*x+j*y)%N for x,y in zip(a,beta)))
    mons=[r for r in Lam if sum(r)==N and r[5]>=1 and max(r)<N-1]
    w4=[r for r in Lam if all(r) and sum(r)==4*N]
    if not mons: return None
    ta={tuple(t*x%N for x in a):t for t in U}
    tb={tuple(t*x%N for x in beta) for t in U}
    col={u:k for k,u in enumerate(mons)}
    M=np.zeros((len(w4),len(mons)))
    for i,c in enumerate(w4):
        for u,k in col.items():
            d=tuple((x-y)%N for x,y in zip(c,u))
            if d in ta: M[i,k]=rng.uniform(0.5,2)*rng.choice([-1,1])
    good=[k for u,k in col.items() if any(tuple((x+y)%N for x,y in zip(tt,u)) in tb for tt in ta)]
    rank=np.linalg.matrix_rank(M) if len(w4) else 0
    kerdim=len(mons)-rank
    goodok=False
    if good and kerdim>0:
        if rank==0: goodok=True
        else:
            # is some good coordinate non-zero on the kernel?  rank of M with a good column removed drops <=> column not in... test via null space
            _,s,vt=np.linalg.svd(M); ns=vt[rank:]
            goodok=bool((np.abs(ns[:,good])>1e-8).any())
    return dict(D5=len(mons),N4=len(w4),rank=int(rank),kerdim=int(kerdim),ngood=len(good),goodok=goodok,lam=len(Lam))
def hodge6(N,a):
    return all(sum(t*x%N for x in a)==3*N for t in range(1,N) if gcd(t,N)==1)
if __name__=="__main__":
    N=int(sys.argv[1]); b=tuple(map(int,sys.argv[2:7])); trials=int(sys.argv[7]); rng=random.Random(int(sys.argv[8]) if len(sys.argv)>8 else 0)
    stats=[]; best=[]
    for _ in range(trials):
        kind=rng.choice(['pairs','pairs','mix'])
        x,y,z=[rng.randrange(1,N) for _ in range(3)]
        a=[x,N-x,y,N-y,z,N-z]
        rng.shuffle(a); a=tuple(a)
        bb=list(b); rng.shuffle(bb); t=rng.choice([t for t in range(1,N) if gcd(t,N)==1]); bb=tuple(t*v%N for v in bb)
        r=analyse(N,a,bb,rng)
        if r is None: continue
        stats.append(r)
        if r['goodok']: best.append((r['kerdim'],a,bb,r))
    print("N",N,"b",b,"| trials with monomials:",len(stats),"| with a tangent direction into the open piece:",len(best))
    best.sort(key=lambda z:-z[0])
    for k,a,bb,r in best[:8]: print("   a =",a,"beta =",bb+(0,),r)
