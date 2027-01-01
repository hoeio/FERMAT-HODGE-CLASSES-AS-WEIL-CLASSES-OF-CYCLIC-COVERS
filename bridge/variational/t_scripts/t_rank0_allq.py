"""Rank 0, all q at once.  Fix a lattice Lambda, Psi, and m with A = Theta_m integral.  For v = b Theta1Theta2 + w_m(q)
the set of (b, q) for which v is twisted-integral is computed exactly:
  (4)  b Theta1Theta2 - gamma A integral          -> b in b0 Z, gamma in finitely many cosets mod H^2(Z)  (q-free)
  (6)  L(q) - gamma w4 - gamma^2 A / 2 integral    -> q in finitely many cosets of the lattice {q : L(q) integral}
  (8)  -gamma L(q) + gamma^2 w4 / 2 + gamma^3 A / 3 integral -> a congruence on those cosets
where L(q) = degree-6 part of w_m (linear in q).  Output: for each solution coset, theta = I m^2 conj(q) mod the
coset lattice, and the smallest chi = 4(I b^2 + Tr theta) over totally positive theta in it."""
import sys, itertools, sympy
from math import sqrt, floor, ceil
sys.path.insert(0, "../s_scripts")
from s_search import *

def lin_solve_mod1(cols, rhs):
    """all y in Q^k with sum y_i cols[i] - rhs integral, as (particular, lattice basis) ; cols, rhs rational forms.
    returns None if no solution."""
    base = saturate(cols)                          # y = sum t_j base_j, t in Z^k makes it integral
    Bcols = [rlin(*[(bj[i], cols[i]) for i in range(len(cols))]) for bj in base]
    keys = sorted(set().union(*[set(c) for c in Bcols]) | set(rhs))
    rows = [[int(c.get(k, Fr(0))) for c in Bcols] for k in keys]
    for r, k in zip(rows, keys):
        pass
    assert all(Fr(c.get(k, 0)).denominator == 1 for c in Bcols for k in keys)
    sol = snf_solve(rows, [rhs.get(k, Fr(0)) for k in keys])
    if sol is None: return None
    y0, gens = sol
    out = []
    for cs in itertools.product(*[range(d) for _, d in gens]):
        t = y0
        for c, (g, _) in zip(cs, gens): t = t + c*g
        t = [Fr(int(sympy.Rational(x).p), int(sympy.Rational(x).q)) for x in t]
        out.append([sum(t[j]*base[j][i] for j in range(len(base))) for i in range(len(cols))])
    return out, base

def gamma_cosets(T, v4, A2, cap=100000):
    rows = [[0]*28 for _ in range(70)]
    for j, mg in enumerate(MASKS2):
        for mk, c in rw({mg: Fr(1)}, A2).items(): rows[MASKS4.index(mk)][j] = int(c)
    sol = snf_solve(rows, [v4.get(mk, Fr(0)) for mk in MASKS4])
    if sol is None: return []
    y0, gens = sol
    n = 1
    for _, d in gens: n *= d
    assert n <= cap, n
    out = []
    for cs in itertools.product(*[range(d) for _, d in gens]):
        y = y0
        for c, (g, _) in zip(cs, gens): y = y + c*g
        out.append({MASKS2[i]: Fr(int(sympy.Rational(y[i]).p), int(sympy.Rational(y[i]).q)) for i in range(28) if y[i] != 0})
    return out

def min_trace_tp(A, th0, basis, R=40):
    """min Tr over totally positive theta in th0 + Z basis (2 elements of F); brute force in a box"""
    best = None
    for k1 in range(-R, R+1):
        for k2 in range(-R, R+1):
            th = add(th0, add(sc(k1, basis[0]), sc(k2, basis[1])))
            try: e1, e2 = emb(A, th)
            except OverflowError: continue      # astronomically large entries: not a small-trace candidate
            if e1 > 0 and e2 > 0:
                t = A.tr(th)
                if best is None or t < best[0]: best = (t, th)
    return best

def analyse0(D, bas, cs, m, bmax_chi=6, verbose=True, cap=100000):
    A = Alg(D)
    Mo1 = Model(D, bas, cs, ONE); MoS = Model(D, bas, cs, (Fr(0), Fr(1)))
    T = TModel(Mo1, cs); I = Mo1.I
    A2 = T.theta(m); assert isint(A2)
    L1, LS = deg(Mo1.wm(m), 6), deg(MoS.wm(m), 6)          # L(q) = q0 L1 + q1 LS
    assert deg(Mo1.wm(m), 2) == A2
    t12 = Mo1.t1t2
    # b lattice: b t12 in H^4(Z) + A2 ^ H^2(Q)
    vecs = [t12] + [rw({mg: Fr(1)}, A2) for mg in MASKS2]
    bl = saturate(vecs); b0 = None
    for c in bl:
        if c[0] != 0: b0 = abs(c[0]) if b0 is None else Fr(sympy.gcd(sympy.Rational(b0), sympy.Rational(abs(c[0]))))
    res = []
    nb = int(sqrt(bmax_chi / (4*float(I))) / float(b0)) if b0 else 0
    for kb in range(0, nb + 1):
        b = kb*b0
        v4 = {k: c*b for k, c in t12.items()}
        for g in gamma_cosets(T, v4, A2, cap):
            w4 = rlin((1, v4), (-1, rw(g, A2)))
            assert isint(w4)
            c6 = rlin((1, rw(g, w4)), (Fr(1, 2), rw(g, rw(g, A2))))
            sol = lin_solve_mod1([L1, LS], c6)
            if sol is None: continue
            parts, base = sol
            for q0 in parts:
                # (8): w8(q) = -g L(q) + g^2 w4/2 + g^3 A/3 ;  q = q0 + t . base, t in Z^2
                def w8(qv):
                    Lq = rlin((qv[0], L1), (qv[1], LS))
                    x = rlin((-1, rw(g, Lq)), (Fr(1, 2), rw(g, rw(g, w4))), (Fr(1, 3), rw(g, rw(g, rw(g, A2)))))
                    return x.get(255, Fr(0))
                c0 = w8(q0); d1 = w8([q0[0] + base[0][0], q0[1] + base[0][1]]) - c0; d2 = w8([q0[0] + base[1][0], q0[1] + base[1][1]]) - c0
                # integer points t with c0 + t1 d1 + t2 d2 in Z: sublattice coset; find by brute force mod denominators
                N = 1
                for x in (c0, d1, d2): N = N * x.denominator // sympy.igcd(N, x.denominator)
                good = [(t1, t2) for t1 in range(N) for t2 in range(N) if (c0 + t1*d1 + t2*d2).denominator == 1]
                if not good: continue
                # sublattice: {t : t1 d1 + t2 d2 in Z}
                sub = [(t1, t2) for t1 in range(N) for t2 in range(N) if (t1*d1 + t2*d2).denominator == 1]
                for (t1, t2) in good[:1]:
                    qq = (q0[0] + t1*base[0][0] + t2*base[1][0], q0[1] + t1*base[0][1] + t2*base[1][1])
                    # lattice of q: generated by N*base and sub-combinations
                    qgens = [(N*base[0][0], N*base[0][1]), (N*base[1][0], N*base[1][1])] + [(s1*base[0][0] + s2*base[1][0], s1*base[0][1] + s2*base[1][1]) for s1, s2 in sub if (s1, s2) != (0, 0)]
                    th = lambda x: A.mul(A.mul((I, Fr(0)), A.mul(m, m)), A.conj(x))
                    # reduce generators of theta lattice to a basis (2 elements) via saturate-free HNF on coordinates
                    M = sympy.Matrix([[sympy.Rational(th(x)[0]), sympy.Rational(th(x)[1])] for x in qgens])
                    den = sympy.ilcm(*[e.q for e in M]); Mi = (M*den).applyfunc(int)
                    H = sympy.Matrix(Mi).T
                    from sympy.matrices.normalforms import hermite_normal_form
                    Hn = hermite_normal_form(H)
                    tb = [(Fr(int(Hn[0, j]), int(den)), Fr(int(Hn[1, j]), int(den))) for j in range(Hn.shape[1])]
                    assert len(tb) == 2, tb
                    best = min_trace_tp(A, th(qq), tb)
                    twisted = not all(c.denominator == 1 for c in g.values())
                    res.append((b, twisted, th(qq), tb, best, g, qq))
    return I, b0, res
if __name__ == "__main__":
    D = int(sys.argv[1]); A = Alg(D); isq = A.inv(F(0, 1))
    I, b0, res = analyse0(D, OF_basis(D), [isq, isq], ONE)
    print("D=%d principal, m=1: I=%s b0=%s" % (D, I, b0))
    for r in res: r = r[:5]; print("  b=%s twisted=%s theta0=%s theta-lattice=%s  min(Tr theta, theta)=%s -> chi_min=%s" % (r[0], r[1], r[2], r[3], r[4], None if r[4] is None else 4*(I*r[0]**2 + r[4][0])))
