"""t_rank0_allq.analyse over the s_scan lattice families and small m: every twisted rank-0 coset with chi_min <= 6"""
import sys, random, time
sys.argv, D, NR = ["x"] + sys.argv[1:], int(sys.argv[1]), int(sys.argv[2])
from t_rank0_allq import *
sys.argv = ["x", str(D), str(NR), "6"]
exec(open("../s_scripts/s_scan.py").read().split("count = 0")[0].replace("{13: 13, 21: 7, 33: 11}", "{5: 5, 13: 13, 21: 7, 33: 11}").replace("qs = {13:", "qs = {5: [], 13:"))
random.seed(5 + D); t0 = time.time()
lats = [("base", OF_basis(D))] + [("sup2", superlat(OF_basis(D), u, 2)) for u in random.sample(list(proj_points(2)), NR)] \
     + [("sub2", sublat(OF_basis(D), u, 2)) for u in random.sample(list(proj_points(2)), NR)] \
     + [("sup%d" % RAM, superlat(OF_basis(D), [random.randrange(RAM) for _ in range(8)], RAM)) for _ in range(NR)]
hist = {}; low = []; ncase = 0; skipped = 0
for cn, cs in (("principal", [isq, isq]), ("Psi2", [isq, ONE])):
    for ln, bas in lats:
        T = TModel(Model(D, bas, cs, ONE), cs); Mo = T.Mo
        om = (Fr(1, 2), Fr(1, 2)) if D % 4 == 1 else (Fr(0), Fr(1))
        cf = saturate([T.theta(ONE), T.theta(om)])
        mb = [add(sc(c[0], ONE), sc(c[1], om)) for c in cf]
        for k1, k2 in ((1, 0), (0, 1), (1, 1), (1, -1)):
            m = add(sc(k1, mb[0]), sc(k2, mb[1]))
            if A.nm(m) == 0: continue
            try:
                I, b0, res = analyse0(D, bas, cs, m)
            except AssertionError as e:
                skipped += 1; continue
            ncase += 1
            for b, tw, th0, tb, best, *_ in res:
                if best is None: continue
                chi = 4*(I*b*b + best[0])
                hist[(tw, chi)] = hist.get((tw, chi), 0) + 1
                if chi <= 6:
                    low.append((cn, ln, m, I, b, tw, best[1], chi))
                    print("LOW chi=%s twisted=%s theta=%s (rational: %s) b=%s I=%s m=%s %s %s" % (chi, tw, best[1], best[1][1] == 0, b, I, m, cn, ln)); sys.stdout.flush()
print("D=%d cases %d (skipped %d), %.0fs; (twisted, chi_min) histogram, smallest:" % (D, ncase, skipped, time.time() - t0), sorted(hist.items(), key=lambda x: x[0][1])[:10])
print("chi<=6 cosets: %d; all with rational theta: %s" % (len(low), all(x[6][1] == 0 for x in low)))
