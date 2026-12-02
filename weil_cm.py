# A Hodge class on a Fermat n-fold (n even) with character a (n+2 entries mod m) is, through the Shioda-Katsura
# inductive structure, a class in the tensor product over F = Q(zeta_m) of n rank-one pieces of H^1 of Fermat curves:
# curve characters c_k = (s_k, a_{k+1}, -s_k - a_{k+1}), s_k = a_0 + ... + a_k (all partial sums must be non-zero).
# Weil type for the CM field F means: at every unit t exactly n/2 of the n curve characters have type (1,0).
import sys, itertools
from math import gcd
def fr(x,m): return (x%m)/m
def curve_type(c,m,t):            # 1 if t*c has weight 1 (type (1,0)), 0 if weight 2 (type (0,1))
    w=sum((t*x)%m for x in c)//m; assert w in (1,2); return 1 if w==1 else 0
def chain(a,m):
    out=[]; s=a[0]
    for k in range(1,len(a)-1):
        if s%m==0 or a[k]%m==0 or (s+a[k])%m==0: return None
        out.append((s%m,a[k]%m,(-s-a[k])%m)); s+=a[k]
    return out
for m,a in ((110,(1,31,71,81,91,55)),(204,(1,13,53,77,157,161,169,185)),(33,(1,4,11,11,16,23)) if False else (110,(1,31,71,81,91,55))):
    pass
cases=[(110,(1,31,71,81,91,55)),(204,(1,13,53,77,157,161,169,185))]
for m,a in cases:
    assert sum(a)%m==0
    n=len(a)-2; U=[t for t in range(1,m) if gcd(t,m)==1]
    hodge=all(sum((t*x)%m for x in a)//m==n//2+1 for t in U)
    best=None
    for p in itertools.permutations(a):
        ch=chain(p,m)
        if ch is None: continue
        sig=[sum(curve_type(c,m,t) for c in ch) for t in U]
        best=(p,ch,sig); break
    p,ch,sig=best
    print("degree",m,"character",a,"| Hodge class:",hodge,"| F = Q(zeta_%d), [F:Q] = %d"%(m,len(U)))
    print("   ordering",p); print("   curve characters",ch)
    print("   number of (1,0) pieces at each unit t: values",sorted(set(sig)),"-> Weil type with d =",n,"and signature (%d,%d) everywhere:"%(n//2,n//2),set(sig)=={n//2})
    print("   abelian variety: product of",n,"CM abelian varieties of dimension",len(U)//2,", total dimension",n*len(U)//2,"; Weil classes in H^%d"%n)

# Compression: the smallest subfield F' of Q(zeta_m) from which the CM types of all n curve pieces are induced.
# Stabiliser of a curve type: H_c = { u unit : type(t*u) = type(t) for all t }.  F' = fixed field of the intersection.
print()
def stab(c,m,U):
    ty={t:curve_type(c,m,t) for t in U}
    return frozenset(u for u in U if all(ty[(t*u)%m]==ty[t] for t in U))
for m,a in cases:
    n=len(a)-2; U=[t for t in range(1,m) if gcd(t,m)==1]; res={}
    for p in itertools.permutations(a):
        if p[0]!=min(a): pass
        ch=chain(p,m)
        if ch is None: continue
        H=frozenset(U)
        for c in ch: H=H&stab(c,m,U)
        deg=len(U)//len(H)
        if deg not in res: res[deg]=(p,ch,sorted(H))
    for deg in sorted(res):
        p,ch,H=res[deg]; print("degree",m,": ordering",p,"-> all pieces induced from a subfield of degree",deg,"| stabiliser",H if len(H)<=12 else len(H)); print("     curves",ch)

# Stabiliser of the exponent multiset (section 0000000.6): a cyclic stabiliser H is realised by a symmetric configuration
# and shrinks the field to the fixed field of H.  Includes the solved degree-33 class as a control.
print()
def stab_multiset(m,a):
    U=[t for t in range(1,m) if gcd(t,m)==1]
    return [u for u in U if sorted((u*x)%m for x in a)==sorted(x%m for x in a)],len(U)
for name,m,a in (("degree 33 (solved, cubic fourfold)",33,(1,31,4,25,16,22)),("E55",110,(1,31,71,81,91,55)),("E55 threefold piece",55,(1,26,16,31,36)),
                 ("E68",204,(1,13,53,77,157,161,169,185)),("E69",69,(1,4,13,16,25,31,49,52,55,58,64,46))):
    assert sum(a)%m==0
    H,phi=stab_multiset(m,a); d=len(a)-2
    U=[t for t in range(1,m) if gcd(t,m)==1]; w=sorted(set(sum((t*x)%m for x in a)//m for t in U))
    print(name,": exponents",a,"| weights at units",w,"| stabiliser",H if len(H)<=11 else len(H),"| field degree",phi,"->",phi//len(H),"| d =",d,"| carrier dimension",d*phi//2,"->",d*phi//(2*len(H)))
