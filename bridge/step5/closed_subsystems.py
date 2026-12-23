#!/usr/bin/env python3
"""Lemma 1 check: every closed symmetric subset of the root system A_{d-1} is the root system of a
block-diagonal (Levi) subgroup, i.e. comes from a set partition of {0..d-1}.  Exhaustive for d<=6.
Count must be the Bell number B_d."""
import itertools
BELL = {2: 2, 3: 5, 4: 15, 5: 52, 6: 203}
for d in range(2, 7):
    pos = [(i, j) for i in range(d) for j in range(i+1, d)]
    count = 0
    for bits in range(1 << len(pos)):
        S = set()
        for t, (i, j) in enumerate(pos):
            if (bits >> t) & 1: S.add((i, j)); S.add((j, i))      # symmetric
        # closed: (i,j),(j,k) in S, i!=k  =>  (i,k) in S     [e_i-e_j + e_j-e_k is a root iff i!=k;
        #          sums of other pairs of roots of A_{d-1} are never roots]
        if all((i, k) in S for (i, j) in S for (j2, k) in S if j2 == j and i != k):
            count += 1
            # then "i~j iff i=j or (i,j) in S" is an equivalence relation -> blocks
            comp = list(range(d))
            for (i, j) in S:
                a, b = comp[i], comp[j]
                if a != b: comp = [a if c == b else c for c in comp]
            assert all(((i, j) in S) == (comp[i] == comp[j]) for i in range(d) for j in range(d) if i != j)
    assert count == BELL[d], (d, count)
    print("d=%d: closed symmetric subsystems = %d = Bell(%d); each is a partition (Levi) subsystem" % (d, count, d))
print("OK")
