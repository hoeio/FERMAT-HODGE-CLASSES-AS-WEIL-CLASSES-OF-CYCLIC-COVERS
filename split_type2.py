# Thirteenth session, corrected after self-review while drafting the paper.
# Split type of the K-hermitian form on the compressed carrier: at a prime of K+ that is inert in K one needs the valuation of
# the discriminant to be even.  The F-form (F = Q(zeta_m)) has discriminant supported on the primes dividing 1 - zeta^{a_j}
# (twisted_form.py).  disc_K = disc_F * (norm from F), so the parity at an inert prime P of K+ can be read off from the F-form
# only if (i) the primes of F+ above P are inert in F (otherwise norms from F have arbitrary valuation there), and
# (ii) the ramification index of F+/K+ at P is odd.  This script decides, prime by prime, which case applies.
from math import gcd
def units(m): return [u for u in range(1,m) if gcd(u,m)==1]
def DI(m,p):
    mm=m
    while mm%p==0: mm//=p
    pw=set(); x=1%mm if mm>1 else 0
    if mm>1:
        while True:
            pw.add(x); x=x*p%mm
            if x==1%mm: break
    D=[u for u in units(m) if (mm==1 or u%mm in pw)]; I=[u for u in units(m) if (mm==1 or u%mm==1%mm)]
    return set(D),set(I)
def stab(m,a): return [u for u in units(m) if sorted((u*x)%m for x in a)==sorted(x%m for x in a)]
def isprime(n): return n>1 and all(n%q for q in range(2,int(n**.5)+1))
def ppower(n): return len([q for q in range(2,n+1) if n%q==0 and isprime(q)])==1
cases=[("E55",110,(1,31,71,81,91,55)),("E68",204,(1,13,53,77,157,161,169,185)),("E69",69,(1,4,13,16,25,31,49,52,55,58,64,46)),
       ("degree 33",33,(1,4,16,25,31,22)),("degree 66",66,(1,25,31,37,49,55)),("degree 84",84,(1,25,37,43,67,79)),
       ("degree 39",39,(1,14,16,22,29,35)),("degree 78a",78,(1,29,35,53,55,61)),("degree 78b",78,(1,25,43,49,55,61)),("degree 126",126,(1,65,67,71,79,95))]
for name,m,a in cases:
    H=set(stab(m,a)); U=units(m); c=m-1; verdict=[]; undetermined=[]; ram=[]
    nonunit=sorted({q for x in a for q in range(2,m+1) if isprime(q) and ppower(m//gcd(x,m)) and (m//gcd(x,m))%q==0})
    for p in [q for q in range(2,2*m) if isprime(q) and (2*m)%q==0]:
        D,I=DI(m,p); DH={(d*h)%m for d in D for h in H}; IH={(i*h)%m for i in I for h in H}
        if c in IH: kind="ramified"; ram.append(p)
        elif c in DH: kind="inert"
        else: kind="split"
        note=""
        if kind=="inert":
            inertF=(c in D) and (c not in I)
            eF=len(I); eK=len(I)//len(I&H) if True else 0          # ramification index of p in K = |image of I in G/H|
            eK=len({frozenset((i*h)%m for h in H) for i in I}); e_rel=eF//eK
            unit=(p not in nonunit)
            if m%p!=0: note="unit (p does not divide m: unimodular by descent along the unramified F/K)"
            elif inertF and e_rel%2==1 and unit: note="even valuation (unit upstairs, parity transfers)"
            elif inertF and e_rel%2==1: note="discriminant not a unit above %d: undetermined"%p; undetermined.append(p)
            else: note="parity does not transfer from F (F/F+ %s there, e(F+/K+) = %d): undetermined"%("inert" if inertF else "split",e_rel); undetermined.append(p)
        verdict.append((p,kind,note))
    if undetermined: concl="NOT ESTABLISHED (inert primes %s)"%undetermined
    elif len(ram)==0: concl="split type"
    else:
        # number of primes of K+ above each ramified p
        cnt=sum(len(U)//len({(d*h*s)%m for d in DI(m,p)[0] for h in H for s in (1,c)}) for p in ram)
        concl="split type (single ramified prime, product formula)" if cnt==1 else "NOT ESTABLISHED (%d ramified primes)"%cnt
    print(name,"| |H| =",len(H),"|",[(p,k) if not n else (p,k,n) for p,k,n in verdict],"=>",concl)
