#!/usr/bin/env python3
"""Own check that paper 51's formulas (10), (11) come from honest curved modules (generic polynomial eta, mod t^3):
right modules S_m (sections of weight m) over (star, d + t^2 V, -t B_T) with connection A_m. Verified on all form degrees:
 (a) (s*f)*h = s*(f*h) and phi*(s*f) = (phi*s)*f;   (b) A_m(s*f) = A_m(s)*f + (-1)^|s| s*(d + t^2 V)f;
 (c) A_n(phi*s) - (-1)^|phi| phi*A_m(s) = (d phi + t d_1 phi + t^2 d_2 phi)*s with d_1, d_2 of (11), |weight phi| = n - m;
 (d) A_m^2 s = c_m*s + s*(t B_T), c_m = t(m^2+15) F1F2 (second implementation; cf. q_p51_curvature.py).
(a)-(d) imply the order-t^2 relations of the category: Hom elements act faithfully as module maps."""
import random
from fractions import Fraction as Fr
from sympy import QQ
from sympy.polys.rings import ring

RR, t, z1, z2, u1, u2 = ring('t,z1,z2,u1,u2', QQ)
Z, U = (z1, z2), (u1, u2)
eta = (1 + 2*z1 + 3*z1**2 - z1**3, 2 - z2 + 5*z2**3)
PI = {(0, 1): 1, (1, 0): -1}


def cut(p):                            # mod t^3
    return RR.from_dict({m: c for m, c in p.items() if m[0] < 3})


def add(*fs):
    o = {}
    for f in fs:
        for k, v in f.items():
            o[k] = o.get(k, RR(0)) + v
    return {k: v for k, v in o.items() if v}


def sc(f, c):
    if isinstance(c, Fr):
        c = QQ(c.numerator, c.denominator)
    return add({k: cut(v*c) for k, v in f.items()})


tr = lambda f: f                       # everything is kept truncated


def wedge(f, g):
    o = {}
    for I, a in f.items():
        for J, b in g.items():
            if set(I) & set(J):
                continue
            q = I + J
            s = (-1)**sum(q[i] > q[j] for i in range(len(q)) for j in range(i + 1, len(q)))
            K = tuple(sorted(q)); o[K] = o.get(K, RR(0)) + cut(a*b)*s
    return {k: v for k, v in o.items() if v}


dz = lambda f, i: add({k: v.diff(Z[i]) for k, v in f.items()})
d = lambda f: add(*[wedge({(i,): RR(1)}, {k: v.diff(U[i]) for k, v in f.items()}) for i in range(2)])
F = [{(i,): eta[i]} for i in range(2)]
H = [{(): Z[i] + U[i]*eta[i].diff(Z[i])} for i in range(2)]
assert all(d(H[i]) == dz(F[i], i) for i in range(2))
F12 = wedge(F[0], F[1])
V = [sc(wedge(F[0], H[1]), 15), sc(wedge(H[0], F[1]), 15)]
R = lambda a, b: QQ(a, b)


def N(f, i, m):
    return add(dz(f, i), sc(f, m*U[i]*eta[i]))


def star(a, ma, b, mb):
    out = [wedge(a, b)]
    for (i, j), p in PI.items():
        ai, bj = N(a, i, ma), N(b, j, mb)
        out.append(sc(wedge(ai, bj), t*R(p, 2)))
        for (k, l), q in PI.items():
            out.append(sc(wedge(N(ai, k, ma), N(bj, l, mb)), t**2*R(p*q, 8)))
    return tr(add(*out))


def A(a, m):
    out = [d(a)]
    for (i, j), p in PI.items():
        out.append(sc(wedge(F[i], N(a, j, m)), -t*R(m*p, 2)))
        for (k, l), q in PI.items():
            out.append(sc(wedge(dz(F[k], i), N(N(a, l, m), j, m)), -t**2*R(m*p*q, 8)))
    out += [sc(wedge(V[j], N(a, j, m)), t**2) for j in range(2)]
    return tr(add(*out))


def DHom(a, ms, mt, wrong=0):
    w = mt - ms
    out = [d(a)]
    for (i, j), p in PI.items():
        out.append(sc(wedge(F[i], N(a, j, w)), -t*R((mt + ms)*p, 2)))
        for (k, l), q in PI.items():
            out.append(sc(wedge(dz(F[k], i), N(N(a, l, w), j, w)), -t**2*R((w + wrong)*p*q, 8)))
    out += [sc(wedge(V[j], N(a, j, w)), t**2) for j in range(2)]
    return tr(add(*out))


rnd = random.Random(2)
mon = [z1, z2, u1, u2, z1*z2, z1**2, z2**2*u1, z1*u2, 1 + z2]
rp = lambda: sum(rnd.randint(-2, 2)*x for x in rnd.sample(mon, 2)) + z1*z2


def rf(d):
    return {k: RR(rp()) for k in {0: [()], 1: [(0,), (1,)], 2: [(0, 1)]}[d]}


zero = lambda x, y: add(x, sc(y, -1)) == {}
par = lambda d: (-1)**d
fired = 0
for ms, mt in ((-5, -3), (-3, 1), (1, -1), (-1, -1)):
    for dp, ds, df in ((0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (2, 0, 0), (1, 0, 1), (0, 0, 2)):
        ph, s, f = rf(dp), rf(ds), rf(df)
        assert zero(star(star(ph, mt-ms, s, ms), mt, f, 0), star(ph, mt-ms, star(s, ms, f, 0), ms))
        h = rf(0)
        assert zero(star(star(s, ms, f, 0), ms, h, 0), star(s, ms, star(f, 0, h, 0), 0))
        assert zero(A(star(s, ms, f, 0), ms),
                    add(star(A(s, ms), ms, f, 0), sc(star(s, ms, A(f, 0), 0), par(ds))))
        lhs = add(A(star(ph, mt-ms, s, ms), mt), sc(star(ph, mt-ms, A(s, ms), ms), -par(dp)))
        assert zero(lhs, star(DHom(ph, ms, mt), mt-ms, s, ms))
        fired += not zero(lhs, star(DHom(ph, ms, mt, 1), mt-ms, s, ms))
        c = sc(F12, t*(ms*ms + 15))
        assert zero(A(A(s, ms), ms), add(star(c, 0, s, ms), star(s, ms, sc(F12, -15*t), 0)))
    print("weights %d -> %d: (a), (b), (c), (d) hold in all form degrees" % (ms, mt), flush=True)
assert fired
print("control: changing the coefficient m_t - m_s in d_2 by 1 breaks (c) in %d cases" % fired)

# (e) change of the second-order ambient coefficient nu = (B2, w, k*pi): new action s*f + (t^2/2) k pi^{ij} N_i s D_j f,
#     new connection A_m + t^2 (w_j N_j - (k/2) pi^{ij} a_i N_j), a_i = [d, N_i] = m F_i, base d + t^2(V + w_j D_j),
#     curvature -t B_T - t^2 B2; claim: relative curvature changes by t^2 ( -B2 - w_j a_j + (k/2) pi^{ij} a_i a_j ).
c1 = lambda x: QQ(rnd.randint(1, 5))
w = [{(0,): RR(c1(0)), (1,): RR(-c1(0))}, {(0,): RR(c1(0)), (1,): RR(c1(0))}]
B2, k = {(0, 1): RR(QQ(7))}, QQ(3)
act = lambda s, m, f: add(star(s, m, f, 0), *[sc(wedge(N(s, i, m), dz(f, j)), t**2*k*QQ(p, 2)) for (i, j), p in PI.items()])


def An(s, m, sg=-1):
    return add(A(s, m), *[sc(wedge(w[j], N(s, j, m)), t**2) for j in range(2)],
               *[sc(wedge(sc(F[i], m), N(s, j, m)), sg*t**2*k*QQ(p, 2)) for (i, j), p in PI.items()])


base = lambda f: add(A(f, 0), *[sc(wedge(w[j], dz(f, j)), t**2) for j in range(2)])
for m in (-3, 1):
    for ds, df in ((0, 0), (1, 0), (0, 1), (1, 1), (0, 2)):
        x, f, h = rf(ds), rf(df), rf(0)
        kstar = lambda a, b: add(star(a, 0, b, 0), *[sc(wedge(dz(a, i), dz(b, j)), t**2*k*QQ(p, 2)) for (i, j), p in PI.items()])
        assert zero(act(act(x, m, f), m, h), act(x, m, kstar(f, h)))
        rhs = add(act(An(x, m), m, f), sc(act(x, m, base(f)), par(ds)))
        assert zero(An(act(x, m, f), m), rhs)
        wrong = add(act(An(x, m, 1), m, f), sc(act(x, m, base(f)), par(ds)))
        if (ds, df) == (0, 0):
            assert not zero(An(act(x, m, f), m, 1), wrong)
        cnew = add(sc(F12, 15*t), sc(B2, -t**2))
        K = add(An(An(x, m), m), act(x, m, cnew))
        aa = [sc(F[i], m) for i in range(2)]
        dO = add(sc(B2, -1), *[sc(wedge(w[j], aa[j]), -1) for j in range(2)],
                 *[sc(wedge(aa[i], aa[j]), k*QQ(p, 2)) for (i, j), p in PI.items()])
        assert zero(K, add(star(sc(F12, t*(m*m + 15)), 0, x, m), sc(wedge(dO, x), t**2)))
print("(e) change of the second-order ambient coefficient: action, Leibniz rule, curvature shift hold (wrong sign fails)")
print("ALL ASSERTIONS PASS")
