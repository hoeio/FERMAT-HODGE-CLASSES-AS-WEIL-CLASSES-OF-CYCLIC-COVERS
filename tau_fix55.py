# Twelfth session: lifts of the rotation to the five-point curve y^55 = prod (t - omega^k)^{e_k}, e = 26^k mod 55.
# Number of fixed points of each lift of order 5, and the genus of the quotient (the curve has genus 81).
import mpmath as mp
mp.mp.dps=50
m=55; u=26; e=[pow(u,k,m) for k in range(5)]; om=mp.e**(2j*mp.pi/5); zeta=mp.e**(2j*mp.pi/m)
q=[(u*e[k]-e[(k+1)%5])//m for k in range(5)]; tot=sum(e); assert tot%m==0
c=mp.e**(2j*mp.pi*tot/(5*m))
F=lambda t: mp.fprod([(t-om**k)**e[k] for k in range(5)])
sig=lambda t,y: c*y**u*mp.fprod([(t-om**k)**(-q[k]) for k in range(5)])
def affine(tpt,label):
    y0=mp.root(F(tpt),m); y0=y0*zeta**(-label(tpt,y0))
    i0=label(om*tpt,sig(tpt,y0)); i1=label(om*tpt,sig(tpt,y0*zeta))
    return (i1-i0)%m,i0
T=mp.mpf(10)**10; d=tot//m
lab_inf=lambda t,y: int(mp.nint(mp.arg(y/t**d)*m/(2*mp.pi)))%m
c0=mp.root(F(mp.mpf(0)),m)
lab_0=lambda t,y: int(mp.nint(mp.arg(y/c0)*m/(2*mp.pi)))%m
aI,bI=affine(T,lab_inf); a0,b0=affine(mp.mpf(10)**(-10),lab_0)
print("sigma on the fibre over infinity: x -> %d x + %d ; over 0: x -> %d x + %d  (mod 55)"%(aI,bI,a0,b0))
from collections import Counter
cnt=Counter()
for k in range(m):                       # all lifts sigma g^k have order 5 here (1+u+..+u^4 = 0 mod 55)
    f=sum(1 for x in range(m) if (aI*(x+k)+bI-x)%m==0)+sum(1 for x in range(m) if (a0*(x+k)+b0-x)%m==0)
    cnt[f]+=1
for f,n in sorted(cnt.items()): print("  lifts with %2d fixed points: %2d  -> genus of the quotient %d"%(f,n,((2*81-2)-4*f)//10+1))
