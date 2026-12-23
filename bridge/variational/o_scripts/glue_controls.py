#!/usr/bin/env python3
"""Controls for glue_H4.py's machinery (saturate, index, glue order) -- each MUST fire."""
import sympy as sp
from glue_H4 import saturate, index
def glue_order(A_rows, B_rows):
    A, B = saturate(A_rows), saturate(B_rows); base = A + B; L = saturate(base)
    Bm, Lm = sp.Matrix(base), sp.Matrix(L); C = (Lm * Bm.T) * (Bm * Bm.T).inv(); assert C * Bm == Lm
    return abs(C.inv().det())
# 1. Z^2 = <(1,1)> + <(1,-1)> has glue 2:  ((1,1)+(1,-1))/2 = (1,0)
g1 = glue_order([[1, 1]], [[1, -1]]); print("toy Z^2 glue:", g1); assert g1 == 2
# 2. same in Z^3 with an extra direction, and a non-primitive generator that saturation must fix
g2 = glue_order([[2, 2, 0]], [[1, -1, 0], [0, 0, 3]]); print("toy Z^3 glue:", g2); assert g2 == 2
# 3. no glue: coordinate lines
g3 = glue_order([[1, 0, 0]], [[0, 5, 0], [0, 0, 1]]); print("coordinate split:", g3); assert g3 == 1
# 4. glue 3 in Z^2:  <(1,1)> + <(1,-2)> : det = -3
g4 = glue_order([[1, 1]], [[1, -2]]); print("toy glue 3:", g4); assert g4 == 3
print("ALL CONTROLS FIRE AS THEY MUST")
