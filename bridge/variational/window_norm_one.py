from fractions import Fraction as Fr
# exact arithmetic in Q(sqrt d): (a,b) means a + b*sqrt(d)
def mul(x,y,d): return (x[0]*y[0]+d*x[1]*y[1], x[0]*y[1]+x[1]*y[0])
def nrm(x,d): return x[0]*x[0]-d*x[1]*x[1]
def smul(c,x): return (c*x[0], c*x[1])
def eq(x,y): return x[0]==y[0] and x[1]==y[1]

for d,pi,eps in [(21,(Fr(3,2),Fr(1,2)),(Fr(5,2),Fr(1,2))),
                 (33,(Fr(6),Fr(1)),(Fr(23),Fr(4)))]:
    print("=== F = Q(sqrt %d) ===" % d)
    print("  pi  =", pi, " Nm(pi)  =", nrm(pi,d))
    print("  eps =", eps, " Nm(eps) =", nrm(eps,d))
    # totally positive?
    import math
    r=math.sqrt(d)
    e1=float(eps[0])+float(eps[1])*r; e2=float(eps[0])-float(eps[1])*r
    print("  eps embeddings: %.6f, %.6f  -> totally positive: %s" % (e1,e2,e1>0 and e2>0))
    # is pi^2 == 3*eps ?
    lhs=mul(pi,pi,d); rhs=smul(Fr(3),eps)
    print("  pi^2 =", lhs, "   3*eps =", rhs, "  equal:", eq(lhs,rhs))
    # hence -eps = -3 * (pi/3)^2 : check -eps * (3/pi^2) == -3/... do it directly
    # -eps = -3 * s^2 with s = pi/3
    s=smul(Fr(1,3),pi)
    chk=smul(Fr(-3),mul(s,s,d))
    print("  -3*(pi/3)^2 =", chk, "   -eps =", smul(Fr(-1),eps), "  equal:", eq(chk,smul(Fr(-1),eps)))
    # so F(sqrt(-eps)) = F(sqrt(-3)) : same quartic CM field
    # is eps a fundamental-unit-like generator? check eps is not a square in F:
    # if eps = (a+b r)^2 then Nm = (a^2-d b^2)^2 = 1 -> a^2-d b^2 = +-1, and 2ab = eps_b
    print("  eps a square in F?  -> would need rational a,b with a^2+d b^2 = eps_0, 2ab = eps_1")
    a2pb2=eps[0]; ab2=eps[1]
    # a^2 + d b^2 = eps0 and 2ab = eps1 -> solve
    disc = a2pb2*a2pb2 - d*ab2*ab2
    print("     discriminant of that system (must be a rational square):", disc, "= Nm(eps)")
