#!/usr/bin/env python3
"""The explicit cubic-type curves on the Fermat surface X^m+Y^m+Z^m+W^m = 0, m = 3k (here k = 13, m = 39):
D_eta = {X^k+Y^k+Z^k = 0, W^3 = eta*X*Y*Z}, eta^k = -3, lie on the surface (a+b+c=0 => a^3+b^3+c^3 = 3abc)."""
import sympy as sp
X, Y, Z, W = sp.symbols('X Y Z W')
k = 13; m = 3 * k
a, b = X**k, Y**k
c = -a - b                                        # impose X^k+Y^k+Z^k = 0 through Z^k = c
F_on_D = sp.expand(a**3 + b**3 + c**3 + (-3) * (X * Y)**k * c)   # W^{3k} = eta^k (XYZ)^k = -3 (XY)^k Z^k
assert F_on_D == 0
print(f"m = {m}: D_eta lies on the Fermat surface (exact identity); {k} curves D_eta, one per eta with eta^{k} = -3")
print("ALL ASSERTIONS PASS")
