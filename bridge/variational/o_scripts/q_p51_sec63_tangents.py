"""Ext^1(F_g,F_g) by Gamma-character and the span of the 88 family tangents, for q_p51_sec63.py (mode dims).
Same tangent cocycles as q_p51_ext1_all.py, with Q(g) in place of Q."""
import itertools
import os
import q_p51_boundary as Bd
from q_p51_ext1_all_basis import basis_chi

S, M = Bd.S, Bd.S.M
P, TERM, WEIGHT = S.P, S.TERM, S.WEIGHT


def run(Q, SEC, NZ, say, chars=(0, 1, 2, 4, 8, 3)):
    tang = []
    for a in range(5):
        for eps in itertools.product((0, 1), repeat=4):
            X = {}
            for t, b, aa, c in NZ:
                if aa == a:
                    S.cadd_into(X, {(t, b): {tuple(eps) + (0,) * 6: c % P}})
            tang.append(X)
    for j in range(4):
        cov = S.ccov(Q, j)
        good = []
        for c in (1, -1, S.INV2, P - S.INV2):
            X = {}
            S.cadd_into(X, cov)
            S.cadd_into(X, {(i, i): S.pscale(S.FF[j], c * WEIGHT[i]) for i in range(32)})
            dX = {}
            S.cadd_into(dX, {k: {m: v % P for m, v in M.pbar(A).items() if v % P} for k, A in X.items()})
            S.cadd_into(dX, S.cprod(Q, X)); S.cadd_into(dX, S.cprod(X, Q))
            if not dX:
                good.append(X)
        assert len(good) == 1, "translation cocycle"
        tang += [good[0], {(i, i): dict(S.FF[j]) for i in range(32)}]
    cls = [S.projection_series(X, 1, Q) for X in tang]
    assert all(not Bd.DP(Y, 1) for Y in cls)
    say(f"{len(cls)} family tangents transferred at g, all D_P(g)-closed")
    want, tot = {0: 79, 1: 2, 2: 2, 4: 2, 8: 2}, 0
    if os.environ.get('P51_REST'):                  # the ten characters not in the default list
        chars = [y for y in range(16) if y not in chars]
    for y in chars:
        i0 = [Bd.flat(Bd.DP(x, 0)) for x in basis_chi(0, y)]
        b1 = basis_chi(1, y)
        r0, r1 = Bd.rank(i0), Bd.rank([Bd.flat(Bd.DP(x, 1)) for x in b1])
        e1 = len(b1) - r0 - r1
        vecs = [{k: c for k, c in Bd.flat(Y).items() if k[1][4] == y} for Y in cls]
        span = Bd.rank(i0 + [v for v in vecs if v]) - r0
        say(f"  character {y:04b}: dim Ext^1 = {e1}, spanned by tangents: {span}  (at id: {want.get(y, 0)})")
        assert e1 == span == want.get(y, 0)
        tot += e1
    say(f"total over these characters {tot}")
