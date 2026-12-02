from math import gcd
def kronecker_symbol(a,n):
    if n==0: return 1 if abs(a)==1 else 0
    r=1
    if n<0:
        n=-n
        if a<0: r=-r
    while n%2==0:
        n//=2
        if a%2==0: return 0
        if a%8 in (3,5): r=-r
    from sympy import jacobi_symbol
    return r*jacobi_symbol(a%n if n>1 else 0,n) if n>1 else r

from fractions import Fraction
from collections import Counter
def units(m): return [t for t in range(1,m) if gcd(t,m)==1]
def wt(a,m,t): return sum(Fraction((t*x)%m,m) for x in a)
def hodge(a,m):
    n=len(a)-2
    return sum(a)%m==0 and all(x%m for x in a) and all(wt(a,m,t)==Fraction(n,2)+1 for t in units(m))
def order(u,m):
    k=1;x=u%m
    while x!=1: x=x*u%m;k+=1
    return k
def gen(S,m):
    G={1};fr=[1]
    while fr:
        x=fr.pop()
        for s in S:
            y=x*s%m
            if y not in G: G.add(y);fr.append(y)
    return G
def D_I(p,m):
    pk=1
    while (m//pk)%p==0: pk*=p
    mp=m//pk
    # CRT: inertia = units ≡1 mod mp ; frob = ≡ p mod mp, ≡1 mod pk
    I=[t for t in units(m) if t%mp==1]
    fr=[t for t in units(m) if t%mp==p%mp and t%pk==1]
    return gen(I+fr,m), gen(I,m)
def analyse(name,m,u,a):
    U=units(m);H=gen([u],m);N=len(H)
    print("==",name,"m",m,"u",u,"N",N,"[K:Q]",len(U)//N,"hodge",hodge(a,m),"sum/m",sum(a)//m)
    orb=[pow(u,k,m)*a[0]%m for k in range(N)]
    print("  orbit e,ue,..:",orb," listed:",a, " listed-order ok:",list(a[:N])==orb, "fixed:",[x for x in a[N:]],[ (u*x-x)%m for x in a[N:]])
    print("  orders of exps:",[m//gcd(x,m) for x in a])
    Hpm=gen([u,m-1],m)
    ps=sorted({p for p in range(2,m+1) if m%p==0 and all(p%q for q in range(2,p))}|{2})
    for p in ps:
        if m%p: 
            D=gen([p],m);I={1}
        else: D,I=D_I(p,m)
        DH={d*h%m for d in D for h in H}; IH={d*h%m for d in I for h in H}
        st="ramified" if (m-1) in IH else ("inert" if (m-1) in DH else "split")
        # local degree [F+_w:K+_v] = |D∩<H,-1>| / [F_w:F+_w]
        loc=len(D&Hpm); ff=2 if (m-1) in D else 1
        print("  p=%d: K/K+ %s; [F_w:K+_v]=%d [F_w:F+_w]=%d [F+_w:K+_v]=%s ; -1 in D:%s"%(p,st,loc,ff,Fraction(loc,ff),(m-1) in D))
    # quadratic subfields: quadratic chars trivial on H -> list discriminants d | m-ish with kronecker
    from sympy import jacobi_symbol
    def kron(d,t):
        # d fundamental disc, t odd or coprime
                return kronecker_symbol(d,t)
    for d in [-3,-4,5,-7,8,-8,-11,12,13,17,-23,21,33,-55,69,-39,-15,-20,-51,-68,-19,-35,28,-84,44,-43,60,-24,24,-52,-56,56,-87,-91]:
        if all(gcd(d,t)==1 for t in U) and all(kron(d,t)==1 for t in H):
            # conductor must divide m
            cond=abs(d)
            if (m if m%2 else (m if m%4==0 else m//2))%cond==0 or m%cond==0: print("   contains Q(sqrt %d)"%d)
analyse("E55",110,31,(1,31,81,91,71,55))
print(" a55 as in paper",hodge((1,31,71,81,91,55),110))
analyse("E55 3fold",55,26,(1,26,16,31,36))
analyse("deg33",33,4,(1,4,16,31,25,22))
analyse("b66",66,25,(1,25,31,49,37,55))
analyse("c84",84,79,(1,79,25,43,37,67))
analyse("d39",39,29,(1,29,22,14,16,35))
analyse("E69",69,4,tuple(pow(4,k,69) for k in range(11))+(46,))
e68=tuple(pow(53,k,204) for k in range(8)); print(e68,sum(e68))
analyse("E68",204,53,e68)
# certificates
def G(v,m):
    c=Counter()
    for x in v:
        x%=m
        if 2*x%m==0: c[x]=(c[x]+1)%2; continue
        if x>m-x: c[m-x]-=1
        else: c[x]+=1
    return {k:v for k,v in c.items() if v}
def comb(terms,m):
    c=Counter()
    for s,B in terms:
        assert len(B)==4 and hodge(B,m),(B,m)
        for k,v in G(B,m).items(): c[k]+=s*v
    if m%2==0 and m//2 in c: c[m//2]%=2
    return {k:v for k,v in c.items() if v}
certs=[(66,(1,25,31,49,37,55),[(1,(1,25,44,62)),(-1,(2,33,35,62)),(1,(2,37,44,49)),(-1,(11,33,44,44))]),
(84,(1,79,25,43,37,67),[(1,(1,42,43,82)),(1,(2,25,67,74)),(-1,(5,42,47,74))]),
(39,(1,29,22,14,16,35),[(1,(1,14,27,36)),(1,(3,16,29,30)),(-1,(4,17,27,30))])]
for m,a,T in certs:
    print(m, G(a,m), comb(T,m), G(a,m)==comb(T,m))
# deg 78, 126, 39 extra
for m,a in [(78,(1,29,35,53,55,61)),(78,(1,25,43,49,55,61)),(126,(1,65,67,71,79,95)),(39,(1,7,16,22,34,37)),(68,(1,9,13,49,64))]:
    print(m,a,"sum",sum(a)%m, "hodge" , hodge(a,m) if len(a)%2==0 else None)
# prop elliptic
b=(1,26,16,31,36)
print("elliptic55", all((wt(b,55,t)==2)==(kronecker_symbol(-55,t)==1) for t in units(55)), Counter(wt(b,55,t) for t in units(55)))
print("all t wts", Counter(wt(b,55,t) for t in range(1,55)))
b=(1,9,13,49,64)
print("elliptic68", all((wt(b,68,t)==2)==(kronecker_symbol(-68,t)==1) for t in units(68)), Counter(wt(b,68,t) for t in units(68)))
print("a55 mod 55",[x%55 for x in (1,31,71,81,91,55)])
# degree 39 (1,16,22) CM type of Q(sqrt-39)
print("39 curve", all((wt((1,16,22),39,t)==1)==(kronecker_symbol(-39,t)==1) for t in units(39)))
# quintic weights
w=(1,136,71,31,91)
print("w: 3w_j+2w_{j+1} mod 275:",[(3*w[j]+2*w[(j+1)%5])%275 for j in range(5)])
# characters of quintic sum u_j^3 u_{j+1}^2: a with 3a_j+2a_{j+1}=0 mod 55? count
import itertools
