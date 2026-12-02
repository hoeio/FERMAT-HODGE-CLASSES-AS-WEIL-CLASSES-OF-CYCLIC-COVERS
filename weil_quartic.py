# all primitive Hodge six-tuples (distinct entries) of degree m that are a single orbit, or an orbit plus fixed elements, of a
# cyclic subgroup H of index 4 in (Z/m)^*: the compressed field is quartic, the carrier an 8-fold with d = 4.
import sys, itertools
from math import gcd
def order(x,m):
    k=1;y=x
    while y!=1: y=y*x%m;k+=1
    return k
def kron(D,n):
    D%=n; r=1
    while D:
        while D%2==0:
            D//=2
            if n%8 in (3,5): r=-r
        D,n=n,D
        if D%4==3 and n%4==3: r=-r
        D%=n
    return r if n==1 else 0
found=[]
for m in range(12,int(sys.argv[1])+1):
    U=[t for t in range(1,m) if gcd(t,m)==1]; phi=len(U)
    if phi%4 or phi//4 not in (4,5,6): continue
    N=phi//4; seenH=set()
    for g in U:
        if order(g,m)!=N: continue
        H=tuple(sorted({pow(g,k,m) for k in range(N)}))
        if H in seenH: continue
        seenH.add(H)
        if (m-1) in H: continue                     # field must be CM: complex conjugation not in H
        fixed=[y for y in range(1,m) if (y*g)%m==y]
        for x in U:
            if x!=min((x*h)%m for h in H): continue
            orb=[(x*h)%m for h in H]
            for extra in itertools.combinations(fixed,6-N):
                a=tuple(orb)+extra
                if len(set(a))!=6 or sum(a)%m: continue
                if all(sum((t*y)%m for y in a)//m==3 for t in U):
                    quad=[D for D in range(-4*m,4*m) if D not in (0,1) and D%4 in (0,1) and (4*m)%abs(D)==0 and all(abs(D if D%4==1 else D//4)%(q*q) for q in range(2,12)) and (D%4==1 or (D//4)%4 in (2,3)) and all(gcd(h,abs(D))==1 and kron(D,h if h%2 else h+abs(D))==1 for h in H)]
                    found.append((m,a,N,quad))
seen=set()
for m,a,N,quad in found:
    key=(m,tuple(quad))
    if key in seen: continue
    seen.add(key); print("degree",m,"| tuple",a,"| symmetry of order",N,"| quadratic subfields (discriminants)",quad)
print("total tuples:",len(found),"| distinct (degree, field):",len(seen))
