from math import gcd
from collections import Counter
def hodge(a,m):
    n=len(a)-2
    return sum(a)%m==0 and all(x%m for x in a) and all(sum((t*x)%m for x in a)==(n//2+1)*m for t in range(1,m) if gcd(t,m)==1)
def G(a,m,sign=1,c=None):
    c=c if c is not None else Counter()
    for x in a:
        x%=m
        if 2*x==m: c[x]=(c[x]+1)%2
        elif x<m-x: c[x]+=sign
        else: c[m-x]-=sign
    return c
def check(m,a,terms):
    c=G(a,m)
    for s,B in terms:
        assert hodge(B,m),(m,B)
        G(B,m,-s,c)
    ok=all(v==0 for v in c.values())
    print(m,a,"hodge:",hodge(a,m),"identity:",ok)
check(66,[2*x for x in (1,4,16,31,25,22)],[(1,(1,25,44,62)),(1,(2,32,33,65)),(1,(8,33,41,50))])
check(66,(1,25,31,49,37,55),[(1,(1,25,44,62)),(-1,(2,33,35,62)),(1,(2,37,44,49)),(-1,(11,33,44,44))])
check(84,(1,79,25,43,37,67),[(1,(1,42,43,82)),(1,(2,25,67,74)),(-1,(5,42,47,74))])
check(39,(1,29,22,14,16,35),[(1,(1,14,27,36)),(1,(3,16,29,30)),(-1,(4,17,27,30))])
print("a33 hodge",hodge((1,4,16,31,25,22),33))
for m,a in [(110,(1,31,71,81,91,55)),(204,(1,13,53,77,157,161,169,185)),(69,tuple(pow(4,k,69) for k in range(11))+(46,)),(78,(1,29,35,53,55,61)),(78,(1,25,43,49,55,61)),(126,(1,65,67,71,79,95)),(39,(1,7,16,22,34,37)),(48,(1,13,25,37,24,44))]:
    print(m,a,hodge(a,m))
b=(1,26,16,31,36)
def kron(D,t):
    # Kronecker symbol (D/t), t>0
    r=1
    while t%2==0:
        t//=2; r*= (0 if D%2==0 else (1 if D%8 in (1,7) else -1))
    from sympy import jacobi_symbol
    return r*jacobi_symbol(D,t)
ok=all((sum((t*x)%55 for x in b)==2*55)==(kron(-55,t)==1) for t in range(1,55) if gcd(t,55)==1)
print("prop elliptic (a):",ok, [sum((t*x)%55 for x in b)//55 for t in range(1,55) if gcd(t,55)==1])
b68=(1,9,13,49,64)
print("E68 b sum",sum(b68)%68,[sum((t*x)%68 for x in b68)//68 for t in range(1,68) if gcd(t,68)==1])
print("E68 (a) with -17? ",all((sum((t*x)%68 for x in b68)==2*68)==(kron(-68,t)==1) for t in range(1,68) if gcd(t,68)==1))
for t in [5,29,37,41,45,57,61,65]:
    print(t,sum((3*y)%204 for y in b68)//204,sum((3*t*y)%204 for y in b68)//204)
print("39 curve char (1,16,22):",sum((1,16,22))%39,[sum((t*x)%39 for x in (1,16,22))//39 for t in range(1,39) if gcd(t,39)==1])
print(all((sum((t*x)%39 for x in (1,16,22))==39)==(kron(-39,t)==1) for t in range(1,39) if gcd(t,39)==1))
