#!/usr/bin/env python3
"""Is [P str O_2] = 0 (q_p51_str2*.py) forced by symmetry alone?  Q is flip-invariant and Q_1 has character {1,2}
(y = 3), so O_2 should be flip-invariant, while H^2(O) (harmonic, p = 0, degree 2) has only characters {i,j} != 0."""
import itertools, os
os.environ['P51_SMALL_ONLY'] = '1'
import q_p51_str2_pre as T
S = T.S
ys = lambda C: sorted({m[4] for A in C.values() for m in A})
print("y-characters: Q", ys(T.Q), " Q1", ys(T.Q1), " diagonal entries of O_2 terms", ys(T.pre))
h2 = []
for du in range(16):
    if bin(du).count('1') != 2: continue
    for y in range(16):
        rng = [range(-2*(y>>j&1)+1, 0) if du>>j&1 else range(0, -2*(y>>j&1)+1) for j in range(4)]
        h2 += [(n, y, du) for n in itertools.product(*rng)]
print("harmonic H^2(O):", h2)
print("flip-invariant part of H^2(O):", [h for h in h2 if h[1] == 0])
print("own str of Q1 (degree 1):", len(T.strace(T.Q1)), "monomials")
