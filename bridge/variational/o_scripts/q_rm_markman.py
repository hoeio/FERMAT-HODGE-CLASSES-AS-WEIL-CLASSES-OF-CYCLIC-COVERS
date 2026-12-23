#!/usr/bin/env python3
"""rank Xi for Markman's quartic-CM object (2509.23079 Lemma 11.2.8) -- the biquadratic case K = F(sqrt -q),
F = Q(sqrt t), which is the case of our carriers (b) t = 33, q = 3 and (c) t = 21, q = 3.

X: abelian fourfold with RM by F.  Adapted coordinates dz_0, dz_1 (eigenspace of sigma1-hat), dz_2, dz_3
(sigma2-hat).  Theta = Theta_1 + Theta_2, Theta_i = sum over its two coordinates of dz dzbar, Theta_i^3 = 0.
    alpha_0 = Theta - (q/6) Theta^3                          (= ch E_0, [M2, Ex. 8.2.4], in P_{K0})
    beta'   = l1 Theta_1 + l2 Theta_2 - (q/2)(l2 Theta_1^2 Theta_2 + l1 Theta_1 Theta_2^2),   l1 l2 = 1
            (= g* Theta - (q/6)(g^-1)* Theta^3 with g* acting by l_i = sigma_i-hat(f)^2 on Theta_i, Nm f = 1)
E = Phi(E_0 [x] E') on X x Xhat.  Orlov's Phi transports HH^2, ev, HH_* and ch (Caldararu; td = 1), so
rank Xi_E = rank Xi(alpha_0 [x] beta') on X x X: coordinates 0..3 for the first factor, 4..7 the second.

Checks against rStation forum post 64 (unverified there): rank Xi(beta') = 20 on X ("ann(beta') is 8-dim").
"""
from fractions import Fraction as F
from q_weak_rank import wedge, exp_class
from q_weil8_rank import add, xi_rows, rank_modp, P1, P2
from q_weak_rank import matrix_of


def Th(i, off=0):
    """Theta_i on a fourfold whose coordinates start at off: i = 1 -> (off, off+1), i = 2 -> (off+2, off+3)."""
    a = off + 2 * (i - 1)
    return {((a,), (a,)): F(1), ((a + 1,), (a + 1,)): F(1)}


def alpha0(q, off=0):
    Tt = add(Th(1, off), Th(2, off))
    T3 = wedge(wedge(Tt, Tt), Tt)
    return add(Tt, T3, coeffs=[1, F(-q, 6)])


def betap(l1, l2, q, off=0):
    T1, T2 = Th(1, off), Th(2, off)
    t112 = wedge(wedge(T1, T1), T2); t122 = wedge(wedge(T1, T2), T2)
    return add(T1, T2, t112, t122, coeffs=[l1, l2, F(-q, 2) * l2, F(-q, 2) * l1])


def rank4(ch):
    M, _ = matrix_of(ch, 4)
    return M.rank(), M[:6, :].rank(), M[6:22, :].rank(), M[22:, :].rank(), M


def rank8(ch, tag):
    rows, _ = xi_rows(ch)
    r1, r2 = rank_modp(rows, P1), rank_modp(rows, P2)
    assert r1 == r2
    b = [rank_modp(rows[:28], P1), rank_modp(rows[28:92], P1), rank_modp(rows[92:], P1)]
    print(f"  {tag:52s} rank Xi = {r1:3d}/120  ker = {120-r1:3d}   blocks [w2T {b[0]}, T(x)Ob {b[1]}/64, w2Ob {b[2]}]")
    return r1


if __name__ == '__main__':
    print("=== on the RM fourfold X (dim HH^2 = 28) ===")
    for q in (2, 3):
        r, *bl, _ = rank4(alpha0(q))
        print(f"  alpha_0 = Theta - (q/6)Theta^3, q = {q}:      rank Xi = {r}  blocks {bl}   (Theta-line secant: expect 12)")
        assert r == 12
    for (l1, l2, q) in ((F(4), F(1, 4), 2), (F(9), F(1, 9), 3), (F(25), F(1, 25), 3), (F(4), F(1, 4), 3)):
        r, *bl, _ = rank4(betap(l1, l2, q))
        print(f"  beta', (l1, l2, q) = ({l1}, {l2}, {q}):        rank Xi = {r}  blocks {bl}   (post 64: 20)")
    # f^2 = 1 (l1 = l2 = 1) puts beta' back on P_{K0}, i.e. beta' = alpha_0 up to the Theta^3 normalization
    r, *bl, _ = rank4(betap(F(1), F(1), 3))
    print(f"  beta' at l1 = l2 = 1 (excluded by f^2 != 1):  rank Xi = {r}  blocks {bl}")

    print("=== Markman's eightfold object, via X x X (coordinates 0..3 | 4..7) ===")
    for (l1, l2, q) in ((F(4), F(1, 4), 3), (F(9), F(1, 9), 3), (F(4), F(1, 4), 2)):
        ch = wedge(alpha0(q, 0), betap(l1, l2, q, 4))
        rank8(ch, f"alpha_0 [x] beta', (l1,l2,q) = ({l1},{l2},{q})")
    print("ALL ASSERTIONS PASS")
