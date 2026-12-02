# Round 3. (1) Is attack3/check4.is_square_in_K sound?  (2) Independent, exact-integer squareness test for disc(P_p) disc(P_q).
# disc_p is evaluated at 250 digits at the 4 embeddings of K; if it is real and takes two values x1,x2 (i.e. lies in K^+, real quadratic),
# T=x1+x2 and Nn=x1*x2 are recognised as integers, and then everything is integer arithmetic:
#   x totally positive is a square in K  <=>  square in K^+  <=>  Nn = n^2 and T+2n or T-2n is a perfect square (z=sqrt x has trace t, norm +-n).
import sys,itertools; sys.path.insert(0,'attack3')
import mpmath as mp
from math import isqrt
from common import *
import check4_lib as L
mp.mp.dps=250; L.mp.mp.dps=250
def discs(m,u,fixed,p):
    N=order(u,m); orb=[pow(u,k,m) for k in range(N)]; H=set(orb); reps=[]; seen=set()
    for t in units(m):
        c=frozenset(t*h%m for h in H)
        if c not in seen: seen.add(c); reps.append(t)
    n1,n2=L.counts(m,orb,fixed,p); out=[]
    for t in reps:
        r,e=L.roots(m,n1,n2,t,p); out.append((mp.fprod((r[i]-r[j])**2 for i,j in itertools.combinations(range(4),2)),e[3]/p**2))
    return out
def toZ(x):
    n=int(mp.nint(x)); assert abs(x-n)<mp.mpf(10)**-100,("not an integer",mp.nstr(x,20)); return n
def TN(vals):   # vals: 4 values of an element of K
    assert all(abs(v.imag)<mp.mpf(10)**-150*max(1,abs(v.real)) for v in vals),"not real: not in K+"
    v=[x.real for x in vals]; a=v[0]; b=next(x for x in v if abs(x-a)>mp.mpf(10)**-100*abs(a))
    assert sorted(min(range(2),key=lambda i:abs(x-(a,b)[i])) for x in v)==[0,0,1,1]
    return toZ(a+b),toZ(a*b),a>0 and b>0
def is_sq_int(k): return k>=0 and isqrt(k)**2==k
def square_in_Kplus(T,Nn): return is_sq_int(Nn) and (is_sq_int(T+2*isqrt(Nn)) or is_sq_int(T-2*isqrt(Nn)))
def square_in_K(vals,beta):
    # K=K^+(sqrt beta), beta<0 rational (beta=-3 for (a),(b),(c)); squares of K inside K^+ are a^2 and beta*b^2 (a,b in K^+).
    T,Nn,pos=TN(vals)
    if Nn<0: return False                      # mixed signs: not a square in K
    if pos: return square_in_Kplus(T,Nn)
    assert beta is not None,"totally negative element and K is not K^+(sqrt of a rational)"
    return square_in_Kplus(beta*T,beta*beta*Nn) if False else square_in_Kplus(T*beta//(beta*beta) if False else T*beta, Nn*beta*beta) and True if False else _neg(T,Nn,beta)
def _neg(T,Nn,beta):
    # x = beta*b^2  <=>  x/beta = b^2 ; x/beta has trace T/beta, norm Nn/beta^2 ; equivalently beta*x = (beta*b)^2 has trace beta*T, norm beta^2*Nn
    return square_in_Kplus(beta*T,beta*beta*Nn)
cases=[("(a) 33",33,4,[22],(331,661,991),-3),("(b) 66",66,25,[55],(331,661,991),-3),("(c) 84",84,79,[],(337,421,673),-3),("(d) 39",39,29,[],(79,157,313),None)]
allok=True
for name,m,u,fx,ps,beta in cases:
    D={p:discs(m,u,fx,p) for p in ps}
    rou=[next((q for q in range(1,13) if abs(e**q-1)<mp.mpf(10)**-100),None) for p in ps for d,e in D[p]]
    V={p:[d for d,e in D[p]] for p in ps}
    info={p:TN(V[p]) for p in ps}
    ctl=[square_in_K([x*x for x in V[p]],beta) for p in ps]; ctl2=[square_in_K([beta*x*x for x in V[p]],beta) for p in ps] if beta else ['n/a']
    single=[square_in_K(V[p],beta) for p in ps]
    prod=[(p,q,square_in_K([x*y for x,y in zip(V[p],V[q])],beta)) for p,q in itertools.combinations(ps,2)]
    # the OLD routine of check4.py, at 60 digits as it was used, on the control disc_p^2 and on a non-square of K^+ (2*disc_p^2 or 3*..)
    mp.mp.dps=60
    import check4_lib as O
    old_ctl=[O.is_square_in_K([mp.mpc(x)*mp.mpc(x) for x in V[p]]) for p in ps]
    mp.mp.dps=250
    old_hi=[O.is_square_in_K([x for x in V[p]]) for p in ps]     # old routine at 250 digits with tol 1e-30 on disc_p itself
    print("%s | orders of e4/p^2: %s | disc_p in K+ and totally positive: %s | NEW exact test: control disc_p^2 %s (and beta*disc_p^2 %s), disc_p %s, disc_p*disc_q %s"%(
        name,sorted(set(rou)),[info[p][2] for p in ps],ctl,ctl2,single,prod))
    print("      OLD check4 routine: control disc_p^2 at 60 digits -> %s (should be True) ; disc_p at 250 digits -> %s (new exact test says %s)"%(old_ctl,old_hi,single),flush=True)
    allok&=all(ctl) and not any(s for _,_,s in prod)
print("SUMMARY new exact test: controls all True and all disc_p*disc_q non-squares in K:",allok)
