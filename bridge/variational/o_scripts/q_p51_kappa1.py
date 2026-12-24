#!/usr/bin/env python3
"""Must-pass test of paper 51's machinery on a deformation along which F is KNOWN to lift to all orders.

kappa_s = D1 dzb2 + D2 dzb1 is a polarized (kappa_s -| theta = 0) Kodaira-Spencer direction of character {1,2}
(the character of u).  By paper 50 §2 (five sections of L^2 lift over every polarized family) F lifts along it to
all orders, so in the same TW model the first lift must exist and the second-order invariant class must be ZERO.
TW realization (own derivation): delta_t = d + t K + t^2 K2 on Hom cochains of weight 2p, with
  K  = F_0 cov_1 + F_1 cov_0,      K2 = F_0 H_1 cov_0 + H_0 F_1 cov_1,     H_j = x_j + u_j D_j eta_j,
where [d,K] = -2p(F0F1 + F1F0) = 0 and K^2 = F0 (D1F1) cov_0 + F1 (D0F0) cov_1 = -[d, K2] (dH_j = D_j F_j).
Negative control: kappa_a = D1 dzb2 - D2 dzb1 (kappa_a -| theta != 0, not in Ann ch F): K_a = F_0 cov_1 - F_1 cov_0
has [d, K_a] = -4p F0F1, i.e. object curvature c_w = -2w F0F1; F must NOT lift at first order.
Stage 1 (exact, Fractions): identities, O_1 = K Q (+ curvature), D_0 O_1 = 0, first-lift solve over the full
degree-1 character-{1,2} small model (= the 100-dim top-row ansatz), Q_1 saved for stage 2."""
import json
import random
import sys
import time
from fractions import Fraction as Fr

sys.argv.append('--pivot')           # paper's quotient basis, as in q_p51_second / q_p51_boundary
import q_p51_firstlift as M  # noqa: E402

t0 = time.time()
TERM = M.TERM
H = [M.padd(M.mono(n=tuple(1 if i == j else 0 for i in range(4))), M.pmul(M.UJ[j], M.pD(M.ETA[j], j)))
     for j in range(4)]
F0H1, H0F1 = M.pmul(M.FF[0], H[1]), M.pmul(H[0], M.FF[1])
F01 = M.pmul(M.FF[0], M.FF[1])


def Kop(P, p, sign=1):
    return M.padd(M.pmul(M.FF[0], M.pcov(P, p, 1)), M.pscale(M.pmul(M.FF[1], M.pcov(P, p, 0)), sign))


def K2op(P, p):
    return M.padd(M.pmul(F0H1, M.pcov(P, p, 0)), M.pmul(H0F1, M.pcov(P, p, 1)))


def cK(C, sign=1):
    return M.cmap(C, lambda P, p: Kop(P, p, sign))


def identities():
    random.seed(3)
    for _ in range(40):
        p = random.choice([-3, -1, 0, 1, 2, 3])
        P = M.mono(n=[random.randint(-3, 3) for _ in range(4)], y=random.randint(0, 15),
                   a=[random.randint(0, 2) for _ in range(4)], du=random.randint(0, 15))
        dK = M.padd(M.pbar(Kop(P, p)), Kop(M.pbar(P), p))
        assert dK == {}, "[d,K] != 0"
        KK = M.padd(Kop(Kop(P, p), p), M.pbar(K2op(P, p)), K2op(M.pbar(P), p))
        assert KK == {}, "K^2 + [d,K2] != 0"
        dKa = M.padd(M.pbar(Kop(P, p, -1)), Kop(M.pbar(P), p, -1))
        assert dKa == M.pscale(M.pmul(F01, P), -4 * p), "[d,K_a] != -4p F0F1"
    # control: without K2 the square does not vanish
    P = M.mono(n=(1, 1, 0, 0)); assert Kop(Kop(P, 1), 1) != {}
    # K is a degree-one derivation of composition (Koszul convention of cprod)
    A = M.Q
    lhs = cK(M.cprod(A, A)); rhs = M.cadd(M.cprod(cK(A), A), M.cscale(M.cprod(A, cK(A)), -1))
    assert lhs == rhs == {} or lhs == rhs


def solve(O, label):
    base = M.lift(M.cscale(M.cmap(O, M.phom), -1), 1)
    R0 = M.cadd(M.D0(base, 1), O)
    if not R0:
        return base
    basis = M.ansatz()
    cols = [(lab, M.lift(Ck, 1)) for lab, Ck in basis]
    cols = [(lab, L, M.D0(L, 1)) for lab, L in cols]
    ncol = len(cols)
    rows = {}
    for j, (_, _, Rk) in enumerate(cols):
        for e, Pp in Rk.items():
            for m, c in Pp.items():
                rows.setdefault((e, m), {})[j] = c
    for e, Pp in R0.items():
        for m, c in Pp.items():
            rows.setdefault((e, m), {})[ncol] = -c
    piv = {}
    for r in rows.values():
        r = dict(r)
        for pc in sorted(piv):
            if pc in r:
                f = r[pc]
                for k2, v2 in piv[pc].items():
                    z = r.get(k2, 0) - f * v2
                    if z:
                        r[k2] = z
                    else:
                        r.pop(k2, None)
        lead = [k2 for k2 in r if k2 < ncol]
        if not lead:
            if r.get(ncol, 0):
                print(f"{label}: NO first lift (inconsistent equation; {len(rows)} equations, {ncol} unknowns)")
                return None
            continue
        pc = min(lead); f = r[pc]
        r = {k2: v2 / f for k2, v2 in r.items()}
        for q_ in list(piv):
            if pc in piv[q_]:
                g = piv[q_][pc]
                for k2, v2 in r.items():
                    z = piv[q_].get(k2, 0) - g * v2
                    if z:
                        piv[q_][k2] = z
                    else:
                        piv[q_].pop(k2, None)
        piv[pc] = r
    sol = [Fr(0)] * ncol
    for pc, r in piv.items():
        sol[pc] = r.get(ncol, Fr(0))
    Q1 = M.cadd(base, *[M.cscale(c[1], sol[j]) for j, c in enumerate(cols) if sol[j]])
    print(f"{label}: first lift found; rank {len(piv)}/{ncol}; nonzero coefficients "
          f"{ {cols[j][0]: str(sol[j]) for j in range(ncol) if sol[j]} }")
    return Q1


if __name__ == '__main__':
    identities()
    print(f"identities: [d,K] = 0, K^2 + [d,K2] = 0, [d,K_a] = -4p F0F1 on 40 random monomials; "
          f"K^2 != 0 without K2; K Leibniz on Q ({time.time()-t0:.0f}s)", flush=True)
    Q = M.Q
    # kappa_s
    O = cK(Q)
    assert M.D0(O, 2) == {}, "O_1(kappa_s) not closed"
    print(f"kappa_s: O_1 = K Q has {sum(map(len, O.values()))} monomials, D_0 O_1 = 0 ({time.time()-t0:.0f}s)", flush=True)
    Q1 = solve(O, "kappa_s")
    assert Q1 is not None, "F failed to lift along the polarized kappa_s"
    assert M.cadd(M.D0(Q1, 1), O) == {}
    assert all(M.endpoints_ok(Pp, TERM[k[0]] - TERM[k[1]]) for k, Pp in Q1.items())
    print(f"kappa_s: D_0 Q_1 = -O_1 exactly, endpoint-regular; Q_1 {sum(map(len, Q1.values()))} monomials "
          f"({time.time()-t0:.0f}s)", flush=True)
    with open(sys.argv[1], 'w') as fh:         # argv[1] is the output path ('--pivot' appended after it)
        json.dump([[a, b, [[list(m), str(c)] for m, c in A.items()]] for (a, b), A in Q1.items()], fh)
    # kappa_a (negative control): object curvature c_w = s * (-2w) F0F1, sign fixed by closedness
    good = []
    for s in (1, -1):
        Oa = M.cadd(cK(Q, -1), {(i, i): M.pscale(F01, s * -2 * M.WEIGHT[i]) for i in range(32)})
        if M.D0(Oa, 2) == {}:
            good.append((s, Oa))
    assert len(good) == 1, "closedness does not fix the curvature sign"
    print(f"kappa_a: closed O_1 with curvature sign {good[0][0]} ({time.time()-t0:.0f}s)", flush=True)
    assert solve(good[0][1], "kappa_a (control)") is None, "control failed: F lifted along kappa_a"
    print(f"ALL ASSERTIONS PASS ({time.time()-t0:.0f}s)")
