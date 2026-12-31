"""check lattice_points against numpy brute force on random skewed 3-d lattices"""
import random, numpy as np
from s_search import lattice_points
random.seed(1); g = np.arange(-40, 41)
C = np.array(np.meshgrid(g, g, g, indexing="ij")).reshape(3, -1).T
for t in range(40):
    B = [[random.uniform(-5, 5) for _ in range(3)] for _ in range(3)]
    B[1] = [x + 7*y for x, y in zip(B[1], B[0])]
    lo = [random.uniform(-6, 0) for _ in range(3)]; hi = [l + random.uniform(0.5, 8) for l in lo]
    P = C @ np.array(B)
    ok = np.all((P >= np.array(lo)) & (P <= np.array(hi)), axis=1)
    got = set(lattice_points(B, lo, hi))
    for cc in C[ok]: assert tuple(int(x) for x in cc) in got, (t, cc)
print("lattice_points LLL test PASS")
