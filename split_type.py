# Thirteenth session: is the hermitian form on the carrier of split type in Markman's sense (Definition 7.3.4)?
# Signature (d/2,d/2) at every place is already checked.  The discriminant lies in F+^x / Nm(K^x); it is supported on the primes
# dividing 2m (the eigen-lattice of a unimodular lattice), and K/F+ is unramified at finite primes when the conductor is not a
# prime power.  A prime of F+ above p splits in K exactly when complex conjugation is NOT in the decomposition group of p.
# If every prime above 2m splits, every element supported there is a local norm at all finite places, so the discriminant is
# determined by its signs at the real places, which the signature fixes: split type.
from math import gcd
def units(m): return [u for u in range(1,m) if gcd(u,m)==1]
def decomp(m,p):
    # decomposition group of p in (Z/m)^*: all u with u = p^k mod m' (m = p^a m'), arbitrary mod p^a
    a=0; mm=m
    while mm%p==0: mm//=p; a+=1
    pw=set(); x=1%mm if mm>1 else 0
    if mm>1:
        while True:
            pw.add(x); x=x*p%mm
            if x==1%mm: break
    return [u for u in units(m) if (mm==1 or u%mm in pw)]
def gen(m,H,u):
    S=set(H)
    return sorted({(h*pow(u,k,m))%m for h in H for k in range(60)})
for name,m,H,ex in (("E55 (Q(zeta_110) = Q(zeta_55))",55,[1],(1,31,16,26,36,0)),
                    ("E55 compressed, K8 = fixed field of <31>",55,[1,31,26,36,16],None),
                    ("degree 33",33,[1],None),("degree 33 compressed, <4>",33,[1,4,16,31,25],None),
                    ("E68, Q(zeta_204)",204,[1],None),("E68 compressed, <53>",204,sorted({pow(53,k,204) for k in range(8)}),None),
                    ("E69, Q(zeta_69)",69,[1],None),("E69 compressed, <4>",69,sorted({pow(4,k,69) for k in range(11)}),None)):
    primes=[p for p in (2,3,5,7,11,13,17,23) if (2*m)%p==0]
    out=[]
    for p in primes:
        D=set(decomp(m,p)); DH={(d_*h)%m for d_ in D for h in H}
        out.append((p,"split" if (m-1) not in DH else "inert or ramified"))
    print(name,"| primes above:",out)
