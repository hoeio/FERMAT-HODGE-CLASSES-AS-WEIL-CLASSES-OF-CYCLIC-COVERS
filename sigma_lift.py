# Twelfth session: the lift of the rotation t -> omega t to C_sym: y^110 = t^55 prod_k (t - omega^k)^{e_k}, e = (1,31,81,91,71).
# sigma(t, y) = (omega t,  y^31 * t^(-15) * prod_k (t - omega^k)^(-q_k)),  e_{k+1} = 31 e_k - 110 q_k.
# Checks: (1) sigma maps the curve to itself; (2) sigma g sigma^{-1} = g^31 for g: y -> zeta y; (3) sigma^5 = g^j, which j.
import mpmath as mp
mp.mp.dps=60
m=110; e=[1,31,81,91,71]; om=mp.e**(2j*mp.pi/5); zeta=mp.e**(2j*mp.pi/110)
q=[(31*e[k]-e[(k+1)%5])//110 for k in range(5)]; assert all(31*e[k]-110*q[k]==e[(k+1)%5] for k in range(5)); print("q =",q)
def F(t): return t**55*mp.fprod([(t-om**k)**e[k] for k in range(5)])
def sigma(t,y,c=1):
    return om*t, c*y**31*t**(-15)*mp.fprod([(t-om**k)**(-q[k]) for k in range(5)])
t0=mp.mpc('0.37','0.81'); y0=mp.root(F(t0),110)          # a point of the curve
t1,y1=sigma(t0,y0)
print("(1) sigma(point) on the curve: |y^110/F(t) - 1| =",mp.nstr(abs(y1**110/F(t1)-1),5))
# (2) sigma(t, zeta y) = (omega t, zeta^31 * sigma_y)
t2,y2=sigma(t0,zeta*y0); print("(2) sigma(g x) = g^31 sigma(x): |ratio - zeta^31| =",mp.nstr(abs(y2/y1-zeta**31),5))
# (3) fifth power
t,y=t0,y0
for i in range(5): t,y=sigma(t,y)
r=y/y0; j=mp.arg(r)*110/(2*mp.pi)
print("(3) sigma^5: t returns:",mp.nstr(abs(t-t0),5),"| y -> zeta^j y with j =",mp.nstr(j%110,12),"| |r| =",mp.nstr(abs(r),12))
# other lifts: (sigma g^k)^5 = sigma^5 g^{k(1+31+31^2+31^3+31^4)} = sigma^5 g^{55k}
print("    1+31+...+31^4 mod 110 =",sum(pow(31,i,110) for i in range(5))%110)
