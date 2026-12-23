#!/usr/bin/env python3
"""Local Poisson obstructions for STRUCTURE sheaves of supports met in Markman's Example 11.2.7
(2509.23079): the sheaf E' is N translates of g*F' (on theta divisors D) glued to a line bundle on a curve C'.
Locally, in C^4 with coordinates (w, x, y, z):
    on C' away from D:   M = O_C    = R/(x, y, z)              (C' = {x=y=z=0}, tangent d/dw)
    at a gluing point:   M = O_{D u C} = R/((w) cap (x,y,z)) = R/(wx, wy, wz)      (D = {w = 0})
    on D:                M = O_D    = R/(w)                     (pd 1: never obstructed)
General graded solver: resolution F of M with homogeneous differentials D_1..D_L; under the Moyal product the
lift (D_i + eps E_i) exists iff  D_i E_{i+1} + E_i D_{i+1} = -C_i  for all consecutive i, with
C_i = (1/2) sum beta_ab (d_a D_i)(d_b D_{i+1}) and E_i homogeneous of degree deg(D_i) - 2 (zero if negative).
We report, for each basis bivector, obstructed or not, and compare with the prediction:
    obstructed  <=>  the component of beta in wedge^2 N_C (the (x,y,z)-legs) is non-zero.
"""
import sympy as sp
from itertools import combinations, product

w, x, y, z = V = sp.symbols('w x y z')


def koszul_from(gens):
    """resolution R <- R^k <- wedge^2 <- ... of R/(gens) when gens = h * (regular sequence), h a common factor:
    D_1 = gens, higher differentials = Koszul of the regular sequence."""
    return gens


def monomials(deg):
    if deg < 0:
        return []
    return [sp.Mul(*[v**e for v, e in zip(V, ex)]) for ex in product(range(deg + 1), repeat=4) if sum(ex) == deg]


def lifts(Ds, a, b):
    """Ds: list of sympy matrices D_1..D_L with homogeneous entries (each D_i of uniform degree)."""
    L = len(Ds)
    degs = []
    for D in Ds:
        ds = {sp.Poly(e, *V).total_degree() for e in D if e != 0}
        assert len(ds) == 1, "non-uniform degree"
        degs.append(ds.pop())
    unknowns, Es = [], []
    for i, D in enumerate(Ds):
        mons = monomials(degs[i] - 2)
        E = sp.zeros(D.rows, D.cols)
        for r in range(D.rows):
            for c in range(D.cols):
                for m in mons:
                    s = sp.Symbol(f'e{i}_{r}_{c}_{len(unknowns)}'); unknowns.append(s); E[r, c] += s * m
        Es.append(E)
    eqs = []
    for i in range(L - 1):
        assert sp.expand(Ds[i] * Ds[i + 1]) == sp.zeros(Ds[i].rows, Ds[i + 1].cols)
        C = sp.Rational(1, 2) * (sp.diff(Ds[i], V[a]) * sp.diff(Ds[i + 1], V[b])
                                 - sp.diff(Ds[i], V[b]) * sp.diff(Ds[i + 1], V[a]))
        R = sp.expand(Ds[i] * Es[i + 1] + Es[i] * Ds[i + 1] + C)
        for e in R:
            if e != 0:
                eqs += sp.Poly(e, *V).coeffs()
    if not eqs:
        return True
    if not unknowns:
        return all(e == 0 for e in eqs)
    sol = sp.linsolve(eqs, unknowns)
    return sol != sp.S.EmptySet


def koszul3(a, b, c, h=1):
    """resolution of R/(h a, h b, h c), (a,b,c) a regular sequence of linear forms."""
    D1 = sp.Matrix([[h * a, h * b, h * c]])
    D2 = sp.Matrix([[-b, -c, 0], [a, 0, -c], [0, a, b]])
    D3 = sp.Matrix([[c], [-b], [a]])
    return [D1, D2, D3]


if __name__ == '__main__':
    names = ['w', 'x', 'y', 'z']
    for label, Ds in (("O_C  = R/(x,y,z)           (curve C, tangent d/dw)", koszul3(x, y, z)),
                      ("O_{D u C} = R/(wx,wy,wz)   (gluing point)        ", koszul3(x, y, z, h=w)),
                      ("O_D  = R/(w)               (divisor, pd 1)       ", [sp.Matrix([[w]])])):
        res = []
        for a, b in combinations(range(4), 2):
            ob = not lifts(Ds, a, b)
            pred = (a != 0 and b != 0) and len(Ds) > 1        # both legs among x, y, z = normal to C
            res.append((f"d{names[a]}^d{names[b]}", ob, pred))
            assert ob == pred, (label, names[a], names[b], ob, pred)
        print(f"  {label}: obstructed = {[r[0] for r in res if r[1]]}  -> rule CONFIRMED")
    print("ALL ASSERTIONS PASS")
