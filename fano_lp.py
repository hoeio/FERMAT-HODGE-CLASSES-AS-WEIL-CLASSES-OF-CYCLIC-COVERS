# Best possible "Fano index" of a monomial quotient carrying V(a):
#   maximise sum(q)  subject to  sum_v q_v * v = (1,...,1),  q >= 0,
# over exponent vectors v >= 0 with a.v = 0 mod m.  A basic optimum uses <= 6 vectors (the columns
# of an exponent matrix E, weights q).  sum(q) > 1 means the weighted hypersurface has negative
# canonical class.  Upper bound: sum(q) <= min weight of t*a over t with t*a nowhere zero.
import sys, itertools
from fractions import Fraction as F
import numpy as np
def hilbert(a,m,bound):
    a=np.array(a); G=np.array(list(itertools.product(range(bound+1),repeat=6)),dtype=np.int64)
    V=sorted((tuple(int(x) for x in v) for v in G[(G@a)%m==0] if v.any()),key=lambda v:(sum(v),max(v)))
    mins=[]; 
    for v in V:
        if not any(all(x<=y for x,y in zip(u,v)) for u in mins): mins.append(v)
    return mins
def solve(a,m,bound=9):
    from math import gcd
    V=hilbert(a,m,bound)
    unit=[tuple((m//gcd(a[i],m)) if j==i else 0 for j in range(6)) for i in range(6)]
    V=[v for v in V if v not in unit]+unit
    basis=list(range(len(V)-6,len(V)))
    def inv(B):
        n=6; A=[[F(B[i][j]) for j in range(n)]+[F(int(i==j)) for j in range(n)] for i in range(n)]
        for c in range(n):
            p=next(r for r in range(c,n) if A[r][c]!=0); A[c],A[p]=A[p],A[c]
            A[c]=[x/A[c][c] for x in A[c]]
            for r in range(n):
                if r!=c and A[r][c]!=0: A[r]=[x-A[r][c]*y for x,y in zip(A[r],A[c])]
        return [row[n:] for row in A]
    for it in range(500):
        B=[[V[basis[j]][i] for j in range(6)] for i in range(6)]     # columns = basis vectors
        Bi=inv(B)
        q=[sum(Bi[j][i] for i in range(6)) for j in range(6)]         # B q = 1
        y=[sum(Bi[j][i] for j in range(6)) for i in range(6)]         # y = 1^T B^{-1}
        red=[(1-sum(y[i]*v[i] for i in range(6)),k) for k,v in enumerate(V) if k not in basis]
        best=max(red)
        if best[0]<=0: break
        k=best[1]; d=[sum(Bi[j][i]*V[k][i] for i in range(6)) for j in range(6)]
        ratios=[(q[j]/d[j],j) for j in range(6) if d[j]>0]
        if not ratios: break
        basis[min(ratios)[1]]=k
    return sum(q),[(V[basis[j]],q[j]) for j in range(6)],y
if __name__=="__main__":
    m=int(sys.argv[1]); a=tuple(map(int,sys.argv[2:8])); b=int(sys.argv[8]) if len(sys.argv)>8 else 9
    s,cols,y=solve(a,m,b)
    wmin=min(sum(t*x%m for x in a)//m for t in range(1,m) if all(t*x%m for x in a))
    print(m,a,"max sum(q) =",s,"=",round(float(s),4),"| upper bound (min weight):",wmin)
    for v,q in cols: print("    column",v,"weight",q)
    print("    dual certificate y =",[str(v) for v in y])
