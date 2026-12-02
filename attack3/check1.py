# Tuples, orbits, fields, dimensions, certificates.
import sys; sys.path.insert(0,'attack3')
from common import *
def genus(m,a):  # y^m = prod (t-p_j)^{a_j}, sum a = 0 mod m, gcd(all)=1
    return (2+ -2*m + sum(m-gcd(x,m) for x in a))//2
def info(name,m,a,u):
    N=order(u,m); H=sorted(pow(u,k,m) for k in range(N))
    orb=[pow(u,k,m)*a[0]%m for k in range(N)]
    rest=sorted(a); 
    for x in orb: rest.remove(x)
    fixed_ok=all((u*x-x)%m==0 for x in rest)
    stab=[t for t in units(m) if sorted(t*x%m for x in a)==sorted(a)]
    n=len(a)-2; phi=len(units(m)); 
    mF=m//2 if m%4==2 else m
    print("%-14s m=%d a=%s sum%%m=%d gcd=%d weights=%s N=ord(u)=%d orbit+fixed ok=%s rest=%s |stab|=%d (=<u>: %s) [K:Q]=%d dim %d->%d genus(C)=%d -1 in H: %s"%(
        name,m,a,sum(a)%m,gcd(m,*a) if False else __import__('functools').reduce(gcd,a+(m,)),weights(a,m),N,fixed_ok,rest,len(stab),stab==H,phi//N,n*phi//2,n*phi//(2*N),genus(m,a),(m-1) in H))
    return H
cases=[("E55",110,(1,31,71,81,91,55),31),("E55 3fold",55,(1,26,16,31,36),26),("E68",204,(1,13,53,77,157,161,169,185),53),
 ("E69",69,(1,4,13,16,25,31,49,52,55,58,64,46),4),("deg33 (a)",33,(1,4,16,31,25,22),4),("(b) 66",66,(1,25,31,49,37,55),25),
 ("(c) 84",84,(1,79,25,43,37,67),79),("(d) 39",39,(1,29,22,14,16,35),29),("78a",78,(1,29,35,53,55,61),29),("78b",78,(1,25,43,49,55,61),43),
 ("126",126,(1,65,67,71,79,95),65),("48",48,(1,13,25,37,24,44),13),("39 ctl",39,(1,7,16,22,34,37),16)]
Hs={}
for c in cases:
    try: Hs[c[0]]=info(*c)
    except AssertionError as e: print(c[0],"ASSERT",c)
# characters fixed fields: quadratic characters trivial on H
def kron(D,t):
    from sympy import jacobi_symbol
    # Kronecker symbol (D/t) for t>0 coprime to D
    s=1; 
    while t%2==0:
        t//=2; s*= (1 if D%8 in (1,7) else -1)
    return s*jacobi_symbol(D%t,t) if t>1 else s
print("\nquadratic subfields Q(sqrt D) fixed by H (D fundamental disc dividing conductor):")
for name,m,D in (("E55",110,(-11,5,-55)),("E68",204,(-4,17,-68,-3,-51)),("E69",69,(-3,-23,69)),("deg33 (a)",33,(-3,-11,33)),("(b) 66",66,(-3,-11,33)),
                 ("(c) 84",84,(-3,21,-7,-4,-84,12,28)),("(d) 39",39,(-3,13,-39)),("78a",78,(-3,13,-39)),("78b",78,(-3,13,-39)),("126",126,(-3,-7,21))):
    H=Hs[name]; print("  ",name,{d:all(kron(d,h)==1 for h in H) for d in D})
print("zeta_5 fixed by <31> mod 110:",all(h%5==1 for h in Hs["E55"]), "| i fixed by <53> mod 204:",all(h%4==1 for h in Hs["E68"]))
for name,m in (("(d) 39",39),("78a",78),("126",126),("E68",204)):
    H=set(Hs[name]); U=units(m)
    # structure of U/H
    cos={frozenset(t*h%m for h in H) for t in U}
    ords=sorted(min(k for k in range(1,50) if pow(t,k,m) in H) for t in {min(c) for c in cos})
    print("  Gal(K/Q) for",name,"element orders",ords)
# MMRV representative
inv29=pow(29,-1,110); print("\n29^-1 * a55 mod 110 =",sorted(inv29*x%110 for x in (1,31,71,81,91,55)))
# Aoki generator check only as multiset stats
# Prop elliptic (a)
from sympy import jacobi_symbol
b=(1,26,16,31,36); bad=[t for t in units(55) if (weight(b,55,t)==2)!=(kron(-55,t)==1)]
print("Prop elliptic(a) m=55: mismatches",bad,"| #lines",len(units(55)),"| weights",weights(b,55), "| #t with weight 1 (p_g):",sum(weight(b,55,t)==1 for t in units(55)),"weight counts",{w:sum(weight(b,55,t)==w for t in units(55)) for w in (1,2,3,4)})
b68=(1,9,13,49,64); print("E68 analogue m=68: sum%%68=%d"%(sum(b68)%68),"mismatches",[t for t in units(68) if (weight(b68,68,t)==2)!=(kron(-68,t)==1)],{w:sum(weight(b68,68,t)==w for t in units(68)) for w in (1,2,3,4)})
print("weights of 2b,24b mod 110:",weight([2*x for x in b],110,1),weight([24*x for x in b],110,1),"| b,12b mod 55:",weight(b,55,1),weight(b,55,12))
# 54 characters of the quintic: 40+10+4
w=(1,136,71,31,91)
print("quintic sum u_j^3 u_{j+1}^2: invariance exponents 3w_j+2w_{j+1} mod 275:",[(3*w[j]+2*w[(j+1)%5])%275 for j in range(5)])
ch=[tuple(t*x%55 for x in b) for t in range(1,55)]
print("multiples tb, t=1..54: no zero entry:",sum(all(c) for c in ch),"| with zero entries:",sum(not all(c) for c in ch), "| t mult of 5 (not 11):",sum(1 for t in range(1,55) if t%5==0),"| t mult of 11:",sum(1 for t in range(1,55) if t%11==0))
# (1,16,22) mod 39 CM type of Q(sqrt -39)
c=(1,16,22); print("(1,16,22) mod 39 sum",sum(c)%39,"type weight1 iff (-39/t)=1:",all((weight(c,39,t)==1)==(kron(-39,t)==1) for t in units(39)),"or iff -1:",all((weight(c,39,t)==1)==(kron(-39,t)==-1) for t in units(39)))
# certificates
def cert(m,a,terms):
    v=gvec(a,m); s=[0]*len(v)
    for e,B in terms:
        assert sum(B)%m==0 and is_hodge(B,m),("not surface Hodge",B)
        s=[x+e*y for x,y in zip(s,gvec(B,m))]
    if m%2==0: s[-1]%=2
    return v==s
print("\ncertificates:")
print(" (a) [2a] in G_66:",cert(66,[2*x for x in (1,4,16,31,25,22)],[(1,(1,25,44,62)),(1,(2,32,33,65)),(1,(8,33,41,50))]))
print(" (b) m=66:",cert(66,(1,25,31,49,37,55),[(1,(1,25,44,62)),(-1,(2,33,35,62)),(1,(2,37,44,49)),(-1,(11,33,44,44))]))
print(" (c) m=84:",cert(84,(1,79,25,43,37,67),[(1,(1,42,43,82)),(1,(2,25,67,74)),(-1,(5,42,47,74))]))
print(" (d) m=39:",cert(39,(1,29,22,14,16,35),[(1,(1,14,27,36)),(1,(3,16,29,30)),(-1,(4,17,27,30))]))
# cubic fourfold monomials
a=(1,31,4,25,16); print(" cubic: 2a_j+a_{j+1} mod 33 along 1,31,4,25,16:",[(2*a[j]+a[(j+1)%5])%33 for j in range(5)],"3*22 mod 33 =",66%33)
# degree 78 tuples + (39,39) split into two surface Hodge chars
import itertools
for t78 in ((1,29,35,53,55,61),(1,25,43,49,55,61)):
    full=list(t78)+[39,39]; found=[]
    for S in itertools.combinations(range(8),4):
        A=[full[i] for i in S]; B=[full[i] for i in range(8) if i not in S]
        if sum(A)%78==0 and is_hodge(A,78) and is_hodge(B,78): found.append((A,B))
    print(" deg 78",t78,"hodge:",is_hodge(t78,78),"split with (39,39):",found[:1])
