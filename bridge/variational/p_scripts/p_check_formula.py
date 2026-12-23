"""Cross-checks of chi on B against the earlier computed values. Exact; exit 0 on success."""
from p_core import *
out = []
def run(name, D, cs, q, scal=None):
    Mo = Model(D, OF_basis(D, scal), cs, q)
    me, mo, Ge, Go = analyse(Mo)
    out.append("%-46s I=%-6s min even=%-6s min odd=%-6s  Gram even=%s  odd=%s" % (
        name, Mo.I, me, mo, [[int(x) for x in r] for r in Ge], [[int(x) for x in r] for r in Go]))
    return Mo, me, mo, Ge, Go

# --- split case F = Q x Q, product of two principal surfaces, q = 1: I_p box I_p'
Mo, me, mo, Ge, Go = run("split D=1, product lattice, q=1", 1, [ONE, ONE], ONE)
assert Mo.integral(Mo.c1c2) and Mo.chi(Mo.c1c2) == 4 and me == 4          # ch(I_p box I_p'), chi = 4
assert Mo.c1c2[FULL] * Mo.orient == 1                                     # chi(E) = int ch_4 = 1
assert Mo.chi(Mo.t1t2) == 4 and mo == 4   # odd: Theta_1 c_2 (m a zero divisor of Q x Q) has chi = 4

# --- F = Q(sqrt 13), principal lattice O_F^2 + (O_F^dual)^2, q = (13+3 sqrt13)/2
A = Alg(13); isq = A.inv(F(0, 1))
q13 = F(Fr(13, 2), Fr(3, 2)); assert A.nm(q13) == 13
Mo, me, mo, Ge, Go = run("Q(sqrt13) principal, q=(13+3s)/2", 13, [isq, isq], q13)
assert Mo.I == 1 and Mo.integral(Mo.c1c2) and Mo.chi(Mo.c1c2) == 52 and min(me, mo) == 52
assert Ge[0][0]*Ge[1][1] - Ge[0][1]**2 == 52*676 and Go[0][0]*Go[1][1] - Go[0][1]**2 == 676*260 - 416**2

# --- F = Q(sqrt 21): principal lattice, q = 3 and q' = eps
A = Alg(21); isq = A.inv(F(0, 1)); eps = F(Fr(5, 2), Fr(1, 2)); assert A.nm(eps) == 1
Mo, me, mo, Ge, Go = run("Q(sqrt21) principal, q=3", 21, [isq, isq], F(3))
assert min(me, mo) == 24 and Mo.chi(Mo.c1c2) == 36
Mo, me, mo, Ge, Go = run("Q(sqrt21) principal, q=eps", 21, [isq, isq], eps)
assert min(me, mo) == 20 and Mo.chi(Mo.c1c2) == 4 and not Mo.integral(Mo.c1c2)
assert Ge[0][0]*Ge[1][1] - Ge[0][1]**2 == 1764*260 - 672**2 and Go[0][0]*Go[1][1] - Go[0][1]**2 == 420*152 - 252**2
v = {m: 21*c for m, c in Mo.c1c2.items()}; assert Mo.integral(v) and Mo.chi(v) == 1764
# rank-one minimum 84 = 4 D_F: Psi = x1^y1/sqrt21 + x2^y2, q = eps  (J = O_F)
Mo, me, mo, Ge, Go = run("Q(sqrt21) Psi=x1y1/s+x2y2, q=eps", 21, [isq, ONE], eps)
assert Mo.I == 21 and Mo.integral(Mo.c1c2) and Mo.chi(Mo.c1c2) == 84

# --- F = Q(sqrt 33)
A = Alg(33); isq = A.inv(F(0, 1)); eps = F(23, 4); assert A.nm(eps) == 1
Mo, me, mo, Ge, Go = run("Q(sqrt33) principal, q=3", 33, [isq, isq], F(3))
assert min(me, mo) == 24
Mo, me, mo, Ge, Go = run("Q(sqrt33) principal, q=eps", 33, [isq, isq], eps)
assert min(me, mo) == 24 and Mo.chi(Mo.c1c2) == 4 and not Mo.integral(Mo.c1c2)
v = {m: 33*c for m, c in Mo.c1c2.items()}; assert Mo.integral(v) and Mo.chi(v) == 4356
Mo, me, mo, Ge, Go = run("Q(sqrt33) Psi=x1y1/s+x2y2, q=eps", 33, [isq, ONE], eps)
assert Mo.I == 33 and Mo.integral(Mo.c1c2) and Mo.chi(Mo.c1c2) == 132

# --- sharpness of Theorem A: K = F(i) (q = 1), principal lattice: chi = 8 in both parts (Markman's alpha, beta)
A = Alg(21); isq = A.inv(F(0, 1))
Mo, me, mo, Ge, Go = run("Q(sqrt21) principal, q=1  [K=F(i)]", 21, [isq, isq], ONE)
assert me == 8 and mo == 8

print("\n".join(out)); print("ALL FORMULA CROSS-CHECKS PASSED")
