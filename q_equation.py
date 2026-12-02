# Twelfth session: a plane model of the genus-3 curve Q = R/<sigma>, R: Y^11 = prod_k (t - omega^k)^{c_k}, c = (1,9,4,3,5).
# W = Y + sigma(Y) + ... + sigma^4(Y) is sigma-invariant; over a value s = t^5 it takes 11 values.  We compute the
# elementary symmetric functions of these 11 values as functions of s and fit polynomials.
import mpmath as mp, itertools
mp.mp.dps=40
m=11; u=9; N=5; e=[pow(u,k,m) for k in range(N)]; om=mp.e**(2j*mp.pi/N); zeta=mp.e**(2j*mp.pi/m)
q=[(u*e[k]-e[(k+1)%N])//m for k in range(N)]; tot=sum(e)
c=mp.e**(2j*mp.pi*tot/(N*m))
F=lambda t: mp.fprod([(t-om**k)**e[k] for k in range(N)])
def sig(t,y): return om*t, c*y**u*mp.fprod([(t-om**k)**(-q[k]) for k in range(N)])
def Wvalues(s):
    t0=mp.root(s,5); y0=mp.root(F(t0),m); vals=[]
    for j in range(m):
        t,y=t0,y0*zeta**j; w=0
        for i in range(N):
            w+=y; t,y=sig(t,y)
        assert abs(t-t0)<mp.mpf(10)**(-30) and abs(y-y0*zeta**j)<mp.mpf(10)**(-25)
        vals.append(w)
    return vals
def elem(vals):
    P=[mp.mpf(1)]
    for v in vals:
        P=[ (P[i] if i<len(P) else 0) - v*(P[i-1] if i>=1 else 0) for i in range(len(P)+1)]
    return P            # coefficients of prod (X - v): P[j] multiplies X^{11-j}
S=[mp.mpc(0.3+0.37*k,0.21-0.13*k) for k in range(14)]
data=[elem(Wvalues(s)) for s in S]
deg=6; print("fit of the coefficient of X^(11-j) as a polynomial in s of degree <= %d:"%deg)
for j in range(1,12):
    A=mp.matrix([[s**d for d in range(deg+1)] for s in S]); b=mp.matrix([data[k][j] for k in range(len(S))])
    x=mp.lu_solve(A,b); r=mp.norm(A*x-b)
    co=[x[d] for d in range(deg+1)]
    nice=[(d,mp.nstr(v,12)) for d,v in enumerate(co) if abs(v)>mp.mpf(10)**(-15)]
    print("  j=%2d residual %s :"%(j,mp.nstr(r,3)),nice)

# check of the plane model: the discriminant in X should be a constant times s^8 (1-s)^10 (two 5-cycles over s = 0 and
# over infinity, an 11-cycle over s = 1), which gives genus 3 by Riemann-Hurwitz.
import numpy as np
def disc_at(s):
    vals=Wvalues(s); d=mp.mpf(1)
    for i in range(len(vals)):
        for j in range(i+1,len(vals)): d*= (vals[i]-vals[j])**2
    return d
pts=[mp.mpc(0.4,0.3),mp.mpc(1.7,-0.6),mp.mpc(-0.8,0.9),mp.mpc(2.3,1.1),mp.mpc(0.2,-1.4)]
rows=[]; rhs=[]
for s in pts:
    rows.append([1,float(mp.log(abs(s))),float(mp.log(abs(1-s)))]); rhs.append(float(mp.log(abs(disc_at(s)))))
sol=np.linalg.lstsq(np.array(rows),np.array(rhs),rcond=None)
print("discriminant ~ C * |s|^a * |1-s|^b with a = %.6f, b = %.6f (fit residual %.1e)"%(sol[0][1],sol[0][2],float(np.abs(np.array(rows)@sol[0]-np.array(rhs)).max())))
print("Riemann-Hurwitz with cycle types (5,5,1),(11),(5,5,1): 2g-2 = -22 + 8 + 10 + 8 = 4, g = 3")
