"""Twisted chi-window search (s_search.search) on neighbour lattices, the same families as p_scan.py:
all index-2 neighbours, NR random index-3 and ramified-prime neighbours, NR random 3-step walks.
Usage: python3 s_scan.py D [NR] [CHIMAX].  Prints every twisted-integral class with chi <= CHIMAX found, and
every case the search could not decide (rank >= 2 with 4a^2X <= CHIMAX, or too many gamma cosets)."""
import sys, random, time
from itertools import product
from s_search import *
D = int(sys.argv[1]); NR = int(sys.argv[2]) if len(sys.argv) > 2 else 30; CH = int(sys.argv[3]) if len(sys.argv) > 3 else 6
random.seed(20270101 + D)
A = Alg(D); isq = A.inv(F(0, 1)); RAM = {13: 13, 21: 7, 33: 11}[D]
qs = {13: [("q=(13+3s)/2", F(Fr(13, 2), Fr(3, 2)))],
      21: [("q=3", F(3)), ("q=eps", F(Fr(5, 2), Fr(1, 2)))],
      33: [("q=3", F(3)), ("q=eps", F(23, 4))]}[D]
def vadd(v, w, c=1): return tuple(add(x, sc(c, y)) for x, y in zip(v, w))
def vsc(c, v): return tuple(sc(c, x) for x in v)
def superlat(bas, u, p):
    j = next(i for i in range(8) if u[i] % p); inv = pow(u[j], p-2, p) if p > 2 else 1
    u = [(x*inv) % p for x in u]; t = tuple([ZERO]*4)
    for i in range(8): t = vadd(t, bas[i], u[i])
    return [vsc(Fr(1, p), t) if i == j else bas[i] for i in range(8)]
def sublat(bas, phi, p):
    j = next(i for i in range(8) if phi[i] % p); inv = pow(phi[j], p-2, p) if p > 2 else 1
    phi = [(x*inv) % p for x in phi]
    return [vsc(p, bas[i]) if i == j else vadd(bas[i], bas[j], -phi[i]) for i in range(8)]
def proj_points(p):
    for u in product(range(p), repeat=8):
        nz = [x for x in u if x]
        if nz and nz[0] == 1: yield u
count = 0; bad = []; und = []; minX = None; t0 = time.time()
def test(bas, cs, q, tag):
    global count, minX
    T = TModel(Model(D, bas, cs, q), cs)
    found, info = search(T, CH); count += 1
    minX = T.X if minX is None else min(minX, T.X)
    if found: bad.append((tag, found)); print("FOUND", tag, found); sys.stdout.flush()
    if info.get("undecided") or info.get("rank>=2 not excluded"): und.append((tag, info)); print("UNDECIDED", tag, info); sys.stdout.flush()
for qn, q in qs:
    for cn, cs in (("principal", [isq, isq]), ("Psi=x1y1/s+x2y2", [isq, ONE])):
        base = OF_basis(D); tag = "D=%d %s %s" % (D, cn, qn)
        test(base, cs, q, tag)
        for u in proj_points(2):
            test(superlat(base, u, 2), cs, q, tag + " super2 %s" % (u,)); test(sublat(base, u, 2), cs, q, tag + " sub2 %s" % (u,))
        for p in (3, RAM):
            for _ in range(NR):
                u = [random.randrange(p) for _ in range(8)]
                if not any(u): continue
                test(superlat(base, u, p), cs, q, tag + " super%d %s" % (p, u)); test(sublat(base, u, p), cs, q, tag + " sub%d %s" % (p, u))
        for _ in range(NR):
            bas = base; w = []
            for _ in range(3):
                p = random.choice([2, 2, 3, RAM]); u = [random.randrange(p) for _ in range(8)]
                if not any(u): continue
                up = random.random() < 0.5
                bas = superlat(bas, u, p) if up else sublat(bas, u, p); w.append((p, up))
            test(bas, cs, q, tag + " walk %s" % w)
        print("%-34s done; lattices so far %d, %.0fs" % (tag, count, time.time() - t0)); sys.stdout.flush()
print("D=%d lattices %d; min X %s; twisted classes with chi<=%d: %d; undecided: %d" % (D, count, minX, CH, len(bad), len(und)))
