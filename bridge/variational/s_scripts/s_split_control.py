"""positive control: split F = Q x Q (D = 1), product of two principal surfaces, q = 1, where chi = 4 classes exist
untwisted (p_check_formula.py).  The twisted search must find them (with gamma = 0 or not)."""
from s_search import *
T = TModel(Model(1, OF_basis(1), [ONE, ONE], ONE), [ONE, ONE])
try:
    f, info = search(T, 6)
except ValueError as e:
    print("ValueError (degenerate Theta_m in split case):", e); f, info = None, None
print("X =", T.X, "found:", f, "info:", info)
c1 = vv_candidates(T, 1, 6); print("vv rank1:", c1)
