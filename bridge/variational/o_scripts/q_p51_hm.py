#!/usr/bin/env python3
"""Own construction of the Horrocks-Mumford linear complex 2O(-3) -> 10O(-2) -> 15O(-1) -> 5O on P^4
(HM 1973 monad 5O(-1) -p-> 2 Lambda^2 V (x) O(-1) -q-> 5O(0) after twisting, with the exterior Euler/Koszul
resolution of the middle term; quotient by im p).  p(e_i) = (e_{i+2}^e_{i+3}, e_{i+1}^e_{i+4}),
q_i(alpha, beta) = <v ^ e_{i+1}^e_{i+4} ^ alpha> - <v ^ e_{i+2}^e_{i+3} ^ beta>.
Checks: q p = 0, d^2 = 0, pointwise ranks (2,8,5) (so the middle cohomology is a rank-2 bundle),
c_1 and the HM Chern classes c1 = 5, c2 = 10 of H from the complex."""
import itertools
import sympy as sp

v = sp.symbols('v0:5')
pairs = list(itertools.combinations(range(5), 2))
pos = {pr: i for i, pr in enumerate(pairs)}


def sgn(seq):
    if len(set(seq)) < len(seq):
        return 0
    return (-1) ** sum(seq[i] > seq[j] for i in range(len(seq)) for j in range(i + 1, len(seq)))


def build(basis='kernel'):
    plus = [((i + 2) % 5, (i + 3) % 5) for i in range(5)]
    minus = [((i + 1) % 5, (i + 4) % 5) for i in range(5)]
    p = sp.zeros(20, 5)
    for i in range(5):
        for blk, pr in enumerate((plus[i], minus[i])):
            p[10 * blk + pos[tuple(sorted(pr))], i] = sgn(list(pr))
    q = sp.zeros(5, 20)
    for i in range(5):
        for k, pr in enumerate(pairs):
            q[i, k] = sum(sgn([a, *minus[i], *pr]) * v[a] for a in range(5))
            q[i, 10 + k] = -sum(sgn([a, *plus[i], *pr]) * v[a] for a in range(5))
    assert (q * p).applyfunc(sp.expand) == sp.zeros(5, 5), "HM monad: q p != 0"
    if basis == 'kernel':                                  # own choice: left kernel of p
        R = sp.Matrix.hstack(*p.T.nullspace()).T          # 15 x 20, R p = 0
        U = R.T * (R * R.T).inv()                         # R U = 1
    else:                                                 # pivot choice (to compare entry-wise with paper 51)
        piv = [next(j for j in range(10) if p[j, i]) for i in range(5)]
        keep = [j for j in range(20) if j not in piv]
        U = sp.eye(20)[:, keep]
        R = sp.eye(20)[keep, :] - p[keep, :] * p[piv, :].inv() * sp.eye(20)[piv, :]
    assert R.shape == (15, 20) and R * p == sp.zeros(15, 5) and R * U == sp.eye(15)
    vw = sp.zeros(10, 5)                                  # e_j -> v ^ e_j
    for j in range(5):
        for a in range(5):
            if a != j:
                vw[pos[tuple(sorted((a, j)))], j] += sgn([a, j]) * v[a]
    k2 = sp.zeros(10, 2); k2[:5, 0] = sp.Matrix(v); k2[5:, 1] = sp.Matrix(v)
    D = [k2, (R * sp.diag(vw, vw)).applyfunc(sp.expand), (q * U).applyfunc(sp.expand)]
    assert (q - q * U * R).applyfunc(sp.expand) == sp.zeros(5, 20)
    return D


if __name__ == '__main__':
    D = build()
    for a, b in zip(D, D[1:]):
        assert (b * a).applyfunc(sp.expand) == sp.zeros(b.rows, a.cols)
    pts = [sp.Matrix([1, 2, 3, 5, 7]), sp.Matrix([2, -1, 4, 1, 3])] + list(sp.eye(5).columnspace())
    for pt in pts:
        assert [M.subs(dict(zip(v, pt))).rank() for M in D] == [2, 8, 5]
    # Chern character of the middle cohomology of 2O(-3) -> 10O(-2) -> 15O(-1) -> 5O: H(-3) up to sign/twist
    h = sp.symbols('h')
    chi = lambda r, t: r * sp.exp(t * h)
    ch = sp.series(chi(2, -3) - chi(10, -2) + chi(15, -1) - chi(5, 0), h, 0, 5).removeO()   # = ch H(-3)
    chH = sp.expand(sp.series(ch * sp.exp(3 * h), h, 0, 5).removeO())
    c1 = chH.coeff(h, 1); c2 = (c1**2 - 2 * chH.coeff(h, 2)) / 2
    print("rank, c1, c2 of H:", chH.coeff(h, 0), c1, sp.nsimplify(c2))
    assert (chH.coeff(h, 0), c1, c2) == (2, 5, 10)
    print("HM complex: q p = 0, d^2 = 0, pointwise ranks (2,8,5) at", len(pts), "points; (rk,c1,c2) = (2,5,10)")
    print("ALL ASSERTIONS PASS")
