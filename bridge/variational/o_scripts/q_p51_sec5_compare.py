#!/usr/bin/env python3
"""Own check of two formal steps in paper 51, Section 5 (local polynomial models, exact arithmetic).
(A) gauge step before (13): with d alpha = B_T - B', conjugating (d + t^2 V, -t B_T) by t alpha gives
    (d + t^2 (V + {alpha,-}), -t B')  mod t^3, and the new differential squares to [-t B', -]_star.
(B) identity (14): D_0 r = O_G g_0 - g_0 O_E for two modules of the SAME central curvature -t B_0 over
    (star, dbar + t^2 W), first-order flat, not flat at order t^2; g closed mod t^2.
These are formal identities: they do not test the global comparison (common resolution, GAGA, descent)."""
import random
import sympy as sp
import q_p51_curvature as C          # re-runs its own assertions on import

t, m = C.t, C.m
# ---------------- (A) ----------------
s0 = lambda f: {k: sp.expand(v.subs(m, 0)) for k, v in f.items() if sp.expand(v.subs(m, 0)) != 0}
star = lambda a, b: C.trunc(s0(C.Lstar(a, b)))
sub = lambda a, b: C.fadd(a, C.fscale(b, -1))
VV = lambda f: C.fadd(*[C.wedge(C.V[j], C.dz(f, j)) for j in range(2)])
z1, z2, u1, u2 = C.z1, C.z2, C.u1, C.u2
al = {(0,): z1*z2 + u2*z1**2 + 3*u1, (1,): z2**2*u1 - 2*z1 + z1*z2*u1}
Bp = sub(C.BT, C.d(al))
assert Bp and Bp != C.BT
pois = lambda f: C.fadd(C.wedge(C.dz(al, 0), C.dz(f, 1)), C.fscale(C.wedge(C.dz(al, 1), C.dz(f, 0)), -1))
dnew = lambda f: C.trunc(C.fadd(C.d(f), C.fscale(C.fadd(VV(f), pois(f)), t**2)))
dold = lambda f: C.fadd(C.d(f), C.fscale(VV(f), t**2))
ta = C.fscale(al, t)
for f in [{(): z1**2*z2 + u1*u2*z2 + z1*u2**2}, {(0,): z2**2 - u1*z1, (1,): z1*z2*u2}]:
    p = 1 if () in f else -1
    comm = lambda c, par: sub(star(c, f), C.fscale(star(f, c), par))
    assert sub(C.trunc(C.fadd(dold(f), comm(ta, p))), dnew(f)) == {}
    cnew = C.trunc(C.fadd(C.fscale(C.BT, -t), dold(ta), star(ta, ta)))
    assert sub(cnew, C.fscale(Bp, -t)) == {}
    lhs, rhs = dnew(dnew(f)), C.trunc(comm(cnew, 1))
    assert sub(C.trunc(lhs), rhs) == {}
    if p == 1:                       # on 0-forms the 2-form part is visible: controls must fail
        assert rhs != {} and sub(C.trunc(dold(dold(f))), rhs) != {}
print("(A) gauge step to (13): PASS; control (old differential, new curvature) fails as it should")

# ---------------- (B) ----------------
w1, w2 = sp.symbols('w1 w2')
Z, Wb = (z1, z2), (w1, w2)
tr = lambda M: M.applyfunc(lambda e: sum(sp.expand(e).coeff(t, i)*t**i for i in range(3)))
c0 = lambda M, i: M.applyfunc(lambda e: sp.expand(e).coeff(t, i))


def ms(A, B):
    PI = ((0, 1, 1), (1, 0, -1))
    out = A*B
    for i, j, p in PI:
        out += t*sp.Rational(p, 2)*A.diff(Z[i])*B.diff(Z[j])
        for k, l, q in PI:
            out += t**2*sp.Rational(p*q, 8)*A.diff(Z[i], Z[k])*B.diff(Z[j], Z[l])
    return tr(out)


Wc = ((1, 2), (-3, 1))               # W_k = sum_j Wc[k][j] d/dz_j  (harmonic: constant)
dd = lambda M, k: tr(M.diff(Wb[k]) + t**2*(Wc[k][0]*M.diff(z1) + Wc[k][1]*M.diff(z2)))
b0 = 7
beta = (sp.zeros(2), -t*b0*w1*sp.eye(2))     # dbar beta = -t b0 dw1^dw2, antiholomorphic potential
cB = -t*b0*sp.eye(2)
rnd = random.Random(5)
mons = [1, z1, z2, w1, w2, z1*w2, z2*w1, z1*z2]
rp = lambda: sum(rnd.randint(-2, 2)*x for x in rnd.sample(mons, 3))
rm = lambda: sp.Matrix(2, 2, lambda i, j: rp())


def unip():
    n1, n2 = sp.Matrix([[0, rp() + t*rp()], [0, 0]]), sp.Matrix([[0, 0], [rp() + t*rp(), 0]])
    I = sp.eye(2)
    return ms(I + n1, I + n2), ms(I - n2, I - n1)


def curv(a):
    return tr(dd(a[1], 0) - dd(a[0], 1) + ms(a[0], a[1]) - ms(a[1], a[0]))


def module(bt):
    U, Ui = unip()
    assert (ms(U, Ui) - sp.eye(2)).expand() == sp.zeros(2)
    S = (rm(), rm())
    a = tuple(tr(ms(Ui, dd(U, k)) + ms(ms(Ui, bt[k]), U) + t**2*S[k]) for k in range(2))
    return U, Ui, a


def test(bG):
    UE, _, aE = module(beta)
    _, UGi, aG = module(bG)
    OE, OG = tr(curv(aE) - cB), tr(curv(aG) - cB)
    flat = all(c0(O, i) == sp.zeros(2) for O in (OE, OG) for i in (0, 1))
    g = tr(ms(UGi, UE) + t**2*rm())
    D = [tr(dd(g, k) + ms(aG[k], g) - ms(g, aE[k])) for k in range(2)]
    closed = all(c0(x, i) == sp.zeros(2) for x in D for i in (0, 1))
    r, g0 = [c0(x, 2) for x in D], c0(g, 0)
    A0, E0 = [c0(x, 0) for x in aG], [c0(x, 0) for x in aE]
    d0 = lambda k, x: x.diff(Wb[k]) + A0[k]*x
    D0r = (d0(0, r[1]) - d0(1, r[0]) + r[0]*E0[1] - r[1]*E0[0]).expand()
    rhs = (c0(OG, 2)*g0 - g0*c0(OE, 2)).expand()
    return flat, closed, (D0r - rhs).expand() == sp.zeros(2), rhs != sp.zeros(2)


for _ in range(3):
    assert test(beta) == (True, True, True, True)
print("(B) identity (14): PASS on 3 random pairs, right side non-zero each time")
flat, *_ = test((sp.zeros(2), -t*(b0 + 1)*w1*sp.eye(2)))
assert not flat
print("    control: a module with a different gerbe potential is not first-order flat")
print("ALL ASSERTIONS PASS")
