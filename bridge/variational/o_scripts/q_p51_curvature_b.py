#!/usr/bin/env python3
"""Independent check (own code) of paper 51, eq. (10): the covariant Moyal connection on L^m,
  A = d - (t m/2) pi^{ij} F_i ^ N_j - (t^2 m/8) pi^{ij} pi^{kl} (D_i F_k) ^ N_j N_l + t^2 V^j N_j ,
has A^2 = L_{t(m^2+15) F1 F2} + R_{t B_T}  mod t^3, with B_T = -15 F1 F2, V^1 = 15 F1 H2, V^2 = 15 H1 F2.
Model: generic polynomial eta_i(z_i) in place of the Kummer eta (the identity must be structural);
D_i = d/dz_i, F_i = eta_i du_i, H_i = z-part + u_i D_i eta_i with d H_i = D_i F_i, N_i = D_i + m u_i eta_i,
d = sum du_i d/du_i (TW differential). pi = D1 ^ D2. Forms: dict {sorted tuple of du-indices: expr}."""
import sympy as sp

z1, z2, u1, u2, t, m = sp.symbols('z1 z2 u1 u2 t m')
Z, U = (z1, z2), (u1, u2)
eta = (1 + 2*z1 + 3*z1**2 - z1**3, 2 - z2 + 5*z2**3)
PI = {(0, 1): 1, (1, 0): -1}


def fadd(*fs):
    out = {}
    for f in fs:
        for k, v in f.items():
            out[k] = sp.expand(out.get(k, 0) + v)
    return {k: v for k, v in out.items() if v != 0}


def fscale(f, c):
    return {k: sp.expand(c*v) for k, v in f.items() if sp.expand(c*v) != 0}


def wedge(f, g):
    out = {}
    for I, a in f.items():
        for J, b in g.items():
            if set(I) & set(J):
                continue
            seq = list(I) + list(J)
            sign = (-1)**sum(1 for p in range(len(seq)) for q in range(p+1, len(seq)) if seq[p] > seq[q])
            K = tuple(sorted(seq))
            out[K] = sp.expand(out.get(K, 0) + sign*a*b)
    return {k: v for k, v in out.items() if v != 0}


def dz(f, i):                      # D_i on coefficients (even operator)
    return {k: sp.expand(sp.diff(v, Z[i])) for k, v in f.items() if sp.diff(v, Z[i]) != 0}


def d(f):                          # TW differential: sum_i du_i ^ d/du_i
    return fadd(*[wedge({(i,): 1}, {k: sp.diff(v, U[i]) for k, v in f.items()}) for i in range(2)])


def N(f, i):
    return fadd(dz(f, i), fscale(f, m*U[i]*eta[i]))


F = [{(0,): eta[0]}, {(1,): eta[1]}]
H = [{(): z1 + U[0]*sp.diff(eta[0], z1)}, {(): z2 + U[1]*sp.diff(eta[1], z2)}]
for i in range(2):
    assert d(H[i]) == dz(F[i], i)                        # dH_i = D_i F_i
import sys as _sys
BB = int(_sys.argv[1]) if len(_sys.argv) > 1 else 15
BT = fscale(wedge(F[0], F[1]), -BB)
V = [fscale(wedge(F[0], H[1]), BB), fscale(wedge(H[0], F[1]), BB)]


def A(a):
    out = [d(a)]
    for (i, j), p in PI.items():
        out.append(fscale(wedge(F[i], N(a, j)), -t*m*p/2))
        for (k, l), q in PI.items():
            out.append(fscale(wedge(dz(F[k], i), N(N(a, l), j)), -t**2*m*p*q/8))
    for j in range(2):
        out.append(fscale(wedge(V[j], N(a, j)), t**2))
    return fadd(*out)


def Lstar(c, a):                   # left Moyal multiplication, scalar form c (weight 0) on section a, mod t^3
    out = [wedge(c, a)]
    for (i, j), p in PI.items():
        out.append(fscale(wedge(dz(c, i), N(a, j)), t*p/2))
        for (k, l), q in PI.items():
            out.append(fscale(wedge(dz(dz(c, i), k), N(N(a, j), l)), t**2*p*q/8))
    return fadd(*out)


def Rstar(a, c):                   # right Moyal multiplication
    out = [wedge(a, c)]
    for (i, j), p in PI.items():
        out.append(fscale(wedge(N(a, i), dz(c, j)), t*p/2))
        for (k, l), q in PI.items():
            out.append(fscale(wedge(N(N(a, i), k), dz(dz(c, j), l)), t**2*p*q/8))
    return fadd(*out)


def trunc(f, n=3):
    return {k: sp.expand(sum(sp.expand(v).coeff(t, e)*t**e for e in range(n))) for k, v in f.items()
            if sp.expand(sum(sp.expand(v).coeff(t, e)*t**e for e in range(n))) != 0}


tests = [{(): z1**2*z2 + u1*u2 + 3*z1*u2**2},                         # 0-form section
         {(0,): z2**3 - u1*z1, (1,): 2*z1*z2*u2 + 1},                  # 1-form section
         {(0, 1): z1 + z2**2*u1}]                                      # 2-form section
for a in tests:
    lhs = trunc(A(A(a)))
    rhs = trunc(fadd(Lstar(fscale(wedge(F[0], F[1]), t*(m**2 + BB)), a), Rstar(a, fscale(BT, t))))
    diff = trunc(fadd(lhs, fscale(rhs, -1)))
    assert diff == {}, diff
    print(f"[b={BB}] A^2 = L_{{t(m^2+b)F1F2}} + R_{{tB_T}}  mod t^3  on section with degrees", sorted({len(k) for k in a}))
# controls: the identity must fail for a wrong constant, and without V
a = tests[0]   # 0-form: the only degree where F1F2 ^ a != 0 in this 2-interval model
lhs = trunc(A(A(a)))
bad = trunc(fadd(lhs, fscale(trunc(fadd(Lstar(fscale(wedge(F[0], F[1]), t*(m**2 + BB - 1)), a), Rstar(a, fscale(BT, t)))), -1)))
assert bad != {}
V_saved = V[:]; V[0] = {}; V[1] = {}
bad2 = trunc(fadd(trunc(A(A(a))), fscale(trunc(fadd(Lstar(fscale(wedge(F[0], F[1]), t*(m**2 + BB)), a), Rstar(a, fscale(BT, t)))), -1)))
assert bad2 != {}
V[:] = V_saved
print(f"controls: constant b-1 = {BB-1} fails; dropping V fails")
print("ALL ASSERTIONS PASS")
