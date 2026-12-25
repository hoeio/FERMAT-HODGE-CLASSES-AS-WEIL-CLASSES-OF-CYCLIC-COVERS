#!/usr/bin/env python3
"""Paper 51 sections 7.1 and 7.3-7.4 tested on an actual lattice (Lemmas 3, 4, 5).  Reuses the forms, Phi and N of
q_p51_sec67_orlov.py (own code); adds a real period (tau = 0.31 + 1.17 i per curve) and checks numerically:
  a. Lambda = 15 theta + theta^ is integral of type (1,1,1,1,15,15,15,15), of type (1,1) and positive;
  b. eta is rational, commutes with the complex structure, eigenvalue multiplicities (4,4) on H^{1,0};
     Lambda(eta v, eta w) = 15 Lambda(v,w); an eta-stable rational Lambda-isotropic 8-space exists (split type);
  c. Lemma 3 at FINITE t: with F_t = e^{tN}F, kappa(G), Lambda and eta stay Hodge for t = 0.05 and 0.4(1+i)/2, to
     rounding error, and Lambda stays positive for the small t.  Controls that must fail: c_1(G) along the same curve,
     and kappa(G) along a random direction;
  d. Lemma 5: the tangents preserving kappa(G), Lambda and eta form a linear space containing N; its dimension.
A class in Lambda^{2p} H^1 has type (p,p) iff the derivation induced by the complex structure J kills it."""
import contextlib
import io
import itertools
import random
from fractions import Fraction as Fr

import numpy as np

with contextlib.redirect_stdout(io.StringIO()):
    import q_p51_sec67_orlov as O

XA, YA, XS, YS = O.XA, O.YA, O.XS, O.YS
GEN = [O.bit(i, s) for i in range(4) for s in (XA, YA, XS, YS)]       # 16 generators of H^1(Y, C)
POS = {b: k for k, b in enumerate(GEN)}
random.seed(7); rs = np.random.RandomState(7)

# ---- real structure.  Curve i: C/(Z + tau Z), lattice classes p, q (dual to 1, tau), dz = p + tau q.
# theta = x y must be the positive generator p q of H^2(E, Z):  dz ^ dzbar = (taubar - tau) p q, so x = dz,
# y = dzbar / (taubar - tau).  H^1(X^) = dual space, with dual basis P, Q of p, q.
tau = 0.31 + 1.17j
c = tau.conjugate() - tau
A = np.array([[1, tau], [1 / c, tau.conjugate() / c]])                 # rows x, y in terms of p, q
Ad = np.linalg.inv(A).T                                                # rows x*, y* in terms of P, Q
B = np.zeros((16, 16), complex)                                        # rows: GEN in the lattice basis p,q,P,Q
for i in range(4):
    B[4 * i:4 * i + 2, 4 * i:4 * i + 2] = A
    B[4 * i + 2:4 * i + 4, 4 * i + 2:4 * i + 4] = Ad
assert abs(A[0, 0] * A[1, 1] - A[0, 1] * A[1, 0] - 1) < 1e-12            # x ^ y = p ^ q


def two(f):                                                            # 2-form -> antisymmetric matrix in the lattice basis
    M = np.zeros((16, 16), complex)
    for k, v in f.items():
        a, b = [POS[g] for g in range(24) if k >> g & 1]
        M[a, b] += float(v); M[b, a] -= float(v)
    return B.T @ M @ B


T10 = [POS[b] for b in GEN if b % 6 in (XA, YS)]
T01 = [POS[b] for b in GEN if b % 6 in (YA, XS)]
Nm = np.zeros((16, 16), complex)                                       # N on GEN coordinates, as rows: gen -> sum
for b, im in O.N.items():
    for k, v in im.items():
        Nm[POS[b], POS[k.bit_length() - 1]] = float(v)


def Jt(t, N):
    """complex structure (acting on H^1 in GEN coordinates, row convention) with H^{1,0} = e^{tN} F"""
    F = (np.eye(16) + t * N)[T10] @ B                                  # rows in the lattice basis
    M = np.vstack([F, F.conj()])
    J = np.linalg.solve(M, np.diag([1j] * 8 + [-1j] * 8) @ M)          # row vectors v -> v J
    assert np.allclose(J.imag, 0, atol=1e-9) and np.allclose(J @ J, -np.eye(16), atol=1e-8)
    return B @ J @ np.linalg.inv(B)


def defect(f, J):
    """max coefficient of the derivation induced by J on the form f (0 iff every component is of type (p,p))"""
    out = {}
    for a in range(16):
        ia = O.iota(f, GEN[a])
        for b in range(16):
            if abs(J[a, b]) > 1e-12:
                for k, v in O.mul({1 << GEN[b]: 1.0}, ia).items():
                    out[k] = out.get(k, 0) + J[a, b] * complex(v)
    return max([abs(v) for v in out.values()] + [0.0]) / max(abs(complex(v)) for v in f.values())


# ---- a. Lambda ----
Lam = O.Lam(15)
L = two(Lam)
assert np.allclose(L, np.round(L.real)), "Lambda is not integral"
D = sorted(int(round(x)) for x in np.sqrt(np.linalg.eigvals(L.real.T @ L.real).real))
Li = np.round(L.real).astype(int)
off = Li - np.vstack([np.hstack([Li[4*i:4*i+4, 4*j:4*j+4] * (i == j) for j in range(4)]) for i in range(4)])
assert not off.any() and all(sorted(abs(Li[4*i:4*i+4, 4*i:4*i+4][Li[4*i:4*i+4, 4*i:4*i+4] > 0])) == [1, 15] for i in range(4))


def polar(J, M):
    """eigenvalues of E(Jv, w) for the 2-form M.  J acts on H^1 by rows, so on H_1 by columns: E(Jv,w) = v^T Jl^T M w.
    For a (1,1) class this matrix is symmetric; that is asserted."""
    H = (np.linalg.inv(B) @ J @ B).real.T @ M.real
    assert np.abs(H - H.T).max() < 1e-7, "E(Jv,w) is not symmetric"
    return np.linalg.eigvalsh((H + H.T) / 2)


J0 = Jt(0, Nm)
thX = two(O.add(*[O.th(i, XA, YA) for i in range(4)])).real            # theta on X is ample: it fixes the sign
s0 = polar(J0, thX)
sign = 1 if s0.max() > 1e-9 and s0.min() > -1e-9 else -1
assert min(sign * s0) > -1e-9
ev0 = sign * polar(J0, L)
assert defect(Lam, J0) < 1e-9 and ev0.min() > 0
print("a. Lambda: integral, type (1^4, 15^4), (1,1), positive (smallest eigenvalue %.3f): PASS" % ev0.min())
Lneg = two(O.add(*[O.add(O.sc(O.th(i, XA, YA), Fr(15)), O.sc(O.th(i, XS, YS), Fr(-1))) for i in range(4)])).real
evn = sign * polar(J0, Lneg)
assert evn.min() < 0
print("   control: 15 theta - theta^ is indefinite")

# ---- b. eta ----
good = []
for sg in (1, -1):
    e = O.eta(sg)
    E = np.zeros((16, 16), complex)
    for b, im in e.items():
        for k, v in im.items():
            E[POS[b], POS[k.bit_length() - 1]] = float(v)
    El = np.linalg.inv(B) @ E @ B
    assert np.allclose(El, np.round(El.real)) and np.allclose(E @ E, -15 * np.eye(16))
    assert np.allclose(E @ J0, J0 @ E) and np.allclose(E @ Nm, Nm @ E)
    tr = np.trace(E[np.ix_(T10, T10)])
    assert abs(tr) < 1e-9                                              # +-sqrt(-15) equally often on H^{1,0}
    # Lambda lives on H_1; El acts on H^1 by rows, hence on H_1 by columns: Lambda(eta v, eta w) = v^T El^T L El w
    assert np.allclose(El.T @ L.real @ El, 15 * L.real)
    good.append(np.round(El.real).astype(int))
E1 = good[0]
# H_1 basis order per curve: duals of p, q, P, Q.  U = span of the first vectors e_i (dual to p_i) and their eta-images
U = np.zeros((16, 8), int)
for i in range(4):
    U[4 * i, i] = 1
U[:, 4:] = E1 @ U[:, :4]
assert np.linalg.matrix_rank(U) == 8 and np.linalg.matrix_rank(np.hstack([U, E1 @ U])) == 8 and not (U.T @ Li @ U).any()
print("b. eta: rational, Hodge, multiplicities (4,4), Lambda(eta,eta) = 15 Lambda, commutes with N;")
print("   an eta-stable rational Lambda-isotropic subspace of dimension 8 = half of 16 exists, so the type is split: PASS")

# ---- c. Lemma 3 at finite t ----
n = 5
Gf = O.sc(O.Phi(O.chF1, O.mul(O.chV, O.exp(O.sc(O.thS, Fr(-n)))), range(4)), -1)
r = Gf[0]
c1 = {k: v for k, v in Gf.items() if bin(k).count('1') == 2}
kap = O.mul(Gf, O.exp(O.sc(c1, -1 / r)))
degs = sorted({bin(k).count('1') // 2 for k in kap})
flt = lambda f: {k: float(v) for k, v in f.items()}
R = np.zeros((16, 16), complex)
R[np.ix_(T10, T01)] = (rs.randn(8, 8) + 1j * rs.randn(8, 8))
R *= np.abs(Nm).max() / np.abs(R).max()
for t in (0.05, 0.2 + 0.2j):
    J = Jt(t, Nm)
    dk = max(defect(flt({k: v for k, v in kap.items() if bin(k).count('1') == 2 * p}), J) for p in degs if p)
    dl, dc, dr = defect(flt(Lam), J), defect(flt(c1), J), defect(flt({k: v for k, v in kap.items() if bin(k).count('1') == 4}), Jt(t, R))
    ev = sign * polar(J, L)
    com = np.abs(E @ J - J @ E).max()
    print(f"c. t = {t}: defect of kappa_p (p in {degs[1:]}) {dk:.1e}, Lambda {dl:.1e}, eta {com:.1e}; "
          f"controls: c_1(G) {dc:.2f}, kappa_2 along a random direction {dr:.2f}; smallest eigenvalue of Lambda {ev.min():.3f}")
    assert dk < 1e-8 and dl < 1e-9 and com < 1e-8 and dc > 1e-3 and dr > 1e-3
    if t == 0.05:
        assert ev.min() > 0

# ---- d. the linear space of Lemma 5 ----
P = (1 << 61) - 1
p10 = [b for b in GEN if b % 6 in (XA, YS)]; p01 = [b for b in GEN if b % 6 in (YA, XS)]
EL = [(p, q) for p in p10 for q in p01]
e = O.eta(1)
vec = {name: [] for name in ('kappa', 'Lambda', 'eta')}
for p, q in EL:
    Np = {p: {1 << q: Fr(1)}}
    vec['kappa'].append({('k', k): v for k, v in O.deriv(Np, kap).items()})
    vec['Lambda'].append({('l', k): v for k, v in O.deriv(Np, Lam).items()})
    full = {b: Np.get(b, {}) for b in GEN}
    vec['eta'].append({('e', b, k): v for b in GEN for k, v in
                       O.add(O.linmap(full, e[b]), O.sc(O.linmap(e, full[b]), -1)).items()})
dim = lambda *names: 64 - O.rank([{str(k): v for d in ds for k, v in d.items()} for ds in zip(*[vec[x] for x in names])])
print("d. dimensions of the linear Hodge loci in the 64-dimensional chart: kappa %d, Lambda %d, Lambda+eta %d, all three %d"
      % (dim('kappa'), dim('Lambda'), dim('Lambda', 'eta'), dim('kappa', 'Lambda', 'eta')))
assert dim('Lambda') == 36 and dim('Lambda', 'eta') == 16 and dim('kappa', 'Lambda', 'eta') >= 1
assert O.deriv(O.N, kap) == {} and O.deriv(O.N, Lam) == {}
print("ALL ASSERTIONS PASS")
