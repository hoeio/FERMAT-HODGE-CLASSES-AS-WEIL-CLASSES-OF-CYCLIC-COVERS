import sys,itertools,collections; sys.path.insert(0,'attack3')
from common import *
from functools import reduce
# ---------- splitting of primes in K/K+ with local degrees
def DI(m,p):
    mm=m
    while mm%p==0: mm//=p
    pw={pow(p,k,mm) for k in range(mm)} if mm>1 else {0}
    D={u for u in units(m) if u%mm in pw} if mm>1 else set(units(m))
    I={u for u in units(m) if u%mm==1%mm} if mm>1 else set(units(m))
    return D,I
def span(m,*sets):
    S={1}
    for X in sets: S={s*x%m for s in S for x in X}
    # closure
    while True:
        T={s*t%m for s in S for t in S}
        if T==S: return S
        S=T
print("splitting in K/K+ (K=fixed field of H in Q(zeta_m)); locdeg=[F+_w:K+_v]; f,e of K+_v/Q_p")
for name,m,u in (("E55",110,31),("E68",204,53),("E69",69,4),("deg33(a)",33,4),("(b)66",66,25),("(c)84",84,79),("(d)39",39,29),("78a",78,29),("78b",78,43),("126",126,65)):
    H={pow(u,k,m) for k in range(order(u,m))}; pm={1,m-1}; out=[]
    for p in [q for q in range(2,m+1) if (2*m)%q==0 and all(q%r for r in range(2,q))]:
        D,I=DI(m,p); DH=span(m,D,H); IH=span(m,I,H)
        kind="ram" if (m-1) in IH else ("inert" if (m-1) in DH else "split")
        Dpm=span(m,D,pm); Hpm=span(m,H,pm)
        locdeg=len(Dpm&Hpm)//2
        Fkind="ram" if (m-1) in I else ("inert" if (m-1) in D else "split")
        nprimesKplus=len(units(m))//len(span(m,D,H,pm))
        out.append("%d:%s(F/F+ %s, locdeg %d, #primes of K+ %d)"%(p,kind,Fkind,locdeg,nprimesKplus))
    print("  %-9s"%name," ".join(out))
# ---------- free lifts on C_sym of E55, computed exactly in Z/110 (no floating point)
# sigma_kappa(t,y)=(w t, kappa y^31 t^-15 prod (t-w^k)^-q_k), kappa=zeta110^i.  Work with exponents: write w=zeta110^22.
m=110; e=[pow(31,k,m) for k in range(5)]; q=[(31*e[k]-e[(k+1)%5])//m for k in range(5)]
assert sum(e)+55==330 and sum(q)==(31*275-275)//110
# fibre at infinity: y = c t^3 (1+..), c^110=1, c=zeta^x.  sigma: c' (w t)^3 = kappa c^31 t^(93-15-sum q) -> x' = 31x + i - 3*22
assert 93-15-sum(q)==3
inf_fix=lambda i: any((31*x+i-66-x)%110==0 for x in range(110))
# order: sigma^5 on fibre at infinity is x -> x + (i-66)(1+31+31^2+31^3+31^4): trivial iff = 0 mod 110 (deck transformation determined by one point)
s=sum(pow(31,k,110) for k in range(5))%110
ord5=[i for i in range(110) if ((i-66)*s)%110==0]
# fibre at 0: y^2 = c t (1+..), c^55 = C := prod(-w^k)^{e_k} = (-1)^275 w^(sum k e_k) ; c = c0*zeta55^x.
# sigma: y^2 -> kappa^2 c^31 t^(31-30) prod(-w^k)^(-2 q_k) = c' w t   => c' = kappa^2 c^31 w^-1 P,  P = prod(-w^k)^(-2q_k) = w^(-2 sum k q_k)
# In exponents of zeta_110 (c0 = zeta110^g0 with 55*g0 = 55 + 22*sum(k e_k) mod 110):
E0=(55+22*sum(k*e[k] for k in range(5)))%110
g0s=[g for g in range(110) if (55*g-E0)%110==0]; g0=g0s[0]
# c = zeta110^(g0+2x), x mod 55;  c' exponent = 2i + 31(g0+2x) - 22 - 44*sum(k q_k)
zero_fix=lambda i: any((2*i+31*(g0+2*x)-22-44*sum(k*q[k] for k in range(5))-(g0+2*x))%110==0 for x in range(55))
free=[i for i in ord5 if not inf_fix(i) and not zero_fix(i)]
print("\nE55 C_sym: lifts of order 5: %d ; fixed over infinity: %d ; fixed over 0: %d ; both: %d ; free: %d ; quotient genus %d"%(
    len(ord5),sum(inf_fix(i) for i in ord5),sum(zero_fix(i) for i in ord5),sum(inf_fix(i) and zero_fix(i) for i in ord5),len(free),(191-1)//5+1))
# Riemann-Hurwitz for a non-free lift (11 fixed points over inf or 0?): count fixed points
for i in ord5:
    if inf_fix(i): print("   example with fixed pts over infinity: i=%d, #fixed=%d"%(i,sum((31*x+i-66-x)%110==0 for x in range(110)))); break
# genus of Q: C_sym / <g^55?> ... central subgroup: elements g^j commuting with sigma: j*(31-1)=0 mod 110 -> j mult of 11 -> order 10
print("   centre of <g>x|<sigma> inside <g>: order",sum(1 for j in range(110) if (30*j)%110==0))
# C/<g^11> is y^10 = t^55 prod (t-w^k)^{e_k} ~ exponents mod 10: 
ex10=[x%10 for x in e]+[55%10]; print("   quotient by centre: y^10 = prod, exponents mod 10:",ex10,"genus",(2-20+sum(10-gcd(x,10) for x in ex10))//2)
# threefold piece: m=55 curve genus 81; centre order 5: y^5=prod (t-w^k)^{e_k mod 5}
e55=[pow(26,k,55) for k in range(5)]; print("   threefold piece: exponents mod 5:",[x%5 for x in e55],"genus of y^5=prod(t-w^k):",(2-10+5*4)//2,"; /rotation: genus g' with 2*6-2 = 5(2g'-2)+ fixed-point terms")
# ---------- Prop count: refine the 184
m=110; L=std_lattice(m); U=units(m); a55=(1,31,71,81,91,55)
subs={tuple(sorted({pow(u,k,m) for k in range(order(u,m))})) for u in U}
out=[]
for H in subs:
    if len(H)<5: continue
    orbs={tuple(sorted({x*h%m for h in H})) for x in range(1,m)}
    free_=sorted(o for o in orbs if len(o)==len(H)); fixed=sorted(o[0] for o in orbs if len(o)==1)
    for r in range(1,4):
        for comb in itertools.combinations(free_,r):
            for nf in range(3):
                for fx in itertools.combinations(fixed,nf):
                    a=tuple(x for o in comb for x in o)+fx
                    if len(a)%2==0 and is_hodge(a,m) and not L.contains(gvec(a,m)): out.append(a)
haspair=lambda a: any(x!=m-x and (m-x) in a for x in a)
prim=lambda a: reduce(gcd,a+(m,))==1
va=gvec(a55,m)
same=sum(L.contains([(x-y) for x,y in zip(gvec(a,m),va)]) for a in out)
print("\nProp count(a): outside Lambda:",len(out),"| containing a cancelling pair (x,-x), x!=55:",sum(haspair(a) for a in out),
      "| imprimitive (all entries share a factor with 110):",sum(not prim(a) for a in out),
      "| primitive & no cancelling pair:",collections.Counter(len(a) for a in out if prim(a) and not haspair(a)),
      "| imprimitive & no pair:",collections.Counter(len(a) for a in out if (not prim(a)) and not haspair(a)),
      "| congruent to a55 mod Lambda:",same)
print("  index-2 check: 2*a55 in Lambda:",L.contains([2*x for x in va]))
# with repeated orbits / repeated fixed exponents allowed (the statement says 'tuples'): how many more?
# ---------- enumeration of sec:ex, including short orbits N<4
print("\nprimitive Hodge six-tuples = one free orbit of a cyclic H of index 4 (CM fixed field) + (6-N) H-fixed exponents:")
res=collections.defaultdict(lambda: collections.Counter())
for mm in range(5,400):
    U=units(mm); phi=len(U)
    if phi%4: continue
    N=phi//4
    if N>6: continue
    seen=set()
    for g in U:
        if order(g,mm)!=N: continue
        H=tuple(sorted({pow(g,k,mm) for k in range(N)}))
        if H in seen or (mm-1) in H: continue
        seen.add(H)
        fixed=[y for y in range(1,mm) if all((y*h-y)%mm==0 for h in H)]
        for x in range(1,mm):
            orb=sorted({x*h%mm for h in H})
            if len(orb)!=N or x!=orb[0]: continue
            for extra in itertools.combinations_with_replacement(fixed,6-N):
                a=tuple(orb)+extra
                if reduce(gcd,a+(mm,))!=1 or not is_hodge(a,mm): continue
                res[mm][(N,"distinct" if len(set(a))==6 else "repeated","unit-orbit" if gcd(x,mm)==1 else "nonunit-orbit")]+=1
for mm in sorted(res): print("  m=%d"%mm,dict(res[mm]))
