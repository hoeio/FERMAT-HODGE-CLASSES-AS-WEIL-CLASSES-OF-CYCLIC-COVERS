"""Clifford pairing M(x,xi) = int v^vee i_x(xi v) on B: invariant under e^gamma, but equal to (chi/2) id (no new information)."""
import sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "s_scripts"))
from s_search import *
FULLM = 255
def contract(j, x):
    out = {}
    for m, c in x.items():
        if m >> j & 1:
            s = (-1)**bin(m & ((1 << j) - 1)).count("1"); out[m ^ (1 << j)] = out.get(m ^ (1 << j), Fr(0)) + s*c
    return {m: c for m, c in out.items() if c}
def integ(Mo, x): return x.get(FULLM, Fr(0)) * Mo.orient
def Mmat(Mo, v):
    vd = dual(v)
    return [[integ(Mo, rw(vd, rw({1 << k: Fr(1)}, contract(j, v)))) for k in range(8)] for j in range(8)]
random.seed(3)
D = 21; A = Alg(D); isq = A.inv(F(0, 1)); q = F(Fr(5, 2), Fr(1, 2))
T = TModel(Model(D, OF_basis(D), [isq, isq], q), [isq, isq]); Mo = T.Mo
if __name__ == "__main__":
    for trial in range(3):
        b = Fr(random.randint(-5, 5), random.randint(1, 4)); m = (Fr(random.randint(-5, 5), 2), Fr(random.randint(-3, 3), 2))
        a = random.choice([0, 0, 1])
        v = T.v(a, b, m); M0 = Mmat(Mo, v)
        g = {mk: Fr(random.randint(-3, 3), random.randint(1, 3)) for mk in random.sample([x for x in range(256) if bin(x).count("1") == 2], 6)}
        M1 = Mmat(Mo, rw(expo(g, 1), v))
        print("a=%d b=%s m=%s invariant under e^gamma: %s" % (a, b, m, M0 == M1))
        for r in M0: print("  ", [str(x) for x in r])
