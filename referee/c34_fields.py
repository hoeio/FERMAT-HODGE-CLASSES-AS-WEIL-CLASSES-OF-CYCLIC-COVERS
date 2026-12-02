# Referee: compression data and split-type local analysis, own code.
from math import gcd
def units(m): return [u for u in range(1,m) if gcd(u,m)==1]
def gen(m,S):
    G={1}
    while True:
        G2={(g*s)%m for g in G for s in S}|G
        if G2==G: return G
        G=G2
def decomp(m,p):
    mm=m; 
    while mm%p==0: mm//=p
    pw={pow(p,k,mm) for k in range(200)} if mm>1 else {0}
    D={u for u in units(m) if u%mm in pw} if mm>1 else set(units(m))
    I={u for u in units(m) if u%mm==1%mm} if mm>1 else set(units(m))
    return D,I
def ppow(n):
    fs=[q for q in range(2,n+1) if n%q==0 and all(q%r for r in range(2,q))]; return len(fs)==1
cases=[("E55",110,(1,31,81,91,71,55)),("deg33",33,(1,4,16,31,25,22)),("E68",204,tuple(pow(53,k,204) for k in range(8))),
 ("E69",69,tuple(pow(4,k,69) for k in range(11))+(46,)),("66",66,(1,25,31,37,49,55)),("84",84,(1,25,37,43,67,79)),("39",39,(1,14,16,22,29,35)),
 ("78cyc",78,(1,29,35,53,55,61)),("78biq",78,(1,25,43,49,55,61)),("126",126,(1,65,67,71,79,95))]
for name,m,a in cases:
    U=units(m); H={u for u in U if sorted(u*x%m for x in a)==sorted(a)}
    cyc=[h for h in H if gen(m,{h})==H]; n=len(a)-2
    hod={sum(t*x%m for x in a)//m-1 for t in U}
    free=[x for x in a if any(h*x%m!=x for h in H)]; fixed=[x for x in a if x not in free]
    oneorbit = len(free)==len(H) and {free[0]*h%m for h in H}==set(free)
    print("\n%s m=%d a=%s sum%%m=%d | |H|=%d cyclic=%s gen=%s one free orbit=%s fixed=%s | h^{1,0} over units=%s (rank %d) | [K:Q]=%d dim A'=%s | -1 in H: %s"
          %(name,m,a,sum(a)%m,len(H),bool(cyc),min(cyc) if cyc else None,oneorbit,fixed,sorted(hod),n,len(U)//len(H),n*len(U)/len(H)/2,(m-1) in H))
    Hc=gen(m,H|{m-1})
    print("   non-unit factors 1-zeta^a (order of a prime power):",[(x,m//gcd(x,m)) for x in a if ppow(m//gcd(x,m))])
    for p in [q for q in range(2,m+1) if (2*m)%q==0 and all(q%r for r in range(2,q))]+[len(H)]:
        if not all(p%r for r in range(2,p)) : continue
        D,I=decomp(m,p) if m%p==0 else (gen(m,{p%m}),{1})
        DH=gen(m,D|H); IH=gen(m,I|H)
        typ="split" if (m-1) not in DH else ("RAMIFIED" if (m-1) in IH else "inert")
        Dc=gen(m,D|{m-1})
        locdeg=len(Dc&Hc)//2
        Fsplit=(m-1) not in D
        print("   p=%d: K/K0 %s | F/F0 at p: %s | local degree [F0_w:K0_v]=%d | lattice unimodular at p (p not | m): %s"%(p,typ,"split" if Fsplit else "nonsplit",locdeg,m%p!=0))
