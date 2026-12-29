#!/usr/bin/env python3
"""r_cusp_rank.py -- combinatorial lower bound for the period rank of finite-cover families
at a maximally degenerate boundary point (nilpotent orbit / Picard-Lefschetz).

Families (see nonmonomial.md):  (A) G_27, 10 reflections;  (B) H_4 x mu_3, 8 reflections + omega*g, omega^-1*g^-1.
Tests with known answers: hyperelliptic, Z2xZ2, S_3 (trigonal), Z3xZ2.

Convention (explained in r_cusp_rank.md):
  leaves 0..s-1 on a line, base point above, g_[a,b] = g_a g_{a+1} ... g_b.  A planar trivalent tree is
  rooted at a vertex whose three arcs [0,a],[a+1,b],[b+1,s-1] do not wrap.  Every internal edge is a
  non-wrapping interval I with G_e = <g_I>; vertex with child arcs I1,I2 has G_v = <g_I1, g_I2>.
  Then G_e < G_v for both ends, and the dual graph of the admissible cover is
  vertices  G/G_v,  edges  G/G_e,  edge xG_e joins xG_v and xG_w.
  Twisted complex:  M = {(alpha_e) in (+)_e sigma^{g_e} : sum_e eps(v,e) alpha_e  _|_  sigma^{G_v}  for all v}
  ~ Hom_G(sigma, H_1(Gamma)), and N_e|M = |G||G_e| * Gram_h(alpha_e)   (Schur orthogonality).
Exact arithmetic in F = Q(sqrt5, sqrt-3), basis (1, s5, s3, s15), s3 = sqrt-3, s15 = sqrt-15.
"""
import sys, random, time
from fractions import Fraction as Fr
import numpy as np
import sympy as sp

T0 = time.time()
random.seed(20261228)
np.random.seed(1)
DEN = 16
BUDGET_A = int(sys.argv[1]) if len(sys.argv) > 1 else 420
BUDGET_B = int(sys.argv[2]) if len(sys.argv) > 2 else 150
OUT = open(__file__.replace('.py', '_output.txt'), 'w')


def say(*a):
    s = ' '.join(str(x) for x in a)
    print(s); OUT.write(s + '\n'); OUT.flush()


# ------------------------------------------------------------------ field F
_MT = [((0, 0), 0, 1), ((0, 1), 1, 1), ((0, 2), 2, 1), ((0, 3), 3, 1), ((1, 0), 1, 1), ((2, 0), 2, 1),
       ((3, 0), 3, 1), ((1, 1), 0, 5), ((1, 2), 3, 1), ((1, 3), 2, 5), ((2, 1), 3, 1), ((2, 2), 0, -3),
       ((2, 3), 1, -3), ((3, 1), 2, 5), ((3, 2), 1, -3), ((3, 3), 0, -15)]
Z = (Fr(0),) * 4


def F(a=0, b=0, c=0, d=0): return (Fr(a), Fr(b), Fr(c), Fr(d))


ONE = F(1)
def fadd(x, y): return tuple(a + b for a, b in zip(x, y))
def fsub(x, y): return tuple(a - b for a, b in zip(x, y))
def fneg(x): return tuple(-a for a in x)
def fconj(x): return (x[0], x[1], -x[2], -x[3])      # CM conjugation
def fgal(x): return (x[0], -x[1], x[2], -x[3])       # sqrt5 -> -sqrt5


def fmul(x, y):
    r = [Fr(0)] * 4
    for (i, j), k, c in _MT:
        if x[i] and y[j]:
            r[k] += c * x[i] * y[j]
    return tuple(r)


def finv(x):
    y = fgal(x); p = fmul(x, y)
    assert p[1] == 0 and p[3] == 0
    n = p[0] ** 2 + 3 * p[2] ** 2
    return fmul(y, (p[0] / n, Fr(0), -p[2] / n, Fr(0)))


def fz(x): return not any(x)


PHI = F(Fr(1, 2), Fr(1, 2)); PHIi = F(Fr(-1, 2), Fr(1, 2)); OMEGA = F(Fr(-1, 2), 0, Fr(1, 2)); HALF = F(Fr(1, 2))


def null_F(rows, ncols):
    """basis of {x : rows x = 0} over F; returns (basis, rank)"""
    A = [list(r) for r in rows]; piv = []; r = 0
    for c in range(ncols):
        p = next((i for i in range(r, len(A)) if not fz(A[i][c])), None)
        if p is None: continue
        A[r], A[p] = A[p], A[r]
        iv = finv(A[r][c]); A[r] = [fmul(iv, x) for x in A[r]]
        for i in range(len(A)):
            if i != r and not fz(A[i][c]):
                f = A[i][c]; A[i] = [fsub(x, fmul(f, y)) for x, y in zip(A[i], A[r])]
        piv.append(c); r += 1
    basis = []
    for fc in range(ncols):
        if fc in piv: continue
        v = [Z] * ncols; v[fc] = ONE
        for i, pc in enumerate(piv): v[pc] = fneg(A[i][fc])
        basis.append(v)
    return basis, r


# ------------------------------------------------------------------ exact integer matrices (coords * DEN)
def bmul(A, B):
    P = np.einsum('Nijs,jku->Niksu', A, B)
    C = np.zeros(P.shape[:4], dtype=np.int64)
    for (s, u), k, c in _MT:
        C[..., k] += c * P[..., s, u]
    assert not (C % DEN).any(), 'lattice too small: raise DEN'
    return C // DEN


def to_int(M):
    n = len(M); A = np.zeros((n, n, 4), dtype=np.int64)
    for i in range(n):
        for j in range(n):
            for t in range(4):
                q = M[i][j][t] * DEN; assert q.denominator == 1; A[i, j, t] = int(q)
    return A


def from_int(A):
    return [[tuple(Fr(int(A[i, j, t]), DEN) for t in range(4)) for j in range(A.shape[1])] for i in range(A.shape[0])]


def ev(A, s5, s3):
    return (A[..., 0] + A[..., 1] * s5 + A[..., 2] * s3 + A[..., 3] * s5 * s3) / DEN


def closure(gens, limit=200000):
    n = gens[0].shape[0]
    I = np.zeros((n, n, 4), dtype=np.int64)
    for i in range(n): I[i, i, 0] = DEN
    elems = [I]; index = {I.tobytes(): 0}; fr = I[None]
    while len(fr):
        new = []
        for g in gens:
            for X in bmul(fr, g):
                k = X.tobytes()
                if k not in index:
                    index[k] = len(elems); elems.append(X); new.append(X)
                    if len(elems) > limit: return None, None
        fr = np.array(new) if new else []
    return np.array(elems), index


PL2 = [(np.sqrt(5.), 1j * np.sqrt(3.)), (-np.sqrt(5.), 1j * np.sqrt(3.))]   # the two places of F^+
PL1 = PL2[:1]


class Grp:
    def __init__(s, elems, index, ns, places, name, hF=None):
        s.elems, s.index, s.ns, s.places, s.name = elems, index, ns, places, name
        s._mul, s._inv, s._sig, s._df, s._D2, s._sigF, s._ord = {}, {}, {}, {}, {}, {}, {}
        if hF is None:   # invariant hermitian form by averaging (exact)
            hF = [[Z] * ns for _ in range(ns)]
            for i in range(len(elems)):
                M = s.sigF(i)
                for a in range(ns):
                    for b in range(ns):
                        acc = Z
                        for c in range(ns): acc = fadd(acc, fmul(fconj(M[c][a]), M[c][b]))
                        hF[a][b] = fadd(hF[a][b], acc)
        s.hF = hF
        s.hnum = [np.array([[complex(fev(x, *p)) for x in r] for r in hF]) for p in places]

    def mul(s, i, j):
        k = (i, j)
        if k not in s._mul:
            s._mul[k] = s.index[bmul(s.elems[i][None], s.elems[j])[0].tobytes()]
        return s._mul[k]

    def order(s, i):
        if i not in s._ord:
            o, x = 1, i
            while x != 0: x = s.mul(x, i); o += 1
            s._ord[i] = o
        return s._ord[i]

    def inv(s, i):
        if i not in s._inv:
            x = i
            for _ in range(s.order(i) - 2): x = s.mul(x, i)
            s._inv[i] = x if s.order(i) > 1 else 0
        return s._inv[i]

    def sig(s, i, p):
        k = (i, p)
        if k not in s._sig: s._sig[k] = ev(s.elems[i][:s.ns, :s.ns], *s.places[p])
        return s._sig[k]

    def sigF(s, i):
        if i not in s._sigF: s._sigF[i] = from_int(s.elems[i][:s.ns, :s.ns])
        return s._sigF[i]

    def dfix(s, i):
        if i not in s._df: s._df[i] = s.ns - np.linalg.matrix_rank(s.sig(i, 0) - np.eye(s.ns), tol=1e-8)
        return s._df[i]

    def D2(s, i, j):
        k = (min(i, j), max(i, j))
        if k not in s._D2:
            A = np.vstack([s.sig(i, 0) - np.eye(s.ns), s.sig(j, 0) - np.eye(s.ns)])
            s._D2[k] = s.ns - np.linalg.matrix_rank(A, tol=1e-8)
        return s._D2[k]


def fev(x, s5, s3): return float(x[0]) + float(x[1]) * s5 + float(x[2]) * s3 + float(x[3]) * s5 * s3


def refl(v):
    vv = Z
    for x in v: vv = fadd(vv, fmul(fconj(x), x))
    c = fmul(F(2), finv(vv)); n = len(v)
    return [[fsub(ONE if i == j else Z, fmul(c, fmul(v[i], fconj(v[j])))) for j in range(n)] for i in range(n)]


def eye_F(n): return [[ONE if i == j else Z for j in range(n)] for i in range(n)]


def diag_F(*d): n = len(d); return [[d[i] if i == j else Z for j in range(n)] for i in range(n)]


# ------------------------------------------------------------------ planar trees
_SUB = {}


def subtrees(a, b):
    if (a, b) not in _SUB:
        if a == b: _SUB[(a, b)] = [('L', a, a)]
        else:
            _SUB[(a, b)] = [('N', a, b, L, R) for k in range(a, b) for L in subtrees(a, k) for R in subtrees(k + 1, b)]
    return _SUB[(a, b)]


def flatten(arcs):
    edges, verts = [], []
    iv = lambda nd: (nd[1], nd[2])

    def handle(nd, pv):
        if nd[0] == 'L': return
        eid = len(edges); edges.append(iv(nd)); vid = len(verts)
        verts.append([iv(nd[3]), iv(nd[4]), [(eid, 1)]]); verts[pv][2].append((eid, -1))
        handle(nd[3], vid); handle(nd[4], vid)
    verts.append([iv(arcs[0]), iv(arcs[1]), []])
    for nd in arcs: handle(nd, 0)
    return {'edges': edges, 'verts': verts}


def canon(iv, s): return iv if iv[1] < s - 1 else (0, iv[0] - 1)


def all_trees(s):
    seen, out = set(), []
    for a in range(0, s - 2):
        for b in range(a + 1, s - 1):
            for A in subtrees(0, a):
                for B in subtrees(a + 1, b):
                    for C in subtrees(b + 1, s - 1):
                        t = flatten((A, B, C)); key = frozenset(canon(e, s) for e in t['edges'])
                        if key not in seen: seen.add(key); t['key'] = key; out.append(t)
    return out


def rand_sub(a, b):
    if a == b: return ('L', a, a)
    k = random.randrange(a, b); return ('N', a, b, rand_sub(a, k), rand_sub(k + 1, b))


def rand_tree(s):
    a = random.randrange(0, s - 2); b = random.randrange(a + 1, s - 1)
    t = flatten((rand_sub(0, a), rand_sub(a + 1, b), rand_sub(b + 1, s - 1)))
    t['key'] = frozenset(canon(e, s) for e in t['edges']); return t


def interval_prods(G, tup):
    s = len(tup); P = {}
    for a in range(s):
        cur = tup[a]; P[(a, a)] = cur
        for b in range(a + 1, s): cur = G.mul(cur, tup[b]); P[(a, b)] = cur
    assert P[(0, s - 1)] == 0, 'product of the tuple is not 1'
    return P


def mult(G, P, t):
    return sum(G.dfix(P[e]) for e in t['edges']) - sum(G.D2(P[v[0]], P[v[1]]) for v in t['verts'])


def braid_walk(G, tup, L, word=None):
    """L random Hurwitz moves; sigma_i: (a,b) -> (a b a^-1, a), sigma_i^-1: (a,b) -> (b, b^-1 a b).
    Returns (tuple, braid word)."""
    t = list(tup); s = len(t); word = list(word or [])
    for _ in range(L):
        i = random.randrange(s - 1); e = random.choice((1, -1)); word.append((i, e))
        t = apply_braid(G, t, [(i, e)])
    return t, word


def apply_braid(G, tup, word):
    t = list(tup)
    for i, e in word:
        a, b = t[i], t[i + 1]
        if e == 1: t[i], t[i + 1] = G.mul(G.mul(a, b), G.inv(a)), a
        else: t[i], t[i + 1] = b, G.mul(G.mul(G.inv(b), a), b)
    return t


# ------------------------------------------------------------------ the forms N_e on M (numerical)
def null(A, n=None):
    if A.shape[0] == 0: return np.eye(A.shape[1], dtype=complex)
    u, sv, vh = np.linalg.svd(A)
    r = int((sv > 1e-9 * max(1., sv[0])).sum())
    return vh[r:].conj().T


def hvec(H):
    k = H.shape[0]
    return [H[i, i].real for i in range(k)] + [f(H[i, j]) for i in range(k) for j in range(i + 1, k) for f in (np.real, np.imag)]


def _cached(G, key, fn):
    c = G.__dict__.setdefault('_nc', {})
    if key not in c: c[key] = fn()
    return c[key]


def numeric_forms(G, P, t, k):
    E = len(t['edges']); vecs = [[] for _ in range(E)]
    for p in range(len(G.places)):
        h = G.hnum[p]; I = np.eye(G.ns)
        Bs = [_cached(G, ('b', P[e], p), lambda: null(G.sig(P[e], p) - I)) for e in t['edges']]
        off = np.cumsum([0] + [B.shape[1] for B in Bs]); tot = off[-1]
        rows = []
        for v0, v1, inc in t['verts']:
            Fv = _cached(G, ('v', P[v0], P[v1], p), lambda: null(np.vstack([G.sig(P[v0], p) - I, G.sig(P[v1], p) - I])))
            for f in Fv.T:
                row = np.zeros(tot, complex)
                for eid, sg in inc: row[off[eid]:off[eid + 1]] += sg * (f.conj() @ h @ Bs[eid])
                rows.append(row)
        K = null(np.array(rows).reshape(len(rows), tot))
        if K.shape[1] != k: return None
        for eid in range(E):
            A = Bs[eid] @ K[off[eid]:off[eid + 1]]
            vecs[eid] += hvec(G.order(P[t['edges'][eid]]) * (A.conj().T @ h @ A))   # N_e = |G||G_e| Gram
    return np.array(vecs)


def num_rank(M):
    sv = np.linalg.svd(M, compute_uv=False)
    r = int((sv > 1e-8 * sv[0]).sum())
    return r, sv


# ------------------------------------------------------------------ exact forms
def exact_forms(G, P, t, k):
    ns = G.ns; h = G.hF

    def herm(x, y):  # y^* h x
        acc = Z
        for a in range(ns):
            if fz(y[a]): continue
            for b in range(ns):
                if not fz(x[b]) and not fz(h[a][b]): acc = fadd(acc, fmul(fconj(y[a]), fmul(h[a][b], x[b])))
        return acc

    def fixb(idx):
        rows = []
        for i in idx:
            M = G.sigF(i)
            for a in range(ns): rows.append([fsub(M[a][b], ONE if a == b else Z) for b in range(ns)])
        return null_F(rows, ns)[0]
    Bs = [fixb([P[e]]) for e in t['edges']]
    off = np.cumsum([0] + [len(B) for B in Bs]); tot = int(off[-1])
    rows = []
    for v0, v1, inc in t['verts']:
        for f in fixb([P[v0], P[v1]]):
            row = [Z] * tot
            for eid, sg in inc:
                for j, b in enumerate(Bs[eid]):
                    val = herm(b, f); row[off[eid] + j] = val if sg > 0 else fneg(val)
            rows.append(row)
    K, _ = null_F(rows, tot)
    assert len(K) == k, ('dim M', len(K), k)
    Hs = []
    for eid in range(len(t['edges'])):
        al = []
        for j in range(k):
            v = [Z] * ns
            for jj, b in enumerate(Bs[eid]):
                c = K[j][off[eid] + jj]
                if not fz(c): v = [fadd(x, fmul(c, y)) for x, y in zip(v, b)]
            al.append(v)
        oe = F(G.order(P[t['edges'][eid]]))
        H = [[fmul(oe, herm(al[l], al[j])) for l in range(k)] for j in range(k)]
        for j in range(k):
            for l in range(k): assert H[l][j] == fconj(H[j][l]), 'not hermitian'
        Hs.append(H)
    return Hs


def qcoords(H):
    k = len(H); return [c for j in range(k) for l in range(j, k) for c in H[j][l]]


def ell_and_Y(Hs):
    """F biquadratic, k = 2: coordinates on Herm_2(F) (Q-dim 8), kernel functional ell, Y with ell = <Y,.>"""
    rows = []
    for H in Hs:
        assert H[0][0][2] == 0 == H[0][0][3] and H[1][1][2] == 0 == H[1][1][3]
        rows.append([H[0][0][0], H[0][0][1], H[1][1][0], H[1][1][1]] + list(H[0][1]))
    A = sp.Matrix(rows)
    ker = A.nullspace()
    if len(ker) != 1: return A.rank(), None, None
    ell = [sp.Rational(x) for x in ker[0]]
    den = sp.ilcm(*[sp.fraction(x)[1] for x in ell]); ell = [x * den for x in ell]
    g = sp.igcd(*[int(x) for x in ell if x != 0]); ell = [x / g for x in ell]

    def mk(c): return [[F(c[0], c[1]), tuple(Fr(int(sp.numer(x)), int(sp.denom(x))) for x in c[4:8])],
                       [None, F(c[2], c[3])]]

    def pair(Y, X):
        v = 2 * fmul(Y[0][0], X[0][0])[0] + 2 * fmul(Y[1][1], X[1][1])[0] + 4 * fmul(Y[0][1], fconj(X[0][1]))[0]
        return v
    basis = [[1 if i == j else 0 for i in range(8)] for j in range(8)]
    Pm = sp.Matrix([[pair(mk(bi), mk(bj)) for bj in basis] for bi in basis])
    y = Pm.T.solve(sp.Matrix(ell))
    Y = mk([sp.Rational(x) for x in y])
    y11, y22, y12 = Y[0][0], Y[1][1], Y[0][1]
    det = fsub(fmul(y11, y22), fmul(y12, fconj(y12)))
    sig = []
    for s5 in (5 ** .5, -5 ** .5):
        Yn = np.array([[fev(y11, s5, 1j * 3 ** .5), fev(y12, s5, 1j * 3 ** .5)],
                       [np.conj(fev(y12, s5, 1j * 3 ** .5)), fev(y22, s5, 1j * 3 ** .5)]])
        e = np.linalg.eigvalsh(Yn)
        sig.append('(%d,%d)%s' % ((e > 1e-9).sum(), (e < -1e-9).sum(), '' if fz(det) is False else ' rank 1'))
    return A.rank(), ell, (Y, det, sig)


def fstr(x):
    names = ['', 's5', 's3', 's15']; parts = []
    for c, nm in zip(x, names):
        if c: parts.append(('%s' % c) + ('*' + nm if nm else ''))
    return '+'.join(parts) if parts else '0'


# ------------------------------------------------------------------ brute force on the dual graph Gamma
def mult_table(G):
    N = len(G.elems); mt = np.zeros((N, N), dtype=np.int32)
    for j in range(N):
        Pj = bmul(G.elems, G.elems[j])
        mt[:, j] = [G.index[X.tobytes()] for X in Pj]
    return mt


def brute_forms(G, P, t, k, mt):
    """build Gamma explicitly; sigma-isotypic part of H_1(Gamma) by the character projector; Gram of q_e"""
    N = len(G.elems); ns = G.ns

    def subgroup(gens):
        H = {0}; fr = [0]
        while fr:
            nf = []
            for x in fr:
                for g in gens:
                    y = int(mt[x, g])
                    if y not in H: H.add(y); nf.append(y)
            fr = nf
        return np.array(sorted(H))

    def cosets(H):
        lab = -np.ones(N, dtype=np.int64); reps = []
        for x in range(N):
            if lab[x] < 0: lab[mt[x, H]] = len(reps); reps.append(x)
        return lab, np.array(reps)
    E = len(t['edges'])
    Ec = [cosets(subgroup([P[e]])) for e in t['edges']]
    Vc = [cosets(subgroup([P[v[0]], P[v[1]]])) for v in t['verts']]
    ends = [[None, None] for _ in range(E)]
    for vid, v in enumerate(t['verts']):
        for eid, sg in v[2]: ends[eid][0 if sg > 0 else 1] = vid    # [child, parent]
    o1 = np.cumsum([0] + [len(c[1]) for c in Ec]); o0 = np.cumsum([0] + [len(c[1]) for c in Vc])
    vecs = [[] for _ in range(E)]
    for p in range(len(G.places)):
        chi = np.array([np.trace(G.sig(i, p)) for i in range(N)])
        blocks = []
        for eid in range(E):
            lab, reps = Ec[eid]; L = len(reps); d = G.dfix(P[t['edges'][eid]])
            R = np.random.randn(L, ns * d + 3); acc = np.zeros((L, R.shape[1]), complex)
            for g in range(N):
                acc[lab[mt[g, reps]]] += np.conj(chi[g]) * R
            acc *= ns / N
            u, sv, _ = np.linalg.svd(acc, full_matrices=False)
            r = int((sv > 1e-8 * max(sv[0], 1e-30)).sum()) if L and d else 0
            assert r == ns * d, ('isotypic dim', r, ns * d)
            blocks.append(u[:, :r])
        K = sum(b.shape[1] for b in blocks)
        X = np.zeros((o1[-1], K), complex); dX = np.zeros((o0[-1], K), complex); c0 = 0
        for eid in range(E):
            b = blocks[eid]; c1 = c0 + b.shape[1]; X[o1[eid]:o1[eid + 1], c0:c1] = b
            reps = Ec[eid][1]; ch, pa = ends[eid]
            np.add.at(dX, (o0[ch] + Vc[ch][0][reps], slice(c0, c1)), b)
            np.add.at(dX, (o0[pa] + Vc[pa][0][reps], slice(c0, c1)), -b)
            c0 = c1
        Nn = null(dX)
        if Nn.shape[1] != ns * k: return None
        V = X @ Nn
        for eid in range(E):
            Ve = V[o1[eid]:o1[eid + 1]]; vecs[eid] += hvec(Ve.conj().T @ Ve)
    return np.array(vecs)


def relations(M):
    """projector onto the space of linear relations among the rows of M"""
    u, sv, vh = np.linalg.svd(M)
    r = int((sv > 1e-8 * sv[0]).sum())
    Q = u[:, r:]; return Q @ Q.T


# ------------------------------------------------------------------ Chevalley-Weil data
def cw_data(G, tup):
    n = G.ns; m = -2 * n + sum(n - G.dfix(g) for g in tup)
    res = []
    for s5 in (5 ** .5, -5 ** .5):
        for s3 in (1j * 3 ** .5, -1j * 3 ** .5):
            ages = Fr(0); cs = 0
            for g in tup:
                ew = np.linalg.eigvals(ev(G.elems[g][:n, :n], s5, s3))
                for z in ew:
                    th = (np.angle(z) / (2 * np.pi)) % 1.0
                    th = Fr(th).limit_denominator(120)
                    if th == 1: th = Fr(0)
                    ages += th
                cs += n - G.dfix(g)
            res.append(('s5=%+.0f*sqrt5' % np.sign(s5), 's3=%+.0fi*sqrt3' % np.sign(s3.imag),
                        'h10=%s' % (-n + ages), 'h01=%s' % (-n + cs - ages)))
    return m, res


# ------------------------------------------------------------------ driver
def study(G, start, nwalk, walkmax, trees, k, hdim, per_tuple=40, brute=None, label='', budget=None, pool_min=None):
    """Braid walks from `start` (so every tuple lies in the Hurwitz component of `start`); for each tuple the
    trees with sigma-multiplicity k = m/2 are kept and the rank of span(N_e) is computed numerically.
    trees = list (all planar trees) or int (that many random trees per tuple).
    budget: run for this many seconds instead of nwalk tuples.  pool_min: tuples reaching rank >= pool_min
    are added to the pool of walk starting points (hill climbing; still braid-equivalent to `start`)."""
    stats = {'tuples': 0, 'mult_ok': 0, 'ranks': {}, 'cases': []}
    pool = [(list(start), [])]; t0 = time.time(); w = 0; best = -1; byr = {}
    while (w <= nwalk) if budget is None else (time.time() - t0 < budget):
        if w == 0: tup, word = list(start), []
        else:
            b0 = random.choice(pool); tup, word = braid_walk(G, b0[0], random.randint(1, walkmax), b0[1])
        w += 1
        P = interval_prods(G, tup); stats['tuples'] += 1; G._nc = {}
        tl = trees if isinstance(trees, list) else [rand_tree(len(tup)) for _ in range(trees)]
        good = [t for t in tl if mult(G, P, t) == k]
        random.shuffle(good)
        for t in good[:per_tuple]:
            M = numeric_forms(G, P, t, k)
            assert M is not None, 'mult formula and kernel dimension disagree'
            r, sv = num_rank(M)
            stats['mult_ok'] += 1; stats['ranks'][r] = stats['ranks'].get(r, 0) + 1
            lst = byr.setdefault(r, [])
            if len(lst) < 200: lst.append((r, sv, tup, t, P, word))
            best = max(best, r)
            if pool_min is not None and r >= pool_min and len(pool) < 300 and all(tup != q[0] for q in pool):
                pool.append((tup, word))
    stats['cases'] = [c for r in sorted(byr) if r >= best - 1 for c in byr[r]]
    say('  %s: %d tuples, %d (tuple,tree) with mult=%d; numerical rank distribution %s; Herm dim %d'
        % (label, stats['tuples'], stats['mult_ok'], k, dict(sorted(stats['ranks'].items())), hdim))
    if stats['cases']:
        stats['max'] = best
        sv_gap = min(c[1][c[0] - 1] / c[1][0] for c in stats['cases'] if c[0] == best)
        say('  max numerical rank %d (min over these cases of smallest kept / largest singular value: %.2e)' % (best, sv_gap))
    else: stats['max'] = None
    if brute is not None and stats['cases']:
        mt = brute; nb = 0; ok = 0
        top = [c for c in stats['cases'] if c[0] == best]
        sel = top[:1] + random.sample(stats['cases'], min(3, len(stats['cases'])))
        for r, sv, tup, t, P, wd in sel:
            Mb = brute_forms(G, P, t, k, mt); Mn = numeric_forms(G, P, t, k)
            nb += 1
            if Mb is not None and num_rank(Mb)[0] == r and np.abs(relations(Mb) - relations(Mn)).max() < 1e-6: ok += 1
        say('  brute-force dual graph Gamma check (incl. one max-rank case): %d/%d agree (same rank, same space of linear relations among the N_e)' % (ok, nb))
        stats['brute'] = (ok, nb)
    return stats


def exact_check(G, cases, k, nmax, want_ell, ex_start):
    out = []
    seen = set()
    tops = sorted(cases, key=lambda c: -c[0]); ft = set(); first = []
    for c in tops:      # one case per distinct tuple first, then the rest
        if tuple(c[2]) not in ft: ft.add(tuple(c[2])); first.append(c)
    for r, sv, tup, t, P, wd in first + tops:
        key = (tuple(tup), t['key'])
        if key in seen: continue
        seen.add(key)
        Hs = exact_forms(G, P, t, k)
        qr = sp.Matrix([qcoords(H) for H in Hs]).rank()
        assert apply_braid(G, ex_start, wd) == tup, 'braid word does not reproduce the tuple'
        rec = {'num': r, 'exact': qr, 'tup': tup, 'tree': sorted(t['key']), 'Hs': Hs, 'word': wd}
        if want_ell:
            rr, ell, Yd = ell_and_Y(Hs); rec['ell'] = ell; rec['Y'] = Yd
        # positivity check: sum of N_e positive definite at each place
        Ssum = [[Z, Z], [Z, Z]] if k == 2 else None
        out.append(rec)
        if len(out) >= nmax: break
    return out


def main():
    say('r_cusp_rank.py  (written by an AI sub-agent, 2026-12-28; not checked by a human)')
    say('DEN =', DEN, ' numpy', np.__version__, ' sympy', sp.__version__)
    trees10 = all_trees(10); trees8 = all_trees(8); trees6 = all_trees(6)
    say('planar trivalent trees: s=6: %d, s=8: %d, s=10: %d (Catalan(s-2) = 14, 132, 1430)' % (len(trees6), len(trees8), len(trees10)))
    assert (len(trees6), len(trees8), len(trees10)) == (14, 132, 1430)

    # ============ sanity tests ============
    say('\n=== SANITY TESTS (known period rank) ===')
    summary = []
    # hyperelliptic
    el, ix = closure([to_int([[F(-1)]])]); G2 = Grp(el, ix, 1, PL1, 'Z2')
    for g, trees in ((2, trees6), (3, trees8), (4, trees10)):
        s = 2 * g + 2; st = study(G2, [1] * s, 0, 1, trees, g, g * (g + 1) // 2, per_tuple=2000,
                                  brute=mult_table(G2), label='hyperelliptic genus %d (s=%d)' % (g, s))
        summary.append(('hyperelliptic g=%d' % g, st['max'], 2 * g - 1))
    # Z2 x Z2 : sigma(a)=-1, sigma(b)=1 ; sigma-part = hyperelliptic curve over the a-points only
    el, ix = closure([to_int(diag_F(F(-1), F(1))), to_int(diag_F(F(1), F(-1)))]); G4 = Grp(el, ix, 1, PL1, 'Z2xZ2')
    a = G4.index[to_int(diag_F(F(-1), F(1))).tobytes()]; b = G4.index[to_int(diag_F(F(1), F(-1))).tobytes()]
    st = study(G4, [a] * 4 + [b, b] + [a] * 4, 30, 20, trees10, 3, 6, per_tuple=100, brute=mult_table(G4),
               label='Z2xZ2, 8 a-points + 2 b-points (true rank 5, Sym_3 dim 6, base 7)')
    summary.append(('Z2xZ2 8+2', st['max'], 5))
    st = study(G4, [a] * 5 + [b] + [a] * 5 + [b], 0, 6, 3000, 4, 10, per_tuple=3000, budget=20, pool_min=6,
               label='Z2xZ2, 10 a-points + 2 b-points, random trees (true rank 7, Sym_4 dim 10, base 9)')
    summary.append(('Z2xZ2 10+2', st['max'], 7))
    # S_3 standard rep, transpositions: sigma-part = H^1 of a trigonal curve of genus s/2-2
    t1 = [[F(-1), F(1)], [Z, F(1)]]; t2 = [[F(1), Z], [F(1), F(-1)]]
    el, ix = closure([to_int(t1), to_int(t2)]); G6 = Grp(el, ix, 2, PL1, 'S3')
    assert len(el) == 6
    i1, i2 = G6.index[to_int(t1).tobytes()], G6.index[to_int(t2).tobytes()]
    st = study(G6, [i1, i1, i2, i2, i1, i1, i2, i2, i1, i1], 40, 20, trees10, 3, 6, per_tuple=60, brute=mult_table(G6),
               label='S3, 10 transpositions (trigonal genus 3 = all of M_3: true rank 6, Sym_3 dim 6, base 7)')
    summary.append(('S3 s=10', st['max'], 6))
    st = study(G6, [i1, i1, i2, i2] * 3, 0, 6, 3000, 4, 10, per_tuple=3000, budget=40, pool_min=8,
               label='S3, 12 transpositions, random trees (genus 4 all trigonal: true rank 9, Sym_4 dim 10, base 9)')
    summary.append(('S3 s=12', st['max'], 9))
    # Z3 x Z2, sigma = omega on Z3, trivial on Z2: depends only on the 6 Z3-points
    x = to_int(diag_F(OMEGA, ONE)); z = to_int(diag_F(ONE, F(-1)))
    el, ix = closure([x, z]); G3 = Grp(el, ix, 1, PL1, 'Z3xZ2')
    ix_, iz = G3.index[x.tobytes()], G3.index[z.tobytes()]
    st = study(G3, [ix_] * 3 + [iz] + [G3.inv(ix_)] * 3 + [iz], 40, 20, trees8, 2, 4, per_tuple=60, brute=mult_table(G3),
               label='Z3xZ2, (w,w,w,z,w^-1,w^-1,w^-1,z) (rank <= 3 = moduli of 6 points; Herm_2(Q(w)) dim 4)')
    summary.append(('Z3xZ2 3+3+2', st['max'], 3))
    say('\n  test summary (family, max lower bound found, known generic rank):')
    allpass = True
    for nm, got, known in summary:
        ok = got == known; allpass &= ok
        say('    %-16s found %s  known %s  %s' % (nm, got, known, 'PASS' if ok else 'FAIL'))
    say('  ALL TESTS PASS' if allpass else '  SOME TEST FAILED')
    say('  [%.0fs]' % (time.time() - T0))

    # ============ family A : G_27 ============
    say('\n=== FAMILY A: G_27 (Valentiner 3.A_6 x 2), sigma 3-dim, 10 reflections ===')
    roots = [[ONE, Z, Z], [Z, ONE, Z], [Z, Z, ONE]]
    for s1 in (1, -1):
        for s2 in (1, -1):
            base = [fmul(HALF, PHI), fmul(HALF, F(s1)), fmul(HALF, fmul(F(s2), PHIi))]
            for c in range(3): roots.append(base[c:] + base[:c])
    H3 = [to_int(refl(r)) for r in roots]
    el, ix = closure(H3); say('  H_3 from the 15 root lines: order', len(el)); assert len(el) == 120
    tval = fadd(ONE, OMEGA)   # e^{i pi/3}
    v = [ONE, tval, Z]; sv_ = to_int(refl(v))
    el, ix = closure(H3 + [sv_], limit=5000)
    say('  <H_3, s_v>, v = (1, e^{i pi/3}, 0): order', len(el)); assert len(el) == 2160
    hI = eye_F(3)
    for g in H3 + [sv_]:
        Mf = from_int(g)
        for i in range(3):
            for j in range(3):
                acc = Z
                for c in range(3): acc = fadd(acc, fmul(fconj(Mf[c][i]), Mf[c][j]))
                assert acc == (ONE if i == j else Z)
    say('  generators unitary for the standard hermitian form (exact): yes')
    GA = Grp(el, ix, 3, PL2, 'G27', hF=hI)
    N = len(el)
    refls = [i for i in range(N) if i and GA.order(i) == 2 and GA.dfix(i) == 2]
    say('  reflections:', len(refls)); assert len(refls) == 45
    tr = [fadd(fadd(GA.sigF(i)[0][0], GA.sigF(i)[1][1]), GA.sigF(i)[2][2]) for i in range(N)]
    for aut in (fgal, fconj, lambda q: fgal(fconj(q))):
        assert any(aut(q) != q for q in tr)
    say('  character field = Q(sqrt5, sqrt-3): no nontrivial automorphism of F fixes all traces (exact)')
    nrm = sum(fmul(q, fconj(q))[0] for q in tr); say('  sum |chi|^2 / |G| =', nrm / N); assert nrm == N
    centre = [i for i in range(N) if all(GA.mul(i, g) == GA.mul(g, i) for g in refls[:6])]
    # generating triple
    random.seed(7)
    while True:
        r1, r2, r3 = random.sample(refls, 3)
        el3, _ = closure([GA.elems[r] for r in (r1, r2, r3)], limit=2200)
        if el3 is not None and len(el3) == 2160: break
    startA = [r1, r1, r2, r2, r3, r3, r1, r1, r2, r2]
    m, cw = cw_data(GA, startA); say('  start tuple (r1,r1,r2,r2,r3,r3,r1,r1,r2,r2), <r1,r2,r3> = G (order 2160, exact)')
    say('  m =', m)
    for c in cw: say('   ', *c)
    say('  [%.0fs]' % (time.time() - T0))
    mtA = mult_table(GA); say('  multiplication table built [%.0fs]' % (time.time() - T0))
    stA = study(GA, startA, 250, 30, trees10, 2, 8, per_tuple=30, brute=None, label='G27, plain braid walks (<=30 moves) from the start tuple')
    stA = study(GA, startA, 0, 8, trees10, 2, 8, per_tuple=1430, brute=mtA, budget=BUDGET_A, pool_min=6,
                label='G27, hill-climbing braid walks (<=8 moves from pool), all trees, %ds' % BUDGET_A)
    say('  [%.0fs]' % (time.time() - T0))
    exA = exact_check(GA, stA['cases'], 2, 24, True, startA)
    report_exact('G27', exA)
    say('  [%.0fs]' % (time.time() - T0))

    # ============ family B : H_4 x mu_3 ============
    say('\n=== FAMILY B: H_4 x mu_3, sigma = refl (x) chi, 8 reflections + omega*g + omega^-1*g^-1 ===')
    vecs = []
    for i in range(4):
        v = [Z] * 4; v[i] = ONE; vecs.append(v)
    for sg in range(8):
        v = [HALF] + [fmul(HALF, F(-1 if sg >> j & 1 else 1)) for j in range(3)]; vecs.append(v)
    import itertools
    evenp = [p for p in itertools.permutations(range(4))
             if sum(1 for i in range(4) for j in range(i + 1, 4) if p[i] > p[j]) % 2 == 0]
    seen = set()
    for p in evenp:
        for sg in range(8):
            vals = [Z, fmul(HALF, F(-1 if sg & 1 else 1)), fmul(HALF, fmul(F(-1 if sg & 2 else 1), PHI)),
                    fmul(HALF, fmul(F(-1 if sg & 4 else 1), PHIi))]
            v = [vals[p[i]] for i in range(4)]
            fnz = next(x for x in v if not fz(x))
            if fev(fnz, 5 ** .5, 0).real < 0: v = [fneg(x) for x in v]
            key = tuple(v)
            if key not in seen: seen.add(key); vecs.append(v)
    say('  H_4 root lines:', len(vecs)); assert len(vecs) == 60
    H4g = [to_int(refl(v)) for v in vecs]
    elH, ixH = closure(H4g); say('  W(H_4) order:', len(elH)); assert len(elH) == 14400
    gH = None
    for i in range(len(elH)):
        X = elH[i]; tr4 = X[0, 0] + X[1, 1] + X[2, 2] + X[3, 3]
        if tr4[0] == -2 * DEN and not tr4[1:].any():
            X3 = bmul(bmul(X[None], X), X)[0]
            if (X3 == elH[0]).all(): gH = X; break
    say('  g in H_4 of order 3, trace -2 (eigenvalues w,w,w^-1,w^-1): found')
    W = to_int(diag_F(OMEGA, OMEGA, OMEGA, OMEGA))
    x1 = bmul(W[None], gH)[0]
    gi = bmul(gH[None], gH)[0]; Wi = bmul(W[None], W)[0]; x2 = bmul(Wi[None], gi)[0]
    random.seed(11)
    while True:
        rs = random.sample(range(60), 4)
        e4, _ = closure([H4g[i] for i in rs], limit=14500)
        if e4 is not None and len(e4) == 14400: break
    gens = [H4g[i] for i in rs] + [x1, x2]
    elB, ixB = closure(gens, limit=50000); say('  group generated by the 10 local monodromies: order', len(elB))
    assert len(elB) == 43200
    GB = Grp(elB, ixB, 4, PL2, 'H4xmu3', hF=eye_F(4))
    ra, rb, rc, rd = [GB.index[H4g[i].tobytes()] for i in rs]
    X1, X2 = GB.index[x1.tobytes()], GB.index[x2.tobytes()]
    startB = [ra, ra, rb, rb, rc, rc, rd, rd, X1, X2]
    tr = [sum(np.array(GB.elems[i][j, j]) for j in range(4)) for i in range(len(elB))]
    trF = [tuple(Fr(int(c), DEN) for c in q) for q in tr]
    for aut in (fgal, fconj, lambda q: fgal(fconj(q))):
        assert any(aut(q) != q for q in trF)
    say('  character field = Q(sqrt5, sqrt-3) (exact); sum|chi|^2/|G| =',
        sum(fmul(q, fconj(q))[0] for q in trF) / len(elB))
    say('  dim fixed spaces of x1, x2:', GB.dfix(X1), GB.dfix(X2), '; orders', GB.order(X1), GB.order(X2))
    m, cw = cw_data(GB, startB); say('  start tuple (ra,ra,rb,rb,rc,rc,rd,rd,x1,x2); m =', m)
    for c in cw: say('   ', *c)
    say('  [%.0fs]' % (time.time() - T0))
    stB = study(GB, startB, 250, 30, trees10, 2, 8, per_tuple=30, brute=None, label='H4xmu3, plain braid walks (<=30 moves) from the start tuple')
    stB = study(GB, startB, 0, 8, trees10, 2, 8, per_tuple=1430, brute=None, budget=BUDGET_B, pool_min=6,
                label='H4xmu3, hill-climbing braid walks (<=8 moves from pool), all trees, %ds' % BUDGET_B)
    say('  [%.0fs]' % (time.time() - T0))
    exB = exact_check(GB, stB['cases'], 2, 16, True, startB)
    report_exact('H4xmu3', exB)
    say('\n  total time %.0fs' % (time.time() - T0))


def det_class(d):
    """d in Q(sqrt5)^*: its class in F+^* / N(F^*), F = F+(sqrt-3), via the Hilbert symbols (d,-3)_v.
    Returns (signs at the two real places, list of finite primes P != (3) with (d,-3)_P = -1, symbol at (3))."""
    from sympy.ntheory import factorint, sqrt_mod
    a, b = d[0], d[1]; assert d[2] == 0 == d[3]
    L = sp.ilcm(a.denominator, b.denominator); A, B = int(a * L), int(b * L); Nn = A * A - 5 * B * B
    sym = {}
    sgn = [1 if float(a) + float(b) * r > 0 else -1 for r in (5 ** .5, -5 ** .5)]
    def vp(x, p):
        v = 0
        while x % p == 0: x //= p; v += 1
        return v
    for p in sorted(set(factorint(abs(Nn))) | set(factorint(L)) | {5}):
        if p in (2, 3): continue          # 2 splits in F/F+, (3) handled by the product formula
        if p == 5:
            vA = 2 * vp(A, 5) if A else 10 ** 6; vB = 2 * vp(B, 5) + 1 if B else 10 ** 6
            v = min(vA, vB) - 2 * vp(L, 5)
            if v % 2: sym['(sqrt5)'] = -1  # -3 = 2 is a non-square mod 5
        elif p % 5 in (1, 4):
            K = vp(Nn, p) + 2
            for r in sorted(set(x % p for x in sqrt_mod(5, p ** K, all_roots=True))):
                rr = next(x for x in sqrt_mod(5, p ** K, all_roots=True) if x % p == r)
                v = vp((A + B * rr) % p ** K, p) if (A + B * rr) % p ** K else K
                v -= vp(L, p)
                if v % 2 and p % 3 == 2: sym['(%d, sqrt5-%d)' % (p, r)] = -1
        # inert p: residue field F_p^2 contains sqrt(-3): symbol 1
    prod = 1
    for x in sgn: prod *= x
    for x in sym.values(): prod *= x
    return sgn, sorted(sym), prod


def report_exact(name, ex):
    say('  exact (Q-rank of the span of the 7 N_e in Herm_2(F), Fraction arithmetic) for %d distinct (tuple, tree):' % len(ex))
    classes = {}
    for i, rec in enumerate(ex):
        S = [[Z, Z], [Z, Z]]
        for H in rec['Hs']:
            S = [[fadd(S[j][l], H[j][l]) for l in range(2)] for j in range(2)]
        dS = fsub(fmul(S[0][0], S[1][1]), fmul(S[0][1], fconj(S[0][1])))
        pd = all(fev(dS, r, 0).real > 0 and fev(S[0][0], r, 0).real > 0 for r in (5 ** .5, -5 ** .5))
        line = '   #%d numerical %d exact %d, sum N_e pos. def. at both places: %s' % (i, rec['num'], rec['exact'], pd)
        if rec.get('ell') is not None:
            Y, det, sig = rec['Y']
            dc = det_class(det) if not fz(det) else ('degenerate Y, signatures', sig)
            classes.setdefault(str(dc), []).append(i)
            line += '\n      ell = %s | Y signatures %s | det Y = %s | class of det Y in F+*/N(F*): %s' % (
                [str(c) for c in rec['ell']], sig, fstr(det), dc)
        say(line)
        say('      tuple', rec['tup'], ' tree edges (canonical intervals)', rec['tree'])
        say('      braid word from the start tuple (i, +-1), applied left to right:', rec['word'])
        if i < 2:
            for e, H in enumerate(rec['Hs']):
                say('      N_%d = [[%s, %s],[., %s]]' % (e, fstr(H[0][0]), fstr(H[0][1]), fstr(H[1][1])))
    if classes:
        say('  GL_2(F) x Q^* classes of Y (ell = Tr tr(Y .)) among these rank-7 cases (nondegenerate Y: signatures + det class, Landherr):', len(classes))
        for c, l in classes.items(): say('    ', c, '<- cases', l)


if __name__ == '__main__':
    main()
