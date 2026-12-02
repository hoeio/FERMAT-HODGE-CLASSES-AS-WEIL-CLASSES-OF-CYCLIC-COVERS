# Which imaginary quadratic fields K can have an elliptic atom on a Fermat curve (3 entries) or threefold (5 entries)?
# Per entry of order f*n (f = conductor of K) the character sum is h(K) * prod_{p|n, p not | f}(1 - chi(p)) / phi(f n)
# of the total (in units where an elliptic type needs 1/2; K = Q(i), Q(sqrt-3) have extra units: factor 2/w).
# So the best per-entry value is a = (2h/w) * B / phi(f), B = 2 if f is odd and chi(2) = -1 else 1  (n = 2),
# times 1 if chi(3) = -1 and 3 does not divide f (n = 3 keeps the value).  Need (#entries) * a >= 1/2.
from math import gcd
from fractions import Fraction as F
from sympy import factorint, totient, jacobi_symbol
def h_and_forms(D):                       # class number of discriminant D<0 by reduced forms
    n=0; a=1
    while 3*a*a<=-D:
        for b in range(-a+1,a+1):
            if (b*b-D)%(4*a)==0:
                c=(b*b-D)//(4*a)
                if c>=a and not (b<0 and c==a) and gcd(gcd(a,abs(b)),c)==1: n+=1
        a+=1
    return n
def fund(D):
    if D%4==1: return all(e==1 for e in factorint(-D).values())
    if D%4==0:
        q=D//4
        return q%4 in (2,3) and all(e==1 for e in factorint(-q).values())
    return False
def kron2(D): return 0 if D%2==0 else (1 if D%8 in (1,7) else -1)
rows=[]
for f in range(3,3000):
    D=-f
    if not fund(D): continue
    h=h_and_forms(D); w=6 if D==-3 else 4 if D==-4 else 2
    B=2 if kron2(D)==-1 else 1
    a=F(2*h*B,w*totient(f))
    if 5*a>=F(1,2):
        t=len(factorint(f)); two=1
        while h%(2*two)==0: two*=2
        order4=two>2**(t-1)
        rows.append((f,h,str(a),"curve" if 3*a>=F(1,2) else "threefold","order-4 class" if order4 else ""))
for r in rows: print("disc -%d  h=%d  best per-entry value %s  %s  %s"%r)
print("fields:",len(rows))
