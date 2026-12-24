#!/usr/bin/env python3
"""Paper 51 §5, step (2): the second-order vector correction V = 15 F1 H2 D1 + 15 H1 F2 D2 is Gamma-invariant.
Each elliptic involution iota_j acts by y_j -> -y_j and D_j -> -D_j (D_j x_j = y_j), fixing x_j, u_j, du_j.
A Gamma-invariant class in H^1(T) is diagonal (span dzb_i d_i), which evaluates to 0 on F (the construction
lifts when the four curves deform), so the gauged W cannot change the invariant obstruction.
Representation: V = sum_i (coefficient form) * D_i; Gamma-parity of a term = parity of y-bits of the form,
times the parity of the vector field index.  Control: F1 H2 D2 (off-diagonal) is Gamma-odd."""
import q_p51_firstlift as M

H = [M.padd(M.mono(n=tuple(1 if i == j else 0 for i in range(4))), M.pmul(M.UJ[j], M.pD(M.ETA[j], j)))
     for j in range(4)]


def parity(form, vec):          # character of (form) * D_vec as a set of factors (XOR of y-bits and vec bit)
    chars = {m[4] ^ (1 << vec) for m in form}
    return chars


V = [(M.pscale(M.pmul(M.FF[0], H[1]), 15), 0), (M.pscale(M.pmul(H[0], M.FF[1]), 15), 1)]
for k, (form, vec) in enumerate(V):
    ch = parity(form, vec)
    print(f"V term {k}: Gamma-characters {sorted(ch)} (0 = invariant)")
    assert ch == {0}
ctrl = parity(M.pmul(M.FF[0], H[1]), 1)
print("control F1 H2 D2: characters", sorted(ctrl))
assert 0 not in ctrl
print("ALL ASSERTIONS PASS")
