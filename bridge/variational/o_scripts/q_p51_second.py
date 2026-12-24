#!/usr/bin/env python3
"""Own recomputation (independent code, mod P = 2^61-1) of paper 51's second-order class at (g2,g3) = (4,1):
  O_2 = d_2 Q + d_1 Q_1 + mu_1(Q,Q_1) + mu_1(Q_1,Q) + mu_2(Q,Q) + Q_1^2          (paper (11), (12))
and its complete cohomological projection P_D O_2 = P sum_n (-[Q,-] h)^n O_2, compared ENTRY BY ENTRY with the
paper's published reference cochain data/reference_numeric_4_1.json (read as data only), and the certificate
Psi = 3 phi_(12,1) + phi_(26,1) - phi_(18,0), which the paper says equals 40 (paper (4)-(6)).

Q, Q_1 come from q_p51_firstlift.py (own model; Q_1 from the paper's 13 coefficients, re-verified D_0 Q_1 = -O_1).
Pruning (own derivation, weaker than the paper's): under every later step of the projection series, x-exponents
never decrease (Q is multilinear in x, h does not touch x, no y^2 arises since Q has no y) and rise by <= 1 per
factor per [Q,-]; the number of [Q,-] steps is <= the current form degree q (each h removes one du); final
representatives have 0 <= n <= k <= 3 (no du) or k < n < 0 (du), k >= -5. So a monomial with some n_j > 3, or
some n_j < -q-5, or a positive u_j power without du_j (never integrated, killed by every projection), lies in
the kernel of the whole series and is dropped."""
import json
import sys
import time

sys.argv.append('--pivot')            # use the pivot quotient basis so entries can be compared with the paper
import q_p51_firstlift as M          # noqa: E402

P = (1 << 61) - 1
t0 = time.time()


def tomod(c):
    return c.numerator % P * pow(c.denominator % P, P - 2, P) % P


def cmod(C):
    return {k: {m: tomod(c) for m, c in Pp.items()} for k, Pp in C.items()}


INV = {a: pow(a, P - 2, P) for a in range(1, 40)}
INV2, INV8 = INV[2], INV[8]
import os as _os
G2, G3 = (int(v) for v in _os.environ.get('P51_CURVE', '4,1').split(','))   # default (4,1)
TERM = M.TERM
WEIGHT = M.WEIGHT


def pc(b):
    return bin(b).count('1')


PRUNE = [True]


def keep(m):
    if not PRUNE[0]:
        return True
    q = pc(m[9])
    for j in range(4):
        n = m[j]
        if n > 3 or n < -q - 5:
            return False
        if m[5 + j] and not m[9] >> j & 1:
            return False
    return True


def acc(out, m, c):
    z = (out.get(m, 0) + c) % P
    if z:
        out[m] = z
    else:
        out.pop(m, None)


def du_sign(A, B):
    s = 0
    for i in range(4):
        if A >> i & 1:
            s += pc(B & ((1 << i) - 1))
    return -1 if s % 2 else 1


def mmul_into(out, m1, c1, m2, c2, sgn, prune):
    if m1[9] & m2[9]:
        return
    s = du_sign(m1[9], m2[9]) * sgn
    base = [m1[0] + m2[0], m1[1] + m2[1], m1[2] + m2[2], m1[3] + m2[3], m1[4] ^ m2[4],
            m1[5] + m2[5], m1[6] + m2[6], m1[7] + m2[7], m1[8] + m2[8], m1[9] | m2[9]]
    terms = [(base, c1 * c2 * s % P)]
    yy = m1[4] & m2[4]
    if yy:
        for j in range(4):
            if yy >> j & 1:
                new = []
                for b, c in terms:
                    for dn, k in ((3, 4), (1, -G2), (0, -G3)):
                        b2 = b[:]; b2[j] += dn; new.append((b2, c * k % P))
                terms = new
    for b, c in terms:
        t = tuple(b)
        if prune and not keep(t):
            continue
        acc(out, t, c)


def pmul(A, B, sgn=1, prune=False):
    out = {}
    for m1, c1 in A.items():
        for m2, c2 in B.items():
            mmul_into(out, m1, c1, m2, c2, sgn, prune)
    return out


def padd(*ps):
    out = {}
    for Pp in ps:
        for m, c in Pp.items():
            acc(out, m, c)
    return out


def pscale(A, c):
    c %= P
    return {m: v * c % P for m, v in A.items()} if c else {}


def pD(A, j):
    out = {}
    for m, c in A.items():
        n = m[j]
        b = list(m); b[4] ^= 1 << j
        if not m[4] >> j & 1:
            terms = [(n - 1, n)]
        else:
            terms = [(n + 2, 4 * n + 6), (n, -G2 * (2 * n + 1) * INV2), (n - 1, -G3 * n)]
        for e, k in terms:
            k %= P
            if k:
                b2 = b[:]; b2[j] = e; acc(out, tuple(b2), c * k)
    return out


ETA = [cmod({0: Pp})[0] for Pp in M.ETA]
UJ = [cmod({0: Pp})[0] for Pp in M.UJ]
FF = [cmod({0: Pp})[0] for Pp in M.FF]
UETA = [pmul(UJ[j], ETA[j]) for j in range(4)]


def pcov(A, p, j):
    return padd(pD(A, j), pscale(pmul(UETA[j], A), 2 * p))


def ccov(C, j):
    out = {}
    for k, A in C.items():
        z = pcov(A, TERM[k[0]] - TERM[k[1]], j)
        if z:
            out[k] = z
    return out


def cadd_into(out, C, c=1):
    for k, A in C.items():
        d = out.setdefault(k, {})
        for m, v in A.items():
            acc(d, m, v * c)
        if not d:
            del out[k]


def cprod(A, B, prune=False, rows=None):
    byt = {}
    for (t, b), Pp in B.items():
        byt.setdefault(t, []).append((b, Pp))
    out = {}
    for (a, t), Pa in A.items():
        if rows is not None and a not in rows:
            continue
        p = TERM[a] - TERM[t]
        for b, Pb in byt.get(t, []):
            d = out.setdefault((a, b), {})
            for m2, c2 in Pb.items():
                sg = -1 if (p * pc(m2[9])) % 2 else 1
                for m1, c1 in Pa.items():
                    mmul_into(d, m1, c1, m2, c2, sg, prune)
            if not d:
                del out[(a, b)]
    return out


# ---- contraction (same definition as q_p51_firstlift, mod P) ----
def k_of(m, p, j):
    return p - 2 * (m[4] >> j & 1)


def proj1(A, p, j):
    out = {}
    for m, c in A.items():
        k = k_of(m, p, j); n = m[j]; a = m[5 + j]
        if m[9] >> j & 1:
            if k < n < 0:
                b = list(m); b[5 + j] = 0; acc(out, tuple(b), c * INV[a + 1])
        elif not a and 0 <= n <= k:
            acc(out, m, c)
    return out


def hom1(A, p, j):
    out = {}
    for m, c in A.items():
        if not m[9] >> j & 1:
            continue
        k = k_of(m, p, j); n = m[j]; a = m[5 + j]
        s = -1 if pc(m[9] & ((1 << j) - 1)) % 2 else 1
        b = list(m); b[9] ^= 1 << j
        w = s * INV[a + 1]
        b2 = b[:]; b2[5 + j] = a + 1; acc(out, tuple(b2), c * w)
        if n > k:
            b2 = b[:]; b2[5 + j] = 0 if n >= 0 else 1; acc(out, tuple(b2), -c * w)
    return out


def phom(A, p):
    h01 = padd(hom1(A, p, 0), hom1(proj1(A, p, 1), p, 0), hom1(A, p, 1), hom1(proj1(A, p, 0), p, 1))
    Q01 = proj1(proj1(A, p, 0), p, 1)
    h23 = padd(hom1(Q01, p, 2), hom1(proj1(Q01, p, 3), p, 2), hom1(Q01, p, 3), hom1(proj1(Q01, p, 2), p, 3))
    return pscale(padd(h01, h23), INV2)


def pproj(A, p):
    for j in range(4):
        A = proj1(A, p, j)
    return A


def cmap(C, f):
    out = {}
    for k, A in C.items():
        z = f(A, TERM[k[0]] - TERM[k[1]])
        if z:
            out[k] = z
    return out


def cprune(C):
    out = {}
    for k, A in C.items():
        z = {m: c for m, c in A.items() if keep(m)}
        if z:
            out[k] = z
    return out


def projection_series(C, deg, Q):
    out = {}
    cadd_into(out, cmap(C, pproj))
    term = cprune(C)
    for _ in range(8):
        hterm = cmap(term, phom)
        if not hterm:
            return out
        inner = {}
        cadd_into(inner, cprod(Q, hterm))
        cadd_into(inner, cprod(hterm, Q), (-1) ** deg)       # [Q, x] = Qx - (-1)^{|x|} xQ with |x| = deg-1
        term = cprune({k: pscale(A, -1) for k, A in inner.items()})
        if not term:
            return out
        cadd_into(out, cmap(term, pproj))
    raise AssertionError("series did not terminate")


if __name__ == '__main__':
    import sys as _s
    from fractions import Fraction as Fr
    O = M.O1()
    basis = M.ansatz()
    PAPER = {(0, 27, -3, -1): -1, (0, 28, -4, -3): -1, (0, 29, -4, -1): 1, (0, 29, -3, -2): -1, (0, 30, -2, -1): -1,
             (0, 31, -4, -2): -1, (1, 27, -3, -1): -1, (1, 27, -2, -2): 2, (1, 28, -1, -1): 2, (1, 29, -4, -1): 1,
             (1, 30, -4, -4): 2, (1, 31, -4, -2): -1, (1, 31, -3, -3): 2}
    Cp = M.cadd(*[M.cscale(Ck, Fr(PAPER[lab])) for lab, Ck in basis if lab in PAPER])
    Q1f = M.cadd(M.lift(M.cscale(M.cmap(O, M.phom), -1), 1), M.lift(Cp, 1))
    assert M.cadd(M.D0(Q1f, 1), O) == {}, "first lift fails in the pivot basis"
    print(f"pivot basis: Q_1 {sum(map(len, Q1f.values()))} monomials, D_0 Q_1 = -O_1 exact ({time.time()-t0:.0f}s)", flush=True)
    Q = cmod(M.Q); Q1 = cmod(Q1f)
    V0 = pscale(pmul(FF[0], cmod({0: M.padd(M.mono(n=(0, 1, 0, 0)), M.pmul(M.UJ[1], M.pD(M.ETA[1], 1)))})[0]), 15)
    V1 = pscale(pmul(cmod({0: M.padd(M.mono(n=(1, 0, 0, 0)), M.pmul(M.UJ[0], M.pD(M.ETA[0], 0)))})[0], FF[1]), 15)
    DF = [pD(FF[0], 0), pD(FF[1], 1)]

    def d1(C):
        out = {}
        for (t, b), A in C.items():
            p = TERM[t] - TERM[b]
            z = padd(pmul(FF[0], pcov(A, p, 1)), pscale(pmul(FF[1], pcov(A, p, 0)), -1))
            z = pscale(z, -(WEIGHT[t] + WEIGHT[b]) * INV2)
            if z:
                out[(t, b)] = z
        return out

    def d2(C):
        out = {}
        for (t, b), A in C.items():
            p = TERM[t] - TERM[b]
            z = padd(pmul(V0, pcov(A, p, 0)), pmul(V1, pcov(A, p, 1)))
            sec = padd(pmul(DF[0], pcov(pcov(A, p, 1), p, 1)), pmul(DF[1], pcov(pcov(A, p, 0), p, 0)))
            z = padd(z, pscale(sec, -(WEIGHT[t] - WEIGHT[b]) * INV8))
            if z:
                out[(t, b)] = z
        return out

    def mu1(A, B, rows=None):
        out = {}
        cadd_into(out, cprod(ccov(A, 0), ccov(B, 1), prune=True, rows=rows))
        cadd_into(out, cprod(ccov(A, 1), ccov(B, 0), prune=True, rows=rows), -1)
        return {k: pscale(v, INV2) for k, v in out.items()}

    def mu2(A, B):
        out = {}
        cadd_into(out, cprod(ccov(ccov(A, 0), 0), ccov(ccov(B, 1), 1), prune=True))
        cadd_into(out, cprod(ccov(ccov(A, 0), 1), ccov(ccov(B, 0), 1), prune=True), -2)
        cadd_into(out, cprod(ccov(ccov(A, 1), 1), ccov(ccov(B, 0), 0), prune=True))
        return {k: pscale(v, INV8) for k, v in out.items()}

    # control: the pruning is exact on the small terms (pruned series == unpruned series)
    if not _os.environ.get('P51_SKIP_CONTROL'):     # memory-heavy; already passed at (4,1) and (2,3)
        X = d2(Q); cadd_into(X, d1(Q1))
        PRUNE[0] = False; full = projection_series(X, 2, Q); PRUNE[0] = True
        assert projection_series(X, 2, Q) == full
        print(f"control: pruned == unpruned projection on d2Q + d1Q1 ({time.time()-t0:.0f}s)", flush=True)
    total = {}
    small = {}
    for name, X in (("d2Q", d2(Q)), ("d1Q1", d1(Q1)), ("mu1_Q_Q1", mu1(Q, Q1)), ("mu1_Q1_Q", mu1(Q1, Q)),
                    ("mu2_Q_Q", mu2(Q, Q))):
        cadd_into(small, X)
        print(f"  {name}: {sum(map(len, X.values()))} monomials ({time.time()-t0:.0f}s)", flush=True)
    for a in sorted({k[0] for k in small}):       # the projection is linear: row by row = whole, less memory
        cadd_into(total, projection_series({k: v for k, v in small.items() if k[0] == a}, 2, Q))
    del small
    rows = sorted({k[0] for k in Q1})
    raw = 0
    for a in rows:
        X = cprod(Q1, Q1, prune=True, rows={a})
        raw += sum(map(len, X.values()))
        cadd_into(total, projection_series(X, 2, Q))
        print(f"  Q1^2 row {a}: {sum(map(len, X.values()))} kept monomials ({time.time()-t0:.0f}s)", flush=True)
    # compare with the paper's published projected cochain at (4,1)
    import pathlib
    ref_path = pathlib.Path('p51_supplement/data/reference_numeric_4_1.json')
    ref = {}
    for a, b, Pp in json.loads(ref_path.read_text()):
        ref[(a, b)] = {tuple(m): tomod(Fr(c)) for m, c in Pp}
    tot = {k: v for k, v in total.items() if v}
    same = tot == {k: v for k, v in ref.items() if v} if (G2, G3) == (4, 1) else 'n/a (reference is for (4,1) only)'
    if (G2, G3) != (4, 1):
        diff = sum(1 for k in set(tot) | set(ref) for m in set(tot.get(k, {})) | set(ref.get(k, {}))
                   if tot.get(k, {}).get(m, 0) != ref.get(k, {}).get(m, 0))
        print(f"curve ({G2},{G3}): {diff} monomial coefficients differ from the (4,1) reference (expected > 0)")
    print(f"own P_D O_2: {len(tot)} entries, {sum(map(len, tot.values()))} monomials; "
          f"paper reference: {len(ref)} entries, {sum(map(len, ref.values()))} monomials; IDENTICAL: {same}")
    W = {(2, 2, 0, 0): 1, (0, 0, 2, 2): 1, (0, 1, 1, 2): -1, (0, 2, 0, 2): -2, (0, 2, 1, 1): 1, (1, 1, 0, 2): 1,
         (1, 2, 0, 1): -1}

    def phi(entry):
        A = tot.get(entry, {})
        return sum(w * A.get(x + (0, 0, 0, 0, 0, 0), 0) for x, w in W.items()) % P

    psi = (3 * phi((12, 1)) + phi((26, 1)) - phi((18, 0))) % P
    print(f"Psi(P_D O_2) at ({G2},{G3}) mod P:", psi if psi < P // 2 else psi - P)
    assert psi == 40 % P
    if _os.environ.get('P51_CHECK'):          # cocycle / non-exactness check of THIS curve's cochain
        with open(_os.environ['P51_CHECK'], 'w') as fh:
            json.dump([[a, b, [[list(m), c] for m, c in A.items()]] for (a, b), A in tot.items()], fh)
        import q_p51_boundary as Bd
        B1 = Bd.basis(1)
        img = [Bd.flat(Bd.DP(x, 1)) for x in B1]
        r0 = Bd.rank(img)
        coc = not Bd.DP(tot, 2)
        r1 = Bd.rank(img + [Bd.flat(tot)])
        print(f"({G2},{G3}): P_D O_2 is a D_P-cocycle: {coc}; boundary rank {r0} -> {r1} with P_D O_2 added; "
              f"Psi(boundary columns) all 0: {all(Bd.psi(Bd.DP(x, 1)) == 0 for x in B1)}", flush=True)
        assert coc and r0 == 1818 and r1 == 1819
    print(f"ALL ASSERTIONS PASS ({time.time()-t0:.0f}s)")
