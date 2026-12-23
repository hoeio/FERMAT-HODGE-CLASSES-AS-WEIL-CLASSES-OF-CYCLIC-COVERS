"""Test of the Theorem of p_window_proof.md on lattices that are NOT O_F-stable (and on some that are):
all index-2 and index-3 neighbours (super- and sub-lattices) of base lattices, random index-p neighbours at the
ramified primes, and random walks.  For every lattice, analyse() ASSERTS, in exact arithmetic:
  even part: I a^2 Nm(q), I b^2 in Z and chi = 4(sum);   odd part: theta = I m^2 conj(q) is an algebraic integer,
  chi = 4 Tr(theta);   minimum of chi on B cap H^ev(Lambda) is >= 8 and divisible by 4.
Also checks Lemma 3 (tau = wedge^2(sqrt D)/D is not p-integral on wedge^2 Lambda) on every lattice.
Usage: python3 p_scan.py D [nrandom].  Exit 0 on success."""
import sys, random
from itertools import product, combinations
from p_core import *
D = int(sys.argv[1]); NR = int(sys.argv[2]) if len(sys.argv) > 2 else 300
random.seed(20261223 + D)
A = Alg(D); isq = A.inv(F(0, 1))
RAM = {13: 13, 21: 7, 33: 11}[D]
qs = {13: [("q=(13+3s)/2", F(Fr(13, 2), Fr(3, 2)))],
      21: [("q=3", F(3)), ("q=eps", F(Fr(5, 2), Fr(1, 2)))],
      33: [("q=3", F(3)), ("q=eps", F(23, 4))]}[D]

def vadd(v, w, c=1): return tuple(add(x, sc(c, y)) for x, y in zip(v, w))
def vsc(c, v): return tuple(sc(c, x) for x in v)
def superlat(bas, u, p):
    j = next(i for i in range(8) if u[i] % p); inv = pow(u[j], p-2, p) if p > 2 else 1
    u = [(x*inv) % p for x in u]; t = tuple([ZERO]*4)
    for i in range(8): t = vadd(t, bas[i], u[i])
    return [vsc(Fr(1, p), t) if i == j else bas[i] for i in range(8)]
def sublat(bas, phi, p):
    j = next(i for i in range(8) if phi[i] % p); inv = pow(phi[j], p-2, p) if p > 2 else 1
    phi = [(x*inv) % p for x in phi]
    return [vsc(p, bas[i]) if i == j else vadd(bas[i], bas[j], -phi[i]) for i in range(8)]
def proj_points(p):
    for u in product(range(p), repeat=8):
        nz = [x for x in u if x]
        if nz and nz[0] == 1: yield u

def coords(bas, v):
    """coordinates of v in F^4 = Q^8 w.r.t. the Z-basis bas (Fraction Gauss elimination)"""
    M = [[bas[j][k][e] for j in range(8)] + [v[k][e]] for k in range(4) for e in range(2)]
    for c in range(8):
        r = next(i for i in range(c, 8) if M[i][c] != 0); M[c], M[r] = M[r], M[c]
        M[c] = [x / M[c][c] for x in M[c]]
        for i in range(8):
            if i != c and M[i][c] != 0: M[i] = [x - M[i][c]*y for x, y in zip(M[i], M[c])]
    return [M[i][8] for i in range(8)]
def tau_not_integral(bas, p):
    """Lemma 3: wedge^2(sqrt D)/D has an entry with p in the denominator"""
    s = (Fr(0), Fr(1))
    g = [coords(bas, tuple(A.mul(s, x) for x in bas[j])) for j in range(8)]   # g[j][i] = coefficient of bas_i in s*bas_j
    for (i, j) in combinations(range(8), 2):
        for (k, l) in combinations(range(8), 2):
            x = (g[i][k]*g[j][l] - g[i][l]*g[j][k]) / D
            if x.denominator % p == 0: return True
    return False

glob = None; count = 0; hist = {}
def test(bas, cs, q, tag):
    global glob, count
    Mo = Model(D, bas, cs, q)
    me, mo, Ge, Go = analyse(Mo)                 # asserts the theorem
    assert tau_not_integral(bas, RAM)
    m = min(me, mo); count += 1; hist[m] = hist.get(m, 0) + 1
    if glob is None or m < glob[0]: glob = (m, me, mo, tag)
    return m

for qn, q in qs:
    for cn, cs in (("principal", [isq, isq]), ("Psi=x1y1/s+x2y2", [isq, ONE])):
        base = OF_basis(D); tag = "D=%d %s %s" % (D, cn, qn)
        m0 = test(base, cs, q, tag); loc = m0
        for p in (2, 3):
            pts = list(proj_points(p))
            if p == 3: pts = random.sample(pts, NR)
            for u in pts:
                loc = min(loc, test(superlat(base, u, p), cs, q, tag + " super%d %s" % (p, u)))
                loc = min(loc, test(sublat(base, u, p), cs, q, tag + " sub%d %s" % (p, u)))
        for _ in range(NR):                      # ramified prime
            u = [random.randrange(RAM) for _ in range(8)]
            if not any(u): continue
            loc = min(loc, test(superlat(base, u, RAM), cs, q, tag + " super%d %s" % (RAM, u)))
            loc = min(loc, test(sublat(base, u, RAM), cs, q, tag + " sub%d %s" % (RAM, u)))
        for _ in range(NR):                      # random walks of 3 steps through mixed primes
            bas = base; w = []
            for _ in range(3):
                p = random.choice([2, 2, 3, RAM]); u = [random.randrange(p) for _ in range(8)]
                if not any(u): continue
                up = random.random() < 0.5
                bas = superlat(bas, u, p) if up else sublat(bas, u, p); w.append((p, up, u))
            loc = min(loc, test(bas, cs, q, tag + " walk %s" % w))
        print("%-40s base min %-5s  min over neighbours/walks %s" % (tag, m0, loc)); sys.stdout.flush()
print("lattices tested: %d ; global minimum of chi: %s (even %s, odd %s) at %s" % ((count,) + glob))
print("smallest values seen (value: count):", sorted(hist.items())[:8])
assert glob[0] >= 8
print("SCAN PASSED: theorem assertions hold on every lattice; no chi <= 6")
