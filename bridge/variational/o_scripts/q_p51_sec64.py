#!/usr/bin/env python3
"""Paper 51 sections 6.4-6.5 tested on the abelian surface A = E x E, mod P = 2^61-1.
A bundle V_c = psi^*H (x) L_A^{-5}, psi: P^1 x P^1 -> P^4 given by five sections c of O(1,1), is represented by the
HM line complex with v_a -> c_a.  (F_g)_s is the case c = g o (elementary symmetric functions times the quadratic of s).
H^i(A, Hom(V_c, V_c')) = sum over flip characters I of H^i(P^1 x P^1, Hom (x) O(-2 on I)), computed exactly by
homological perturbation on the two-chart Cech complex of each P^1 (all higher transfers kept; own code, no curve
data enter).  Checks, each at trivial translation and trivial flat twist:
  1. (F_g)_s: h^0(V(-L)) = 0 and Ext = (1,122,1), for general s, a repeated root and a point at infinity;
  2. an EXPLICIT companion V (five random sections): same numbers; its 19-parameter family has Kodaira-Spencer rank
     19 > 4, so its general member lies outside the image of (20), whose dimension is at most 4;
  3. (21): H^*(Hom) = (0,120,0) between (F_g)_s and V in both directions.
Control: a coordinate plane is unstable by (16); there h^0(V(-L)) and End must jump."""
import itertools
import random
import sys
import time

import q_p51_hm as hm

P = (1 << 61) - 1
RANKS = (2, 10, 15, 5)
START = (0, 2, 12, 27)
TERM = [j for j, r in enumerate(RANKS) for _ in range(r)]
t0 = time.time()
rng = random.Random(64)
rnd = lambda: rng.randrange(1, P)
HM = hm.build('pivot')
NZ = [(START[k + 1] + i, START[k] + j, a, int(D[i, j].expand().coeff(hm.v[a])))
      for k, D in enumerate(HM) for i in range(D.rows) for j in range(D.cols) if D[i, j] != 0 for a in range(5)
      if D[i, j].expand().coeff(hm.v[a]) != 0]


def say(*a):
    print(*a, f"({time.time()-t0:.0f}s)", flush=True)


def acc(d, k, c):
    z = (d.get(k, 0) + c) % P
    if z:
        d[k] = z
    else:
        d.pop(k, None)


def rank(vecs):
    piv = {}
    for v in vecs:
        v = dict(v)
        while v:
            k = min(v)
            if k not in piv:
                inv = pow(v[k], P - 2, P)
                piv[k] = {q: c * inv % P for q, c in v.items()}
                break
            f = v[k]
            for q, c in piv[k].items():
                acc(v, q, -f * c)
    return len(piv)


class Obj:
    """complex of line bundles: deg[i] = position, wt[i] = twist in O(1,1), Q[(t,b)] = section of O(1,1)"""
    def __init__(self, deg, wt, Q):
        self.deg, self.wt, self.Q = deg, wt, Q
        self.col, self.row = {}, {}
        for (t, b), s in Q.items():
            self.col.setdefault(b, []).append((t, s)); self.row.setdefault(t, []).append((b, s))


def bundle(sec):                         # sec: five dicts {(e1,e2): coefficient}
    Q = {}
    for t, b, a, c in NZ:
        d = Q.setdefault((t, b), {})
        for e, z in sec[a].items():
            acc(d, e, c * z)
    return Obj(TERM, TERM, {k: v for k, v in Q.items() if v})


# One P^1, twist k, two charts: state 0 = x^n on U_0 (n >= 0), 1 = x^n on U_inf (n <= k), 2 = x^n on the overlap.
# d(x^n on U_inf) = +x^n, d(x^n on U_0) = -x^n.  h(x^n) = x^n on U_inf if n <= k, else -x^n on U_0 if n >= 0, else 0.
# With this h: ip(x^n on U_0) = x^n on both charts if n <= k, else 0; ip(U_inf) = 0; on the overlap ip = 1 iff k < n < 0.
def h1(s, n, k):
    if s != 2:
        return ()
    return ((1, 1),) if n <= k else ((0, -1),) if n >= 0 else ()


def ip1(s, n, k):
    if s == 2:
        return ((2, 1),) if k < n < 0 else ()
    return ((0, 1), (1, 1)) if s == 0 and n <= k else ()


class HomC:
    """transferred complex of Hom(E, F) (x) O(-2 on I)"""
    def __init__(self, E, F, I):
        self.E, self.F, self.I = E, F, I

    def k(self, a, b):
        w = self.F.wt[a] - self.E.wt[b]
        return w - 2 * (self.I & 1), w - 2 * (self.I >> 1)

    def basis(self, deg):
        out = []
        for a in range(len(self.F.deg)):
            for b in range(len(self.E.deg)):
                k1, k2 = self.k(a, b)
                p = self.F.deg[a] - self.E.deg[b]
                opt = [[(0, n) for n in range(0, k + 1)] + [(2, n) for n in range(k + 1, 0)] for k in (k1, k2)]
                for (s1, n1), (s2, n2) in itertools.product(*opt):
                    if p + (s1 == 2) + (s2 == 2) == deg:
                        out.append((a, b, s1, n1, s2, n2))
        return out

    def incl(self, m):
        a, b, s1, n1, s2, n2 = m
        return {(a, b, t1, n1, t2, n2): 1 for t1 in ((0, 1) if s1 == 0 else (2,)) for t2 in ((0, 1) if s2 == 0 else (2,))}

    def proj(self, X):                   # coordinates in basis(): coefficient on U_0, resp. the overlap
        out = {}
        for (a, b, s1, n1, s2, n2), c in X.items():
            k1, k2 = self.k(a, b)
            if s1 != 1 and s2 != 1 and ip1(s1, n1, k1) and ip1(s2, n2, k2):
                out[(a, b, s1, n1, s2, n2)] = c
        return out

    def H(self, X):                      # (-1)^p (h (x) 1 + ip (x) h), Koszul sign on the second factor
        out = {}
        for (a, b, s1, n1, s2, n2), c in X.items():
            k1, k2 = self.k(a, b)
            c = -c if (self.F.deg[a] - self.E.deg[b]) % 2 else c
            for t, z in h1(s1, n1, k1):
                acc(out, (a, b, t, n1, s2, n2), c * z)
            for t, z in ip1(s1, n1, k1):
                for u, w in h1(s2, n2, k2):
                    acc(out, (a, b, t, n1, u, n2), c * z * w * (-1 if s1 == 2 else 1))
        return out

    def dint(self, X):                   # Q_F X - (-1)^p X Q_E
        out = {}
        for (a, b, s1, n1, s2, n2), c in X.items():
            for t, sec in self.F.col.get(a, ()):
                for (e1, e2), z in sec.items():
                    acc(out, (t, b, s1, n1 + e1, s2, n2 + e2), c * z)
            sg = 1 if (self.F.deg[a] - self.E.deg[b]) % 2 else -1
            for t, sec in self.E.row.get(b, ()):
                for (e1, e2), z in sec.items():
                    acc(out, (a, t, s1, n1 + e1, s2, n2 + e2), sg * c * z)
        return out

    def dcech(self, X):
        out = {}
        for (a, b, s1, n1, s2, n2), c in X.items():
            c = -c if (self.F.deg[a] - self.E.deg[b]) % 2 else c
            if s1 != 2:
                acc(out, (a, b, 2, n1, s2, n2), c if s1 else -c)
            if s2 != 2:
                acc(out, (a, b, s1, n1, 2, n2), (c if s2 else -c) * (-1 if s1 == 2 else 1))
        return out

    def D(self, m):                      # transferred differential of a basis element (dict of basis elements)
        term, out = self.dint(self.incl(m) if isinstance(m, tuple) else m), {}
        for _ in range(4):
            for q, c in self.proj(term).items():
                acc(out, q, c)
            term = {q: -c % P for q, c in self.dint(self.H(term)).items()}
            if not term:
                return out
        raise AssertionError("perturbation series did not terminate")

    def cohomology(self, degs):
        r = {d: rank([self.D(m) for m in self.basis(d)]) for d in range(min(degs) - 1, max(degs) + 1)}
        return [len(self.basis(d)) - r[d] - r[d - 1] for d in degs]


def ext(E, F, degs=range(-1, 4)):
    by = [HomC(E, F, I).cohomology(degs) for I in range(4)]
    tot = [sum(x) for x in zip(*by)]
    assert tot[0] == tot[-1] == 0        # degrees -1 and 3 vanish on a surface
    return tot[1:-1], [b[1:-1] for b in by]


O_SRC = Obj([2], [3], {})                # Hom(O_SRC, V_c) = V_c (x) L^{-1} (the complex of H(-3), H in position 2)


def h0_minus(V):                         # h^0(A, V (x) L^{-1})
    return sum(HomC(O_SRC, V, I).cohomology([0])[0] for I in range(4))


def self_test(E, F):
    for I in range(4):
        C = HomC(E, F, I)
        for _ in range(60):              # d h + h d = 1 - ip, dint^2 = 0 and dint dcech + dcech dint = 0
            a, b = rng.randrange(len(F.deg)), rng.randrange(len(E.deg))
            k = C.k(a, b); s, n = [], []
            for j in range(2):
                sj = rng.randrange(3); lo, hi = (0, 5) if sj == 0 else (k[j] - 5, k[j]) if sj == 1 else (-6, 6)
                s.append(sj); n.append(rng.randint(lo, hi))
            x = {(a, b, s[0], n[0], s[1], n[1]): 1}
            res = dict(x)
            for q, c in C.dcech(C.H(x)).items(): acc(res, q, -c)
            for q, c in C.H(C.dcech(x)).items(): acc(res, q, -c)
            for t1, z1 in ip1(s[0], n[0], k[0]):
                for t2, z2 in ip1(s[1], n[1], k[1]): acc(res, (a, b, t1, n[0], t2, n[1]), -z1 * z2)
            assert not res, "contraction identity"
            y = C.dcech(C.dint(x))
            for q, c in C.dint(C.dcech(x)).items(): acc(y, q, c)
            assert not y and not C.dint(C.dint(x))
        for d in (0, 1):                 # transferred D^2 = 0 on random basis elements
            B = C.basis(d)
            for m in rng.sample(B, min(15, len(B))):
                tot = {}
                for q, c in C.D(m).items():
                    for q2, c2 in C.D(q).items(): acc(tot, q2, c * c2)
                assert not tot, "D^2"


def F_gs(G, r3, r4):
    """five sections of (F_g)_s; r = (al, be) is the root point of the linear form al + be T"""
    lin = lambda f, g: [sum(f[i] * g[k - i] for i in range(len(f)) if 0 <= k - i < len(g)) % P
                        for k in range(len(f) + len(g) - 1)]
    q = lin(list(r3), list(r4))
    e = [{(0, 0): 1}, {(1, 0): 1, (0, 1): 1}, {(1, 1): 1}]
    base = [{} for _ in range(5)]
    for i in range(3):
        for j in range(3):
            for m, c in e[i].items(): acc(base[i + j], m, c * q[j])
    out = [{} for _ in range(5)]
    for a in range(5):
        for b in range(5):
            for m, c in base[b].items(): acc(out[a], m, G[a][b] * c)
    return bundle(out)


if __name__ == '__main__':
    G = [[rnd() for _ in range(5)] for _ in range(5)]
    p1, p2 = (1, rnd()), (1, rnd())
    V = bundle([{e: rnd() for e in itertools.product((0, 1), repeat=2)} for _ in range(5)])
    pts = {"general s": F_gs(G, p1, p2), "repeated root": F_gs(G, p1, p1), "one root at infinity": F_gs(G, p1, (0, 1)),
           "explicit V": V}
    self_test(pts["general s"], V); self_test(V, V)
    say("self-tests: contraction identity, d_int^2 = 0, anticommutation, transferred D^2 = 0")
    for name, W in pts.items():
        h, (e, by) = h0_minus(W), ext(W, W)
        say(f"{name}: h^0(V(-L)) = {h}; Ext^(0,1,2) = {e}; by character {by}")
        assert h == 0 and e == [1, 122, 1]
    C = HomC(V, V, 0)
    tang = [{(t, b) + (0, e[0], 0, e[1]): c % P for t, b, aa, c in NZ if aa == a}
            for a in range(5) for e in itertools.product((0, 1), repeat=2)]
    assert all(not {q: c for q, c in sum_D.items()} for sum_D in
               [(lambda T: (lambda o: [[acc(o, q, c * z) for q, z in C.D(m).items()] for m, c in T.items()] and o)({}))(T)
                for T in tang]), "tangent not closed"
    bd = [C.D(m) for m in C.basis(0)]
    ks = rank(bd + tang) - rank(bd)
    say(f"Kodaira-Spencer rank of the coefficient family at V: {ks} of 20 - 1 = 19 (image of (20) has dimension <= 4)")
    assert ks == 19
    for name in ("general s", "repeated root", "one root at infinity"):
        for x, y, lab in ((pts[name], V, "Hom((F_g)_s, V)"), (V, pts[name], "Hom(V, (F_g)_s)")):
            e, by = ext(x, y)
            say(f"{name}: H^(0,1,2) {lab} = {e}")
            assert e == [0, 120, 0]
    bad = bundle([{(0, 0): 1}, {(1, 0): 1, (0, 1): 1}, {(1, 1): 1}, {}, {}])       # the coordinate plane v3 = v4 = 0
    h, (e, _) = h0_minus(bad), ext(bad, bad)
    say(f"control, coordinate plane (unstable by (16)): h^0(V(-L)) = {h}, Ext = {e}")
    assert h > 0 and e[0] > 1 and e[0] - e[1] + e[2] == -120
    say("ALL ASSERTIONS PASS")
