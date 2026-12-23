"""Exact-arithmetic checks for the Fermat -> CM abelian variety step. Python 3.8, stdlib only."""
from fractions import Fraction
from math import gcd
import random

def frac_sum(a, m, t):
    return sum(Fraction((t * x) % m, m) for x in a)

def is_hodge(a, m):
    """a in (Z/m)^(n+2), all a_j != 0, sum = 0; Hodge iff <ta> = (n+2)/2 for every unit t."""
    assert all(x % m for x in a), "zero entry"
    assert sum(a) % m == 0, "sum not 0 mod m"
    half = Fraction(len(a), 2)
    bad = [(t, frac_sum(a, m, t)) for t in range(1, m) if gcd(t, m) == 1 and frac_sum(a, m, t) != half]
    return (not bad), bad

a55 = (1, 31, 81, 91, 71, 55); m55 = 110
a68 = (1, 13, 53, 77, 157, 161, 169, 185); m68 = 204

for name, a, m in (("a55", a55, m55), ("a68", a68, m68)):
    ok, bad = is_hodge(a, m)
    units = sum(1 for t in range(1, m) if gcd(t, m) == 1)
    print(name, "mod", m, "sum =", sum(a), "= %d*m" % (sum(a) // m), "units checked:", units, "HODGE:", ok)
    assert ok, bad

# negative controls (must fail)
controls = [("ctrl_A (1,1,1,1,1,105) mod 110", (1, 1, 1, 1, 1, 105), 110),
            ("ctrl_B a55 perturbed (..,70,56)", (1, 31, 81, 91, 70, 56), 110),
            ("ctrl_C a68 perturbed (..,170,184)", (1, 13, 53, 77, 157, 161, 170, 184), 204)]
for name, a, m in controls:
    ok, bad = is_hodge(a, m)
    print(name, "HODGE:", ok, "| first failing t, value:", bad[0] if bad else None)
    assert not ok
# positive control: trivially Hodge (pairs a,-a)
assert is_hodge((1, 109, 3, 107, 7, 103), 110)[0]

# Fermat curve characters: a=(a0,a1,a2), a_i != 0 mod m, sum 0.
# (i) count = (m-1)(m-2) = 2g; (ii) order d = m/gcd(m,a0,a1,a2) is always >= 3 (so Q(zeta_d) is CM);
# (iii) sum over Galois orbits of phi(d) = 2g (rank-one over product of cyclotomic fields);
# (iv) each orbit is closed under a -> -a and exactly half its members have <a> = 1 (type (1,0)).
def phi(d):
    return sum(1 for t in range(1, d + 1) if gcd(t, d) == 1)
for m in list(range(1, 61)) + [110, 204]:
    chars = [(a, b, (-a - b) % m) for a in range(1, m) for b in range(1, m) if (a + b) % m]
    assert len(chars) == (m - 1) * (m - 2)
    seen = set(); tot = 0
    for c in chars:
        if c in seen:
            continue
        d = m // gcd(m, gcd(c[0], gcd(c[1], c[2])))
        assert d >= 3, (m, c)
        orb = {tuple((t * x) % m for x in c) for t in range(1, m) if gcd(t, m) == 1}
        assert len(orb) == phi(d)
        assert sum(1 for o in orb if sum(o) == m) * 2 == len(orb)
        seen |= orb; tot += phi(d)
    assert tot == (m - 1) * (m - 2)
print("Fermat curve H^1 character checks OK for m = 1..60, 110, 204 (count, d>=3, orbit sizes, CM-type balance)")

# Shioda-Katsura map lands on X^{r+s}_m: with X_i = x_i^m, Y_j = y_j^m, eps^m = -1,
# sum_i X_i*Y_{s+1} + (-1)*X_{r+1}*sum_j Y_j = 0 whenever X_{r+1} = -sum X_i, Y_{s+1} = -sum Y_j.
random.seed(0)
for _ in range(1000):
    r, s = random.randint(1, 5), random.randint(1, 5)
    X = [random.randint(-99, 99) for _ in range(r + 1)]; Xl = -sum(X)
    Y = [random.randint(-99, 99) for _ in range(s + 1)]; Yl = -sum(Y)
    assert sum(x * Yl for x in X) - Xl * sum(Y) == 0
print("Shioda-Katsura map identity OK")
