#!/usr/bin/env python3
"""rank of the composite  sigma_E o ev_E  on an abelian variety, from ch(E) alone.

Markman's weak criterion (Question 11.4) asks that sigma_E be injective on im(ev_E), where
    ev_E   : HH^2(Y) -> Ext^2(E,E)            (Hochschild action)
    sigma_E: Ext^2(E,E) -> (+)_q H^{q+2}(Omega^q_Y)    (Buchweitz-Flenner).
The trace identity gives  sigma_E(ev_E(z)) = z _| ch(E)  (contraction).  Write Xi for that composite.
Since ker(ev_E) is always inside ker(Xi), the criterion is exactly  rank(Xi) = rank(ev_E), and

    *** Xi injective  ==>  ev_E injective  ==>  the weak criterion holds. ***

That implication needs nothing but ch(E).  This script computes rank(Xi).

Model.  Y abelian of dimension g.  H^{p,q} = wedge^p Omega (x) wedge^q Omega-bar, Omega = <dz_1..dz_g>.
HKR:  HH^2(Y) = H^0(wedge^2 T) (+) H^1(T) (+) H^2(O) = wedge^2 Theta (+) Theta(x)Omega-bar (+) wedge^2 Omega-bar,
of dimensions C(g,2) + g^2 + C(g,2).  Contraction of z into a class of type (k,k):
    wedge^2 Theta        : drop two dz   -> H^{k-2,k}
    Theta (x) Omega-bar  : drop one dz, add one dz-bar -> H^{k-1,k+1}
    wedge^2 Omega-bar    : add two dz-bar -> H^{k,k+2}
all of which lie in the target (+)_q H^{q,q+2}.

Forms are dicts {(I, J): coeff} with I, J sorted tuples, meaning coeff . dz_I ^ dzbar_J, all dz's
written before all dzbar's.
"""
import sys
from fractions import Fraction as F
from itertools import combinations
import sympy as sp


def _merge(a, b):
    """wedge of two sorted index tuples; returns (sign, merged) or (0, None)."""
    if set(a) & set(b):
        return 0, None
    out = list(a) + list(b)
    sign = 1
    for i in range(len(out)):          # insertion sort, counting transpositions
        for j in range(len(out) - 1, i, -1):
            if out[j] < out[j - 1]:
                out[j], out[j - 1] = out[j - 1], out[j]
                sign = -sign
    return sign, tuple(out)


def wedge(f, g):
    """(I,J) x (K,L) -> sign (-1)^{|J||K|} for moving dz_K past dzbar_J."""
    out = {}
    for (I, J), c in f.items():
        for (K, L), d in g.items():
            s1, I2 = _merge(I, K)
            if not s1:
                continue
            s2, J2 = _merge(J, L)
            if not s2:
                continue
            s = s1 * s2 * (-1) ** (len(J) * len(K))
            out[(I2, J2)] = out.get((I2, J2), F(0)) + s * c * d
    return {k: v for k, v in out.items() if v}


def oneone(M, g):
    """the (1,1) class sum M[i][j] dz_i ^ dzbar_j."""
    return {((i,), (j,)): F(M[i][j]) for i in range(g) for j in range(g) if M[i][j]}


def exp_class(theta, g):
    """exp(theta) = sum theta^k / k!, theta of type (1,1)."""
    out = {((), ()): F(1)}
    cur = {((), ()): F(1)}
    for k in range(1, g + 1):
        cur = wedge(cur, theta)
        if not cur:
            break
        cur = {key: v / k for key, v in cur.items()}
        for key, v in cur.items():
            out[key] = out.get(key, F(0)) + v
    return {k: v for k, v in out.items() if v}


def contract_dz(f, a):
    """interior product with d/dz_a: delete a from I with the Koszul sign."""
    out = {}
    for (I, J), c in f.items():
        if a not in I:
            continue
        p = I.index(a)
        out[(I[:p] + I[p + 1:], J)] = out.get((I[:p] + I[p + 1:], J), F(0)) + (-1) ** p * c
    return {k: v for k, v in out.items() if v}


def wedge_dzbar(f, b):
    """wedge with dzbar_b on the right."""
    return wedge(f, {((), (b,)): F(1)})


def hh2_images(ch, g):
    """images Xi(z) = z _| ch for a basis of HH^2(Y); returns (list of forms, list of labels)."""
    ims, lab = [], []
    for a, b in combinations(range(g), 2):              # wedge^2 Theta
        ims.append(contract_dz(contract_dz(ch, b), a))  # d/dz_a ^ d/dz_b
        lab.append(f"T2[{a},{b}]")
    for a in range(g):                                  # Theta (x) Omega-bar
        for b in range(g):
            ims.append(wedge_dzbar(contract_dz(ch, a), b))
            lab.append(f"T1[{a}|{b}]")
    for a, b in combinations(range(g), 2):              # wedge^2 Omega-bar
        ims.append(wedge(ch, {((), (a, b)): F(1)}))
        lab.append(f"O2[{a},{b}]")
    return ims, lab


def keep_target(f):
    """keep only components of type (q, q+2) -- the Buchweitz-Flenner target. Asserts nothing else."""
    out, other = {}, {}
    for (I, J), c in f.items():
        (out if len(J) == len(I) + 2 else other)[(I, J)] = c
    return out, other


def rank_of(ch, g, verbose=False):
    ims, lab = hh2_images(ch, g)
    rows = []
    for f in ims:
        tgt, other = keep_target(f)
        assert not other, ("image left the (q,q+2) target", lab[ims.index(f)], sorted(other)[:3])
        rows.append(tgt)
    keys = sorted(set().union(*[set(r) for r in rows])) if any(rows) else []
    if not keys:
        return 0, len(ims)
    den = 1
    for r in rows:
        for v in r.values():
            den = den * v.denominator // sp.igcd(den, v.denominator)
    M = sp.Matrix([[int(r.get(k, F(0)) * den) for k in keys] for r in rows])
    rk = M.rank()
    if verbose:
        print(f"      HH^2 dim = {len(ims)}, target coords touched = {len(keys)}, rank = {rk}")
    return rk, len(ims)


def ch_from_coeffs(coeffs, theta, g):
    """sum_k coeffs[k] . theta^k / k!  -- the usual way a secant character is printed."""
    out, cur = {}, {((), ()): F(1)}
    for k in range(min(len(coeffs), g + 1)):
        if k:
            cur = {key: v / k for key, v in wedge(cur, theta).items()}
        if coeffs[k]:
            for key, v in cur.items():
                out[key] = out.get(key, F(0)) + F(coeffs[k]) * v
    return {k: v for k, v in out.items() if v}


def matrix_of(ch, g):
    """the HH^2 x (+)_q H^{q,q+2} matrix of Xi = (_| ch), over Z, plus the coordinate keys."""
    ims, lab = hh2_images(ch, g)
    rows = []
    for f, l in zip(ims, lab):
        tgt, other = keep_target(f)
        assert not other, ("image left the (q,q+2) target", l, sorted(other)[:3])
        rows.append(tgt)
    keys = sorted(set().union(*[set(r) for r in rows])) if any(rows) else []
    den = 1
    for r in rows:
        for v in r.values():
            den = den * v.denominator // sp.igcd(den, v.denominator)
    M = sp.Matrix([[int(r.get(k, F(0)) * den) for k in keys] for r in rows]) if keys \
        else sp.zeros(len(rows), 1)
    return M, lab


def block_ranks(ch, g, tag=""):
    """rank of Xi restricted to each HKR block, and of the whole; a diagnostic."""
    M, lab = matrix_of(ch, g)
    nb = [g * (g - 1) // 2, g * g, g * (g - 1) // 2]
    cuts = [0, nb[0], nb[0] + nb[1], sum(nb)]
    rs = [M[cuts[i]:cuts[i + 1], :].rank() for i in range(3)]
    tot = M.rank()
    print(f"   {tag}rank Xi = {tot} of dim HH^2 = {sum(nb)};  blocks "
          f"[wedge^2 T: {rs[0]}/{nb[0]}, T(x)Obar: {rs[1]}/{nb[1]}, wedge^2 Obar: {rs[2]}/{nb[2]}]")
    return tot, rs


def kernel(ch, g):
    """ker(Xi) as a list of rational row vectors in HH^2 coordinates."""
    M, _ = matrix_of(ch, g)
    return [list(v.T) for v in M.T.nullspace()]


def span_rank(vecs):
    return sp.Matrix(vecs).rank() if vecs else 0


def split_vs_sum(chs, g, signs=None, tag=""):
    """For E = (+)_i E_i with ch(E_i) = chs[i]:  ev_E has kernel  intersect_i ker(ev_{E_i}),
    and for E_i a LINE BUNDLE ker(ev_{E_i}) = ker(Xi_{E_i}) (rank Xi = dim Ext^2 = C(g,2), saturated).
    The weak criterion for the split object is then  ker(Xi_sum) = intersect_i ker(Xi_i),
    i.e. rank(Xi_sum) = dim HH^2 - dim(intersection) = rank(ev_E).  Returns both ranks."""
    signs = signs or [1] * len(chs)
    tot = {}
    for s, c in zip(signs, chs):
        for k, v in c.items():
            tot[k] = tot.get(k, F(0)) + s * v
    tot = {k: v for k, v in tot.items() if v}
    Ms = [matrix_of(c, g)[0] for c in chs]
    # intersection of kernels = kernel of the stacked map z -> (Xi_i(z))_i : block-diagonal in targets
    stacked = sp.Matrix.hstack(*Ms)
    rk_ev = stacked.rank()                       # = dim HH^2 - dim intersect ker = rank(ev_E)
    rk_xi = matrix_of(tot, g)[0].rank()
    print(f"   {tag}rank(ev_E) [split model] = {rk_ev},  rank(sigma_E o ev_E) = {rk_xi}  ->  "
          f"weak criterion {'HOLDS' if rk_ev == rk_xi else 'FAILS'} for the split object")
    return rk_ev, rk_xi


def hodge_ranks(g):
    """dim HH^2 and dim (+)_q H^{q,q+2}."""
    from math import comb
    return comb(g, 2) * 2 + g * g, sum(comb(g, q) * comb(g, q + 2) for q in range(g - 1))


def demo():
    print("=== controls ===")
    for g in (3, 4):
        d_hh, d_tgt = hodge_ranks(g)
        print(f"  g = {g}: dim HH^2 = {d_hh}, dim (+)_q H^{{q,q+2}} = {d_tgt}")

        # (1) ch = r (rank r, trivial everything else): only the wedge^2 Omega-bar block survives
        rk, n = rank_of({((), ()): F(5)}, g)
        print(f"   ch = 5          : rank Xi = {rk}   (expect C(g,2) = {g*(g-1)//2})")
        assert rk == g * (g - 1) // 2

        # (2) ch = exp(theta), theta nondegenerate: E is a line bundle, so Ext^2(E,E) = H^2(O_Y) and
        #     rank Xi <= dim H^2(O) = C(g,2).  A real test of the implementation, not a tautology.
        M = [[F(1) if i == j else F(0) for j in range(g)] for i in range(g)]
        rk, n = rank_of(exp_class(oneone(M, g), g), g)
        print(f"   ch = exp(Theta) : rank Xi = {rk}   (must be <= C(g,2) = {g*(g-1)//2}: line bundle)")
        assert rk <= g * (g - 1) // 2, "line-bundle bound violated: identity or code is wrong"

        # (3) a non-principal, still nondegenerate polarization
        M2 = [[F(i + 1) if i == j else F(0) for j in range(g)] for i in range(g)]
        rk2, _ = rank_of(exp_class(oneone(M2, g), g), g)
        print(f"   ch = exp(D)     : rank Xi = {rk2}  (D = diag(1..g))")
        assert rk2 <= g * (g - 1) // 2

        # (4) degenerate theta (rank 1): fewer directions should survive
        M3 = [[F(1) if (i == 0 and j == 0) else F(0) for j in range(g)] for i in range(g)]
        rk3, _ = rank_of(exp_class(oneone(M3, g), g), g)
        print(f"   ch = exp(deg)   : rank Xi = {rk3}  (theta of rank 1)")

        # (5) a signed sum: ch = exp(A) - exp(B), rank 0.  The shape of a secant character.
        A = oneone([[F(1) if i == j else F(0) for j in range(g)] for i in range(g)], g)
        B = oneone([[F(2) if i == j else F(0) for j in range(g)] for i in range(g)], g)
        s = dict(exp_class(A, g))
        for k, v in exp_class(B, g).items():
            s[k] = s.get(k, F(0)) - v
        s = {k: v for k, v in s.items() if v}
        rk5, _ = rank_of(s, g)
        print(f"   ch = e^A - e^B  : rank Xi = {rk5}  (rank 0 object)")

    print("=== block diagnostics and the split-object test, g = 4 ===")
    def diagcls(vals):
        return oneone([[F(vals[i]) if i == j else F(0) for j in range(4)] for i in range(4)], 4)
    L = [exp_class(diagcls(v), 4) for v in ([1, 1, 1, 1], [1, 2, 1, 1], [2, 1, 3, 1])]
    for i, c in enumerate(L):
        block_ranks(c, 4, tag=f"L{i+1}:  ")
    # one line bundle: rank Xi = dim Ext^2(L,L) = C(4,2) = 6, so ker(ev_L) = ker(Xi_L) exactly
    for i, c in enumerate(L):
        assert matrix_of(c, 4)[0].rank() == 6
    split_vs_sum(L, 4, tag="E = L1 (+) L2 (+) L3:          ")
    split_vs_sum(L, 4, signs=[1, 1, -1], tag="E with a minus sign (rank 1):  ")
    split_vs_sum(L[:2], 4, signs=[1, -1], tag="E = L1 - L2 (rank 0):         ")
    print("ALL ASSERTIONS PASS")


if __name__ == '__main__':
    demo()
