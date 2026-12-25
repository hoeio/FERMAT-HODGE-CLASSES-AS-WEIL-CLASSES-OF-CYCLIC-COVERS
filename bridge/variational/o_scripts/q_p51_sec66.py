#!/usr/bin/env python3
"""Paper 51 section 6.6, evaluation side of the weak equality (1) for F_g, computed directly (it was taken from paper 50
before).  Mod P = 2^61-1, curve (4,1), own Thom-Whitney model.

HH^*(X) of an abelian variety is the exterior algebra on HH^1 = H^1(O) + H^0(T), and evaluation HH^* -> Ext^*(F,F) is
an algebra map.  So ev on HH^2 (dimension 28) is given by the products of the eight classes
  e_j = F_j id (flat twists) and A_j = translation tangents, j = 1..4.
Products have flip character {i,j} (or 0 for A_j e_j).  We compute their rank in Ext^2 = H^2(D_P), character by
character.  Predictions: total rank 12 = rank of HH^2 acting on ch(F); A_j e_j = 0 (the invariant part of HH^2);
A_i e_j - A_j e_i = 0 up to sign (polarized directions); A_i A_j = lambda e_i e_j with |lambda| = 15.
For g = dense only the pair {1,2} is computed: g o f is S_4-invariant, so S_4 carries it to the other five pairs.
usage: q_p51_sec66.py id|diag|dense"""
import itertools
import sys

g = sys.argv[1] if len(sys.argv) > 1 else 'id'
sys.argv = ['x', 'none', g]                 # q_p51_sec63 builds Q(g) at import and reads its arguments from here
import q_p51_sec63 as G                     # noqa: E402
from q_p51_ext1_all_basis import basis_chi  # noqa: E402

S, Bd, M, Q, P, say = G.S, G.Bd, G.M, G.Q, G.P, G.say


def neg(C, c=-1):
    return {k: S.pscale(A, c) for k, A in C.items()}


def plus(*Cs):
    out = {}
    for C in Cs:
        S.cadd_into(out, C)
    return out


e = [{(i, i): dict(S.FF[j]) for i in range(32)} for j in range(4)]
A = []
for j in range(4):
    good = [X for c in (1, -1, S.INV2, P - S.INV2)
            for X in [plus(S.ccov(Q, j), {(i, i): S.pscale(S.FF[j], c * S.WEIGHT[i]) for i in range(32)})]
            if not G.D0(X, 1)]
    assert len(good) == 1
    A.append(good[0])
assert all(not G.D0(X, 1) for X in e)
gens = [('e', j, e[j]) for j in range(4)] + [('A', j, A[j]) for j in range(4)]

prod = {}
for (n1, i, X), (n2, j, Y) in itertools.product(gens, gens):
    Z = S.cprod(X, Y)
    assert not G.D0(Z, 2), "product not closed"
    prod[n1, i, n2, j] = S.projection_series(Z, 2, Q)
say("8 classes and their 64 products are D_0-closed")




total = 0
PAIRS = [(0, 1)] if g == 'dense' else list(itertools.combinations(range(4), 2))
for i, j in PAIRS:
    y = 1 << i | 1 << j
    bd = [Bd.flat(Bd.DP(x, 1)) for x in basis_chi(1, y)]
    r = Bd.rank(bd)
    rk = lambda *Z: Bd.rank(bd + [Bd.flat(z) for z in Z]) - r
    ee, ae, ea, aa = prod['e', i, 'e', j], prod['A', i, 'e', j], prod['e', i, 'A', j], prod['A', i, 'A', j]
    n = rk(ee, ae, ea, aa)
    total += n * (6 // len(PAIRS))
    lam = [c for c in range(-40, 41) if rk(plus(aa, neg(ee, -c))) == 0]
    pol = [s for s in (1, -1) if rk(plus(ae, neg(ea, s))) == 0]
    # graded commutativity in Ext: XY + YX = 0 for degree-1 classes coming from HH^1
    com = all(rk(plus(prod[a, i, b, j], prod[b, j, a, i])) == 0 for a in 'eA' for b in 'eA')
    say(f"character {{{i+1},{j+1}}}: rank of the 4 products {n}; A_iA_j = lambda e_ie_j for lambda in {lam}; "
        f"A_i e_j + s e_i A_j = 0 for s in {pol}; anticommute: {com}")
    assert n == 2 and rk(ee) == 1 and len(lam) == 1 and abs(lam[0]) == 15 and len(pol) == 1 and com
bd = [Bd.flat(Bd.DP(x, 1)) for x in basis_chi(1, 0)]
r = Bd.rank(bd)
inv = Bd.rank(bd + [Bd.flat(prod['A', j, 'e', j]) for j in range(4)]) - r
nonzero = [bool(prod['A', j, 'e', j]) for j in range(4)]
say(f"invariant part: rank of A_j e_j, j = 1..4, in Ext^2 is {inv} (boundary rank {r}; transferred cochains non-zero: {nonzero})")
assert inv == 0
total += inv
say(('pair {1,2} counted six times by S_4-symmetry: ' if g == 'dense' else '') +
    f"rank of ev on HH^2(X) = {total} of 28, kernel {28 - total}")
assert total == 12
say("ALL ASSERTIONS PASS")
