#!/usr/bin/env python3
"""Checks for the repaired Sections 6-7 of p51_comparison_note.tex (first-order classes without HKR signs).

Part 1. Free graded algebra over Q: letters q (= dbar, odd, q^2 = 0), n_j (= nabla_j, even), g, h (Homs, either
parity), w (constant (0,1)-form: odd, supercentral, commutes with n_j up to sign rule).  With A_j = [q, n_j] and
   lift(g)  = g + t/2 pi^{ij} (nabla_i g) nabla_j,
   conn     = q + t w n_1 - t/2 pi^{ij} A_i nabla_j,
the order-t structure on Homs must be the cup products of the cocycles theta_j = (-A_j, nabla_j):
   arity 2: 1/2 pi^{ij} (nabla_i g)(nabla_j h)
   arity 1: w nabla_1 g + 1/2 pi^{ij} ( (-1)^|g| (nabla_i g) A_j - A_i nabla_j g )
   arity 0: -w A_1 + 1/2 pi^{ij} A_i A_j.
Part 2. HH^1 of X x X -> HH^1 of X x X^: v = u - u' has no wedge^2 T component, and xi lies in span(N_a, N_b).
Part 3. In that span, the xi killing ch(B) form exactly one line, that of the N of paper 51 (32), for every N in (22).
Part 4. Linear algebra of the section "The weak condition": Cayley-Hamilton in rank two, injectivity of Xi^1 for ch(F), ch(V),
Lefschetz, the kappa-part of ker Xi_F is symmetric, and the kernels for O_S.
Part 5. Section "The Hodge clauses and the first-order lifts": N_a + N_b maps H^{1,0}(Y) to H^{0,1}(Y), is zero on H^{0,1},
kills Lambda = 15 theta + theta^ (N_a alone does not); and in a model (g = 3, random integral N') a class alpha of type (p,p)
lies in F^p of the graph point F' = (1+N')F iff rho(N') alpha = 0 (linearity of the Hodge locus in the graph chart)."""
import io, contextlib
from fractions import Fraction as Fr
from itertools import product

# ---------- Part 1 ----------
def par(wd, P): return sum(P[c] for c in wd) % 2
def nf(wd, c, P):
    """move w to the front (supercentral), w^2 = 0; q q = 0"""
    k = wd.count('w')
    if k > 1: return None
    if k:
        i = wd.index('w')
        if par(wd[:i], P): c = -c
        wd = ('w',) + wd[:i] + wd[i+1:]
    if any(wd[i] == wd[i+1] == 'q' for i in range(len(wd)-1)): return None
    return wd, c
def A(*fs):
    o = {}
    for f in fs:
        for k, c in f.items(): o[k] = o.get(k, 0) + c
    return {k: c for k, c in o.items() if c}
def S(c, f): return {k: c*v for k, v in f.items() if c}
def M(P, *fs):
    o = {(): Fr(1)}
    for f in fs:
        n = {}
        for a, x in o.items():
            for b, y in f.items():
                r = nf(a + b, x*y, P)
                if r: n[r[0]] = n.get(r[0], 0) + r[1]
        o = {k: c for k, c in n.items() if c}
    return o
L = lambda c: {(c,): Fr(1)}
def part1(coef_conn=Fr(-1, 2)):
    ok = True
    for pg, ph in product((0, 1), repeat=2):
        P = dict(q=1, n1=0, n2=0, g=pg, h=ph, w=1)
        m = lambda *f: M(P, *f)
        def br(a, b, pa, pb): return A(m(a, b), S(-(-1)**(pa*pb), m(b, a)))
        q, g, h, w = L('q'), L('g'), L('h'), L('w')
        n = {1: L('n1'), 2: L('n2')}
        Aj = {j: br(q, n[j], 1, 0) for j in n}
        pi = {(1, 2): Fr(1), (2, 1): Fr(-1)}
        nab = lambda j, f: br(n[j], f, 0, 0)
        Sg = lambda F: A(*[S(c/2, F(i, j)) for (i, j), c in pi.items()])
        lift1 = lambda f: Sg(lambda i, j: m(nab(i, f), n[j]))
        conn1 = A(m(w, n[1]), S(coef_conn*2, Sg(lambda i, j: m(Aj[i], n[j]))))
        # arity 2
        lhs = A(m(g, lift1(h)), m(lift1(g), h), S(-1, lift1(m(g, h))))
        ok &= lhs == Sg(lambda i, j: m(nab(i, g), nab(j, h)))
        # arity 1
        dg = br(q, g, 1, pg)
        lhs = A(br(conn1, g, 1, pg), br(q, lift1(g), 1, pg), S(-1, lift1(dg)))
        rhs = A(m(w, nab(1, g)), Sg(lambda i, j: A(S((-1)**pg, m(nab(i, g), Aj[j])), S(-1, m(Aj[i], nab(j, g))))))
        ok &= lhs == rhs
        # arity 0 (the order-t part of conn^2, a right-linear operator)
        lhs = A(m(q, conn1), m(conn1, q))
        ok &= lhs == A(S(-1, m(w, Aj[1])), Sg(lambda i, j: m(Aj[i], Aj[j])))
        # theta_j is a cocycle
        ok &= A(br(q, nab(1, g), 1, pg), S(-1, nab(1, dg)), S(-1, br(Aj[1], g, 1, pg))) == {}
    return ok
assert part1() and not part1(Fr(1, 2))
print("Part 1: order-t structure on Homs = cup products of theta_j = (-A_j, nabla_j): PASS (wrong sign in the connection fails)")

# ---------- Part 2: exterior algebra on HH^1 ----------
def wedge(a, b):
    o = {}
    for x, c in a.items():
        for y, d in b.items():
            if x == y: continue
            k, s = ((x, y), 1) if x < y else ((y, x), -1)
            o[k] = o.get(k, 0) + s*c*d
    return {k: c for k, c in o.items() if c}
e = lambda s, i: {(s, i): Fr(1)}
# X x X with coordinates x = z + a, y = z.  Fields: moving x alone = d_a; moving y alone = d_z - d_a.
Dx, Dy = (lambda i: e('Ta', i)), (lambda i: A(e('Tz', i), S(-1, e('Ta', i))))
bx, by = (lambda i: A(e('Oz', i), e('Oa', i))), (lambda i: e('Oz', i))
def image(cB, cpi, sgn2, e1, e2):
    """Fourier-Mukai in z: translation d_z -> e1 * (flat line on X^), flat line in z -> e2 * translation of X^"""
    f = lambda v: {('OX^' if s == 'Tz' else 'TX^' if s == 'Oz' else s, i): c*(e1 if s == 'Tz' else e2 if s == 'Oz' else 1) for (s, i), c in v.items()}
    o = {}
    for D, b, s in ((Dx, bx, 1), (Dy, by, sgn2)):
        o = A(o, S(s*cpi, wedge(f(D(1)), f(D(2)))), S(s*cB, wedge(f(b(1)), f(b(2)))))
    return o
T = lambda s: s[0].startswith('T')
for e1, e2, cB in product((1, -1), (1, -1), (15, -15, 7)):
    v = image(Fr(cB), Fr(1), -1, e1, e2)
    assert not any(T(a) and T(b) for a, b in v)
    xi = {k: c for k, c in v.items() if T(k[0]) != T(k[1])}
    keys = {frozenset(k) for k in xi}
    assert keys == {frozenset(p) for p in ((('Ta', 1), ('OX^', 2)), (('Ta', 2), ('OX^', 1)), (('Oa', 1), ('TX^', 2)), (('Oa', 2), ('TX^', 1)))}
    # antisymmetric in 1 <-> 2, i.e. xi in span(N_a, N_b)
    val = lambda p, q: xi[(p, q)] if (p, q) in xi else -xi[(q, p)]
    assert val(('Ta', 1), ('OX^', 2)) == -val(('Ta', 2), ('OX^', 1)) and val(('Oa', 1), ('TX^', 2)) == -val(('Oa', 2), ('TX^', 1))
    # the N_a-coefficient of xi is +-1 (from pi = D_1 ^ D_2), so xi != 0 whatever the signs
    assert abs(val(('Ta', 1), ('OX^', 2))) == 1
assert any(T(a) and T(b) for a, b in image(Fr(15), Fr(1), 1, 1, 1))
print("Part 2: u - u has no wedge^2 T part on X x X^, xi in span(N_a, N_b) with N_a-coefficient +-1, for all signs: PASS (u + u fails)")

# ---------- Part 3 ----------
with contextlib.redirect_stdout(io.StringIO()):
    import q_p51_sec67_orlov as O
Na = {b: f for b, f in O.N.items() if b % 6 == O.XA}
Nb = {b: f for b, f in O.N.items() if b % 6 == O.YS}
assert len(Na) == len(Nb) == 2
# "xi kills ch(B)", B = G (x) L^-1, is P_xi(N) := r xi(ch G) - xi(c_1) ch G = 0.  ch(G) has degree <= 2 in N (theta_S^3 = 0),
# so P_xi has degree <= 4 in N: five values determine it, the others are a check of the degree.
assert O.mul(O.thS, O.mul(O.thS, O.thS)) == {}
def P(xi, n):
    G = O.Phi(O.chF1, O.mul(O.chV, O.exp(O.sc(O.thS, Fr(-n)))), range(4))
    r = G.get(0, Fr(0)); c1 = {k: c for k, c in G.items() if bin(k).count('1') == 2}
    return O.add(O.sc(O.deriv(xi, G), r), O.sc(O.mul(O.deriv(xi, c1), G), -1))
def interp(vals):                     # coefficients of the polynomial through (n, value), low degree first
    out = [Fr(0)]*len(vals)
    for a, ya in vals:
        q, d = [Fr(1)], Fr(1)
        for b, _ in vals:
            if b != a:
                q = [x - b*y for x, y in zip([Fr(0)] + q, q + [Fr(0)])]; d *= a - b
        out = [o + ya*x/d for o, x in zip(out, q)]
    return out
Ns = list(range(-3, 4))
PA, PB = {n: P(Na, n) for n in Ns}, {n: P(Nb, n) for n in Ns}
assert all(O.add(PA[n], PB[n]) == {} for n in Ns)          # N_a + N_b kills ch(B) for every N
polys = {k: interp([(n, PA[n].get(k, Fr(0))) for n in Ns]) for k in set().union(*PA.values())}
assert all(c[5] == c[6] == 0 for c in polys.values())      # degree <= 4, as claimed
pos = [c for c in polys.values() if c[0] and c[1] == c[3] == 0 and c[0]*c[4] > 0 and c[0]*c[2] >= 0]
assert pos                                                  # a coefficient of P_{N_a} without real zeros
print("Part 3: for every N, (x N_a + y N_b) kills ch(B) iff x = y; a coefficient of P_{N_a} is", " + ".join("%s N^%d" % (c, i) for i, c in enumerate(pos[0]) if c), ": PASS")
# ---------- Part 4: linear algebra used in Section "The weak condition" ----------
# Model of q_weak_rank.py: HH^2 = wedge^2 T (+) T(x)Obar (+) wedge^2 Obar acting by contraction / wedge on ch.
import sympy as sp
import q_weak_rank as W
a_, b_, c_ = sp.symbols('a b c')                      # commuting entries (even forms)
Mt = sp.Matrix([[a_, b_], [c_, -a_]])                 # traceless 2x2
assert sp.simplify(Mt*Mt - (Mt*Mt).trace()/2*sp.eye(2)) == sp.zeros(2, 2)   # Cayley-Hamilton, rank two
def xi1(ch, g):                                       # HH^1 = H^0(T) (+) H^1(O)
    return [W.contract_dz(ch, i) for i in range(g)] + [W.wedge_dzbar(ch, j) for j in range(g)]
def rank_forms(fs):
    keys = sorted(set().union(*[set(f) for f in fs])) if any(fs) else []
    return sp.Matrix([[f.get(k, 0) for k in keys] for f in fs]).rank() if keys else 0
def theta(g): return W.oneone([[1 if i == j else 0 for j in range(g)] for i in range(g)], g)
chF = W.ch_from_coeffs([2, 0, -30, 0, 450], theta(4), 4)     # e^{s theta} + e^{-s theta}, s^2 = -15
chV = W.ch_from_coeffs([2, 0, -30], theta(2), 2)              # v(V) = (2,0,-30): ch_2 = -15 theta_A^2
chO = {((), ()): Fr(1)}
assert rank_forms(xi1(chF, 4)) == 8 and rank_forms(xi1(chV, 2)) == 4      # K_1 for F and V: Xi^1 injective
assert rank_forms(xi1(chO, 2)) == 2                                         # O_S: ker Xi^1 = H^0(T)
ims, lab = W.hh2_images(chF, 4)
t13 = lambda f: {k: v for k, v in f.items() if len(k[0]) == 1 and len(k[1]) == 3}
assert all(not t13(f) for f, l in zip(ims, lab) if not l.startswith("T1"))   # (1,3)-part sees only kappa
lef = [W.wedge(theta(4), {((), (i, j)): Fr(1)}) for i in range(4) for j in range(i+1, 4)]
assert rank_forms(lef) == 6                                                 # theta ^ : H^{0,2} -> H^{1,3} injective
K = W.kernel(chF, 4)
T1 = [[v[6 + 4*i + j] for i in range(4) for j in range(4)] for v in K]
assert len(K) == 16 and sp.Matrix(T1).rank() == 10
assert all(r[4*i + j] == r[4*j + i] for r in T1 for i in range(4) for j in range(4))   # kappa-part symmetric
assert W.matrix_of(chO, 2)[0].rank() == 1                                   # O_S: ker Xi^2 = all but H^2(O)
print("Part 4: Cayley-Hamilton (rank 2), Xi^1 injective for ch(F), ch(V), Lefschetz H^{0,2}->H^{1,3}, kappa-part of ker Xi_F symmetric (16 = 10 + 6), O_S kernels: PASS")
# ---------- Part 5: Hodge clauses ----------
Nsum = {b: O.add(Na.get(b, {}), Nb.get(b, {})) for b in set(Na) | set(Nb)}
assert Nsum == {b: f for b, f in O.N.items() if f}                          # N_a + N_b is the N of the transform
gen_t = lambda f: {b % 6 for k in f for b in range(64) if k >> b & 1}
assert all(b % 6 in (O.XA, O.YS) and gen_t(f) <= {O.YA, O.XS} for b, f in Nsum.items())   # H^{1,0} -> H^{0,1}, zero on H^{0,1}
assert O.deriv(Nsum, O.Lam(15)) == {} and O.deriv(Na, O.Lam(15)) != {}
assert all(O.deriv(Nsum, f) == {} for f in Nsum.values())                     # N^2 = 0 on H^1
# linear Hodge locus: H^1 = F (+) Fbar, F = <f_1..f_g>, Fbar = <b_1..b_g>; a point of the graph chart is F' = (1+N')F
import random
from itertools import combinations
random.seed(5)
g = 3
vecs = ['f%d' % i for i in range(g)] + ['b%d' % i for i in range(g)]
def wedge_list(vs):                   # vs: list of 1-forms {name: coeff}; returns {sorted tuple: coeff}
    out = {(): sp.Integer(1)}
    for v in vs:
        n = {}
        for k, c in out.items():
            for x, d in v.items():
                if x in k: continue
                kk = k + (x,); perm = sorted(range(len(kk)), key=lambda i: vecs.index(kk[i]))
                sgn = sp.Matrix(sp.eye(len(kk))[:, perm]).det() if kk else 1
                key = tuple(kk[i] for i in perm); n[key] = n.get(key, 0) + sgn*c*d
        out = {k: c for k, c in n.items() if c != 0}
    return out
def rho(Np, form):                     # derivation induced by N' (zero on Fbar)
    out = {}
    for k, c in form.items():
        for pos, x in enumerate(k):
            if x.startswith('f'):
                for y, d in Np[x].items():
                    t = wedge_list([{z: 1} for z in k[:pos]] + [{y: d}] + [{z: 1} for z in k[pos+1:]])
                    for kk, cc in t.items(): out[kk] = out.get(kk, 0) + c*cc
    return {k: c for k, c in out.items() if c != 0}
def typ(k): return sum(1 for x in k if x.startswith('f'))
ntests = nfalse = 0
for trial in range(6):
    Np = {'f%d' % i: {'b%d' % j: sp.Integer(random.randint(-3, 3)) for j in range(g)} for i in range(g)}
    Fp = [dict([('f%d' % i, sp.Integer(1))] + list(Np['f%d' % i].items())) for i in range(g)]
    B = [{'b%d' % j: sp.Integer(1)} for j in range(g)]
    for p in (1, 2):
        basis = [k for k in combinations(vecs, 2*p) if typ(k) == p]          # H^{p,p} at the base point
        keys = list(combinations(vecs, 2*p))
        # F^p at F': spanned by f'_I ^ b_J (|I| >= p) and f'_I ^ b_J with more f' (all with >= p factors from F')
        span = [wedge_list([Fp[i] for i in I] + [B[j] for j in J]) for a in range(p, 2*p + 1)
                for I in combinations(range(g), a) for J in combinations(range(g), 2*p - a)]
        Sm = sp.Matrix([[w.get(k, 0) for k in keys] for w in span])
        rS = Sm.rank()
        R = sp.Matrix([[rho(Np, {k: 1}).get(kk, 0) for k in basis] for kk in keys])   # rho(N') on H^{p,p}
        ker = R.nullspace()
        for v in ker + [sp.Matrix([random.randint(-2, 2) for _ in basis])]:
            alpha = {k: v[i] for i, k in enumerate(basis) if v[i] != 0}
            if not alpha: continue
            inF = sp.Matrix.vstack(Sm, sp.Matrix([[alpha.get(k, 0) for k in keys]])).rank() == rS
            assert inF == (rho(Np, alpha) == {}); ntests += 1; nfalse += not inF
assert ntests > 12 and 0 < nfalse < ntests
print("Part 5: N_a + N_b : H^{1,0} -> H^{0,1}, N^2 = 0, N Lambda = 0 (N_a alone fails); Hodge locus in the graph chart is {rho(N') alpha = 0} (%d tests, g = 3, p = 1, 2): PASS" % ntests)
print("ALL ASSERTIONS PASS")
