#!/usr/bin/env python3
"""cd_check.py -- brute-force check of C-domination of A'^j by A'^N.

Written by an AI sub-agent; not checked by a human mathematician.  Python 3.8 + NumPy.

Model.  r places alpha; at each place a pair of embeddings {sigma, sigma-bar} with
V_sigma = C^d (standard rep of GL_d), V_sigma-bar = dual.  H^*(A'^k, C) is
    tensor_alpha  wedge^*( V_sigma (x) C^k  (+)  V_sigma^* (x) C^k ),   graded by degree n.
Nothing below uses Cauchy's formula or any closed form for the answer: we expand the torus
character as an array, and extract irreducible multiplicities with the Weyl alternation
    mult(lambda, n) = sum_w sgn(w) * coeff( lambda + rho - w.rho , n ).
Hodge types come from the cocharacter chi = (1^p, (-1)^q) at each place (z on the (1,0) part
of V_sigma, 1/z on its (0,1) part): a weight vector of weight e in degree n has
p - q = <e, chi>.  The level of an irreducible module is its largest <e, chi>, computed by
brute force over the Weyl orbit of the highest weight.  "Fully twisted in H^n" means level = n.

mode 'SU': group is prod SL_d (highest weights taken modulo (1,...,1)).
mode 'U' : group is prod GL_d (what the Hodge group's complexification is if it is NOT
           inside SU; forced when p != q because then det chi(z) = z^(p-q) != 1).
"""
import itertools, sys
from math import factorial
import numpy as np

def comb(n, k):
    return factorial(n) // (factorial(k) * factorial(n - k)) if 0 <= k <= n else 0

def sign(perm):
    s, perm = 1, list(perm)
    for i in range(len(perm)):
        while perm[i] != i:
            j = perm[i]; perm[i], perm[j] = perm[j], perm[i]; s = -s
    return s

def character(r, d, k):
    """Array A[e + k (r*d axes), n]: dimension of the weight-e part of H^n(A'^k, C)."""
    A = np.zeros((2 * k + 1,) * (r * d) + (2 * r * d * k + 1,), dtype=np.int64)
    A[(k,) * (r * d) + (0,)] = 1
    for ax in range(r * d):
        for s in (1, -1):               # V_sigma (x) C^k, then V_sigma^* (x) C^k
            for _ in range(k):          # multiply by (1 + t x_ax^s); no wrap-around occurs
                A = A + np.roll(np.roll(A, s, axis=ax), 1, axis=-1)
    return A

def decompose(A, r, d, k):
    """{(lambda_1,...,lambda_r): vector of multiplicities by degree} for prod GL_d."""
    rho = tuple(range(d - 1, -1, -1))
    shifts = [(sign(w), tuple(rho[i] - rho[w[i]] for i in range(d)))
              for w in itertools.permutations(range(d))]
    dom = [e for e in itertools.product(range(k, -k - 1, -1), repeat=d)
           if all(e[i] >= e[i + 1] for i in range(d - 1))]
    out = {}
    for lam in itertools.product(dom, repeat=r):
        m = np.zeros(A.shape[-1], dtype=np.int64)
        for ws in itertools.product(shifts, repeat=r):
            sg, idx, ok = 1, [], True
            for a in range(r):
                sg *= ws[a][0]
                for i in range(d):
                    v = lam[a][i] + ws[a][1][i] + k
                    if not 0 <= v <= 2 * k:
                        ok = False
                    idx.append(v)
            if ok:
                m += sg * A[tuple(idx)]
        assert (m >= 0).all()
        if m.any():
            out[lam] = m
    return out

def weyl_dim(lam):
    n = len(lam); num = den = 1
    for i in range(n):
        for j in range(i + 1, n):
            num *= lam[i] - lam[j] + j - i; den *= j - i
    return num // den

def level1(lam, chi):
    return max(sum(a * b for a, b in zip(w, chi)) for w in set(itertools.permutations(lam)))

def analyse(r, d, k, p, mode, cache={}):
    """{key: set of degrees n in which the irreducible module 'key' occurs in H^n(A'^k)},
    with consistency checks. key = tuple over places of highest weights (normalised if SU)."""
    if (r, d, k, p, mode) in cache:
        return cache[(r, d, k, p, mode)]
    q = d - p
    chi = (1,) * p + (-1,) * q
    A = character(r, d, k)
    dec = decompose(A, r, d, k)
    tot = np.zeros(A.shape[-1], dtype=object); top = np.zeros(A.shape[-1], dtype=object)
    occ = {}
    for lam, m in dec.items():
        dim = 1; tdim = 1; lev = 0
        for l in lam:
            dim *= weyl_dim(l); tdim *= weyl_dim(l[:p]) * weyl_dim(l[p:]); lev += level1(l, chi)
        key = tuple(tuple(x - l[-1] for x in l) for l in lam) if mode == 'SU' else lam
        for n in np.nonzero(m)[0]:
            n = int(n)
            assert n >= lev and (n - lev) % 2 == 0     # effective, right parity
            tot[n] += int(m[n]) * dim
            if n == lev:
                top[n] += int(m[n]) * tdim
            occ.setdefault(key, set()).add(n)
    N2 = 2 * r * d * k
    assert all(tot[n] == comb(N2, n) for n in range(N2 + 1)), "decomposition incomplete"
    # sum over fully twisted constituents of dim(top piece) must equal h^{n,0} = C(g,n), g = r*d*k
    assert all(top[n] == comb(r * d * k, n) for n in range(N2 + 1)), "(n,0) count mismatch"
    # h^{n,0} directly from the weights of chi
    E = np.indices(A.shape[:-1]) - k
    a = sum(E[ax] * chi[ax % d] for ax in range(r * d))
    for n in range(0, N2 + 1):
        assert int(A[..., n][a == n].sum()) == comb(r * d * k, n)
    cache[(r, d, k, p, mode)] = occ
    return occ

def level(key, d, p):
    chi = (1,) * p + (-1,) * (d - p)
    return sum(level1(l, chi) for l in key)

def failures(r, d, p, mode, j, N):
    """Irreducibles of H^*(A'^j) with no fully twisted copy in H^*(A'^N)."""
    src, tgt = analyse(r, d, j, p, mode), analyse(r, d, N, p, mode)
    return sorted(key for key in src if level(key, d, p) not in tgt.get(key, ()))

def predicted_minN_SU(l, m):
    """min over c in [l_{m+1}, l_m] of max(l_1 - c, c - l_d)   (balanced SU case)."""
    return min(max(l[0] - c, c - l[-1]) for c in range(l[m], l[m - 1] + 1))

def main():
    big = '--big' in sys.argv
    print("== 1. balanced signature, Hodge group SU: minimal N with A'^N dominating A'^j ==")
    cases = [(1, 2, 1), (1, 2, 2), (1, 2, 3), (2, 2, 1), (2, 2, 2), (3, 2, 1),
             (1, 4, 1), (1, 4, 2), (1, 4, 3), (1, 6, 1)]
    if big:
        cases += [(2, 4, 1)]
    for r, d, j in cases:
        m = d // 2
        res = []
        Nmax = 2 * j + 1 if (r * d <= 6 and not (r, d, j) == (1, 6, 1)) else 2 * j
        if (r, d, j) == (1, 6, 1): Nmax = 3
        for N in range(1, Nmax + 1):
            f = failures(r, d, m, 'SU', j, N)
            res.append((N, len(f)))
            # per-irreducible prediction: fully twisted copy in A'^N  iff  N >= max_alpha minN(lambda_alpha)
            src = analyse(r, d, j, m, 'SU')
            pred = sorted(key for key in src if max(predicted_minN_SU(l, m) for l in key) > N)
            assert pred == f, (r, d, j, N)
        nirr = len(analyse(r, d, j, m, 'SU'))
        minN = min(N for N, c in res if c == 0)
        assert all(c == 0 for N, c in res if N >= minN)
        print("r=%d d=%d j=%d: %4d irreducibles in H^*(A'^j); (N, #undominated) = %s; minimal N = %d"
              % (r, d, j, nirr, res, minN))
        assert minN == (2 * j if d >= 4 else j)
        if (r, d, j) == (1, 4, 1):
            print("   undominated by A' itself:", failures(1, 4, 2, 'SU', 1, 1))
    print("   per-irreducible formula  N_min(lambda) = min_{c in [l_{m+1}, l_m]} max(l_1-c, c-l_d)  confirmed in all cases")

    print("== 2. multi-place: irreducibles of prod_alpha GL_d are exactly the tuples, degrees add ==")
    for r, d, k in [(2, 2, 1), (2, 2, 2), (3, 2, 1)] + ([(2, 4, 1), (2, 4, 2)] if big else []):
        one = decompose(character(1, d, k), 1, d, k)
        full = decompose(character(r, d, k), r, d, k)      # brute force, no factorisation used
        conv = {}
        for combo in itertools.product(one.items(), repeat=r):
            v = np.array([1], dtype=np.int64)
            for _, mvec in combo:
                v = np.convolve(v, mvec)
            conv[tuple(l[0] for l, _ in combo)] = v
        assert set(conv) == set(full) and all((conv[key] == full[key]).all() for key in full)
        print("r=%d d=%d k=%d: brute-force decomposition of H^*(A'^k) = graded tensor product over places (%d irreducibles)"
              % (r, d, k, len(full)))

    print("== 3. negative controls ==")
    chi = (1, 1, 1, -1)
    print("signature (3,1): det chi(z) = z^%d, so the Hodge cocharacter is NOT in SL_4: Hodge group is not SU." % sum(chi))
    print("   level of (1,0,0,0) = %d but of (2,1,1,1) = %d: 'level' is not a function of the SL_4-class."
          % (level1((1, 0, 0, 0), chi), level1((2, 1, 1, 1), chi)))
    for (p, label) in [(3, "signature (3,1), group U"), (2, "signature (2,2), group U (not SU)")]:
        for N in (1, 2, 3):
            f = failures(1, 4, p, 'U', 1, N)
            src = analyse(1, 4, 1, p, 'U')
            pred = sorted(key for key in src
                          if not (key[0][p - 1] >= 0 >= key[0][p] and N >= max(key[0][0], -key[0][-1])))
            assert pred == f
            print("%s: j=1, N=%d: %d of %d irreducibles undominated%s"
                  % (label, N, len(f), len(src), (", e.g. %s" % [k[0] for k in f[:4]]) if N == 3 else ""))
        assert f, "negative control did not fail"
        assert ((1, 1, 1, 1),) in f       # det = wedge^d V_sigma
        # For r = 1 the complex conjugate of the module lambda is its dual -reverse(lambda).
        # A rational Hodge structure is undominated only if lambda AND its conjugate fail.
        fq = [k[0] for k in f if (tuple(-x for x in reversed(k[0])),) in f]
        print("   of these, failing together with their complex conjugate (genuine failure over Q): %s" % fq)
        assert (1, 1, 1, 1) in fq
    print("ALL CHECKS PASSED")

if __name__ == '__main__':
    main()
