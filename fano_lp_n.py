# Fano-index LP for characters of any length (sixfolds, eightfolds, ...): informational.
import sys, itertools
from fractions import Fraction as F
from math import gcd
import numpy as np
def solve(a,m,bound):
    n=len(a); A=np.array(a)
    G=np.array(list(itertools.product(range(bound+1),repeat=n)),dtype=np.int64)
    V=sorted((tuple(int(x) for x in v) for v in G[(G@A)%m==0] if v.any()),key=lambda v:(sum(v),max(v)))
    mins=[]
    for v in V:
        if not any(all(x<=y for x,y in zip(u,v)) for u in mins): mins.append(v)
    unit=[tuple((m//gcd(a[i],m)) if j==i else 0 for j in range(n)) for i in range(n)]
    V=[v for v in mins if v not in unit]+unit
    basis=list(range(len(V)-n,len(V)))
    def inv(B):
        Aug=[[F(B[i][j]) for j in range(n)]+[F(int(i==j)) for j in range(n)] for i in range(n)]
        for c in range(n):
            p=next(r for r in range(c,n) if Aug[r][c]!=0); Aug[c],Aug[p]=Aug[p],Aug[c]
            Aug[c]=[x/Aug[c][c] for x in Aug[c]]
            for r in range(n):
                if r!=c and Aug[r][c]!=0: Aug[r]=[x-Aug[r][c]*y for x,y in zip(Aug[r],Aug[c])]
        return [row[n:] for row in Aug]
    for it in range(400):
        B=[[V[basis[j]][i] for j in range(n)] for i in range(n)]; Bi=inv(B)
        q=[sum(Bi[j][i] for i in range(n)) for j in range(n)]; y=[sum(Bi[j][i] for j in range(n)) for i in range(n)]
        red=max((1-sum(y[i]*v[i] for i in range(n)),k) for k,v in enumerate(V) if k not in basis)
        if red[0]<=0: break
        d=[sum(Bi[j][i]*V[red[1]][i] for i in range(n)) for j in range(n)]
        ratios=[(q[j]/d[j],j) for j in range(n) if d[j]>0]
        if not ratios: break
        basis[min(ratios)[1]]=red[1]
    return sum(q),[(V[basis[j]],q[j]) for j in range(n) if q[j]>0]
if __name__=="__main__":
    m=int(sys.argv[1]); bound=int(sys.argv[2]); a=tuple(map(int,sys.argv[3:]))
    s,cols=solve(a,m,bound)
    print(m,a,"max sum(q) =",s,"=",round(float(s),3),"(need >",len(a)//2-2,")")
    for v,q in cols: print("   ",v,q)
