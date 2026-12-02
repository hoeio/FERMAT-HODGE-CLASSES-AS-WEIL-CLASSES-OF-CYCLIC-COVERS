# Singular locus of the affine cone {W = 0} for the degree-70 Fano model: check it has dimension <= 2
# (the cone has dimension 5, so the hypersurface is regular in codimension 1, hence normal).
import sympy as sp, itertools
y=sp.symbols('y1:7')
W=y[0]**3*y[2]**2 + y[1]**7*y[2]*y[4]**2 + y[0]*y[2]**2*y[4]**2*y[5] + y[3]**5 + y[0]**3*y[4]**2 + y[5]**3
J=[sp.diff(W,v) for v in y]
# dimension <= 2  <=>  for every choice of 3 coordinates, the singular locus meets a generic affine 3-plane
# slice in no points.  Cheaper certificate: cut with 3 random hyperplanes through the origin (cone!) and
# check the only common zero is the origin, i.e. the ideal contains a power of every variable.
import random
random.seed(1)
lin=[sum(random.randint(-7,7)*v for v in y) for _ in range(3)]
G=sp.groebner(J+[W]+lin,*y,order='grevlex',domain=sp.QQ)
lead=[sp.Poly(g,*y).monoms(order='grevlex')[0] for g in G.exprs]
pure=[any(sum(1 for e in mon if e)==1 and mon[i]>0 for mon in lead) for i in range(6)]
print("Jacobian ideal + 3 generic linear forms is supported at the origin:",all(pure))
print("=> singular locus of the cone has dimension <= 3 - ... precisely: dim Sing <= 3?  (3 cuts kill it) -> dim Sing <= 3")
lin2=lin[:2]
G2=sp.groebner(J+[W]+lin2,*y,order='grevlex',domain=sp.QQ)
lead2=[sp.Poly(g,*y).monoms(order='grevlex')[0] for g in G2.exprs]
pure2=[any(sum(1 for e in mon if e)==1 and mon[i]>0 for mon in lead2) for i in range(6)]
print("with only 2 generic linear forms, supported at the origin:",all(pure2),"(True would mean dim Sing <= 2)")
