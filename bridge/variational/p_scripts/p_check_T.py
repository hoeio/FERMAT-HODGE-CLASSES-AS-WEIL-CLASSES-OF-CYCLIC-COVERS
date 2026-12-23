"""Symbolic check of the operator T_N on wedge^2 (Lemma 2 of p_window_proof.md).
Real model: V1 = <e1..e4>, V2 = <e5..e8>, Theta1 = e12+e34, Theta2 = e56+e78, w_i = Theta_i^2/2,
N = x1 w1 + x2 w2 + b Theta1 Theta2,  <T(u), eta> = int N ^ (i_u N) ^ eta  with int e^{1..8} = 1
(on a lattice with int w1 w2 = I the operator is I times this one).  Exit 0 on success."""
import sympy as sp
from itertools import combinations
x1, x2, b = sp.symbols('x1 x2 b')
def sign(a, c):
    a >>= 1; n = 0
    while a:
        n += bin(a & c).count("1"); a >>= 1
    return -1 if n & 1 else 1
def wedge(x, y):
    out = {}
    for ma, ca in x.items():
        for mb, cb in y.items():
            if ma & mb: continue
            out[ma | mb] = out.get(ma | mb, 0) + sign(ma, mb)*ca*cb
    return out
def bit(*idx): return sum(1 << (i-1) for i in idx)
T1 = {bit(1, 2): 1, bit(3, 4): 1}; T2 = {bit(5, 6): 1, bit(7, 8): 1}
w1 = {bit(1, 2, 3, 4): 1}; w2 = {bit(5, 6, 7, 8): 1}
N = {}
for c, f in ((x1, w1), (x2, w2), (b, wedge(T1, T2))):
    for m, v in f.items(): N[m] = N.get(m, 0) + c*v
pairs = [bit(i, j) for i, j in combinations(range(1, 9), 2)]
def contract(u):                       # i_{e_i ^ e_j} N as a 2-form
    return {m ^ u: c*sign(u, m ^ u) for m, c in N.items() if m & u == u}
T = sp.zeros(28, 28)
for a, u in enumerate(pairs):
    Nu = wedge(N, contract(u))
    for r, eta in enumerate(pairs):
        T[r, a] = sp.expand(wedge(Nu, {eta: 1}).get(255, 0))
def vec(d): return sp.Matrix([d.get(p, 0) for p in pairs])
P1 = vec({bit(1, 2): 1, bit(3, 4): 1}); P2 = vec({bit(5, 6): 1, bit(7, 8): 1})
# (1) on <Pi1, Pi2>:  eigenvalues (sqrt(x1 x2) +- 2b)^2
assert sp.expand(T*P1 - ((x1*x2 + 4*b**2)*P1 + 4*b*x1*P2)) == sp.zeros(28, 1)
assert sp.expand(T*P2 - ((x1*x2 + 4*b**2)*P2 + 4*b*x2*P1)) == sp.zeros(28, 1)
# (2) primitive part of wedge^2 V_i : scalar eps * x1 x2
prim = [{bit(1, 3): 1}, {bit(1, 4): 1}, {bit(2, 3): 1}, {bit(2, 4): 1}, {bit(1, 2): 1, bit(3, 4): -1},
        {bit(5, 7): 1}, {bit(5, 8): 1}, {bit(6, 7): 1}, {bit(6, 8): 1}, {bit(5, 6): 1, bit(7, 8): -1}]
epss = set()
for d in prim:
    v = vec(d); k = [i for i in range(28) if v[i] != 0][0]
    lam = sp.expand((T*v)[k]/v[k]); assert sp.expand(T*v - lam*v) == sp.zeros(28, 1)
    epss.add(sp.simplify(lam/(x1*x2)))
assert len(epss) == 1 and list(epss)[0] in (1, -1)
# (3) V1 (x) V2 : scalar eps' * b^2
epm = set()
for i in range(1, 5):
    for j in range(5, 9):
        v = vec({bit(i, j): 1}); lam = sp.expand((T*v)[pairs.index(bit(i, j))])
        assert sp.expand(T*v - lam*v) == sp.zeros(28, 1); epm.add(sp.simplify(lam/b**2))
assert len(epm) == 1 and list(epm)[0] in (1, -1)
print("T on <Pi1,Pi2>: [[x1x2+4b^2, 4b x2],[4b x1, x1x2+4b^2]]; on primitive: %s*x1*x2; on V1(x)V2: %s*b^2"
      % (list(epss)[0], list(epm)[0]))
print("T-OPERATOR CHECK PASSED")
