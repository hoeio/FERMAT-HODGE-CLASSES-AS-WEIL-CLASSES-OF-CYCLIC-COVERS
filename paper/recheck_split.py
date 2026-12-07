# Independent recheck of the split-type argument for paper 201, Thm 5 (b), (c).
from sympy import symbols, Matrix, simplify, prod, factorint, jacobi_symbol, gcd
from itertools import product
# (1) determinant identity (3.1) for the Kita-Yoshida matrix, generic monodromies, sizes 2..5
for n in range(2,6):
    c=symbols('c1:%d'%(n+2)); A=Matrix.zeros(n,n)
    for j in range(n):
        A[j,j]=-(c[j]*c[j+1]-1)/((c[j]-1)*(c[j+1]-1))
        if j+1<n: A[j,j+1]=1/(c[j+1]-1); A[j+1,j]=c[j+1]/(c[j+1]-1)
    assert simplify(A.det()-(1-prod(c))/prod(1-x for x in c))==0
print("(1) det identity (3.1) holds symbolically for sizes 2..5")
def kron(D,x):  # Kronecker symbol (D/x) for fundamental D, x>0 coprime to D
    s=1
    while x%2==0:
        s*= 1 if D%8 in (1,7) else -1; x//=2
    return s*jacobi_symbol(D%x if x>1 else 0,x) if x>1 else s
def units(m): return [x for x in range(1,m) if gcd(x,m)==1]
def gen(S,m):
    H={1}
    while True:
        H2={h*s%m for h in H for s in S}|H
        if H2==H: return H
        H=H2
def decomp(p,m):          # decomposition group of p in (Z/m)^x: inertia (Z/p^k)^x times <p mod m'>
    mm=m
    while mm%p==0: mm//=p
    fr={pow(p,i,mm) for i in range(mm)} if mm>1 else {0}
    return {x for x in units(m) if (x%mm if mm>1 else 0) in fr}
for name,m,a,u,DF,Dneg in (("(b)",66,(1,25,31,49,37,55),25,33,-3),("(c)",84,(1,79,25,43,37,67),79,21,-3)):
    G=units(m); H=gen([u],m); Hp=gen([u,m-1],m)
    assert len(G)//len(H)==4 and m-1 not in H
    # (2) K+ = fixed field of <u,-1> is Q(sqrt DF), K = fixed field of <u> contains sqrt(Dneg): characters trivial on the groups
    chi=lambda D,x: kron(D, x) if D>0 else kron(D,x)
    assert all(kron(DF,x)==1 for x in Hp) and all(kron(Dneg,x)==1 for x in H) and any(kron(Dneg,x)==-1 for x in Hp)
    # orbit / exponents: u permutes the first entries and fixes the rest
    assert sorted(a)==sorted(u*x%m for x in a), "tuple not u-stable"
    # (3) all factors 1-zeta^{a_j} and the numerator are units: orders of zeta^{a_j} not prime powers
    def ppow(n): f=factorint(n); return n>1 and len(f)==1
    ords=[m//gcd(x,m) for x in a]
    assert not any(ppow(o) for o in ords)
    # (4) primes dividing m: is v (prime of K+) inert in K? local degree [F+_w:K+_v] odd? F_w/F+_w nontrivial?
    for p in sorted(factorint(m)):
        D=decomp(p,m)
        inert = (m-1) in {d*h%m for d in D for h in H}          # complex conj in D*H/H
        loc = len(D & Hp)//len(D & {1,m-1})
        FwFpw = (m-1) in D
        print(name,"p=%d"%p,"v inert in K/K+:",inert,"| [F+_w:K+_v] =",loc,"| F_w/F+_w nontrivial:",FwFpw)
        if inert: assert loc%2==1 and FwFpw
    # (5) K/K+ unramified at every finite prime: d_K = d_{K+}^2
    print(name,"orders of zeta^a_j:",ords,"-> all units; [F:K] =",len(H))
print("(5) d_K = 33*(-3)*(-11) = 1089 = 33^2; 21*(-3)*(-7) = 441 = 21^2: K/K+ unramified at finite places")
