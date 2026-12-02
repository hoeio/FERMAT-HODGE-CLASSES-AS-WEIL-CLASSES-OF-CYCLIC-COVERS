# Criterion F (surface fibrations with trivial Chow group of points).
# Merge the six branch exponents of a into four classes; abar = class sums.  A suitable quotient
# X/K carrying V(a) is then an isotrivial family, over a surface, of the cyclic surface
#     S(abar):  w^m = s0^abar0 s1^abar1 s2^abar2 s3^abar3   on the plane s0+s1+s2+s3 = 0.
# S(abar) is dominated by a Fermat surface (so has finite-dimensional motive, Kimura) and q = 0.
# If also p_g(S(abar)) = 0, then CH_0(S) = Z (Bloch's conjecture holds in this case), so CH_0 of
# the fourfold is supported in dimension <= 3, and Bloch-Srinivas gives the Hodge conjecture for
# its (2,2)-classes.  Hence V(a) is algebraic.
import sys, itertools
def partitions4(n=6):
    for lab in itertools.product(range(4),repeat=n):
        if lab[0]==0 and all(lab[i]<=max(lab[:i])+1 for i in range(1,n)) and max(lab)==3: yield lab
def pg(ab,m):
    return sum(1 for t in range(1,m) if all(t*x%m for x in ab) and sum(t*x%m for x in ab)==m)
def witness(a,m):
    for lab in partitions4():
        ab=[sum(a[i] for i in range(6) if lab[i]==c)%m for c in range(4)]
        if all(ab) and pg(ab,m)==0: return lab,tuple(ab)
    return None
if __name__=="__main__":
    m=int(sys.argv[1]); a=tuple(map(int,sys.argv[2:8])); print(m,a,witness(a,m))
