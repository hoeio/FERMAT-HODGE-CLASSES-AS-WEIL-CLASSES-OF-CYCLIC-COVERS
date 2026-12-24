#!/usr/bin/env python3
"""Own re-implementation (from the text of paper 51 §3, not running its supplement) of the first-order equation
D_0 Q_1 = -O_1 for F = f^*H (x) L^{-5} on E^4 along u = (B_T, 0, pi), pi = D_1 ^ D_2, at (g2, g3) = (4, 1).

Model (paper 51 §3): Thom-Whitney cochains on the two Kummer charts of each elliptic factor:
  monomial = x^n y^eps u^a (du)^delta per factor; y^2 = 4x^3 - g2 x - g3; D x = y, D y = 6x^2 - g2/2;
  a Hom of weight 2p: regular at the affine endpoint (u=0) iff n >= 0, at infinity (u=1) iff n <= p - 2 eps.
  eta = -y/(2x), F = eta du, covariant derivative on weight 2p: D + 2p u eta.
  HM line complex (own construction, q_p51_hm.py) with line weights (-5,-3,-1,1), ranks (2,10,15,5),
  entries v_k -> e_k(x_1..x_4) (the symmetric map (P^1)^4 -> P^4).
  O_1 = diag(m^2+15) F1F2 + d_1 Q + mu_1(Q,Q);  D_0 = d + [Q, -].
Instead of using the paper's 13 coefficients we SOLVE for C in the paper's 100-dim ansatz
  C = sum c_k E_{tb} y1 y2 S_ac (x3^-2 x4^-1 - x3^-1 x4^-2) du1du2du3du4,   Q_1 = (1 + h delta)^{-1}(C - h O_1),
and test D_0 Q_1 + O_1 = 0 exactly, plus endpoint regularity of Q_1.  Then compare with the paper's table."""
import itertools
import sys
import time
from fractions import Fraction as Fr
import sympy as sp

sys.setrecursionlimit(10000)
import os as _os
G2, G3 = (Fr(int(v)) for v in _os.environ.get('P51_CURVE', '4,1').split(','))   # default (4,1)
NF = 4


def popcount(b):
    return bin(b).count('1')


# ---------- scalar cochains: dict monomial -> Fraction; monomial = (n0..n3, ybits, a0..a3, dubits) ----------
def padd(*ps):
    out = {}
    for P in ps:
        for k, c in P.items():
            z = out.get(k, 0) + c
            if z:
                out[k] = z
            else:
                out.pop(k, None)
    return out


def pscale(P, c):
    if not c:
        return {}
    return {k: v * c for k, v in P.items()}


def mono(n=(0, 0, 0, 0), y=0, a=(0, 0, 0, 0), du=0, c=1):
    return {tuple(n) + (y,) + tuple(a) + (du,): Fr(c)}


def du_sign(A, B):   # sign of du_A ^ du_B -> sorted order
    s = 0
    for i in range(NF):
        if A >> i & 1:
            s += popcount(B & ((1 << i) - 1))
    return -1 if s % 2 else 1


_mm = {}


def mmul(m1, m2):
    key = (m1, m2)
    if key in _mm:
        return _mm[key]
    if m1[9] & m2[9]:
        _mm[key] = ()
        return ()
    s = du_sign(m1[9], m2[9])
    base = [m1[i] + m2[i] for i in range(4)] + [m1[4] ^ m2[4]] + [m1[5 + i] + m2[5 + i] for i in range(4)] + [m1[9] | m2[9]]
    terms = [(base, Fr(s))]
    yy = m1[4] & m2[4]
    for j in range(NF):
        if yy >> j & 1:          # y_j^2 = 4 x_j^3 - g2 x_j - g3
            new = []
            for b, c in terms:
                for dn, k in ((3, Fr(4)), (1, -G2), (0, -G3)):
                    if k:
                        b2 = list(b); b2[j] += dn; new.append((b2, c * k))
            terms = new
    res = tuple((tuple(b), c) for b, c in terms)
    _mm[key] = res
    return res


def pmul(P, Qp):
    out = {}
    for m1, c1 in P.items():
        for m2, c2 in Qp.items():
            for m, k in mmul(m1, m2):
                z = out.get(m, 0) + c1 * c2 * k
                if z:
                    out[m] = z
                else:
                    out.pop(m, None)
    return out


def pD(P, j):            # derivation D_j: x -> y, y -> 6x^2 - g2/2
    out = {}
    for m, c in P.items():
        n = m[j]; ey = m[4] >> j & 1
        b = list(m); b[4] ^= (1 << j)
        if not ey:       # x^n -> n x^{n-1} y
            terms = [(n - 1, Fr(n))]
        else:            # x^n y -> n x^{n-1} y^2 + x^n (6x^2 - g2/2), y^2 reduced
            terms = [(n + 2, Fr(4 * n + 6)), (n, -G2 * (Fr(n) + Fr(1, 2))), (n - 1, -G3 * n)]
        for e, k in terms:
            if k:
                b2 = list(b); b2[j] = e; t = tuple(b2)
                z = out.get(t, 0) + c * k
                if z:
                    out[t] = z
                else:
                    out.pop(t, None)
    return out


def pbar(P):             # d = sum du_j d/du_j, du_j placed in front
    out = {}
    for m, c in P.items():
        for j in range(NF):
            a = m[5 + j]
            if a and not m[9] >> j & 1:
                b = list(m); b[5 + j] -= 1; b[9] |= 1 << j; t = tuple(b)
                s = -1 if popcount(m[9] & ((1 << j) - 1)) % 2 else 1
                z = out.get(t, 0) + c * a * s
                if z:
                    out[t] = z
                else:
                    out.pop(t, None)
    return out


ETA = [mono(n=tuple(-1 if i == j else 0 for i in range(4)), y=1 << j, c=Fr(-1, 2)) for j in range(NF)]
UJ = [mono(a=tuple(1 if i == j else 0 for i in range(4))) for j in range(NF)]
FF = [pmul(ETA[j], mono(du=1 << j)) for j in range(NF)]


def pcov(P, p, j):       # covariant derivative on a Hom of weight 2p
    return padd(pD(P, j), pscale(pmul(pmul(UJ[j], ETA[j]), P), 2 * p))


def k_of(m, p, j):
    return p - 2 * (m[4] >> j & 1)


def pproj1(P, p, j):     # projection onto harmonic representatives in factor j
    out = {}
    for m, c in P.items():
        k = k_of(m, p, j); n = m[j]; a = m[5 + j]
        if m[9] >> j & 1:
            if k < n < 0:
                b = list(m); b[5 + j] = 0; t = tuple(b); w = c * Fr(1, a + 1)
            else:
                continue
        else:
            if a or not (0 <= n <= k):
                continue
            t = m; w = c
        z = out.get(t, 0) + w
        if z:
            out[t] = z
        else:
            out.pop(t, None)
    return out


def phom1(P, p, j):      # homotopy in factor j: primitive of u^a du_j with endpoint corrections
    out = {}
    for m, c in P.items():
        if not m[9] >> j & 1:
            continue
        k = k_of(m, p, j); n = m[j]; a = m[5 + j]
        s = -1 if popcount(m[9] & ((1 << j) - 1)) % 2 else 1
        b = list(m); b[9] ^= 1 << j
        terms = [(a + 1, Fr(s, a + 1))]
        if n > k:        # not allowed at infinity: subtract J(1) (allowed at affine) or u J(1) (neither)
            terms.append((0 if n >= 0 else 1, -Fr(s, a + 1)))
        for e, w in terms:
            b2 = list(b); b2[5 + j] = e; t = tuple(b2)
            z = out.get(t, 0) + c * w
            if z:
                out[t] = z
            else:
                out.pop(t, None)
    return out


def phom(P, p):          # pair-averaged tensor contraction (pairs {0,1}, {2,3})
    h01 = padd(phom1(P, p, 0), phom1(pproj1(P, p, 1), p, 0), phom1(P, p, 1), phom1(pproj1(P, p, 0), p, 1))
    Q01 = pproj1(pproj1(P, p, 0), p, 1)
    h23 = padd(phom1(Q01, p, 2), phom1(pproj1(Q01, p, 3), p, 2), phom1(Q01, p, 3), phom1(pproj1(Q01, p, 2), p, 3))
    return pscale(padd(h01, h23), Fr(1, 2))


def pproj(P, p):
    for j in range(NF):
        P = pproj1(P, p, j)
    return P


def endpoints_ok(P, p):
    acc = {}
    for m, c in P.items():
        for j in range(NF):
            if m[9] >> j & 1:
                continue
            k = k_of(m, p, j); n = m[j]
            for ep in (0, 1):
                if (ep == 0 and n >= 0) or (ep == 1 and n <= k):
                    continue
                if ep == 0 and m[5 + j]:
                    continue     # u^a vanishes at u = 0
                b = list(m); b[5 + j] = 0; key = (j, ep, tuple(b))
                acc[key] = acc.get(key, 0) + c     # value at u=1 sums u-powers
    return all(v == 0 for v in acc.values())


# ---------- the HM Hom algebra ----------
RANKS = (2, 10, 15, 5)
START = (0, 2, 12, 27)
TERM = tuple(j for j, r in enumerate(RANKS) for _ in range(r))
WEIGHT = tuple(2 * j - 5 for j in TERM)


def cadd(*cs):
    out = {}
    for C in cs:
        for key, P in C.items():
            z = padd(out.get(key, {}), P)
            if z:
                out[key] = z
            else:
                out.pop(key, None)
    return out


def cscale(C, c):
    return {k: z for k, P in C.items() if (z := pscale(P, c))} if c else {}


def cprod(A, B):
    byt = {}
    for (t, b), P in B.items():
        byt.setdefault(t, []).append((b, P))
    out = {}
    for (a, t), P in A.items():
        p = TERM[a] - TERM[t]
        for b, Pb in byt.get(t, []):
            qf = popcount(next(iter(Pb))[9])
            R = pmul(P, Pb)
            if p * qf % 2:
                R = pscale(R, -1)
            z = padd(out.get((a, b), {}), R)
            if z:
                out[(a, b)] = z
            else:
                out.pop((a, b), None)
    return out


def cmap(C, f):
    out = {}
    for k, P in C.items():
        z = f(P, TERM[k[0]] - TERM[k[1]])
        if z:
            out[k] = z
    return out


def make_Q():
    import q_p51_hm as hm
    D = hm.build('pivot' if '--pivot' in sys.argv else 'kernel')
    esym = []
    for kk in range(5):
        P = {}
        for S in itertools.combinations(range(4), kk):
            P = padd(P, mono(n=tuple(1 if i in S else 0 for i in range(4))))
        esym.append(P)
    out = {}
    for k, M in enumerate(D):
        for i in range(M.rows):
            for j in range(M.cols):
                e = sp.expand(M[i, j])
                if e == 0:
                    continue
                P = padd(*[pscale(esym[a], Fr(int(e.coeff(hm.v[a])))) for a in range(5)])
                if P:
                    out[(START[k + 1] + i, START[k] + j)] = P
    return out


Q = make_Q()


def internal(C, deg):
    return cadd(cprod(Q, C), cscale(cprod(C, Q), -(-1) ** deg))


def D0(C, deg):
    return cadd(cmap(C, lambda P, p: pbar(P)), internal(C, deg))


def lift(C, deg):        # (1 + h delta)^{-1} C
    out, term = C, C
    for _ in range(8):
        term = cscale(cmap(internal(term, deg), phom), -1)
        if not term:
            return out
        out = cadd(out, term)
    raise AssertionError("perturbation series did not terminate")


def mu1(A, B):
    return cscale(cadd(cprod(cmap(A, lambda P, p: pcov(P, p, 0)), cmap(B, lambda P, p: pcov(P, p, 1))),
                       cscale(cprod(cmap(A, lambda P, p: pcov(P, p, 1)), cmap(B, lambda P, p: pcov(P, p, 0))), -1)),
                  Fr(1, 2))


def d1(C):
    out = {}
    for (t, b), P in C.items():
        p = TERM[t] - TERM[b]
        z = padd(pmul(FF[0], pcov(P, p, 1)), pscale(pmul(FF[1], pcov(P, p, 0)), -1))
        z = pscale(z, -Fr(WEIGHT[t] + WEIGHT[b], 2))
        if z:
            out[(t, b)] = z
    return out


def O1():
    F01 = pmul(FF[0], FF[1])
    curv = {(i, i): pscale(F01, WEIGHT[i] ** 2 + 15) for i in range(32)}
    return cadd(curv, d1(Q), mu1(Q, Q))


def ansatz():
    basis = []
    for tgt in range(2):
        for src in range(27, 32):
            for a, b in itertools.combinations_with_replacement(range(-4, 0), 2):
                P = {}
                for aa, bb in ({(a, b), (b, a)}):
                    for c, d, s in ((-2, -1, 1), (-1, -2, -1)):
                        P = padd(P, mono(n=(aa, bb, c, d), y=3, du=15, c=s))
                basis.append(((tgt, src, a, b), {(tgt, src): P}))
    return basis


def self_tests():
    import random
    random.seed(1)
    for _ in range(60):    # d h + h d = 1 - P on random regular-looking monomials
        p = random.choice([-3, -1, 0, 1, 3]); m = {}
        n = [random.randint(-4, 3) for _ in range(4)]; y = random.randint(0, 15); du = random.randint(0, 15)
        P = mono(n=n, y=y, a=[random.randint(0, 2) for _ in range(4)], du=du)
        for j in range(4):
            if du >> j & 1:
                continue
            k = p - 2 * (y >> j & 1)
            if n[j] < 0:
                P = pmul(P, UJ[j])
            if n[j] > k:
                P = pmul(P, padd(mono(), pscale(UJ[j], -1)))
        assert endpoints_ok(P, p)
        hp = phom(P, p)
        assert endpoints_ok(hp, p)
        assert padd(pbar(hp), phom(pbar(P), p), pproj(P, p), pscale(P, -1)) == {}
    for j in range(4):   # dH = D F for H = x + u D eta
        H = padd(mono(n=tuple(1 if i == j else 0 for i in range(4))), pmul(UJ[j], pD(ETA[j], j)))
        assert pbar(H) == pD(FF[j], j)
    assert cprod(Q, Q) == {}
    return True


if __name__ == '__main__':
    t0 = time.time()
    assert self_tests(); print("self-tests: contraction identity, dH = DF, Q^2 = 0  OK", flush=True)
    O = O1()
    assert D0(O, 2) == {}, "O_1 not D_0-closed"
    print(f"O_1: {len(O)} entries, {sum(map(len, O.values()))} monomials, D_0 O_1 = 0  ({time.time()-t0:.0f}s)", flush=True)
    base = lift(cscale(cmap(O, phom), -1), 1)              # Q_1(0) = I_D(-h O_1)
    R0 = cadd(D0(base, 1), O)
    print(f"Q_1(0) = I_D(-h O_1): {sum(map(len, base.values()))} monomials; residual {sum(map(len, R0.values()))} ({time.time()-t0:.0f}s)", flush=True)
    basis = ansatz()
    PAPER = {(0, 27, -3, -1): -1, (0, 28, -4, -3): -1, (0, 29, -4, -1): 1, (0, 29, -3, -2): -1, (0, 30, -2, -1): -1,
             (0, 31, -4, -2): -1, (1, 27, -3, -1): -1, (1, 27, -2, -2): 2, (1, 28, -1, -1): 2, (1, 29, -4, -1): 1,
             (1, 30, -4, -4): 2, (1, 31, -4, -2): -1, (1, 31, -3, -3): 2}
    Cp = cadd(*[cscale(Ck, Fr(PAPER[lab])) for lab, Ck in basis if lab in PAPER])
    Q1p = cadd(base, lift(Cp, 1))
    resid = cadd(D0(Q1p, 1), O)
    regular = all(endpoints_ok(P, TERM[k[0]] - TERM[k[1]]) for k, P in Q1p.items())
    print(f"paper's 13-coefficient C in OUR model: Q_1 has {len(Q1p)} entries, {sum(map(len, Q1p.values()))} monomials; "
          f"D_0 Q_1 + O_1 = 0: {resid == {}}; endpoint-regular: {regular}  ({time.time()-t0:.0f}s)", flush=True)
    assert resid == {} and regular
    # control: change one coefficient -> the equation must fail
    bad = dict(PAPER); bad[(1, 30, -4, -4)] = 1
    Cb = cadd(*[cscale(Ck, Fr(bad[lab])) for lab, Ck in basis if lab in bad])
    assert cadd(D0(cadd(base, lift(Cb, 1)), 1), O) != {}
    print(f"control: coefficient (1,30,-4,-4) changed 2 -> 1 breaks the equation  ({time.time()-t0:.0f}s)", flush=True)
    if '--solve' not in sys.argv:
        print("ALL ASSERTIONS PASS (first-order equation verified with the paper's coefficients; run --solve for the full ansatz)")
        sys.exit(0)
    cols = []
    for i_, (lab, Ck) in enumerate(basis):
        Lk = lift(Ck, 1)
        cols.append((lab, Lk, D0(Lk, 1)))
        if i_ % 10 == 9:
            print(f"  column {i_+1}/100 lifted ({time.time()-t0:.0f}s)", flush=True)
    print(f"ansatz lifted ({len(cols)} columns, {time.time()-t0:.0f}s)", flush=True)
    # solve sum_k c_k R_k = -R0 over Q: sparse elimination over the 100 unknowns (rows = monomial coordinates)
    ncol = len(cols)
    rows = {}
    for j, (_, _, Rk) in enumerate(cols):
        for e, P in Rk.items():
            for m, c in P.items():
                rows.setdefault((e, m), {})[j] = c
    for e, P in R0.items():
        for m, c in P.items():
            rows.setdefault((e, m), {})[ncol] = -c          # augmented column
    print("equations:", len(rows), flush=True)
    piv = {}                                                # pivot col -> normalized row (dict)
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
                print("NO SOLUTION in the 100-dim ansatz (inconsistent row)")
                sys.exit(1)
            continue
        pc = min(lead); f = r[pc]
        r = {k2: v2 / f for k2, v2 in r.items()}
        for q_ in list(piv):                                # keep reduced
            if pc in piv[q_]:
                g = piv[q_][pc]
                for k2, v2 in r.items():
                    z = piv[q_].get(k2, 0) - g * v2
                    if z:
                        piv[q_][k2] = z
                    else:
                        piv[q_].pop(k2, None)
        piv[pc] = r
    free = [j for j in range(ncol) if j not in piv]
    solv = [Fr(0)] * ncol
    for pc, r in piv.items():
        solv[pc] = r.get(ncol, Fr(0))                       # free variables set to 0
    params = free
    paper = {(0, 27, -3, -1): -1, (0, 28, -4, -3): -1, (0, 29, -4, -1): 1, (0, 29, -3, -2): -1, (0, 30, -2, -1): -1,
             (0, 31, -4, -2): -1, (1, 27, -3, -1): -1, (1, 27, -2, -2): 2, (1, 28, -1, -1): 2, (1, 29, -4, -1): 1,
             (1, 30, -4, -4): 2, (1, 31, -4, -2): -1, (1, 31, -3, -3): 2}
    pv = [Fr(paper.get(c[0], 0)) for c in cols]
    ok = all(sum((r.get(j, 0) * pv[j] for j in range(ncol)), Fr(0)) == r.get(ncol, 0) for r in rows.values())
    print("paper's 13 coefficients solve OUR system:", ok, flush=True)
    class _S:  # minimal shim for the code below
        pass
    sol0 = solv
    print("solution space dimension:", len(params))
    found = {cols[j][0]: str(sol0[j]) for j in range(len(cols)) if sol0[j] != 0}
    print("particular solution (label: coeff):", found, flush=True)
    _unused = {(0, 27, -3, -1): -1, (0, 28, -4, -3): -1, (0, 29, -4, -1): 1, (0, 29, -3, -2): -1, (0, 30, -2, -1): -1,
             (0, 31, -4, -2): -1, (1, 27, -3, -1): -1, (1, 27, -2, -2): 2, (1, 28, -1, -1): 2, (1, 29, -4, -1): 1,
             (1, 30, -4, -4): 2, (1, 31, -4, -2): -1, (1, 31, -3, -3): 2}
    Q1 = cadd(base, *[cscale(c[1], sol0[j]) for j, c in enumerate(cols) if sol0[j] != 0])
    assert cadd(D0(Q1, 1), O) == {}
    assert all(endpoints_ok(P, TERM[k[0]] - TERM[k[1]]) for k, P in Q1.items())
    print(f"D_0 Q_1 + O_1 = 0 exactly and Q_1 endpoint-regular: {len(Q1)} entries, "
          f"{sum(map(len, Q1.values()))} monomials  ({time.time()-t0:.0f}s)")
    print("ALL ASSERTIONS PASS")
