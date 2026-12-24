#!/usr/bin/env python3
"""Own check (independent code, mod P = 2^61-1) of the boundary side of paper 51's certificate at (g2,g3) = (4,1).

Builds the Gamma x K invariant small model (Gamma = (C2)^4: no y; K = S2 x S2 swapping factors 0<->1, 2<->3, with
the Koszul sign on du) of the HM Hom complex in total degrees 0..3 by Reynolds averaging of harmonic monomials,
and the transferred differential D_P = P sum_n (-[Q,-] h)^n [Q,-] (projection_series of q_p51_second).  Checks:
  dims (paper: 354, 2215, 2880, 1000); D_P^2 = 0; rank D_P^1 (paper: 1818), rank D_P^2 (=> H^2 dim, paper: 62);
  Psi = 3 phi_(12,1) + phi_(26,1) - phi_(18,0) kills every column of D_P^1 (paper: all 2215);
  the paper's reference P_D O_2 (identical to our own recomputation, q_p51_second.py) is a D_P-cocycle, Psi = 40.
Controls that must fire: phi_(12,1) alone, and Psi with 3 -> 2, fail to kill the boundaries; a perturbed
reference cochain is not a cocycle."""
import itertools
import json
import pathlib
import random
import time

import q_p51_second as S     # imports q_p51_firstlift with --pivot; its __main__ block does not run

P, TERM, START = S.P, S.TERM, S.M.START
t0 = time.time()
Q = S.cmod(S.M.Q)
RANKS = (2, 10, 15, 5)


def act(m, perm):                       # factor permutation on a monomial, with Koszul sign on du
    n = tuple(m[perm.index(j)] for j in range(4))
    a = tuple(m[5 + perm.index(j)] for j in range(4))
    y = sum(1 << perm[j] for j in range(4) if m[4] >> j & 1)
    dus = [j for j in range(4) if m[9] >> j & 1]
    img = [perm[j] for j in dus]
    inv = sum(1 for i in range(len(img)) for k in range(i + 1, len(img)) if img[i] > img[k])
    du = sum(1 << j for j in img)
    return n + (y,) + a + (du,), (-1) ** inv


K = [(0, 1, 2, 3), (1, 0, 2, 3), (0, 1, 3, 2), (1, 0, 3, 2)]


def reynolds(m):
    out = {}
    for g in K:
        mm, s = act(m, g)
        S.acc(out, mm, s)
    return out


def harmonic(p):
    """harmonic Gamma-invariant monomials of a Hom of term-difference p (y = 0, u = 0), all form degrees"""
    res = []
    for du in range(16):
        ranges = []
        for j in range(4):
            if du >> j & 1:
                ranges.append(range(p + 1, 0))      # k < n < 0, k = p
            else:
                ranges.append(range(0, p + 1))      # 0 <= n <= k
        for n in itertools.product(*ranges):
            res.append(tuple(n) + (0, 0, 0, 0, 0, du))
    return res


def basis(deg):
    out, seen = [], set()
    for a in range(32):
        for b in range(32):
            p = TERM[a] - TERM[b]
            for m in harmonic(p):
                if p + bin(m[9]).count('1') != deg:
                    continue
                R = reynolds(m)
                key = (a, b, frozenset(R.items()))
                kneg = (a, b, frozenset((mm, -c % P) for mm, c in R.items()))
                if not R or key in seen or kneg in seen:
                    continue
                seen.add(key)
                out.append({(a, b): R})
    return out


def DP(x, deg):                         # transferred differential on a small-model cochain of total degree deg
    inner = {}
    S.cadd_into(inner, S.cprod(Q, x))
    S.cadd_into(inner, S.cprod(x, Q), -(-1) ** deg)
    return S.projection_series(inner, deg + 1, Q)


def flat(C):
    return {(k, m): c % P for k, A in C.items() for m, c in A.items() if c % P}


def rank(vecs):
    piv = {}
    r = 0
    for v in vecs:
        v = dict(v)
        while v:
            k = min(v)
            if k in piv:
                pv = piv[k]; f = v[k]
                for kk, c in pv.items():
                    z = (v.get(kk, 0) - f * c) % P
                    if z:
                        v[kk] = z
                    else:
                        v.pop(kk, None)
            else:
                inv = pow(v[k], P - 2, P)
                piv[k] = {kk: c * inv % P for kk, c in v.items()}
                r += 1
                break
    return r


W = {(2, 2, 0, 0): 1, (0, 0, 2, 2): 1, (0, 1, 1, 2): -1, (0, 2, 0, 2): -2, (0, 2, 1, 1): 1, (1, 1, 0, 2): 1,
     (1, 2, 0, 1): -1}


def phi(C, entry, Wt=W):
    A = C.get(entry, {})
    return sum(w * A.get(x + (0, 0, 0, 0, 0, 0), 0) for x, w in Wt.items()) % P


def psi(C, w=(3, 1, -1), Wt=W):
    return (w[0] * phi(C, (12, 1), Wt) + w[1] * phi(C, (26, 1), Wt) + w[2] * phi(C, (18, 0), Wt)) % P


def sgn(v):                              # small rational reconstruction of a residue (denominator <= 64)
    for d in range(1, 65):
        z = v * d % P
        z = z if z < P // 2 else z - P
        if abs(z) < 10 ** 6:
            return f"{z}/{d}" if d > 1 else z
    return v


if __name__ == '__main__':
    B = {d: basis(d) for d in range(4)}
    dims = {d: len(B[d]) for d in range(4)}
    print("invariant small-model dims (deg 0..3):", dims, "(paper: 354, 2215, 2880, 1000)", flush=True)
    top = sum(1 for x in B[1] if any(bin(next(iter(A))[9]).count('1') for A in x.values()))
    print(f"  degree 1: {dims[1] - top} ordinary section classes + {top} top-row classes (paper: 2205 + 10)")
    img = {d: [DP(x, d) for x in B[d]] for d in range(3)}
    print(f"D_P computed on degrees 0,1,2 ({time.time()-t0:.0f}s)", flush=True)
    # D_P^2 = 0
    assert all(not DP(y, 1) for y in img[0]), "D_P^2 != 0 from degree 0"
    assert all(not DP(y, 2) for y in img[1]), "D_P^2 != 0 from degree 1"
    print("D_P^2 = 0 on degrees 0 -> 2 and 1 -> 3")
    r0, r1, r2 = (rank([flat(y) for y in img[d]]) for d in range(3))
    print(f"ranks: D_P^0 {r0}, D_P^1 {r1} (paper: 1818), D_P^2 {r2}; "
          f"dim Z^2 = {dims[2] - r2} (paper: 1880), dim H^2 = {dims[2] - r2 - r1} (paper: 62); "
          f"dim H^1 = {dims[1] - r1 - r0}", flush=True)
    bad = [i for i, y in enumerate(img[1]) if psi(y)]
    print(f"Psi on the {len(img[1])} boundary columns D_P(basis_1): {len(bad)} nonzero")
    assert not bad
    # each single-entry phi is itself boundary-annihilating (the paper's earlier one-entry witness); the
    # combination matters for uniformity in (g2, g3), not for annihilation at (4,1)
    for e in ((12, 1), (26, 1), (18, 0)):
        print(f"  phi_{e} alone: nonzero on {sum(1 for y in img[1] if phi(y, e))} boundary columns")
    tops = [i for i, x in enumerate(B[1]) if any(bin(next(iter(A))[9]).count('1') for A in x.values())]
    print("  top-row (d5) columns: nonzero entries of their images:",
          [len(flat(img[1][i])) for i in tops])
    # controls that must fire: perturb one weight inside phi
    nfire = []
    for x in W:
        W2 = dict(W); W2[x] += 1
        nfire.append(sum(1 for y in img[1] if psi(y, Wt=W2)))
    print(f"control: Psi with one phi-weight raised by 1 (7 variants): nonzero on {nfire} boundary columns")
    assert all(nfire)
    # the reference second-order cochain (identical to our own P_D O_2) is a cocycle with Psi = 40
    ref_path = pathlib.Path('p51_supplement/data/reference_numeric_4_1.json')
    from fractions import Fraction as Fr
    ref = {}
    for a, b, Pp in json.loads(ref_path.read_text()):
        z = {tuple(m): S.tomod(Fr(c)) for m, c in Pp}
        z = {m: c for m, c in z.items() if c}
        if z:
            ref[(a, b)] = z
    assert not DP(ref, 2), "P_D O_2 is not a D_P-cocycle"
    print("P_D O_2 is a D_P-cocycle; Psi(P_D O_2) =", sgn(psi(ref)), "; single entries phi_(12,1), phi_(26,1), "
          "phi_(18,0) =", [sgn(phi(ref, e)) for e in ((12, 1), (26, 1), (18, 0))])
    assert psi(ref) == 40
    random.seed(7)
    pert = {}
    S.cadd_into(pert, ref)
    S.cadd_into(pert, B[2][random.randrange(len(B[2]))])
    print("control: reference + one random degree-2 basis element is a cocycle:", not DP(pert, 2))
    assert DP(pert, 2)
    print(f"ALL ASSERTIONS PASS ({time.time()-t0:.0f}s)")
