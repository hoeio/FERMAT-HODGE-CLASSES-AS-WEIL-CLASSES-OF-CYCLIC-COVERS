#!/usr/bin/env python3
"""Q1 of Hodge5 (q_xi_eightfold.md): over the flat ring of a split quartic-CM Weil eightfold, the maximum of
rank Xi is 112 = 120 - 8, and the forced kernel is ONE fixed 8-dim subspace of H^1(T) (the Weil-family
tangent), the same for every flat ch.  Upper bound: Griffiths transversality (flat classes stay Hodge
along the 8-dim family, so v _| ch = 0 for v tangent).  Lower bound: mod-p rank <= rank over Q, so a
mod-p rank of 112 proves rank_Q >= 112.  Here: random flat ch with a Weil ch_2, and the kernels compared.
"""
import random
from fractions import Fraction as F
from q_weak_rank import wedge, exp_class
from q_weil8_rank import W, theta, add, xi_rows, rank_modp, P1, P2, G

def kernel_modp(rows, p, n=120):
    """basis of {c in F_p^n : sum_i c_i rows_i = 0} (left kernel), by elimination on [rows | I]."""
    aug = []
    for i, r in enumerate(rows):
        den = 1
        for v in r.values():
            den = den * v.denominator // __import__('math').gcd(den, v.denominator)
        row = {('a', k): int(v * den) % p for k, v in r.items()}
        row = {k: v for k, v in row.items() if v}
        row[('z', i)] = 1
        aug.append(row)
    piv = {}
    kern = []
    for row in aug:
        while True:
            ak = [k for k in row if k[0] == 'a']
            if not ak:
                kern.append({k[1]: v for k, v in row.items()}); break
            k0 = min(ak)
            if k0 in piv:
                pr = piv[k0]; f = row[k0]
                for k, v in pr.items():
                    row[k] = (row.get(k, 0) - f * v) % p
                    if not row[k]: del row[k]
            else:
                inv = pow(row[k0], p - 2, p); piv[k0] = {k: v * inv % p for k, v in row.items()}; break
    return kern

def span_rank_modp(vecs, p):
    rows = [{k: F(v) for k, v in vec.items()} for vec in vecs]
    return rank_modp(rows, p)

ta, tb = theta(1, 0), theta(0, 1)
one = {((), ()): F(1)}
def wc(c):  # c = coefficients on the four embedding lines (generic point of W_K (x) C)
    return add(W['s1'], W['s1b'], W['s2'], W['s2b'], coeffs=c)

def main():
    random.seed(11)
    def rnd(): return F(random.randint(-6, 6) or 1)
    def random_flat():
        """random element of the flat ring with a nonzero Weil part in ch_2: products of theta_a, theta_b, w's."""
        w1 = wc([rnd() for _ in range(4)]); w2 = wc([rnd() for _ in range(4)])
        gens = [one, ta, tb, w1]
        terms = [one, ta, tb, wedge(ta, ta), wedge(ta, tb), wedge(tb, tb), w1,
                 wedge(ta, w1), wedge(tb, w1), wedge(w1, w2), wedge(wedge(ta, ta), w1), wedge(wedge(ta, tb), w2),
                 wedge(wedge(ta, ta), wedge(tb, tb)), wedge(w1, wedge(w2, ta)), wedge(wedge(w1, w1), wedge(ta, tb))]
        return add(*terms, coeffs=[rnd() for _ in terms])

    kers = []
    print("random flat characters (Weil part in ch_2 nonzero):")
    for t in range(5):
        ch = random_flat()
        rows, _ = xi_rows(ch)
        r1, r2 = rank_modp(rows, P1), rank_modp(rows, P2)
        assert r1 == r2 == 112, (r1, r2)
        k = kernel_modp(rows, P1); assert len(k) == 8
        assert all(set(v) <= set(range(28, 92)) for v in k), "kernel must lie in the H^1(T) block (rows 28..91)"
        kers.append(k)
        print(f"  #{t}: rank Xi = {r1} (mod two primes), ker = 8, inside H^1(T): True")
    # the kernels coincide: span of all of them still has dimension 8
    tot = span_rank_modp([v for k in kers for v in k], P1)
    print(f"  dim of the span of all five kernels = {tot}  (8 means one common forced kernel)")
    assert tot == 8
    # and the three hand-picked 112-characters of q_weil8_rank.py have the same kernel
    th, th2 = theta(1, 2), theta(3, 1); wg = wc([1, 1, 3, 3])
    for ch in (add(exp_class(th, G), exp_class(th2, G), wg), add(exp_class(th, G), wg, wedge(wg, wg))):
        k = kernel_modp(xi_rows(ch)[0], P1)
        assert span_rank_modp(kers[0] + k, P1) == 8
    print("  the hand-picked 112-characters have the same kernel: True")
    # what is it?  test the candidate: H^1(T) elements preserving each V_sigma and the polarization
    #   rows 28..91 are T1[a|b] = d/dz_a (x) dzbar_b, index 28 + 8a + b
    fam = []
    blocks = [(0, 1), (2, 3), (4, 5), (6, 7)]          # V_{s1}, V_{s1bar}, V_{s2}, V_{s2bar} (holomorphic coords)
    partner = {0: 1, 1: 0, 2: 3, 3: 2}                 # sigma <-> sigmabar
    for bi, (a0, a1) in enumerate(blocks):
        pj = blocks[partner[bi]]
        for a in (a0, a1):
            for b in pj:
                fam.append({28 + 8 * a + b: 1})
    print(f"  candidate 'maps V_sigma^(1,0)* -> V_sigmabar^(0,1)' : {len(fam)} tensors; "
          f"span with the forced kernel = {span_rank_modp(kers[0] + fam, P1)}")


if __name__ == '__main__':
    main()
    print('ALL ASSERTIONS PASS')
