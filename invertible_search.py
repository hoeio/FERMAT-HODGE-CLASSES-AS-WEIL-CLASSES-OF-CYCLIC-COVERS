# Uniruled quotients from invertible polynomials (Kreuzer-Skarke atomic types).
# W = sum over i of x_i^{alpha_i} * x_{next(i)}  (or x_i^{alpha_i} at the end of a chain / Fermat),
# where the "next" map forms disjoint chains and loops on the six indices.  W is quasi-smooth,
# and {W = 0} in weighted projective space carries V(a) iff, for every variable j,
#     alpha_j * a_j + a_{pred(j)} = 0  (mod m)        (pred(j) = the i with next(i) = j, if any).
# With weights q solving  E q = 1,  {W=0} is a (log terminal) Fano variety iff  sum(q) > 1;
# it is then rationally connected, so its (2,2)-classes are algebraic.
import sys, itertools
from fractions import Fraction
from math import gcd
def solve_alpha(aj,ap,m):
    # smallest alpha >= 1 with alpha*aj + ap = 0 mod m (ap = 0 if no predecessor)
    for al in range(1,m+1):
        if (al*aj+ap)%m==0: return al
    return None
def structures(n=6):
    # a structure = permutation sigma (next map) + a set of "cut" positions: i in cut means monomial i has no next
    for sigma in itertools.permutations(range(n)):
        cycles=[]; seen=set()
        for i in range(n):
            if i in seen: continue
            c=[i]; seen.add(i); j=sigma[i]
            while j!=i: c.append(j); seen.add(j); j=sigma[j]
            cycles.append(c)
        opts=[]
        for c in cycles:
            if len(c)==1: opts.append([(c[0],)])               # Fermat (cut)
            else: opts.append([()]+[(x,) for x in c])          # loop, or chain ending at x
        for choice in itertools.product(*opts):
            cut={x for ch in choice for x in ch}
            yield sigma,cut
def search(a,m):
    best=None
    for sigma,cut in structures():
        nxt={i:sigma[i] for i in range(6) if i not in cut}
        pred={v:k for k,v in nxt.items()}
        alpha=[]
        for j in range(6):
            al=solve_alpha(a[j], a[pred[j]] if j in pred else 0, m)
            if al is None: break
            alpha.append(al)
        else:
            # solve E q = 1: row i: alpha_i q_i + q_next(i) = 1
            # chains: solve from the end; loops: solve linear cycle
            M=[[Fraction(0)]*6 for _ in range(6)]
            for i in range(6):
                M[i][i]+=alpha[i]
                if i in nxt: M[i][nxt[i]]+=1
            # gaussian elimination
            A=[row+[Fraction(1)] for row in M]; ok=True
            for col in range(6):
                p=next((r for r in range(col,6) if A[r][col]!=0),None)
                if p is None: ok=False; break
                A[col],A[p]=A[p],A[col]
                A[col]=[v/A[col][col] for v in A[col]]
                for r in range(6):
                    if r!=col and A[r][col]!=0: A[r]=[x-A[r][col]*y for x,y in zip(A[r],A[col])]
            if not ok: continue
            q=[A[i][6] for i in range(6)]
            if min(q)<=0: continue
            s=sum(q)
            if best is None or s>best[0]: best=(s,alpha,nxt,q)
    return best
if __name__=="__main__":
    m=int(sys.argv[1]); a=tuple(map(int,sys.argv[2:8])); b=search(a,m)
    if b: print(m,a,"best sum of weights =",b[0],"=",float(b[0]),"FANO" if b[0]>1 else "not Fano","| exponents",b[1],"next",b[2])
    else: print(m,a,"no invertible model")
