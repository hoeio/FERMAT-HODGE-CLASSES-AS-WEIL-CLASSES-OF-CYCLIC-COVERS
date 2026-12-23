#!/usr/bin/env python3
"""Intersection numbers of the Weil classes on an abelian variety of Weil type -- exact arithmetic.

MODEL.  K a CM field of degree d, totally real subfield K^+, conjugation bar, delta in K with
bar(delta) = -delta.  H_1 = K^n, so dim_Q H_1 = nd and dim A = nd/2.  phi : K^n x K^n -> K a hermitian
form (K-linear in the first slot, phi(y,x) = bar(phi(x,y))).  Then
    theta_u(x,y)      = Tr_{K/Q}( delta * u * phi(x,y) ),     u in K^+     [the polarizations]
    w_c(x_1,...,x_n)  = Tr_{K/Q}( c * det_K(x_1,...,x_n) ),   c in K       [the Weil classes]
are Q-multilinear alternating, so theta_u is in H^2 (spanning NS (x) Q, of dimension [K^+:Q]) and w_c is
in H^n (spanning W_K = wedge^n_K H_1, of dimension [K:Q] over Q).  H^* = wedge^*(Q^{nd}) and integration
over A is the coefficient of the top monomial e_0 ^ ... ^ e_{nd-1}.

WHAT IS CLAIMED.  Only the vanishing pattern and the RATIOS.  Absolute numbers depend on the
normalization of theta and on which form in the genus phi is; both are left open here on purpose.
"""
from fractions import Fraction as F
from itertools import combinations
import random, sys, time

# ----------------------------------------------------------------- exterior algebra over Q
def _sortsign(seq):
    s, lst = 1, list(seq)
    for i in range(len(lst)):
        for j in range(len(lst) - 1, i, -1):
            if lst[j - 1] > lst[j]:
                lst[j - 1], lst[j] = lst[j], lst[j - 1]; s = -s
    return s, tuple(lst)

def wedge(p, q):
    r = {}
    for a, ca in p.items():
        sa = frozenset(a)
        for b, cb in q.items():
            if sa & frozenset(b): continue
            s, k = _sortsign(a + b)
            r[k] = r.get(k, F(0)) + s * ca * cb
    return {k: v for k, v in r.items() if v}

def top2(p, q, N):
    """integral of p ^ q, deg p + deg q = N"""
    full = frozenset(range(N)); tot = F(0)
    for a, ca in p.items():
        comp = tuple(sorted(full - frozenset(a)))
        cb = q.get(comp)
        if cb:
            s, _ = _sortsign(a + comp); tot += s * ca * cb
    return tot

def top3(p, q, r, N):
    """integral of p ^ q ^ r, degrees summing to N"""
    full = frozenset(range(N)); tot = F(0)
    for a, ca in p.items():
        fa = frozenset(a)
        for b, cb in q.items():
            if fa & frozenset(b): continue
            comp = tuple(sorted(full - fa - frozenset(b)))
            cc = r.get(comp)
            if cc:
                s, _ = _sortsign(a + b + comp); tot += s * ca * cb * cc
    return tot

def power(p, k):
    r = {(): F(1)}
    for _ in range(k): r = wedge(r, p)
    return r

# ----------------------------------------------------------------- CM fields
class CMquad:
    """K = Q(t), t^2 = -q (q > 0 rational).  Q-basis 1, t.  K^+ = Q."""
    def __init__(self, q): self.q = F(q); self.d = 2; self.name = f"Q(sqrt(-{q}))"
    def mul(self, a, b): return (a[0]*b[0] - self.q*a[1]*b[1], a[0]*b[1] + a[1]*b[0])
    def conj(self, a): return (a[0], -a[1])
    def trace(self, a): return 2*a[0]
    def one(self): return (F(1), F(0))
    def delta(self): return (F(0), F(1))
    def basis(self): return [(F(1), F(0)), (F(0), F(1))]
    def plus_basis(self): return [(F(1), F(0))]
    def norm(self, a): return a[0]**2 + self.q*a[1]**2
    def nm_plus(self, a): return (self.norm(a),)

class CMquart:
    """K = Q(s,t), s^2 = D > 0, t^2 = -q with q = q0 + q1 s totally positive in K^+ = Q(s).
    Q-basis 1, s, t, st.  Conjugation t -> -t."""
    def __init__(self, D, q0, q1=0):
        self.D = F(D); self.q = (F(q0), F(q1)); self.d = 4
        self.name = f"Q(sqrt {D}, sqrt(-({q0}+{q1} sqrt {D})))"
    def mul(self, a, b):
        a0,a1,a2,a3 = a; b0,b1,b2,b3 = b; D = self.D; q0,q1 = self.q
        # t*t = -(q0 + q1 s); s*s = D
        c0 = a0*b0 + D*a1*b1 - (q0*(a2*b2 + D*a3*b3) + D*q1*(a2*b3 + a3*b2))
        c1 = a0*b1 + a1*b0 - (q1*(a2*b2 + D*a3*b3) + q0*(a2*b3 + a3*b2))
        c2 = a0*b2 + a2*b0 + D*(a1*b3 + a3*b1)
        c3 = a0*b3 + a3*b0 + a1*b2 + a2*b1
        return (c0,c1,c2,c3)
    def conj(self, a): return (a[0], a[1], -a[2], -a[3])
    def trace(self, a): return 4*a[0]
    def one(self): return (F(1),F(0),F(0),F(0))
    def delta(self): return (F(0),F(0),F(1),F(0))
    def basis(self): return [(F(1),F(0),F(0),F(0)),(F(0),F(1),F(0),F(0)),
                             (F(0),F(0),F(1),F(0)),(F(0),F(0),F(0),F(1))]
    def plus_basis(self): return [(F(1),F(0),F(0),F(0)),(F(0),F(1),F(0),F(0))]
    def nm_plus(self, a):
        n = self.mul(a, self.conj(a)); assert n[2]==0 and n[3]==0, n
        return (n[0], n[1])
    def norm(self, a):
        n0, n1 = self.nm_plus(a)
        return n0**2 - self.D*n1**2

# ----------------------------------------------------------------- the forms
class WeilData:
    def __init__(self, Kf, n):
        self.Kf, self.n = Kf, n
        self.d = Kf.d; self.N = n*Kf.d
        assert self.N % 2 == 0
        self.zero = tuple([F(0)]*self.d
        )
    def qb(self, k):
        """k-th Q-basis vector of K^n: index k = j*d + i  <->  e_j * (i-th basis elt of K)"""
        j, i = divmod(k, self.d)
        v = [self.zero]*self.n
        v[j] = self.Kf.basis()[i]
        return v
    def phi(self, x, y):
        """split hermitian form: hyperbolic planes (e_0,e_1), (e_2,e_3), ..."""
        Kf = self.Kf; tot = self.zero
        for i in range(0, self.n, 2):
            for (a, b) in ((i, i+1), (i+1, i)):
                term = Kf.mul(x[a], Kf.conj(y[b]))
                tot = tuple(p+q for p, q in zip(tot, term))
        return tot
    def theta(self, u):
        Kf = self.Kf; f = {}
        du = Kf.mul(Kf.delta(), u)
        for a in range(self.N):
            xa = self.qb(a)
            for b in range(a+1, self.N):
                val = Kf.trace(Kf.mul(du, self.phi(xa, self.qb(b))))
                if val: f[(a, b)] = F(val)
        return f
    def detK(self, vs):
        Kf = self.Kf
        def dt(rows, cols):
            if not cols: return Kf.one()
            tot = self.zero; i = rows[0]
            for idx, j in enumerate(cols):
                sub = dt(rows[1:], cols[:idx]+cols[idx+1:])
                t = Kf.mul(vs[i][j], sub)
                sg = 1 if idx % 2 == 0 else -1
                tot = tuple(p + sg*q for p, q in zip(tot, t))
            return tot
        return dt(tuple(range(self.n)), tuple(range(self.n)))
    def weil(self, c):
        Kf = self.Kf; f = {}
        for S in combinations(range(self.N), self.n):
            val = Kf.trace(Kf.mul(c, self.detK([self.qb(k) for k in S])))
            if val: f[S] = F(val)
        return f

def kcomb(Kf, coeffs, bas):
    out = tuple([F(0)]*Kf.d)
    for a, b in zip(coeffs, bas):
        out = tuple(x + F(a)*y for x, y in zip(out, b))
    return out

# ----------------------------------------------------------------- the run
def run(Kf, n, label, verbose=True):
    W = WeilData(Kf, n); N = W.N; d = Kf.d; half = N//2
    print(f"\n=== {label}:  K = {Kf.name}, n = {n}, dim_Q H_1 = {N}, dim A = {half} ===")
    th = W.theta(Kf.one()); assert th, "theta vanished"
    wb = [W.weil(b) for b in Kf.basis()]
    assert all(wb), "a Weil form vanished"
    print(f"  theta: {len(th)} terms;  Weil basis forms: {[len(w) for w in wb]} terms")

    # --- theta^{half} : the degree of the polarization (nonzero <=> phi nondegenerate)
    tq = power(th, half//2) if half % 2 == 0 else None
    if half % 2 == 0:
        int_th = top2(tq, tq, N)
    else:
        int_th = top2(power(th, half-1), th, N)
    print(f"  int theta^{half} = {int_th}   (must be nonzero: Poincare duality / nondegeneracy)")
    assert int_th != 0

    res = {'int_theta_top': int_th}

    # --- (1) w_c ^ theta^{(N-n)/2} : claim 0, the Weil space is theta-primitive in the top pairing
    if (N - n) % 2 == 0:
        k = (N - n)//2
        if k >= 2:
            thk2 = power(th, k - (k//2))     # split so the wedges stay small
            tha = power(th, k//2)
            vals = [top3(w, tha, thk2, N) for w in wb]
        else:
            vals = [top2(w, power(th, k), N) for w in wb]
        print(f"  int w_c ^ theta^{k} for c in a Q-basis of K:  {vals}")
        res['w_theta'] = vals

    # --- (2) the quadratic form q(c) = int w_c ^ w_c ^ theta^{(N-2n)/2}
    if N - 2*n >= 0 and (N - 2*n) % 2 == 0:
        k = (N - 2*n)//2
        T = power(th, k) if k else {(): F(1)}
        G = [[None]*d for _ in range(d)]
        for i in range(d):
            for j in range(i, d):
                v = top3(wb[i], wb[j], T, N) if k else top2(wb[i], wb[j], N)
                G[i][j] = G[j][i] = v
        print(f"  Gram of (c,c') |-> int w_c ^ w_c' ^ theta^{k} on the basis {['1','s','t','st'][:d]}:")
        for row in G: print("      ", row)
        res['gram2'] = G
        # structural claim: q(c) depends on c only through Nm_{K/K+}(c) = c * bar c, Q-linearly
        bad = []
        for _ in range(40):
            co = [random.randint(-4, 4) for _ in range(d)]
            c = kcomb(Kf, co, Kf.basis())
            q = sum(F(co[i])*F(co[j])*G[i][j] for i in range(d) for j in range(d))
            nu = Kf.nm_plus(c)
            bad.append((nu, q))
        # fit a Q-linear functional L on K^+ with q(c) = L(nu);  solve from the first [K+:Q] independent
        dp = len(Kf.plus_basis())
        rows = [(list(nu), q) for nu, q in bad]
        sol = solve_linear(rows, dp)
        if sol is None:
            print("  !! q(c) is NOT a linear functional of Nm_{K/K^+}(c) -- claim fails")
            res['trace_form'] = None
        else:
            print(f"  q(c) = L(Nm_(K/K+)(c)) with L on the basis {['1','s'][:dp]} equal to {sol}  "
                  f"[checked on 40 random c]")
            res['trace_form'] = sol
    return res

def solve_linear(rows, dp):
    """find L (dp rationals) with sum L_k nu_k = q for every row; None if impossible"""
    import itertools
    M = [r[0][:dp] + [r[1]] for r in rows]
    # gaussian elimination
    M = [[F(x) for x in row] for row in M]
    piv = []
    r = 0
    for c in range(dp):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        pv = M[r][c]
        M[r] = [x/pv for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f0 = M[i][c]; M[i] = [a - f0*b for a, b in zip(M[i], M[r])]
        piv.append(c); r += 1
        if r == len(M): break
    for row in M[r:]:
        if row[dp] != 0 and all(x == 0 for x in row[:dp]): return None
    L = [F(0)]*dp
    for i, c in enumerate(piv): L[c] = M[i][dp]
    for row in rows:                                     # verify
        if sum(L[k]*F(row[0][k]) for k in range(dp)) != row[1]: return None
    return L

if __name__ == '__main__':
    random.seed(20261223)
    t0 = time.time()
    # control 1: K imaginary quadratic, n = 2  -> abelian surface, W in H^2
    run(CMquad(1), 2, "CONTROL 1  (abelian surface)")
    # control 2: K imaginary quadratic, n = 4  -> Weil's abelian fourfold, W in H^4
    run(CMquad(1), 4, "CONTROL 2  (Weil abelian fourfold)")
    run(CMquad(3), 4, "CONTROL 2b (Weil abelian fourfold, q = 3)")
    # the case of papers 201/206: K quartic CM, n = 4 -> abelian EIGHTfold, W in H^4
    run(CMquart(33, 3, 0), 4, "TARGET     (quartic eightfold of paper 201)")
    print(f"\n[{time.time()-t0:.1f}s]")
