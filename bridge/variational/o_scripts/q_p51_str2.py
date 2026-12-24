#!/usr/bin/env python3
# WITHDRAWN AS EVIDENCE: [P str O_2] = 0 is forced by flip characters alone; see q_p51_str2_vacuity.py.
"""Order-t^2 trace consistency of paper 51's model, not tested before.

str: End complex -> TW complex of O is a chain map and str[Q,X] = 0, so str(P_D O_2) = P str(O_2).
F has rank 2 and the model's central curvature is -tB_0, with NO t^2 term.  Hence a genuine curved
module forces the trace part of the second curvature to vanish in cohomology: [P str O_2] = 0 in H^2(O).
This is the order-t^2 analogue of the first-order test, where [P str O_1(b)] = 2(b-15)[F1F2] forced b = 15
(q_p51_hkr.py).  If [P str O_2] != 0 the model says det F is obstructed at second order too.

Reads the saved projected cochains: the paper's (4,1) reference (data only) and our own (2,3) run.
Also prints which diagonal entries occur at all, since str sees only those."""
import json
import pathlib
import sys
from fractions import Fraction as Fr

import q_p51_second as S

M = S.M
TERM, P = S.TERM, S.P
SP = ('./')
ref = {}
for a, b, Pp in json.loads(pathlib.Path(SP + 'p51_supplement/data/reference_numeric_4_1.json').read_text()):
    z = {tuple(m): S.tomod(Fr(c)) for m, c in Pp}
    z = {m: c for m, c in z.items() if c}
    if z:
        ref[(a, b)] = z
own23 = {(a, b): {tuple(m): c for m, c in A}                   # JSON written by q_p51_second.py with P51_CHECK
         for a, b, A in json.loads(pathlib.Path(SP + 'p51_PDO2_23.json').read_text())}


def strace(C):
    out = {}
    for (t, s), Pp in C.items():
        if t == s:
            S.cadd_into(out if False else out, {}) if False else None
            for m, c in Pp.items():
                S.acc(out, m, c * (-1) ** TERM[t])
    return {m: c for m, c in out.items() if c % P}


for name, C in (("paper reference (4,1)", ref), ("own run (2,3)", own23)):
    diag = sorted(k for k in C if k[0] == k[1])
    st = strace(C)
    print(f"{name}: {len(C)} entries, {sum(map(len, C.values()))} monomials; "
          f"diagonal entries {diag}; [P str P_D O_2] = {st} -> zero: {not st}", flush=True)

# positive control: str must detect a deliberately added diagonal term.  F1F2 on entry (0,0) is the
# first-order generator, whose class is non-zero (q_p51_hkr.py).
F01 = S.pmul(S.FF[0], S.FF[1])
bad = dict(ref)
bad[(0, 0)] = S.padd(bad.get((0, 0), {}), {m: c for m, c in S.cmap({(0, 0): F01}, S.pproj)[(0, 0)].items()})
stb = strace(bad)
print(f"control (reference + harmonic F1F2 on entry (0,0)): [P str] = {stb} -> non-zero: {bool(stb)}")
assert not strace(ref) and not strace(own23) and stb
print("ALL ASSERTIONS PASS: the order-t^2 trace part vanishes at both curves; control fires")
