"""Exact exterior-algebra model for B = B_{sqrt(-q)Theta} on a lattice Lambda in W = F^4.
F = Q[s]/(s^2 - D)  (D = 1 gives the split algebra Q x Q).  Elements are pairs (a, b) = a + b s.
Forms on Lambda (rank 8) are dicts {bitmask: F-number} in the dual basis of the given Z-basis of Lambda,
so 'integral' means: all coefficients are rational integers.
"""
from fractions import Fraction as Fr
from math import gcd

class Alg:
    def __init__(s, D): s.D = D
    def mul(s, x, y): return (x[0]*y[0] + s.D*x[1]*y[1], x[0]*y[1] + x[1]*y[0])
    def conj(s, x): return (x[0], -x[1])
    def nm(s, x): return x[0]*x[0] - s.D*x[1]*x[1]
    def tr(s, x): return 2*x[0]
    def inv(s, x):
        n = s.nm(x); return (x[0]/n, -x[1]/n)

def add(x, y): return (x[0]+y[0], x[1]+y[1])
def sc(c, x): return (c*x[0], c*x[1])
ZERO = (Fr(0), Fr(0)); ONE = (Fr(1), Fr(0))
def F(a, b=0): return (Fr(a), Fr(b))

def sign(a, b):
    """sign of e_a ^ e_b for disjoint masks"""
    a >>= 1; n = 0
    while a:
        n += bin(a & b).count("1"); a >>= 1
    return -1 if n & 1 else 1

def wedge(A, x, y):
    out = {}
    for ma, ca in x.items():
        for mb, cb in y.items():
            if ma & mb: continue
            c = A.mul(ca, cb)
            if sign(ma, mb) < 0: c = (-c[0], -c[1])
            m = ma | mb
            out[m] = add(out[m], c) if m in out else c
    return {m: c for m, c in out.items() if c != ZERO}

def lin(*terms):
    """sum of (rational coefficient, form)"""
    out = {}
    for c, x in terms:
        for m, v in x.items():
            out[m] = add(out.get(m, ZERO), sc(c, v))
    return {m: c for m, c in out.items() if c != ZERO}

def rlin(*terms):
    """same for rational forms {mask: Fraction}"""
    out = {}
    for c, x in terms:
        for m, v in x.items(): out[m] = out.get(m, Fr(0)) + c*v
    return {m: c for m, c in out.items() if c != 0}

def fmul(A, f, x): return {m: A.mul(f, c) for m, c in x.items()}
def fconj(A, x): return {m: A.conj(c) for m, c in x.items()}
FULL = 255

def psi(A, cs, v, w):
    """F-valued symplectic form  sum_k cs[k] (x_k y_k' - y_k x_k'),  coordinates (x1,x2,y1,y2)"""
    t = ZERO
    for k in range(2):
        t = add(t, A.mul(cs[k], add(A.mul(v[k], w[k+2]), sc(-1, A.mul(v[k+2], w[k])))))
    return t

class Model:
    """Lambda = Z-span of 8 vectors 'basis' in F^4; Psi = sum cs[k] x_k^y_k; q in F totally positive."""
    def __init__(s, D, basis, cs, q):
        A = s.A = Alg(D); s.q = q; s.basis = basis
        T1 = {}
        for i in range(8):
            for j in range(i+1, 8):
                c = psi(A, cs, basis[i], basis[j])
                if c != ZERO: T1[(1 << i) | (1 << j)] = c
        T2 = fconj(A, T1)
        w1 = lin((Fr(1, 2), wedge(A, T1, T1))); w2 = fconj(A, w1)
        top = wedge(A, w1, w2)[FULL]
        assert top[1] == 0 and top[0] != 0
        s.orient = 1 if top[0] > 0 else -1      # complex orientation: int w1 w2 > 0
        s.I = abs(top[0])
        c1 = lin((1, {0: ONE}), (-1, fmul(A, q, w1))); c2 = fconj(A, c1)
        s.c1c2 = s.rat(wedge(A, c1, c2))
        s.t1t2 = s.rat(wedge(A, T1, T2))
        s.X = wedge(A, T1, c2)                  # Theta_1 c_2 ; w_m = m X + conj
    def rat(s, x):
        for c in x.values(): assert c[1] == 0, "class is not rational"
        return {m: c[0] for m, c in x.items()}
    def wm(s, m):
        y = fmul(s.A, m, s.X)
        return s.rat(lin((1, y), (1, fconj(s.A, y))))
    def integral(s, v): return all(c.denominator == 1 for c in v.values())
    def chi(s, v, w=None):
        """Mukai/Euler pairing  chi(v,w) = int v^dual w,  v^dual = sum (-1)^k v_k  (Todd class of a torus is 1)"""
        w = v if w is None else w
        t = Fr(0)
        for m, c in v.items():
            mc = FULL ^ m
            if mc in w:
                k = bin(m).count("1") // 2
                t += (-1)**k * c * w[mc] * sign(m, mc)
        return t * s.orient

def saturate(vecs):
    """basis (as coefficient vectors) of {c in Q^k : sum c_i vecs[i] integral}"""
    k = len(vecs)
    keys = sorted(set().union(*[set(v) for v in vecs]))
    rows = [[v.get(m, Fr(0)) for v in vecs] for m in keys]
    d = 1
    for r in rows:
        for x in r: d = d * x.denominator // gcd(d, x.denominator)
    M = [[int(x*d) for x in r] for r in rows]
    M = [r for r in M if any(r)]
    H = []
    for col in range(k):                         # integer row echelon form
        piv = [r for r in M if r[col] != 0]
        rest = [r for r in M if r[col] == 0]
        while len(piv) > 1:
            piv.sort(key=lambda r: abs(r[col]))
            p = piv[0]; new = [p]
            for r in piv[1:]:
                f = r[col] // p[col]
                r = [a - f*b for a, b in zip(r, p)]
                (new if r[col] != 0 else rest).append(r)
            piv = new
        assert piv, "vectors are dependent"
        H.append(piv[0]); M = [r for r in rest if any(r)]
    # H c in d Z^k  <=>  c in d H^{-1} Z^k ; H upper triangular
    cols = []
    for j in range(k):
        e = [Fr(0)]*k
        for i in reversed(range(k)):
            rhs = (Fr(d) if i == j else Fr(0)) - sum(H[i][l]*e[l] for l in range(i+1, k))
            e[i] = rhs / H[i][i]
        cols.append(e)
    return cols

def binary_min(g11, g12, g22):
    """minimum of a positive definite binary form (Gauss reduction), exact"""
    assert g11 > 0 and g11*g22 - g12*g12 > 0
    while True:
        if g11 > g22: g11, g22 = g22, g11
        t = round(g12 / g11)
        if t == 0: return g11
        g22 = g22 - 2*t*g12 + t*t*g11; g12 = g12 - t*g11

def odd_val_primes(D):
    """primes p with v_p(D) odd"""
    out = []; p = 2; n = D
    while n > 1:
        k = 0
        while n % p == 0: n //= p; k += 1
        if k & 1: out.append(p)
        p += 1
    return out

def analyse(Mo, check=True):
    """returns (min even, min odd, even Gram, odd Gram); asserts the statements of the theorem"""
    A, q, I = Mo.A, Mo.q, Mo.I
    ev = [Mo.c1c2, Mo.t1t2]
    od_m = [ONE, (Fr(0), Fr(1))]
    od = [Mo.wm(m) for m in od_m]
    res = []
    for kind, vecs in (("even", ev), ("odd", od)):
        cf = saturate(vecs)
        bas = [rlin(*[(c[i], vecs[i]) for i in range(2)]) for c in cf]
        for b in bas: assert Mo.integral(b)
        G = [[Mo.chi(bas[i], bas[j]) for j in range(2)] for i in range(2)]
        mn = binary_min(G[0][0], G[0][1], G[1][1])
        if check:
            for c in cf + [[cf[0][i] + cf[1][i] for i in range(2)], [cf[0][i] - cf[1][i] for i in range(2)]]:
                if kind == "even":
                    a, b = c
                    n1 = I*a*a*A.nm(q); n2 = I*b*b
                    assert n1.denominator == 1 and n2.denominator == 1, ("n1,n2 not integral", n1, n2)
                    v = rlin((a, ev[0]), (b, ev[1]))
                    assert Mo.chi(v) == 4*(n1 + n2)
                    for p in odd_val_primes(A.D):          # (E3): p | (n1-n2)(n1-9 n2)
                        assert ((n1 - n2)*(n1 - 9*n2)) % p == 0, ("E3 fails", p, n1, n2)
                else:
                    m = add(sc(c[0], od_m[0]), sc(c[1], od_m[1]))
                    th = sc(I, A.mul(A.mul(m, m), A.conj(q)))
                    assert A.tr(th).denominator == 1 and A.nm(th).denominator == 1, ("theta not integral", th)
                    assert A.tr(th) > 0 and (A.nm(th) > 0 or A.D == 1)   # D = 1: m may be a zero divisor
                    assert Mo.chi(Mo.wm(m)) == 4*A.tr(th)
            assert mn % 4 == 0 and mn >= (8 if A.D != 1 else 4), mn
        res.append((mn, G))
    return res[0][0], res[1][0], res[0][1], res[1][1]

def OF_basis(D, scal=None):
    """Z-basis of O_F^4 (or of prod_k scal[k] O_F); D = 1: Z x Z with idempotents"""
    om = (Fr(1, 2), Fr(1, 2)) if D % 4 == 1 else (Fr(0), Fr(1))
    A = Alg(D); out = []
    for k in range(4):
        for g in (ONE, om):
            g2 = A.mul(g, scal[k]) if scal else g
            out.append(tuple(g2 if j == k else ZERO for j in range(4)))
    return out
