# Check: on an abelian variety, with at = sum_i A_i dz_i and the A_i graded-central (odd), contraction identities
#   kappa-part: iota_i(at^{q+1}/(q+1)!) = iota_i(at) * at^q/q!
#   pi-part:    iota_j iota_i(at^{q+2}/(q+2)!) = (iota_j iota_i (at^2/2)) * at^q/q!
# hold in the free supercommutative algebra on odd A_1..A_n, dz_1..dz_n.  These give sigma o ev = Xi from Huang Thm A.
from fractions import Fraction as Fr
from math import factorial
n = 4
gens = [('A', i) for i in range(n)] + [('z', i) for i in range(n)]
idx = {g: k for k, g in enumerate(gens)}
def mul(x, y):
    o = {}
    for a, c in x.items():
        for b, d in y.items():
            if set(a) & set(b): continue
            w = list(a + b); s = 1
            for i in range(len(w)):            # bubble sort, odd generators anticommute
                for j in range(len(w) - 1 - i):
                    if w[j] > w[j+1]: w[j], w[j+1] = w[j+1], w[j]; s = -s
            k = tuple(w); o[k] = o.get(k, 0) + s*c*d
    return {k: v for k, v in o.items() if v}
def add(*xs):
    o = {}
    for x in xs:
        for k, v in x.items(): o[k] = o.get(k, 0) + v
    return {k: v for k, v in o.items() if v}
sc = lambda c, x: {k: c*v for k, v in x.items() if c*v}
def iota(i, x):                                # odd derivation, iota(dz_i)=1
    o = {}
    zi = idx[('z', i)]
    for k, v in x.items():
        if zi in k:
            p = k.index(zi); s = (-1)**p
            kk = k[:p] + k[p+1:]; o[kk] = o.get(kk, 0) + s*v
    return {k: v for k, v in o.items() if v}
at = add(*[mul({(idx[('A', i)],): Fr(1)}, {(idx[('z', i)],): Fr(1)}) for i in range(n)])
def pw(x, k):
    o = {(): Fr(1)}
    for _ in range(k): o = mul(o, x)
    return o
for q in range(0, 3):
    P = sc(Fr(1, factorial(q)), pw(at, q))
    for i in range(n):
        assert iota(i, sc(Fr(1, factorial(q+1)), pw(at, q+1))) == mul(iota(i, at), P)
        for j in range(n):
            lhs = iota(j, iota(i, sc(Fr(1, factorial(q+2)), pw(at, q+2))))
            rhs = mul(iota(j, iota(i, sc(Fr(1, 2), pw(at, 2)))), P)
            assert lhs == rhs, (q, i, j)
# The identities use that the A_i are odd and graded-central (they lie in the image of HH^1); the trace is linear and commutes with iota, so it is not modelled.
print("S1-from-S2 contraction identities: PASS (n=4, q=0..2)")
