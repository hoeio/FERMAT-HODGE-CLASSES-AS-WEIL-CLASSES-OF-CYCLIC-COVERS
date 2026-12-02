# Independent check (my own code) of the key computations in rStation hodge_conjecture/180 (lelong_ridge, 29 Nov 2026):
# the quotient of X^4_110 by H = Lambda^perp x| S_5 is birational to m^2 + n*P_11(e1,e2,e3,e4,n^5) = 0, a conic bundle.
import sympy as sp, itertools
from math import gcd
L=110; a=(1,31,81,91,71,55)
U=[t for t in range(1,L) if gcd(t,L)==1]
print("alpha is a Hodge character of X^4_110:", all(sum((t*x)%L for x in a)==3*L for t in U), "| first five entries distinct mod 11:", len({x%11 for x in a[:5]})==5, "| alpha mod 10:", tuple(x%10 for x in a), "| alpha mod 11:", tuple(x%11 for x in a))
# 1. invariance of the generators under Lambda^perp: K10 = {g in mu_10^6 : g0..g4 g5^5 = 1}, K11 = {(1,..,1,z)}, and S_5
#    t = x0..x4, w = x5^11, s_i = x_i^10, n = t^2, m = t w^5: exponents of g5 after eliminating g0..g4 product = g5^-5 (mod 10)
print("n=t^2 invariant under K10:", (2*(-5))%10==0, "| m=t*w^5 invariant under K10:", (-5+5*11)%10==0, "| w invariant under K11:", 11%11==0)
# 2. the relation: sum_i s_i^11 + w^10 = 0 on X, m^2 = t^2 w^10 = n*v, e5 = prod s_i = t^10 = n^5
e=sp.symbols('e1:6'); s=sp.symbols('s0:5'); n=sp.symbols('n')
# power sum p_11 in elementary symmetric functions by Newton's identities
p=[None]*12
for k in range(1,12):
    val=0
    for i in range(1,k): val+=(-1)**(i-1)*(e[i-1] if i<=5 else 0)*p[k-i]
    val+=(-1)**(k-1)*k*(e[k-1] if k<=5 else 0)
    p[k]=sp.expand(val)
P11=p[11]
el=[sum(sp.prod(c) for c in itertools.combinations(s,k)) for k in range(1,6)]
chk=sp.expand(P11.subs(dict(zip(e,el)))-sum(x**11 for x in s))
print("P_11(e) equals the 11th power sum:", chk==0)
Q=sp.Poly(sp.expand(P11.subs(e[4],n**5)),e[3])
print("degree of P_11(e1,e2,e3,e4,n^5) in e4:", Q.degree(), "| leading coefficient in e4:", sp.factor(Q.all_coeffs()[0]))
# conic m^2 + n*(A e4^2 + B e4 + C) = 0 over the function field of (n,e1,e2,e3): non-degenerate iff n*A*(B^2-4AC) != 0
A,B,C=Q.all_coeffs()
print("conic non-degenerate (discriminant not identically zero):", sp.expand(B**2-4*A*C)!=0)
# 3. degree of X -> V: 120 * (10^4 * 55 / 5) = |H| = 110^5 / (10 * 11^4) * 120
print("generic fibre:", 120*(10**4*55//5), "| |H| =", (110**5//(10*11**4))*120)
