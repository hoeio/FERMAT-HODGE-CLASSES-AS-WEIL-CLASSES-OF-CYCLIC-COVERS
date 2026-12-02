# Check the weighted Fano threefold models used by tool 8.
#   - every column is orthogonal to the character mod m
#   - integer weights w and degree D with  E w = D,  sum(w) > D
#   - the weighted projective space is well-formed
#   - the hypersurface contains no singular stratum of codimension <= 2 of the weighted space
# (A column with weight 0 would be a parameter; the models below have none after dropping unused rows.)
from fractions import Fraction as F
from math import gcd
from functools import reduce
import itertools
def check(m,c,cols,q):
    n=len(c); k=len(cols)
    ok_orth=all(sum(ci*vi for ci,vi in zip(c,v))%m==0 for v in cols)
    den=reduce(lambda a,b:a*b//gcd(a,b),[x.denominator for x in q]); w=[int(x*den) for x in q]; D=den
    g=reduce(gcd,w); w=[x//g for x in w]; D=F(D,g)
    rows=[[cols[j][i] for j in range(k)] for i in range(n)]
    ok_hom=all(sum(r[j]*w[j] for j in range(k))==D for r in rows)
    wf=all(reduce(gcd,[w[j] for j in range(k) if j!=i])==1 for i in range(k)) if k>1 else True
    bad=[]
    for r in range(max(k-2,1),k):
        for S in itertools.combinations(range(k),r):
            if reduce(gcd,[w[j] for j in S])>1 and not any(all(row[j]==0 for j in range(k) if j not in S) for row in rows): bad.append(S)
    mono=[" ".join(f"y{j+1}^{r[j]}" if r[j]>1 else f"y{j+1}" for j in range(k) if r[j]) for r in rows]
    print(f"degree {m} character {c}: k={k} variables for {n} terms")
    print("   W =", " + ".join(mono))
    print("   weights",w,"degree",D,"sum",sum(w),"| orthogonal:",ok_orth,"| homogeneous:",ok_hom,"| well-formed:",wf,"| bad strata:",bad,"| -K ample:",sum(w)>D)
    return ok_orth and ok_hom and wf and not bad and sum(w)>D
if __name__=="__main__":
    R=[]
    R.append(check(44,(11,31,40,43,7),[(4,0,0,0,0),(0,3,1,1,0),(0,0,11,0,0),(0,0,1,3,1),(0,1,0,1,2)],[F(1,4),F(3,16),F(1,16),F(1,8),F(7,16)]))
    R.append(check(52,(1,5,9,50,39),[(2,0,0,1,0),(0,3,0,1,1),(0,0,6,1,0),(0,0,0,0,4)],[F(1,2),F(1,3),F(1,6),F(1,6)]))
    R.append(check(52,(12,37,45,49,13),[(13,0,0,0,0),(0,3,1,0,0),(2,0,3,1,0),(0,0,1,2,1),(0,0,0,0,4)],[F(1,15),F(1,3),F(1,15),F(7,15),F(2,15)]))
    R.append(check(35,(1,3,8,28,30),[(2,1,0,0,1),(1,2,0,1,0),(0,1,4,0,0),(0,0,0,5,0),(0,0,0,0,7)],[F(5,12),F(1,6),F(1,4),F(1,6),F(1,12)]))
    print("all checks pass:",all(R))

