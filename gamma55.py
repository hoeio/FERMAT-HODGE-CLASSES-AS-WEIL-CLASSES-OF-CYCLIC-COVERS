# Gamma-monomial of E55: R = prod Gamma(b_i/55) / prod Gamma(<2 b_i/55>), b=(1,16,26,31,36).
# Both tuples have weight 2, so R should be algebraic (Deligne); E55 is the statement that this is "geometric".
from mpmath import mp, gamma, mpf, findpoly, sqrt, identify
mp.dps=60
b=(1,16,26,31,36); m=55
G=lambda t: __import__('functools').reduce(lambda x,y:x*y,[gamma(mpf(t*x%m)/m) for x in b])
for s in (2,4,8):
    R=G(1)/G(s)
    print("s=%d  R=%s"%(s,mp.nstr(R,30)))
    for k in (1,2,4):
        p=findpoly(R**k,8,maxcoeff=10**6,tol=mpf(10)**-40)
        if p: print("   minimal polynomial of R^%d (degree <=8):"%k,p); break
    else: print("   no polynomial of degree <= 8 with small coefficients for R, R^2, R^4")
