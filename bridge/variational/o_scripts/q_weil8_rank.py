#!/usr/bin/env python3
"""rank of  Xi = (_| ch) o HKR : HH^2(Y) -> (+)_q H^{q,q+2}(Y)  for Weil classes on an abelian EIGHTFOLD of
split Weil type for a quartic CM field K  (dim_K H^1 = 4, signature (2,2) at each pair of embeddings).

Adapted coordinates (the same at every point of the period domain, since MT acts transitively on it):
H^1 (x) C = (+)_sigma V_sigma over the 4 embeddings sigma1, sigma1bar, sigma2, sigma2bar, each of dim 4, and
V_sigma^{1,0} has dim 2.  Holomorphic coordinates dz_0..dz_7:
    0,1 -> V_{s1}^{1,0},  2,3 -> V_{s1bar}^{1,0},  4,5 -> V_{s2}^{1,0},  6,7 -> V_{s2bar}^{1,0}.
V_sigma^{0,1} = conj(V_sigmabar^{1,0}), so
    wedge^4 V_sigma = wedge^2 V_sigma^{1,0} (x) wedge^2 V_sigma^{0,1}:
    w_{s1}    = dz0 dz1 ^ dzb2 dzb3,   w_{s1bar} = dz2 dz3 ^ dzb0 dzb1,
    w_{s2}    = dz4 dz5 ^ dzb6 dzb7,   w_{s2bar} = dz6 dz7 ^ dzb4 dzb5.
The polarization E(ax,y) = E(x, abar y) pairs V_sigma with V_sigmabar, so a K^+-class is
    theta_t = sum_k t_{place(k)} dz_k ^ dzb_k,   t at the two real places (s1 ~ s1bar, s2 ~ s2bar).
W_K (x) C = span{w_sigma}: 4 lines, rank 4 over Q, matching weil_intersections.py.

Rank is computed mod a large prime on sparse rows (exactness: a rank mod p is <= the rank over Q, and we
re-check every reported rank at a second prime).
"""
from fractions import Fraction as F
from itertools import combinations
from q_weak_rank import wedge, exp_class, ch_from_coeffs, hh2_images, keep_target  # noqa

G = 8
P1, P2 = 2**61 - 1, 2**31 - 1


def mono(I, J, c=1):
    return {(tuple(sorted(I)), tuple(sorted(J))): F(c)}


def add(*fs, coeffs=None):
    out = {}
    coeffs = coeffs or [1] * len(fs)
    for c, f in zip(coeffs, fs):
        for k, v in f.items():
            out[k] = out.get(k, F(0)) + F(c) * v
    return {k: v for k, v in out.items() if v}


W = {'s1': mono((0, 1), (2, 3)), 's1b': mono((2, 3), (0, 1)),
     's2': mono((4, 5), (6, 7)), 's2b': mono((6, 7), (4, 5))}
# sign check: a (2,2) monomial dz_I ^ dzb_J; the real structure is irrelevant for ranks.


def theta(t1, t2):
    place = [t1, t1, t1, t1, t2, t2, t2, t2]
    return {((k,), (k,)): F(place[k]) for k in range(G)}


def rank_modp(rows, p):
    """rank of sparse rows {key: Fraction} mod p (denominators cleared row by row)."""
    piv = {}                                  # pivot key -> reduced row (dict key -> int mod p)
    rk = 0
    for r in rows:
        if not r:
            continue
        den = 1
        for v in r.values():
            den = den * v.denominator // __import__('math').gcd(den, v.denominator)
        row = {k: (int(v * den)) % p for k, v in r.items()}
        row = {k: v for k, v in row.items() if v}
        while row:
            k0 = min(row)
            if k0 in piv:
                pr = piv[k0]; f = row[k0]
                for k, v in pr.items():
                    row[k] = (row.get(k, 0) - f * v) % p
                    if not row[k]:
                        del row[k]
            else:
                inv = pow(row[k0], p - 2, p)
                piv[k0] = {k: (v * inv) % p for k, v in row.items()}
                rk += 1
                break
    return rk


def xi_rows(ch):
    ims, lab = hh2_images(ch, G)
    rows = []
    for f, l in zip(ims, lab):
        tgt, other = keep_target(f)
        assert not other, ("left the (q,q+2) target", l)
        rows.append(tgt)
    return rows, lab


def rank_xi(ch, tag):
    rows, lab = xi_rows(ch)
    r1, r2 = rank_modp(rows, P1), rank_modp(rows, P2)
    assert r1 == r2, (tag, r1, r2)
    nb = [28, 64, 28]; cuts = [0, 28, 92, 120]
    blocks = [rank_modp(rows[cuts[i]:cuts[i + 1]], P1) for i in range(3)]
    print(f"  {tag:46s} rank Xi = {r1:3d} / 120   ker = {120 - r1:3d}   "
          f"blocks [w2T {blocks[0]}/28, T(x)Ob {blocks[1]}/64, w2Ob {blocks[2]}/28]")
    return r1


if __name__ == '__main__':
    print("=== controls on an abelian eightfold ===")
    assert rank_xi({((), ()): F(1)}, "ch = 1 (O_Y)") == 28
    th = theta(1, 2)
    r = rank_xi(exp_class(th, G), "ch = exp(theta_t), t = (1,2): a line bundle")
    assert r <= 28, "line-bundle bound violated"
    print("=== quartic-CM Weil classes, split type ===")
    wreal1 = add(W['s1'], W['s1b'])              # Tr-type real combinations
    wreal2 = add(W['s2'], W['s2b'])
    wall = add(W['s1'], W['s1b'], W['s2'], W['s2b'])
    wgen = add(W['s1'], W['s1b'], W['s2'], W['s2b'], coeffs=[1, 1, 3, 3])
    rank_xi(W['s1'], "ch = w_{s1} (one embedding line)")
    rank_xi(wreal1, "ch = w_{s1} + w_{s1bar}")
    rank_xi(wall, "ch = sum of all four w_sigma  (w_c, c = 1)")
    rank_xi(wgen, "ch = w_c, c generic in K^+")
    rank_xi(add({((), ()): F(1)}, wall), "ch = 1 + w")
    rank_xi(add({((), ()): F(4)}, wgen), "ch = 4 + w_c")
    r104 = rank_xi(add(exp_class(th, G), wgen), "ch = exp(theta) + w_c")
    assert r104 == 104
    print("=== twist invariance (tensoring by L is an autoequivalence) and the maximum 112 ===")
    one = {((), ()): F(1)}
    assert rank_xi(wedge(exp_class(th, G), add(one, wgen)), "ch = e^theta (1 + w_c)  [= twist of 1 + w_c]") == 80
    th2 = theta(3, 1)
    # 112 = 120 - 8 is the maximum: the 8-dim tangent space of the Weil-type family keeps ch Hodge,
    # so it always lies in ker Xi (Griffiths transversality).  When rank = 112, ker Xi IS that space,
    # and it lies inside H^1(T): no bivector / H^2(O) ("gerby") component.
    for ch, tag in ((add(exp_class(th, G), exp_class(th2, G), wgen), "ch = e^th1 + e^th2 + w_c"),
                    (add(exp_class(th, G), wedge(th, wgen)), "ch = e^th + theta . w_c"),
                    (add(exp_class(th, G), wgen, wedge(wgen, wgen)), "ch = e^th + w_c + w_c^2")):
        rows, _ = xi_rows(ch)
        assert rank_xi(ch, tag) == 112
        assert rank_modp(rows[28:92], P1) == 56, "ker Xi should lie in H^1(T) and be 8-dimensional"
    print("ALL ASSERTIONS PASS")
