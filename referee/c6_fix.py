# Referee C6: five-point curve y^55 = prod (t-w^k)^{e_k}, e=(1,31,26,36,16): lift with c_inf=0; c_0 mod 5 from kappa^11 * g0^6
import cmath; from math import pi
m,u,N=55,31,5; e=[pow(u,k,m) for k in range(N)]; s=sum(e)//m; q=[(u*e[k]-e[(k+1)%N])//m for k in range(N)]
w=cmath.exp(2j*pi/N); g0=1; kap=w**s
for k in range(N): g0*=(-w**k)**e[k]; kap*=(-w**k)**(-q[k])
val=kap**11*g0**6
print("e",e,"s",s,"q",q,"| zeta_5^{c_0} =",val,"c_0 mod 5 =",round(cmath.phase(val)/(2*pi)*5)%5)
# genus bookkeeping
def genus(m,exps):   # y^m = prod (t-p_j)^{a_j}, all points listed incl. those with a=0 mod m omitted
    from math import gcd
    return 1+(-2*m+sum(m-gcd(a,m) for a in exps))//2
print("genus C_sym(110):",genus(110,[1,31,81,91,71,55]),"| five-point(55):",genus(55,e),"| R (11):",genus(11,[1,9,4,3,5]),"| C* (5):",genus(5,[1]*5))
print("eigen dims of C_sym by order of character:",{d:sum(1 for k in range(1,110) if 110//__import__('math').gcd(k,110)==d)*(sum(1 for a in [1,31,81,91,71,55] if (a*(110//d))%110)-2)//2 for d in (2,5,10,11,22,55,110)})
