"""Rank transport for the weak condition (replaces the categorical-trace inputs).

C_Y = span{ beta wedge (beta in H^{0,1}), i_D (D in H^0(T)) } acting on H^*(Y,C).
rk Xi_E = dim C_Y C_Y ch(E).  Checks, exactly mod a large prime:
 (1) Psi C_M = C_N Psi for Psi = (id x FM_z) o phi^*, phi(a,z) = (z+a,z), and for twists e^c;
 (2) rk Xi_Q = 70 = 12*1 + 8*6 + 1*10 (Kuenneth) and rk Xi_G = 70, also after the determinant twist;
 (3) controls: a wrong Hodge type for C_N breaks (1); ch(G) has rank +-(120 N^2 - 1800).
N here is any integer; nothing depends on the sign of the line-bundle twist.
Forms are dicts {bitmask: coeff}.  Source X x X: a_i,abar_i,z_i,zbar_i; target: z replaced by zhat.
Bits: 0-3 a, 4-7 abar, 8-11 z, 12-15 zbar, 16-19 zhat, 20-23 zhatbar.
"""
import random
P = 2**31 - 1
A, AB, Z, ZB, H, HB = (list(range(k, k + 4)) for k in (0, 4, 8, 12, 16, 20))

def pc(x): return bin(x).count("1")
def sgn(a, b):                       # sign of e_a ^ e_b, increasing order, disjoint
    s, a = 0, a >> 1
    while a:
        s += pc(a & b); a >>= 1
    return -1 if s & 1 else 1
def mul(u, v):
    r = {}
    for a, x in u.items():
        for b, y in v.items():
            if not a & b:
                k = a | b
                r[k] = (r.get(k, 0) + sgn(a, b) * x * y) % P
    return {k: c for k, c in r.items() if c}
def add(*us):
    r = {}
    for u in us:
        for k, c in u.items(): r[k] = (r.get(k, 0) + c) % P
    return {k: c for k, c in r.items() if c}
def sc(c, u): return {k: c * x % P for k, x in u.items() if c * x % P}
def iota(i, u):                      # contraction by the vector dual to generator i
    return {k ^ (1 << i): (-x if pc(k & ((1 << i) - 1)) & 1 else x) % P for k, x in u.items() if k >> i & 1}
def g(i): return {1 << i: 1}
def expo(u):
    r, t, n = {0: 1}, {0: 1}, 1
    while True:
        t = sc(pow(n, P - 2, P), mul(t, u))
        if not t: return r
        r = add(r, t); n += 1

def subst(u, m):                     # algebra map on generators, m[i] = 1-form
    r, cache = {}, {}
    for k, c in u.items():
        t = {0: c}
        for i in range(16):
            if k >> i & 1: t = mul(t, m[i])
        r = add(r, t)
    return r
# phi(a,z) = (z+a, z): first factor form dw -> da + dz, second dz -> dz
M = {i: g(i) for i in range(16)}
for i in A + AB: M[i] = add(g(i), g(i + 8))
# Poincare class, type (1,1): sum dz_i dzhatbar_i + dzhat_i dzbar_i (up to scale)
c1P = add(*[mul(g(Z[i]), g(HB[i])) for i in range(4)], *[mul(g(H[i]), g(ZB[i])) for i in range(4)])
TOP = sum(1 << i for i in Z + ZB)
# exp(c1P) is a product of 8 commuting factors
def times_expP(u):
    for i in range(4):
        u = add(u, mul(u, mul(g(Z[i]), g(HB[i]))))
        u = add(u, mul(u, mul(g(H[i]), g(ZB[i]))))
    return u
def FM(u):                           # fibre integration over z (even fibre dimension)
    v = times_expP(u)
    return {k ^ TOP: (c * sgn(TOP, k ^ TOP)) % P for k, c in v.items() if k & TOP == TOP}
def Psi(u): return FM(subst(u, M))

def ops(hol, anti): return [("w", i) for i in anti] + [("i", i) for i in hol]
def act(o, u): return mul(g(o[1]), u) if o[0] == "w" else iota(o[1], u)
CM, CN = ops(A + Z, AB + ZB), ops(A + H, AB + HB)

def rank(vs):
    piv = {}
    for v in vs:
        v = dict(v)
        while v:
            k = min(v)
            if k in piv:
                c = v[k]
                for j, x in piv[k].items():
                    y = (v.get(j, 0) - c * x) % P
                    if y: v[j] = y
                    else: v.pop(j, None)
            else:
                inv = pow(v[k], P - 2, P)
                piv[k] = {j: x * inv % P for j, x in v.items()}
                break
    return len(piv)
def squares(C, ch):
    first = [act(o, ch) for o in C]
    return [act(C[i], first[j]) for i in range(16) for j in range(i)]

rng = random.Random(1)
def rnd(bits, n=6):
    return {sum(1 << b for b in bits if rng.random() < .5): rng.randrange(1, P) for _ in range(n)}

def coeffs_in(target, vecs):         # is target in span(vecs)?
    return rank(vecs) == rank(vecs + [target])

# (1) intertwining, on random alpha: use the SAME linear combination on several alphas by stacking
def stack(us): return {(j << 24) | k: c for j, u in enumerate(us) for k, c in u.items()}
alphas = [rnd(range(16)) for _ in range(5)]
imgs = [Psi(a) for a in alphas]
assert all(imgs)
basisN = [stack([act(o, b) for b in imgs]) for o in CN]
assert rank(basisN) == 16
for o in CM:
    assert coeffs_in(stack([Psi(act(o, a)) for a in alphas]), basisN), o
wrong = ops(AB + HB, A + H)
basisW = [stack([act(o, b) for b in imgs]) for o in wrong]
assert not all(coeffs_in(stack([Psi(act(o, a)) for a in alphas]), basisW) for o in CM)
print("(1) Psi C_M = C_N Psi: PASS; control with the wrong Hodge type fails as it should")

def th(hol, anti): return add(*[mul(g(h), g(b)) for h, b in zip(hol, anti)])
for N in (4, 5, 7):
    t1, tA, tS = th(A, AB), th(Z[:2], ZB[:2]), th(Z[2:], ZB[2:])  # factor 1 in slots a, factor 2 in z
    c2 = sc(15, mul(t1, t1))         # rank 2, c1 = 0: ch = 2 - c2 + c2^2/12
    ch1 = add({0: 2}, sc(-1, c2), sc(pow(12, P - 2, P), mul(c2, c2)))
    ch2 = mul(add({0: 2}, sc(-15, mul(tA, tA))), expo(sc(-N, tS)))
    chQ = mul(ch1, ch2)
    rQ = rank(squares(CM, chQ))
    chG = Psi(chQ)
    rk = chG.get(0, 0); rk = rk - P if rk > P // 2 else rk
    assert abs(rk) == abs(120 * N * N - 1800), rk
    rG = rank(squares(CN, chG))
    c1 = {k: c for k, c in chG.items() if pc(k) == 2}
    chB = mul(chG, expo(sc(-pow(rk % P, P - 2, P) % P, c1)))
    assert not any(pc(k) == 2 for k in chB)
    rB = rank(squares(CN, chB))
    print("(2) N=%d rk(G)=%d  rk Xi_Q=%d  rk Xi_G=%d  rk Xi_B=%d  (of 120)" % (N, rk, rQ, rG, rB))
    assert rQ == rG == rB == 70
print("ALL ASSERTIONS PASS")
