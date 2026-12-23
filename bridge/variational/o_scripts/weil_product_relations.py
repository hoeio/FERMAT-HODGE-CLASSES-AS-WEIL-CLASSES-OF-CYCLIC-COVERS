#!/usr/bin/env python3
"""Explicit relations among products of Weil classes in H^8 of the quartic eightfold.

From the ranks in weil_middle_gram.py:  Sym^2(W_K) (dim 10) -> H^8 has image Z of dim 6, so a
4-dimensional kernel, and Z meets U = image of Sym^4(NS) in dimension 2.  Here we compute both
EXPLICITLY, as kernels of the linear map
     Q^10 (+) Q^5  ->  wedge^8,     (a_ij, b_m)  |->  sum a_ij w_i w_j  -  sum b_m theta-mon_m
and identify them with K-arithmetic.

Prediction from the embedding picture (o_weil_intersection.md section 7):
  w_c w_c' has component sigma(c) tau(c') + tau(c) sigma(c') on det_sigma det_tau (sigma != tau).
  * a combination of products VANISHES iff all 6 components vanish;
  * it is LEFSCHETZ (lies in U) iff its components on the 4 NON-conjugate pairs {sigma, tau},
    tau != sigma-bar, vanish.  Then it is a combination of the two classes det_rho det_rhobar,
    one per real place rho of K^+, i.e. of theta_rho^4, the 4th powers of the two eigen-divisors.
"""
from fractions import Fraction as F
from itertools import combinations_with_replacement as cwr
import sympy as sp
from weil_intersections import CMquart, WeilData, wedge
from weil_middle_gram import mono

Kf = CMquart(33, 3, 0); W = WeilData(Kf, 4); N = W.N
th = [W.theta(u) for u in Kf.plus_basis()]; wb = [W.weil(c) for c in Kf.basis()]
pairs = list(cwr(range(4), 2))
cols = [wedge(wb[i], wb[j]) for i, j in pairs] + [mono(th, (a, 4-a)) for a in range(5)]
keys = sorted(set().union(*[c.keys() for c in cols]))
M = sp.Matrix([[c.get(k, 0) for c in cols] for k in keys])
ker = M.nullspace()
print(f"kernel of (Sym^2 W (+) Sym^4 NS) -> H^8 has dimension {len(ker)}  (expected 10 + 5 - 9 = 6)")
assert len(ker) == 6
# split: vectors with b = 0 are genuine relations among Weil products; the rest give Weil = Lefschetz
Kb = sp.Matrix.hstack(*ker)
relW = Kb[10:, :].nullspace()          # combinations of kernel vectors with zero theta-part
pure = [Kb * v for v in relW]
print(f"  relations sum a_ij w_i w_j = 0 :  {len(pure)}   (expected 4)")
names = [f"w{['1','s','t','st'][i]}*w{['1','s','t','st'][j]}" for i, j in pairs]
for v in pure:
    v = v / max(abs(x) for x in v if x != 0)
    print("     0 = " + " + ".join(f"({sp.nsimplify(v[k])}) {names[k]}" for k in range(10) if v[k] != 0))
assert len(pure) == 4
# Lefschetz identities: the kernel modulo the pure relations, dimension 2
print("  identities  (Weil product) = (polynomial in divisors), modulo the pure relations:")
lef = [k for k in ker if any(k[10 + m] != 0 for m in range(5))]
# reduce to 2 independent ones mod the pure relations
basis = sp.Matrix.hstack(*pure)
chosen = []
for k in lef:
    trial = sp.Matrix.hstack(basis, *chosen, k)
    if trial.rank() > basis.rank() + len(chosen): chosen.append(k)
print(f"     number of independent identities: {len(chosen)}   (expected 2)")
assert len(chosen) == 2
tn = [f"t1^{a} ts^{4-a}" for a in range(5)]
for k in chosen:
    lhs = " + ".join(f"({sp.nsimplify(k[i])}) {names[i]}" for i in range(10) if k[i] != 0)
    rhs = " + ".join(f"({sp.nsimplify(k[10+m])}) {tn[m]}" for m in range(5) if k[10+m] != 0)
    print(f"     {lhs}\n         = {rhs}")

# ---- check against the embedding prediction, exactly, in K-arithmetic ----
# embeddings of K = Q(s,t), s^2=33, t^2=-3:  (s,t) -> (+-sqrt33, +-i sqrt3);  conj: t -> -t
s33, t3 = sp.sqrt(33), sp.I*sp.sqrt(3)
emb = {'1': (s33, t3), '1b': (s33, -t3), '2': (-s33, t3), '2b': (-s33, -t3)}
def ev(e, b):   # value of basis element b (0..3 = 1,s,t,st) at embedding e
    s, t = emb[e]; return [1, s, t, s*t][b]
nonconj = [('1','2'), ('1','2b'), ('1b','2'), ('1b','2b')]
conj = [('1','1b'), ('2','2b')]
def comp(a, pr):  # component of sum a_ij w_i w_j on det_sigma det_tau
    sg, tu = pr
    return sp.simplify(sum(a[k] * (ev(sg, i)*ev(tu, j) + ev(tu, i)*ev(sg, j)) for k, (i, j) in enumerate(pairs)))
for v in pure:
    assert all(comp(list(v[:10]), pr) == 0 for pr in nonconj + conj)
for k in chosen:
    a = list(k[:10])
    assert all(comp(a, pr) == 0 for pr in nonconj), "Lefschetz identity has a non-conjugate component"
    assert any(comp(a, pr) != 0 for pr in conj)
print("  embedding prediction: pure relations kill all 6 components; Lefschetz identities kill exactly the")
print("  4 non-conjugate ones and survive on the 2 conjugate pairs  ->  CONFIRMED")
print("ALL ASSERTIONS PASS")
