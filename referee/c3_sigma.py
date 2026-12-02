# Referee C3: exact bookkeeping for the lift of t -> omega t, no floating point for the order question.
# f = t^b * prod_k (t-w^k)^{e_k}, e_k = a u^k mod m (integer reps), u b = b mod m.
# f(wt) = w^S f(t)^u t^{-m qb} prod (t-w^{k})^{-m q_k'}   with exact integer exponents (checked below as polynomial-exponent identities).
# With Y = y/t^s (s=S/m) at infinity (unramified), the lift y -> w^s y^u t^{-qb} prod (t-w^k)^{-q_k} sends Y -> Y^u at t=inf:
# it fixes the point Y=1, so its N-th power is a deck transformation with a fixed point = identity.  Order exactly N.
import cmath
from math import gcd, pi
def check(name,m,a0,u,N,b):
    e=[a0*pow(u,k,m)%m for k in range(N)]; S=sum(e)+b
    assert pow(u,N,m)==1 and all(pow(u,k,m)!=1 for k in range(1,N)) and (u*b-b)%m==0 and S%m==0, name
    s=S//m
    # exponent of (t-w^k) in f(wt): e_{k+1}; in f^u: u e_k ; need u e_k - e_{k+1} = m q_k
    q=[(u*e[k]-e[(k+1)%N])//m for k in range(N)]; assert all(u*e[k]-e[(k+1)%N]==m*q[k] for k in range(N))
    qb=(u*b-b)//m
    # degree at infinity of Y∘sigma / Y^u :  u*s - qb - sum q - s  must vanish
    deg=u*s-qb-sum(q)-s
    tot=sum(pow(u,k,m) for k in range(N))%m
    lifts_orderN=sum(1 for c in range(m) if c*tot%m==0)
    print(name,"| exponents",e,"+",b,"at 0 | s =",s,"| q =",q,"qb =",qb,"| degree defect at infinity:",deg,"| 1+u+..+u^(N-1) mod m =",tot,"| lifts of order N:",lifts_orderN,"of",m)
    return e,q,qb,s
check("E55",110,1,31,5,55); check("deg33",33,1,4,5,22); check("E68",204,1,53,8,0); check("E69",69,1,4,11,46)
check("E55 threefold",55,1,31,5,0); check("66",66,1,25,5,55); check("84",84,1,67,6,0); check("39",39,1,29,6,0); check("126",126,1,65,6,0)
# numeric: for E55, the lift with c_inf=0: its action on the 55 points over t=0, label Z=y^2/t: Z -> kappa Z^u ; c_0 mod 5 from (kappa Z0^{u-1})^{11}
m,u,N,b=110,31,5,55; e,q,qb,s=check("E55 again",110,1,31,5,55)
w=cmath.exp(2j*pi/N); g0=1
for k in range(N): g0*=(-w**k)**e[k]
kap=w**(2*s)/w
for k in range(N): kap*=(-w**k)**(-2*q[k])
val=kap**11*g0**6          # = zeta_5^{c_0}
print("zeta_5^{c_0} =",val,"|val|=%.12f"%abs(val),"c_0 mod 5 =",round(cmath.phase(val)/(2*pi)*5)%5)
