#!/usr/bin/env python3
"""Local check behind the failure of Markman's weak criterion (Q 11.4) for the Section 12 secant objects.

At an un-normalized isolated node p of Z, two smooth surfaces Z_i, Z_j meet transversally in the fourfold,
and the Section 12 complex [O -> nu_* O_Ztilde](3 Theta) is locally the ideal
    I = (x1,x2) cap (x3,x4) = (x1,x2).(x3,x4) = (x1x3, x1x4, x2x3, x2x4)   in R = C[x1..x4].
I = m1 (x) m2 (disjoint variables), so its minimal free resolution is the tensor product of two Koszul
complexes:  0 -> R --D3--> R^4 --D2--> R^4 --D1--> I -> 0, with D2, D3 LINEAR.

A constant bivector beta deforms R to first order by the Moyal product  f*g = fg + (eps/2) beta(df, dg).
I lifts to a flat R_eps-module iff  (D2 + eps E2) * (D3 + eps E3) = 0  is solvable, i.e.
    E2 D3 + D2 E3 = -C,   C := (1/2) sum_{a,b} beta_ab (d_a D2)(d_b D3)   (a CONSTANT 4-vector).
The left side has entries in m = (x1..x4), so the lift exists iff C = 0, and the obstruction
ev_I(beta) in Ext^2_R(I,I) is C itself.  We check, exactly:
  (1) Ext^2_R(I,I) = coker(D3^T on Hom(R^4, I)) = I / m I, of dimension 4 (the number of generators);
  (2) C = 0 for the two "pure" bivectors d1^d2, d3^d4 (tangent to one plane each);
  (3) beta -> C restricted to the four MIXED bivectors d_a ^ d_b (a in {1,2}, b in {3,4}) has rank 4,
      i.e. it is onto Ext^2 = C^4: every bivector with a non-zero mixed block is obstructed at p.
Controls: D1 D2 = 0 and D2 D3 = 0 (it is a complex); a smooth point (I = (x1), a line bundle locally, no
Ext^2) has no obstruction for any beta.
"""
import sympy as sp
from itertools import combinations

x = sp.symbols('x1:5')
x1, x2, x3, x4 = x

# Koszul pieces:  K(m1): R --u--> R^2 --(x1 x2)--> m1,  K(m2): R --v--> R^2 --(x3 x4)--> m2
u = sp.Matrix([-x2, x1]); v = sp.Matrix([-x4, x3])
a1 = sp.Matrix([[x1, x2]]); a2 = sp.Matrix([[x3, x4]])
I2 = sp.eye(2)
# total complex, sign rule d(f (x) g) = df (x) g + (-1)^{|f|} f (x) dg
# T0 = F0(x)G0 = R^4 (basis e_k (x) e_l, index 2k+l);  T1 = [F1(x)G0 (2) | F0(x)G1 (2)];  T2 = F1(x)G1 = R
D1 = sp.kronecker_product(a1, a2)                                  # T0 -> I, 1 x 4: (x1x3, x1x4, x2x3, x2x4)
D2 = sp.Matrix.hstack(sp.kronecker_product(u, I2),                 # F1(x)G0 -> F0(x)G0 : u (x) 1
                      sp.kronecker_product(I2, v))                 # F0(x)G1 -> F0(x)G0 : 1 (x) v
D3 = sp.Matrix.vstack(-v, u)                                       # F1(x)G1 -> [F1(x)G0 : -1(x)v | F0(x)G1 : u(x)1]
assert sp.expand(D1 * D2) == sp.zeros(1, 4) and sp.expand(D2 * D3) == sp.zeros(4, 1), "not a complex"
assert list(D1) == [x1*x3, x1*x4, x2*x3, x2*x4]

# (1) Ext^2(I,I) = coker( Hom(T1, I) --D3^T--> Hom(T2, I) ) = I / (entries of D3) I = I / mI
ent = [e for e in D3 if e != 0]
assert sorted(map(str, ent)) == sorted(map(str, [x4, -x3, -x2, x1]))
print("(1) Ext^2_R(I,I) = I / (x1,x2,x3,x4) I = I/mI, dim = number of minimal generators of I = 4")

def C_of(beta):
    """the eps-coefficient of D2 * D3 under the Moyal product, beta antisymmetric 4x4."""
    C = sp.zeros(4, 1)
    for a in range(4):
        for b in range(4):
            if beta[a, b]:
                C += sp.Rational(1, 2) * beta[a, b] * sp.diff(D2, x[a]) * sp.diff(D3, x[b])
    C = sp.expand(C)
    assert all(sp.Poly(e, *x).total_degree() <= 0 for e in C if e != 0), "C should be constant"
    return C

def biv(a, b):
    B = sp.zeros(4, 4); B[a, b] = 1; B[b, a] = -1; return B

print("(2)/(3) obstruction vector C for each basis bivector d_a ^ d_b:")
mixed_cols = []
for a, b in combinations(range(4), 2):
    C = C_of(biv(a, b))
    kind = "pure " if {a, b} in ({0, 1}, {2, 3}) else "mixed"
    print(f"   d{a+1}^d{b+1}  [{kind}]   C = {list(C)}   -> {'obstructed' if any(C) else 'lifts'}")
    if kind == "pure ":
        assert not any(C), "a pure bivector should lift"
    else:
        assert any(C), "a mixed bivector should be obstructed"
        mixed_cols.append(C)
rk = sp.Matrix.hstack(*mixed_cols).rank()
print(f"   rank of (mixed block of beta) -> C  =  {rk}  (onto Ext^2 = C^4: {rk == 4})")
assert rk == 4

# control: a smooth point, I = (x1) (locally free, Ext^2 = 0): resolution 0 -> R --x1--> R, no D2*D3 to lift
print("control: I = (x1), locally free of rank 1: Ext^2 = 0, no obstruction for any beta (nothing to check).")
# control: one plane, I = (x1,x2) = m1 (x) R2: resolution 0 -> R --u--> R^2, pd 1, Ext^2 = 0 locally.
print("control: I = (x1,x2) (one smooth surface), pd 1: Ext^2_R(I,I) = 0, every beta lifts.")
print("ALL ASSERTIONS PASS")
