# attack1: exact arithmetic checks of paper claims (Hodge type, certificates, splitting, ramification)
from math import gcd
from fractions import Fraction
from itertools import combinations
from sympy import factorint, kronecker_symbol

def units(m): return [t for t in range(1,m) if gcd(t,m)==1]
def wt(a,m,t): return sum(Fraction((t*x)%m,m) for x in a)
def hodge(a,m):
    n=len(a)-2
    return sum(a)%m==0 and all(x%m for x in a) and all(wt(a,m,t)==Fraction(n,2)+1 for t in units(m))
def gen(S,m):
    G={1}; fr=[1]
    while fr:
        x=fr.pop()
        for s in S:
            y=x*s%m
            if y not in G: G.add(y); fr.append(y)
    return G
def crt_part(m,p):
    k=1
    while m%(p*k)==0: k*=p
    return k, m//k   # p-part, prime-to-p part
def inertia(m,p):
    pk,mp=crt_part(m,p); return {x for x in units(m) if x%mp==1} if mp>1 else set(units(m))
def decomp(m,p):
    pk,mp=crt_part(m,p); I=inertia(m,p)
    # Frobenius: element = p mod mp, 1 mod pk
    fr=[x for x in units(m) if x%mp==p%mp and x%pk==1] if mp>1 else [1]
    return gen(list(I)+fr,m)
def report(name,m,a,u):
    H=gen([u],m); N=len(H)
    orb=[pow(u,k,m)*a[0]%m for k in range(N)]
    fixed=[x for x in a if x*u%m==x]
    print(name,'m',m,'N',N,'orbit ok',sorted(orb)==sorted([x for x in a if x not in fixed]) ,'fixed',fixed,'Hodge',hodge(a,m),'-1 in H',(m-1) in H, '[K:Q]',len(units(m))//N)
    for p in factorint(m):
        I=inertia(m,p); D=decomp(m,p)
        IH=gen(list(I)+[u],m); DH=gen(list(D)+[u],m)
        ram=(m-1) in IH; nonsplit=(m-1) in DH
        # local degree [F+_w : K+_v] = |D<-1>|/2 ... compute |D.<-1>| / |image of D.<-1> in Gal(K+)| 
        Dm=gen(list(D)+[m-1],m); HDm=gen(list(H)+[m-1],m)
        inter=len(Dm & HDm)  # = |Gal(F_w... )| decomposition group of F+/K+ times 2
        print('   p',p,'K/K+ ramified' if ram else 'unram', 'INERT/ram' if nonsplit else 'split','local deg [F+_w:K+_v]=',inter//2 if True else None,
              ' nonunit exps:',[x for x in a if len(factorint(m//gcd(x,m)))==1])
    # p=2 if 2 does not divide m
    return H
report('E55',110,(1,31,71,81,91,55),31)
report('E55-3fold',55,(1,26,16,31,36),26)
report('E68',204,(1,13,53,77,157,161,169,185),53)
report('E69',69,(1,4,13,16,25,31,49,52,55,58,64,46),4)
report('(a)',33,(1,4,16,31,25,22),4)
report('(b)',66,(1,25,31,49,37,55),25)
report('(c)',84,(1,79,25,43,37,67),79)
report('(d)',39,(1,29,22,14,16,35),29)
report('78a',78,(1,29,35,53,55,61),29)
report('78b',78,(1,25,43,49,55,61),43)
report('126',126,(1,65,67,71,79,95),65)
# inert primes not dividing m: just report splitting of 2 for odd m
for name,m,u in [('(a)',33,4),('E69',69,4),('(d)',39,29)]:
    D=gen([2],m); print(name,'2:', 'nonsplit' if (m-1) in gen(list(D)+[u],m) else 'split')
print('--- certificates')
def G(m,terms):
    from collections import Counter
    c=Counter()
    for eps,B in terms:
        assert hodge(B,m),(m,B)
        for x in B:
            x%=m
            if 2*x==m: c[x]=(c[x]+eps)%2
            elif x<m-x: c[x]+=eps
            else: c[m-x]-=eps
    return {k:v for k,v in c.items() if v}
print(G(66,[(1,(1,25,44,62)),(1,(2,32,33,65)),(1,(8,33,41,50))]), G(66,[(1,())]) , 'target', G.__name__)
def tgt(m,a):
    from collections import Counter
    c=Counter()
    for x in a:
        if 2*x==m: c[x]=(c[x]+1)%2
        elif x<m-x: c[x]+=1
        else: c[m-x]-=1
    return {k:v for k,v in c.items() if v}
print(G(66,[(1,(1,25,44,62)),(1,(2,32,33,65)),(1,(8,33,41,50))])==tgt(66,[2*x for x in (1,4,16,31,25,22)]))
print(G(66,[(1,(1,25,44,62)),(-1,(2,33,35,62)),(1,(2,37,44,49)),(-1,(11,33,44,44))])==tgt(66,(1,25,31,49,37,55)))
print(G(84,[(1,(1,42,43,82)),(1,(2,25,67,74)),(-1,(5,42,47,74))])==tgt(84,(1,79,25,43,37,67)))
print(G(39,[(1,(1,14,27,36)),(1,(3,16,29,30)),(-1,(4,17,27,30))])==tgt(39,(1,29,22,14,16,35)))
for a in [(1,29,35,53,55,61),(1,25,43,49,55,61)]:
    L=list(a)+[39,39]; ok=[]
    for S in combinations(range(8),4):
        A=[L[i] for i in S]; B=[L[i] for i in range(8) if i not in S]
        if hodge(A,78) and hodge(B,78): ok.append((A,B))
    print(a,'splits:',ok[:1])
print('--- elliptic (a)')
b=(1,26,16,31,36)
print(all((wt(b,55,t)==2)==(kronecker_symbol(-55,t)==1) and wt(b,55,t) in (2,3) for t in units(55)))
print('weights of nonunit multiples:',sorted((t,str(wt(b,55,t))) for t in range(1,55) if gcd(t,55)>1 and all(t*x%55 for x in b)))
b68=(1,9,13,49,64)
print('E68 3fold',sum(b68)%68, all((wt(b68,68,t)==2)==(kronecker_symbol(-68,t)==1) and wt(b68,68,t) in (2,3) for t in units(68)))
print('39:',all((wt((1,16,22),39,t)==1)==(kronecker_symbol(-39,t)==1) for t in units(39)), hodge((1,7,16,22,34,37),39))
print('--- elliptic (c)')
for k in range(1,9):
    m=55*k; U=units(m); found=[]
    chi={t:kronecker_symbol(-55,t) for t in U}
    for x in range(1,m):
        for y in range(x,m):
            z=(-x-y)%m
            if z<y or z==0: continue
            w1=wt((x,y,z),m,1)
            s=None; good=True
            for t in U:
                v=(wt((x,y,z),m,t)==1)
                if s is None: s=(v==(chi[t]==1))
                elif (v==(chi[t]==1))!=s: good=False;break
            if good: found.append((x,y,z))
    print(m,found[:3])
