# Explicit generator of the Hilbert class field of Q(sqrt(-55)) over its genus field Q(sqrt5, sqrt(-11)):
# find alpha = a + b*sqrt5 (or over sqrt(-11)) with: p = x^2+xy+14y^2  <=>  alpha is a square mod p.
from sympy import primerange, sqrt_mod
def principal(p):
    y=0
    while 55*y*y<=4*p:
        d=4*p-55*y*y; s=int(round(d**.5))
        if s*s==d and (s-y)%2==0: return True
        y+=1
    return False
ps=[p for p in primerange(7,40000) if p%11 in (1,3,4,5,9) and p%5 in (1,4)]
r5={p:sqrt_mod(5,p) for p in ps}; i2={p:pow(2,-1,p) if False else (p+1)//2 for p in ps}
pr={p:principal(p) for p in ps}
leg=lambda x,p: pow(x%p,(p-1)//2,p)==1
found=[]
for a2 in range(-12,13):
    for b2 in range(-12,13):
        if b2==0: continue
        for s in (1,):
            ok=all((leg((a2+b2*r5[p])*i2[p],p))==pr[p] for p in ps if (a2+b2*r5[p])%p)
            if ok: found.append((a2,b2,(a2*a2-5*b2*b2)/4))
print(len(ps),"primes split in the genus field;",sum(pr.values()),"principal")
for f in found[:12]: print("alpha = (%d + %d*sqrt5)/2, norm %s"%f)
