# Reduction R*: the inductive structure identifies the piece V(a) of H^4(Fermat fourfold) with
# a tensor product of four Fermat-curve pieces V(c_1)..V(c_4), one per vertex of a trivalent
# tree with the six a_i on the leaves (edge labels = partial sums).  If the four CM types pair
# up into complementary pairs (<t c_i> + <t c_j> = 3 for all units t), the Hodge class is a
# product of two divisor classes on curve x curve, hence algebraic (Lefschetz (1,1)).
import sys, re, ast, itertools
from math import gcd
def trees(a,m):
    idx=range(6)
    for p in itertools.permutations(idx):          # caterpillar  (x1 x2) x3 x4 (x5 x6)
        if p[0]>p[1] or p[4]>p[5] or p[0]>p[4]: continue
        x=[a[i] for i in p]; s2=(x[0]+x[1])%m; s3=(s2+x[2])%m; s4=(s3+x[3])%m
        if s2 and s3 and s4: yield ("cat",p,[(x[0],x[1],m-s2),(s2,x[2],m-s3),(s3,x[3],m-s4),(s4,x[4],x[5])])
    for p in itertools.permutations(idx):          # three cherries on a centre
        if p[0]>p[1] or p[2]>p[3] or p[4]>p[5] or not p[0]<p[2]<p[4]: continue
        x=[a[i] for i in p]; s=[(x[0]+x[1])%m,(x[2]+x[3])%m,(x[4]+x[5])%m]
        if all(s): yield ("star",p,[(x[0],x[1],m-s[0]),(x[2],x[3],m-s[1]),(x[4],x[5],m-s[2]),tuple(s)])
def solve(a,m):
    U=[t for t in range(1,m) if gcd(t,m)==1]
    for kind,p,cs in trees(a,m):
        w=[tuple(sum(t*v%m for v in c)//m for t in U) for c in cs]
        comp=lambda i,j: all(x+y==3 for x,y in zip(w[i],w[j]))
        for (i,j),(k,l) in (((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))):
            if comp(i,j) and comp(k,l): return kind,[cs[i],cs[j]],[cs[k],cs[l]]
    return None
if __name__=="__main__":
    summ={}; out=open(sys.argv[2],"w")
    for l in open(sys.argv[1]):
        m=int(l.split()[0]); a=ast.literal_eval(re.search(r'\(.*?\)',l).group()); n=int(re.search(r'multisets=(\d+)',l).group(1)); st=l.split()[8]
        r=solve(a,m)
        if r and st=="OPEN": st="tree"
        elif r: st+="+tree"
        s=summ.setdefault(m,{}); s[st]=s.get(st,0)+n
        out.write(f"{m} {a} multisets={n} {st} {r if r else ''}\n")
    for m,s in sorted(summ.items()): print(m,s)
