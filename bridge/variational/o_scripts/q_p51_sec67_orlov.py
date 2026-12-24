#!/usr/bin/env python3
"""Own cohomological check of paper 51, Sections 6.4-7.3 (exact arithmetic over Q, own code).
X = E^4, W = H^1(X) with basis x_i (type 1,0), y_i (type 0,1), theta = sum x_i y_i; pi contracts x_1, x_2.
Y = X x X^, H^1(Y) = W + W*, with x_i* of type (0,1) and y_i* of type (1,0).
Phi = Orlov transform: fibre over (a,P) is H^*(X, F_1(z+a) (x) F_2^v(z) (x) P^{-1}).
Forms: dict bitmask -> Fraction. Bits per curve i: 6i + (xz, yz, xa, ya, xs, ys)."""
import random
from fractions import Fraction as Fr
from itertools import combinations


def sgn(A, B):
    s, A = 0, A >> 1
    while A:
        s += bin(A & B).count('1'); A >>= 1
    return -1 if s & 1 else 1


def add(*fs):
    o = {}
    for f in fs:
        for k, c in f.items():
            o[k] = o.get(k, 0) + c
    return {k: c for k, c in o.items() if c}


def sc(f, c):
    return {k: c*v for k, v in f.items()} if c else {}


def mul(f, g):
    o = {}
    for A, a in f.items():
        for B, b in g.items():
            if not A & B:
                o[A | B] = o.get(A | B, 0) + sgn(A, B)*a*b
    return {k: c for k, c in o.items() if c}


def iota(f, b):                       # contraction with the vector dual to generator b
    return {k ^ 1 << b: (-1)**bin(k & ((1 << b) - 1)).count('1')*c for k, c in f.items() if k >> b & 1}


def exp(f):
    o, p, n = {0: Fr(1)}, {0: Fr(1)}, 1
    while p:
        p = sc(mul(p, f), Fr(1, n)); o = add(o, p); n += 1
    return o


g1 = lambda b: {1 << b: Fr(1)}
XZ, YZ, XA, YA, XS, YS = range(6)
bit = lambda i, s: 6*i + s


def subst(f, images):                 # algebra map on generators: images[b] = 1-form
    o = {}
    for k, c in f.items():
        t = {0: c}
        for b in range(24):
            if k >> b & 1:
                t = mul(t, images[b])
        o = add(o, t)
    return o


def Phi(f1, f2, curves, sP=-1):
    """f1, f2 forms on X written in the bits (XZ, YZ); returns a form on Y in the bits XA..YS."""
    im = {}
    for i in curves:
        for z, a in ((XZ, XA), (YZ, YA)):
            im[bit(i, z)] = add(g1(bit(i, z)), g1(bit(i, a)))
    F = mul(subst(f1, im), f2)
    top = 0
    for i in curves:                  # one curve at a time: multiply by e^{sP P_i}, integrate over z_i
        P = add(mul(g1(bit(i, XZ)), g1(bit(i, XS))), mul(g1(bit(i, YZ)), g1(bit(i, YS))))
        t = 1 << bit(i, XZ) | 1 << bit(i, YZ)
        F = {k ^ t: c for k, c in mul(F, exp(sc(P, sP))).items() if k & t == t}
    return F


th = lambda i, s, r: mul(g1(bit(i, s)), g1(bit(i, r)))
B_op = lambda f, c: mul(sc(mul(g1(bit(0, YZ)), g1(bit(1, YZ))), c), f)
pi_op = lambda f: iota(iota(f, bit(1, XZ)), bit(0, XZ))


def deriv(N, f):                      # derivation of the exterior algebra with N: generator -> 1-form
    return add(*[mul(im, iota(f, b)) for b, im in N.items()])


# ---- u kills ch(F_1), ch(V): fixes the constant in B = beta y1 y2 ----
thX = add(*[th(i, XZ, YZ) for i in range(4)])
thA, thS = add(th(0, XZ, YZ), th(1, XZ, YZ)), add(th(2, XZ, YZ), th(3, XZ, YZ))
th2 = mul(thX, thX)
chF1 = add({0: Fr(2)}, sc(th2, Fr(-15)), sc(mul(th2, th2), Fr(75, 4)))
chV = add({0: Fr(2)}, sc(mul(thA, thA), Fr(-15)))
beta = next(b for b in (15, -15) if not add(B_op(chF1, b), pi_op(chF1)))
u = lambda f: add(B_op(f, beta), pi_op(f))
assert u(chF1) == {} and u(chV) == {} and add(B_op(chF1, beta*2), pi_op(chF1)) != {}
print("u = (B,0,pi) kills ch(F_1) and ch(V): PASS (B = %d y1 y2; doubling B fails)" % beta)

# ---- equivariance: Phi intertwines u + u* with b ^ + iota_xi for ONE choice u* = -u (genus-2 part, random forms) ----
rnd = random.Random(1)
zb = [bit(i, s) for i in (0, 1) for s in (XZ, YZ)]


def rform(par):
    o = {}
    for r in range(par, 5, 2):
        for c in combinations(zb, r):
            o[sum(1 << b for b in c)] = Fr(rnd.randint(-3, 3))
    return {k: c for k, c in o.items() if c}


yb = [bit(i, s) for i in range(2) for s in (XA, YA, XS, YS)]
name = {bit(i, s): n + str(i+1) for i in range(4) for s, n in ((XA, 'x'), (YA, 'y'), (XS, 'x*'), (YS, 'y*'))}


def target_op(sign2, N, b2):
    for _ in range(12):
        p, q = rnd.randint(0, 1), rnd.randint(0, 1)
        a, b = rform(p), rform(q)
        lhs = add(Phi(u(a), b, (0, 1)), sc(Phi(a, u(b), (0, 1)), sign2))
        w = Phi(a, b, (0, 1))
        if add(lhs, sc(deriv(N, w), -1), sc(mul(b2, w), -1)):
            return False
    return True


# solve for the operator: evaluate on enough forms, unknown xi (4x4: (1,0)->(0,1)), b in H^{0,2}, and pi' in wedge^2 T


def solve(rows, rhs, n):              # the unique solution of an overdetermined consistent system
    piv = {}
    for row, y in zip(rows, rhs):
        v = [Fr(c) for c in row] + [Fr(y)]
        for c, w in piv.items():
            if v[c]:
                m = v[c]; v = [a - m*b for a, b in zip(v, w)]
        c = next((i for i in range(n) if v[i]), None)
        if c is None:
            assert v[n] == 0, "inconsistent"
            continue
        v = [a/v[c] for a in v]
        for d in piv:
            if piv[d][c]:
                m = piv[d][c]; piv[d] = [a - m*b for a, b in zip(piv[d], v)]
        piv[c] = v
    assert len(piv) == n, "not unique"
    return [piv[c][n] for c in range(n)]


t10, t01 = [b for b in yb if b % 6 in (XA, YS)], [b for b in yb if b % 6 in (YA, XS)]
ops = [('xi', p, q, lambda f, p=p, q=q: mul(g1(q), iota(f, p))) for p in t10 for q in t01]
ops += [('b', p, q, lambda f, p=p, q=q: mul(mul(g1(p), g1(q)), f)) for p, q in combinations(t01, 2)]
ops += [('pi', p, q, lambda f, p=p, q=q: iota(iota(f, q), p)) for p, q in combinations(t10, 2)]
sols = {}
for sign2 in (1, -1):
    rows, rhs = [], []
    for _ in range(3):
        a, b = rform(0), rform(0)
        w = Phi(a, b, (0, 1))
        lhs = add(Phi(u(a), b, (0, 1)), sc(Phi(a, u(b), (0, 1)), sign2))
        cols = [o[3](w) for o in ops]
        for k in set(lhs).union(*cols):
            rows.append([c.get(k, Fr(0)) for c in cols])
            rhs.append(lhs.get(k, Fr(0)))
    x = solve(rows, rhs, len(ops))
    sols[sign2] = {o[:3]: c for o, c in zip(ops, x) if c}
    print("u* = %+d u  ->" % sign2, {(k[0], name[k[1]], name[k[2]]): str(c) for k, c in sols[sign2].items()})
good = [s for s in sols if not any(k[0] == 'pi' for k in sols[s])]
assert good == [-1], good
S = sols[-1]
N, b2 = {}, {}
for (t, p, q), c in S.items():
    if t == 'xi':
        N[p] = add(N.get(p, {}), {1 << q: c})
    else:
        b2 = add(b2, {1 << p | 1 << q: c*sgn(1 << p, 1 << q)})
assert target_op(-1, N, b2) and N
print("u + u* -> (b, xi, 0), xi != 0, checked on 12 further random forms of all parities: PASS")
rows4 = {name[p]: {name[k.bit_length() - 1]: str(c) for k, c in f.items()} for p, f in N.items()}
print("   N =", rows4)

# ---- Lambda = 15 theta + theta^, eta ----
ht = lambda i: th(i, XS, YS)
Lam = lambda c: add(*[add(sc(th(i, XA, YA), Fr(c)), ht(i)) for i in range(4)])
assert deriv(N, Lam(15)) == {} and deriv(N, Lam(14)) != {} and deriv(N, Lam(-15)) != {}
print("N Lambda = 0 for Lambda = 15 theta + theta^ (14 and -15 fail): PASS")


def linmap(img, f):
    return add(*[sc(img[k.bit_length() - 1], c) for k, c in f.items()])


def eta(sg):                          # W* -> W : 15 Theta, W -> W* : -Theta^{-1}; Theta(x*) = sg y, Theta(y*) = -sg x
    m = {}
    for i in range(4):
        m[bit(i, XS)], m[bit(i, YS)] = {1 << bit(i, YA): Fr(15*sg)}, {1 << bit(i, XA): Fr(-15*sg)}
        m[bit(i, YA)], m[bit(i, XA)] = {1 << bit(i, XS): Fr(-sg)}, {1 << bit(i, YS): Fr(sg)}
    return m


Nfull = {bit(i, s): N.get(bit(i, s), {}) for i in range(4) for s in (XA, YA, XS, YS)}
for sg in (1, -1):
    e = eta(sg)
    for b in Nfull:
        assert linmap(e, e[b]) == {1 << b: Fr(-15)}
        assert add(linmap(Nfull, e[b]), sc(linmap(e, Nfull[b]), -1)) == {}
print("eta^2 = -15 and eta N = N eta: PASS")


# ---- ch(G), kappa(G) for several N ----
def rank(vecs, p=(1 << 61) - 1):
    piv = {}
    for v in vecs:
        v = {k: c.numerator*pow(c.denominator, -1, p) % p for k, c in v.items()}
        while v:
            k = max(v)
            if k not in piv:
                i = pow(v[k], -1, p); piv[k] = {a: c*i % p for a, c in v.items()}; break
            m = v[k]
            for a, c in piv[k].items():
                x = (v.get(a, 0) - m*c) % p
                if x: v[a] = x
                else: v.pop(a, None)
    return len(piv)


def hh2(f, t10, t01):                 # the 120 operators of HH^2 applied to f
    y = [(lambda h, q=q: mul(g1(q), h)) for q in t01] + [(lambda h, p=p: iota(h, p)) for p in t10]
    first = [o(f) for o in y]
    return [y[i](first[j]) for i, j in combinations(range(16), 2)]


Y10 = [bit(i, s) for i in range(4) for s in (XA, YS)]
Y01 = [bit(i, s) for i in range(4) for s in (YA, XS)]
for n in (4, 5, 7):
    chF2d = mul(chV, exp(sc(thS, Fr(-n))))
    G = Phi(chF1, chF2d, range(4))
    r = G[0]
    G = sc(G, -1); r = -r             # Phi(Q) = G[1]
    assert r == 120*n*n - 1800 > 0
    c1 = {k: c for k, c in G.items() if bin(k).count('1') == 2}
    assert all(c.denominator == 1 for c in c1.values())
    kap = mul(G, exp(sc(c1, -1/r)))
    assert not any(bin(k).count('1') == 2 for k in kap)
    assert add(deriv(N, G), mul(b2, G)) == {}
    assert deriv(N, kap) == {} and deriv(N, G) != {}
    # the class b' after normalization vanishes: b + iota_xi c1/r = 0
    assert add(b2, sc(deriv(N, c1), 1/r)) == {}
    # source rank: ch(F1) x ch(F2^v) on X x X, second copy placed in the bits (XA, YA)
    sh = lambda f: subst(f, {bit(i, s): g1(bit(i, s + 2)) for i in range(4) for s in (XZ, YZ)})
    Q = mul(chF1, sh(chF2d))
    rs = rank(hh2(Q, [bit(i, s) for i in range(4) for s in (XZ, XA)], [bit(i, s) for i in range(4) for s in (YZ, YA)]))
    rt, rk = rank(hh2(G, Y10, Y01)), rank(hh2(kap, Y10, Y01))
    ks = 64 - rank([mul(g1(q), iota(kap, p)) for p in Y10 for q in Y01])
    print("N=%d: rank G = %s = 120N^2-1800; (b,xi,0) kills ch(G); xi kills kappa(G) but not ch(G); b'=0;" % (n, r),
          "HH^2-rank on ch(Q), ch(G), kappa(G) = %d, %d, %d; dim{xi in H^1(T): xi.kappa=0} = %d" % (rs, rt, rk, ks))
    assert rs == rt == rk == 12 + 8*6 + (1 + 4*2 + 1)
print("rank 70 = 12 + 8*6 + 10, the Kuenneth count of Section 6.6: PASS")
# ---- Hilbert functions behind (17), (19) (chi on P^2 versus chi(L_A^(2t-k)) = (2t-k)^2) and the numbers of 6.4 ----
O = lambda t: Fr((t + 1)*(t + 2), 2)
Om = lambda t: 3*O(t - 1) - O(t)
for t in range(-6, 7):
    assert O(t - 3) + 6*O(t - 4) + O(t - 5) == (2*t - 5)**2
    assert O(t) + O(t - 1) + O(t - 2) + O(t - 3) + 2*Om(t) == (2*t)**2
v2 = -2*2*(-15*2)                     # v = (2, 0, -30), theta_A^2 = 2
assert (v2, v2 + 2, v2 + 2 - 2) == (120, 122, 120)
print("Hilbert functions of (17), (19); v^2 = 120, moduli 122, fixed determinant 120 > 4: PASS")
print("ALL ASSERTIONS PASS")
