import sys; sys.path.insert(0,'attack3')
from common import *
import numpy as np, mpmath as mp
from sympy import jacobi_symbol
def kron_odd(D,t,cond):   # Kronecker symbol (D/t) for D=1 mod 4, t>0 coprime to D: periodic mod |D|
    while t%2==0: t+=cond
    return int(jacobi_symbol(D%t,t)) if t>1 else 1
def count(m,D):
    U=np.array(units(m)); target=np.array([kron_odd(D,int(t)%abs(D) or abs(D),abs(D))==1 for t in U])
    hits=[]
    for c0 in range(1,m):
        c1=np.arange(c0,m)[:,None]; c2=(-c0-c1)%m
        w=((U[None,:]*c0)%m+(U[None,:]*c1)%m+(U[None,:]*c2)%m)//m
        ok=(c2[:,0]!=0)&(c2[:,0]>=c1[:,0])
        h=ok&(((w==1)==target[None,:]).all(axis=1)|((w==2)==target[None,:]).all(axis=1))
        for i in np.nonzero(h)[0]: hits.append((c0,int(c1[i,0]),int(c2[i,0])))
    return hits
print("positive control: curve characters mod 39 with the CM type of Q(sqrt -39):",count(39,-39)[:6])
print("positive control: mod 78:",len(count(78,-39)),"| mod 11 for Q(sqrt -11):",count(11,-11)[:4],"| mod 7, Q(sqrt -7):",count(7,-7)[:4])
for m in range(55,441,55): print("m=%d: characters with CM type of Q(sqrt -55): %d"%(m,len(count(m,-55))),flush=True)
# Klein cubic: five binary cubics (s-s_j)^2 (s-s_{j+1}), s_j = zeta_11^{c_j}, c=(1,9,4,3,5): rank of the 5x4 coefficient matrix
mp.mp.dps=80
def rankdata(c):
    z=mp.e**(2j*mp.pi/11); s=[z**k for k in c]; rows=[]
    for j in range(5):
        a,b=s[j],s[(j+1)%5]   # (x-a)^2 (x-b) = x^3 -(2a+b)x^2 + (a^2+2ab)x - a^2 b
        rows.append([1,-(2*a+b),a*a+2*a*b,-a*a*b])
    M=mp.matrix(rows); S=mp.svd_c(M,compute_uv=False); return [mp.nstr(x,5) for x in S]
print("singular values at c=(1,9,4,3,5):",rankdata((1,9,4,3,5)))
print("singular values at c=(1,2,3,4,5) (control):",rankdata((1,2,3,4,5)))
# exact: 4x4 minors vanish in Q(zeta_11)?  use sympy cyclotomic arithmetic
import sympy as sp
x=sp.symbols('x'); Phi=sp.Poly(sp.cyclotomic_poly(11,x),x)
def red(e): return sp.Poly(e,x).rem(Phi)
c=(1,9,4,3,5); s=[x**k for k in c]; rows=[]
for j in range(5):
    a,b=s[j],s[(j+1)%5]; rows.append([sp.Integer(1),-(2*a+b),a*a+2*a*b,-a*a*b])
import itertools
ok=all(red(sp.expand(sp.Matrix([rows[i] for i in S]).det())).is_zero for S in itertools.combinations(range(5),4))
print("all five 4x4 minors vanish exactly in Q(zeta_11):",ok)
