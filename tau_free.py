# Twelfth session: lifts tau = sigma g^k of the rotation to C_sym (degree 110).  Which have order 5 and act freely?
# Fixed points can only lie over t = 0 and t = infinity.  We follow the action on the two fibres numerically.
import mpmath as mp
mp.mp.dps=50
m=110; e=[1,31,81,91,71]; om=mp.e**(2j*mp.pi/5); zeta=mp.e**(2j*mp.pi/m)
q=[(31*e[k]-e[(k+1)%5])//m for k in range(5)]
def sig_y(t,y): return y**31*t**(-15)*mp.fprod([(t-om**k)**(-q[k]) for k in range(5)])
F=lambda t: t**55*mp.fprod([(t-om**k)**e[k] for k in range(5)])
# fibre over infinity: label x in Z/110 by  y/t^3 -> zeta^x  (y^110 ~ t^330)
T=mp.mpf(10)**12
def label_inf(t,y): return int(mp.nint(mp.arg(y/t**3)*m/(2*mp.pi)))%m
y0=mp.root(F(T),m); y0=y0*zeta**(-label_inf(T,y0))          # the point with label 0
imgs=[]
for x in (0,1):
    y=y0*zeta**x; imgs.append(label_inf(om*T,sig_y(T,y)))
a_inf=(imgs[1]-imgs[0])%m; b_inf=imgs[0]
print("fibre over infinity: sigma acts as x -> %d x + %d (mod 110)"%(a_inf,b_inf))
# fibre over 0: label x in Z/55 by (y^2/t)/c0 -> zeta55^x,  c0 = a fixed 55th root of prod(-omega^k)^{e_k}
t0=mp.mpf(10)**(-12); z55=mp.e**(2j*mp.pi/55)
c0=mp.root(mp.fprod([(-om**k)**e[k] for k in range(5)]),55)
def label_0(t,y): return int(mp.nint(mp.arg((y*y/t)/c0)*55/(2*mp.pi)))%55
yb=mp.root(F(t0),m)
l0=label_0(t0,yb); l1=label_0(t0,yb*zeta)                   # g shifts the label by l1-l0
s0=label_0(om*t0,sig_y(t0,yb)); s1=label_0(om*t0,sig_y(t0,yb*zeta))
shift=(l1-l0)%55; mult=((s1-s0)*pow(shift,-1,55))%55; const=(s0-mult*l0)%55
print("fibre over 0: g shifts the label by %d; sigma acts as x -> %d x + %d (mod 55)"%(shift,mult,const))
free=[]
for k in range(m):
    if (55*k)%m: continue                                    # order 5 needs sigma^5 g^{55k} = 1, sigma^5 = 1
    fix_inf=any((a_inf*(x+k)+b_inf-x)%m==0 for x in range(m))
    fix_0=any((mult*(x+shift*k)+const-x)%55==0 for x in range(55))
    if not fix_inf and not fix_0: free.append(k)
print("k with tau = sigma g^k of order 5 and no fixed point:",free[:12],"... (%d of the 55 even k)"%len(free))
print("genus of the quotient by a free tau: (191-1)/5+1 =",(191-1)//5+1)
