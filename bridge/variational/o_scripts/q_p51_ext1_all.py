#!/usr/bin/env python3
"""Own check of the last input of paper 51 §2: every class in Ext^1(F,F) is tangent to an actual (unobstructed)
deformation of F, so all Yoneda squares vanish.  At (g2,g3) = (4,1), mod P = 2^61-1, in the pivot basis.

1. Ext^1 by Gamma-character chi (y-bits): H^1 of the transferred small model (no K-symmetrization),
   dim = dim ker(D_P^1|chi) - rank(D_P^0|chi).  Paper (7): 79 (trivial) + 2 for each {j}, nothing else; total 87.
2. Tangent cocycles of genuine families, transferred by P_D:
   - coefficient maps: e_a -> e_a + t x^eps (eps in {0,1}^4; 5 x 16 = 80 directions; the overall scalar is trivial);
   - translations along factor j: cov_j Q + c * diag(w_i F_j), c fixed by D_0-closedness;
   - flat twists: F_j * id.
   They must be D_P-cocycles and span H^1 in every character (rank 79 + 8 = 87 modulo im D_P^0)."""
import itertools
import time
from fractions import Fraction as Fr

import q_p51_boundary as Bd
import q_p51_second as S

M = S.M
t0 = time.time()
TERM, WEIGHT, P = S.TERM, S.WEIGHT, S.P
Q = S.cmod(M.Q)


def harmonic_all(p, y):
    res = []
    for du in range(16):
        ranges = []
        for j in range(4):
            k = p - 2 * (y >> j & 1)
            ranges.append(range(k + 1, 0) if du >> j & 1 else range(0, k + 1))
        for n in itertools.product(*ranges):
            res.append(tuple(n) + (y, 0, 0, 0, 0, du))
    return res


def basis_chi(deg, y):
    out = []
    for a in range(32):
        for b in range(32):
            p = TERM[a] - TERM[b]
            for m in harmonic_all(p, y):
                if p + bin(m[9]).count('1') == deg:
                    out.append({(a, b): {m: 1}})
    return out


# ---- 1. Ext^1 by character
ext1 = {}
data = {}
for y in range(16):
    b0, b1 = basis_chi(0, y), basis_chi(1, y)
    i0 = [Bd.flat(Bd.DP(x, 0)) for x in b0]
    i1 = [Bd.flat(Bd.DP(x, 1)) for x in b1]
    r0, r1 = Bd.rank(i0), Bd.rank(i1)
    ext1[y] = len(b1) - r1 - r0
    data[y] = (i0, r0)
    print(f"  character y={y:04b}: deg0 {len(b0)}, deg1 {len(b1)}, rank D_P^0 {r0}, rank D_P^1 {r1} -> "
          f"Ext^1 {ext1[y]} ({time.time()-t0:.0f}s)", flush=True)
print("Ext^1 by character:", {f"{y:04b}": v for y, v in ext1.items() if v}, " total", sum(ext1.values()))

# ---- 2. tangent cocycles
tang = []
import q_p51_hm as hm
D = hm.build('pivot')
for a in range(5):
    for eps in itertools.product((0, 1), repeat=4):
        out = {}
        for kk, Mx in enumerate(D):
            for i in range(Mx.rows):
                for j in range(Mx.cols):
                    c = int(__import__('sympy').expand(Mx[i, j]).coeff(hm.v[a]))
                    if c:
                        out[(S.M.START[kk + 1] + i, S.M.START[kk] + j)] = {tuple(eps) + (0, 0, 0, 0, 0, 0): c % P}
        tang.append((f"coef a={a} eps={eps}", out))


for j in range(4):
    cov = {}
    for k, A in Q.items():
        z = S.pcov(A, TERM[k[0]] - TERM[k[1]], j)
        if z:
            cov[k] = z
    ok = None
    for c in (1, -1, S.INV2, P - S.INV2):
        X = {}
        S.cadd_into(X, cov)
        S.cadd_into(X, {(i, i): S.pscale(S.FF[j], c * WEIGHT[i]) for i in range(32)})
        # D_0 X = d X + [Q, X]; d acts only through u-dependence (u eta in cov) and F_j is closed
        dX = {}
        for k, A in X.items():
            z = S.cmod({0: M.pbar({m: Fr(v if v < P // 2 else v - P) for m, v in A.items()})})[0]
            if z:
                dX[k] = z
        S.cadd_into(dX, S.cprod(Q, X)); S.cadd_into(dX, S.cprod(X, Q))
        if not {k: v for k, v in dX.items() if v}:
            ok = (c, X)
            break
    assert ok, f"no closed translation cocycle for factor {j}"
    tang.append((f"translation {j} (c={Bd.sgn(ok[0])})", ok[1]))
    tang.append((f"flat twist {j}", {(i, i): dict(S.FF[j]) for i in range(32)}))

cls = {}
for name, X in tang:
    Y = {k: v for k, v in S.projection_series(X, 1, Q).items() if v}
    assert not Bd.DP(Y, 1), f"{name}: transferred tangent is not a D_P-cocycle"
    cls[name] = Y
print(f"{len(tang)} tangent cocycles transferred; all D_P-closed ({time.time()-t0:.0f}s)", flush=True)
span = 0
for y in range(16):
    vecs = [Bd.flat(Y) for Y in cls.values()]
    vecs = [{k: c for k, c in v.items() if next(iter(k[1:]))[4] == y} for v in vecs]
    vecs = [v for v in vecs if v]
    i0, r0 = data[y]
    rr = Bd.rank(i0 + vecs) - r0
    span += rr
    if ext1[y] or rr:
        print(f"  character {y:04b}: tangents span {rr} of Ext^1 = {ext1[y]}")
    assert rr == ext1[y], "tangents do not span Ext^1 in this character"
print(f"tangent span {span} = dim Ext^1 {sum(ext1.values())}")
assert ext1[3] == 0 and sum(ext1.values()) == 87
print(f"ALL ASSERTIONS PASS: Ext^1(F,F) = 87 with no {{1,2}} part, spanned by genuine family tangents "
      f"(so every Yoneda square vanishes) ({time.time()-t0:.0f}s)")
