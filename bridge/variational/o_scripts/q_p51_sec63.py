#!/usr/bin/env python3
"""Paper 51 section 6.3 (persistence of the obstruction for F_g = (g o f)^*H (x) L^{-5}) tested at a SECOND point g.
Own model (q_p51_firstlift / _second / _boundary), mod P = 2^61-1, curve (4,1).  Replacing f by g o f only replaces
the section e_a by sum_b g_ab e_b in the HM differential Q, so Q = Q(g) is linear in g and the graded pieces of the
small model do not depend on g: ranks of D_P(g) are lower semicontinuous, which is the paper's openness argument.

  mode dims:  Ext^1 by Gamma-character at g for characters 0, {j}, {1,2}; the 88 family tangents span it.
  mode lift:  the first lift: solve D_P C = -P_D O_1 for C in the 100-dim K-sign part of degree 1, character {1,2};
              verify D_0 Q_1 = -O_1 in the full model.  Control: curvature constant 14 for 15 must be unsolvable.
  mode full:  lift, then O_2(g), its transfer, cocycle test, and the boundary rank with and without it.
  g:  id | diag (random torus element) | dense (random matrix) | all from a fixed seed.
usage: q_p51_sec63.py MODE G"""
import itertools
import random
import sys
import time

MODE, GKIND = (sys.argv + ['lift', 'id'])[1:3] if len(sys.argv) >= 3 else ('lift', 'id')
sys.argv = sys.argv[:1]
import q_p51_boundary as Bd      # noqa: E402  (imports q_p51_second with --pivot)
import q_p51_hm as hm            # noqa: E402

S, M = Bd.S, Bd.S.M
P, TERM, WEIGHT = S.P, S.TERM, S.WEIGHT
t0 = time.time()
rng = random.Random(63)
if GKIND == 'id':
    G = [[int(a == b) for b in range(5)] for a in range(5)]
elif GKIND == 'diag':
    G = [[rng.randrange(1, P) if a == b else 0 for b in range(5)] for a in range(5)]
else:
    G = [[rng.randrange(1, P) for b in range(5)] for a in range(5)]


def say(*a):
    print(*a, f"({time.time()-t0:.0f}s)", flush=True)


ESYM = [{tuple(1 if i in s else 0 for i in range(4)) + (0,) * 6: 1 for s in itertools.combinations(range(4), k)}
        for k in range(5)]
SEC = [S.padd(*[S.pscale(ESYM[b], G[a][b]) for b in range(5)]) for a in range(5)]
HM = hm.build('pivot')
NZ = [(M.START[k + 1] + i, M.START[k] + j, a, int(D[i, j].expand().coeff(hm.v[a])))
      for k, D in enumerate(HM) for i in range(D.rows) for j in range(D.cols) if D[i, j] != 0 for a in range(5)
      if D[i, j].expand().coeff(hm.v[a]) != 0]
Q = {}
for t, b, a, c in NZ:
    S.cadd_into(Q, {(t, b): S.pscale(SEC[a], c)})
Bd.Q = Q                          # D_P now uses Q(g)
if GKIND == 'id':
    assert Q == S.cmod(M.Q)
assert not S.cprod(Q, Q), "Q(g)^2 != 0"
say(f"g = {GKIND}: Q(g) has {len(Q)} entries, {sum(map(len, Q.values()))} monomials; Q(g)^2 = 0")


def modP(C):
    out = {}
    for k, A in C.items():
        z = {m: c % P for m, c in A.items() if c % P}
        if z:
            out[k] = z
    return out


def D0(C, deg):
    out = {}
    S.cadd_into(out, modP({k: M.pbar(A) for k, A in C.items()}))
    S.cadd_into(out, S.cprod(Q, C))
    S.cadd_into(out, S.cprod(C, Q), -(-1) ** deg)
    return out


def lift(C, deg):                 # (1 + h [Q,-])^{-1} C
    out = {}
    S.cadd_into(out, C)
    term = C
    for _ in range(8):
        inner = {}
        S.cadd_into(inner, S.cprod(Q, term)); S.cadd_into(inner, S.cprod(term, Q), -(-1) ** deg)
        term = S.cmap(inner, lambda A, p: S.pscale(S.phom(A, p), -1))
        if not term:
            return out
        S.cadd_into(out, term)
    raise AssertionError("series did not terminate")


F01 = S.pmul(S.FF[0], S.FF[1])


def d1(C):
    out = {}
    for (t, b), A in C.items():
        p = TERM[t] - TERM[b]
        z = S.padd(S.pmul(S.FF[0], S.pcov(A, p, 1)), S.pscale(S.pmul(S.FF[1], S.pcov(A, p, 0)), -1))
        z = S.pscale(z, -(WEIGHT[t] + WEIGHT[b]) * S.INV2)
        if z:
            out[(t, b)] = z
    return out


def mu1(A, B, prune):
    out = {}
    S.cadd_into(out, S.cprod(S.ccov(A, 0), S.ccov(B, 1), prune=prune))
    S.cadd_into(out, S.cprod(S.ccov(A, 1), S.ccov(B, 0), prune=prune), -1)
    return {k: S.pscale(v, S.INV2) for k, v in out.items()}


def O1(const=15):
    out = {(i, i): S.pscale(F01, WEIGHT[i] ** 2 + const) for i in range(32)}
    out = {k: v for k, v in out.items() if v}
    S.cadd_into(out, d1(Q)); S.cadd_into(out, mu1(Q, Q, False))
    return out


def solve(cols, rhs):
    """sum x_k cols[k] = rhs over F_P; returns (rank, x or None)"""
    n = len(cols)
    rows = {}
    for j, C in enumerate(cols + [rhs]):
        for e, c in Bd.flat(C).items():
            rows.setdefault(e, {})[j] = c
    piv = {}
    for r in rows.values():
        while r:
            k = min(r)
            if k == n:
                return len(piv), None
            if k not in piv:
                inv = pow(r[k], P - 2, P)
                piv[k] = {j: c * inv % P for j, c in r.items()}
                break
            f = r[k]
            for j, c in piv[k].items():
                z = (r.get(j, 0) - f * c) % P
                if z:
                    r[j] = z
                else:
                    r.pop(j, None)
    x = [0] * n
    for k in sorted(piv, reverse=True):
        x[k] = (piv[k].get(n, 0) - sum(c * x[j] for j, c in piv[k].items() if k < j < n)) % P
    return len(piv), x


def first_lift():
    basis = [(lab, S.cmod(C)) for lab, C in M.ansatz()]
    cols = [Bd.DP(C, 1) for _, C in basis]
    O = O1()
    assert not D0(O, 2), "O_1(g) not closed"
    rk, x = solve(cols, S.projection_series(modP({k: S.pscale(A, -1) for k, A in O.items()}), 2, Q))
    assert rk == 100 and x is not None, f"first lift: rank {rk}, solvable {x is not None}"
    say(f"first-lift system: rank {rk} of 100 (unique), consistent; {sum(1 for c in x if c)} nonzero coefficients")
    rk14, x14 = solve(cols, S.projection_series(modP({k: S.pscale(A, -1) for k, A in O1(14).items()}), 2, Q))
    assert x14 is None
    say("control: curvature constant 14 instead of 15 -> no solution")
    if GKIND == 'id':
        got = {lab: Bd.sgn(c) for (lab, _), c in zip(basis, x) if c}
        assert got == {(0, 27, -3, -1): -1, (0, 28, -4, -3): -1, (0, 29, -4, -1): 1, (0, 29, -3, -2): -1,
                       (0, 30, -2, -1): -1, (0, 31, -4, -2): -1, (1, 27, -3, -1): -1, (1, 27, -2, -2): 2,
                       (1, 28, -1, -1): 2, (1, 29, -4, -1): 1, (1, 30, -4, -4): 2, (1, 31, -4, -2): -1,
                       (1, 31, -3, -3): 2}
        say("at g = id the solution is exactly the paper's 13 coefficients")
    C = {}
    for (_, Ck), c in zip(basis, x):
        if c:
            S.cadd_into(C, Ck, c)
    S.cadd_into(C, S.cmap(O, S.phom), -1)
    Q1 = lift(C, 1)
    R = D0(Q1, 1); S.cadd_into(R, O)
    assert not R, "D_0 Q_1 + O_1 != 0"
    say(f"D_0 Q_1(g) = -O_1(g) exactly in the full model; Q_1 has {sum(map(len, Q1.values()))} monomials")
    return Q1


def second(Q1):
    V0 = S.pscale(S.pmul(S.FF[0], S.cmod({0: M.padd(M.mono(n=(0, 1, 0, 0)), M.pmul(M.UJ[1], M.pD(M.ETA[1], 1)))})[0]), 15)
    V1 = S.pscale(S.pmul(S.cmod({0: M.padd(M.mono(n=(1, 0, 0, 0)), M.pmul(M.UJ[0], M.pD(M.ETA[0], 0)))})[0], S.FF[1]), 15)
    DF = [S.pD(S.FF[0], 0), S.pD(S.FF[1], 1)]
    small = {}
    for (t, b), A in Q.items():                                    # d_2 Q
        p = TERM[t] - TERM[b]
        z = S.padd(S.pmul(V0, S.pcov(A, p, 0)), S.pmul(V1, S.pcov(A, p, 1)))
        sec = S.padd(S.pmul(DF[0], S.pcov(S.pcov(A, p, 1), p, 1)), S.pmul(DF[1], S.pcov(S.pcov(A, p, 0), p, 0)))
        S.cadd_into(small, {(t, b): S.padd(z, S.pscale(sec, -(WEIGHT[t] - WEIGHT[b]) * S.INV8))})
    S.cadd_into(small, d1(Q1)); S.cadd_into(small, mu1(Q, Q1, True)); S.cadd_into(small, mu1(Q1, Q, True))
    cc = lambda X, i, j: S.ccov(S.ccov(X, i), j)
    for i, j, k, l, w in ((0, 0, 1, 1, 1), (0, 1, 0, 1, -2), (1, 1, 0, 0, 1)):
        S.cadd_into(small, S.cprod(cc(Q, i, j), cc(Q, k, l), prune=True), w * S.INV8)
    say("terms of O_2(g) other than Q_1^2 computed")
    total = {}
    for a in sorted({k[0] for k in small}):
        S.cadd_into(total, S.projection_series({k: v for k, v in small.items() if k[0] == a}, 2, Q))
    for a in sorted({k[0] for k in Q1}):
        S.cadd_into(total, S.projection_series(S.cprod(Q1, Q1, prune=True, rows={a}), 2, Q))
        say(f"  Q_1^2 row {a} done")
    return {k: v for k, v in total.items() if v}


def boundary_rank(extra=None):
    B0, B1 = Bd.basis(0), Bd.basis(1)
    r0 = Bd.rank([Bd.flat(Bd.DP(x, 0)) for x in B0])
    img = [Bd.flat(Bd.DP(x, 1)) for x in B1]
    r1 = Bd.rank(img)
    h1 = len(B1) - r0 - r1
    say(f"Gamma x K invariant part at g: rank D_P^0 {r0}, rank D_P^1 {r1}, dim H^1 {h1}  (at id: 1818 boundaries)")
    if extra is None:
        return r1, None
    return r1, Bd.rank(img + [Bd.flat(extra)])


def dims():
    import q_p51_sec63_tangents as T
    T.run(Q, SEC, NZ, say)


if __name__ == '__main__':
    if MODE == 'dims':
        dims()
    else:
        Q1 = first_lift()
        if MODE == 'full':
            r, _ = boundary_rank()
            assert r == 1818
            tot = second(Q1)
            if GKIND == 'id':
                assert Bd.psi(tot) == 40
            assert not Bd.DP(tot, 2), "P_D O_2(g) is not a cocycle"
            r1, r2 = boundary_rank(tot)
            say(f"P_D O_2(g): {len(tot)} entries, {sum(map(len, tot.values()))} monomials, D_P-cocycle; "
                f"boundary rank {r1} -> {r2} with it added; Psi (the functional for g = id) = {Bd.sgn(Bd.psi(tot))}")
            assert (r1, r2) == (1818, 1819), "class of O_2(g) is zero or the rank jumped"
    say("ALL ASSERTIONS PASS")
