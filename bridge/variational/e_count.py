"""Line E: dimension budget for cover sources (Python 3.8, stdlib only).
A. Chevalley-Weil on P^1, checked on Klein's quartic and the icosahedral cover.
B. Primitive Shephard-Todd groups R (rank>=3) and scalar extensions R.mu_k:
   best possible (target dim - Hurwitz dim) for a balanced rank-m source over the character field.
C. Twisted deleted permutation modules S_N x mu_k: the two necessary conditions (i),(ii) of the report.
Group data (degrees, fields) are typed from memory -- see report section 8.
"""
from fractions import Fraction as Fr
from math import gcd
from itertools import combinations_with_replacement as cwr

# ---------- A. Chevalley-Weil ----------
def cw(n, pts):
    """pts: list of eigenvalue-exponent lists (theta in [0,1)) of sigma(g_i).
    Returns (m, h10, h01): m = -2n + sum c_i ; h10 = -n + sum of ages; h01 = same for the dual."""
    c = [sum(1 for t in p if t != 0) for p in pts]
    age = [sum(p) for p in pts]
    aged = [sum((1 - t) for t in p if t != 0) for p in pts]
    m = -2 * n + sum(c)
    h10 = -n + sum(age); h01 = -n + sum(aged)
    assert h10 + h01 == m
    return m, h10, h01

F = Fr
# Klein quartic: PSL(2,7), signature (2,3,7), genus 3, H^{1,0} = one 3-dim irreducible.
k = cw(3, [[0, F(1,2), F(1,2)], [0, F(1,3), F(2,3)], [F(1,7), F(2,7), F(4,7)]])
kb = cw(3, [[0, F(1,2), F(1,2)], [0, F(1,3), F(2,3)], [F(3,7), F(5,7), F(6,7)]])
assert k == (1, 0, 1) and kb == (1, 1, 0), (k, kb)   # sigma + sigma-bar = H^1, genus 3 = 3*1
# A_5, (2,3,5), genus 0: the 3-dim rep (rotations) must not occur.
assert cw(3, [[0, F(1,2), F(1,2)], [0, F(1,3), F(2,3)], [0, F(1,5), F(4,5)]])[0] == 0
# cyclic check: y^5 = x(x-1), 3 branch points (1,1,3)/5, genus 2; character chi^j has m=1.
for j in range(1, 5):
    assert cw(1, [[F(j % 5, 5)], [F(j % 5, 5)], [F(3 * j % 5, 5)]])[0] == 1
# G_34, 20 reflections of order 2: m=8, balanced (4,4); G_27, 10 reflections: (2,2)
assert cw(6, [[0]*5 + [F(1,2)]] * 20) == (8, 4, 4)
assert cw(3, [[0]*2 + [F(1,2)]] * 10) == (4, 2, 2)
print("A. Chevalley-Weil checks pass (Klein quartic, A5 (2,3,5), y^5=x(x-1), G_34 x20, G_27 x10)")

# ---------- abelian fields as (N, H): fixed by H <= (Z/N)^* ----------
def units(N): return [a for a in range(1, N + 1) if gcd(a, N) == 1]
def lcm(a, b): return a * b // gcd(a, b)
def compositum_with_cyclo(fld, k):
    N, H = fld
    M = lcm(N, k)
    Hp = [a for a in units(M) if (a % N if N > 1 else 0) in {h % N if N > 1 else 0 for h in H} and (k == 1 or a % k == 1 % k)]
    deg = len(units(M)) // len(Hp)
    real = (M - 1) in Hp or M <= 2
    return deg, real
Q = (1, [1]); Qi = (4, [1]); Qw = (3, [1]); Qs5 = (5, [1, 4]); Qs7 = (7, [1, 2, 4])
Qw5 = (15, [a for a in units(15) if a % 3 == 1 and a % 5 in (1, 4)])
ST = {  # name: (degrees, field)
 'G23=H3': ([2,6,10], Qs5), 'G24': ([4,6,14], Qs7), 'G25': ([6,9,12], Qw), 'G26': ([6,12,18], Qw),
 'G27': ([6,12,30], Qw5), 'G28=F4': ([2,6,8,12], Q), 'G29': ([4,8,12,20], Qi), 'G30=H4': ([2,12,20,30], Qs5),
 'G31': ([8,12,20,24], Qi), 'G32': ([12,18,24,30], Qw), 'G33': ([4,6,10,12,18], Qw),
 'G34': ([6,12,18,24,30,42], Qw), 'G35=E6': ([2,5,6,8,9,12], Q), 'G36=E7': ([2,6,8,10,12,14,18], Q),
 'G37=E8': ([2,8,12,14,18,20,24,30], Q)}

def order_of(j, L): return L // gcd(j, L)
def min_excess(degs, k):
    """R.mu_k = R o mu_L, L = lcm(k, z), z = |Z(R)|. Elements outside R are zeta*r; the class of zeta
    in mu_L/mu_z = Z/q. Cheapest element of class x: c = n - max a(ord zeta'), zeta' in the class
    (Springer: max dim of a zeta'-eigenspace in R is a(d) = #degrees divisible by d).
    Returns min over generating zero-sum multisets of nonzero classes of sum(c-1), with the multiset."""
    n = len(degs); z = 0
    for d in degs: z = gcd(z, d)
    L = lcm(k, z); q = L // z
    if q == 1: return 0, ()
    a = lambda d: sum(1 for x in degs if x % d == 0)
    cost = {}
    for x in range(1, q):
        best = max(a(order_of(j, L)) for j in range(L) if j % q == x)  # zeta^j, class j mod q
        cost[x] = n - 1 - best
    best = None
    for size in range(2, 5):
        for ms in cwr(range(1, q), size):
            if sum(ms) % q: continue
            g = q
            for x in ms: g = gcd(g, x)
            if g != 1: continue
            tot = sum(cost[x] for x in ms)
            if best is None or tot < best[0]: best = (tot, tuple((x, cost[x] + 1) for x in ms))
    return best

print("\nB. primitive Shephard-Todd groups of rank >= 3 and scalar extensions R.mu_k")
print("   deficit = (target r m^2/4) - (s-3), minimised over even m >= 4; <=0 dominant possible, 1 hypersurface")
print("   %-8s %3s %2s %6s %7s  %s" % ("R", "k", "2r", "excess", "deficit", "best m, s, base, target, outside elements (class,c)"))
rows = []
for name, (degs, fld) in ST.items():
    n = len(degs)
    for k in [1, 3, 4, 5, 6, 7, 8, 9, 10, 12, 15, 20, 24]:
        deg, real = compositum_with_cyclo(fld, k)
        if real or deg > 8: continue
        if k > 1 and compositum_with_cyclo(fld, 1) == (deg, real) and min_excess(degs, k)[0] == 0: continue
        r = deg // 2
        ex, ms = min_excess(degs, k)
        cand = []
        for m in range(4, 21, 2):
            s = 2 * n + m - ex; tgt = r * m * m // 4
            cand.append((tgt - (s - 3), m, s, s - 3, tgt))
        d, m, s, base, tgt = min(cand)
        rows.append((d, name, k, deg))
        if d <= 3:
            print("   %-8s %3d %2d %6d %7d  m=%d s=%d base=%d target=%d %s" % (name, k, deg, ex, d, m, s, base, tgt, ms))
print("   dominant-possible (deficit<=0), any CM degree :", sorted((nm, k, dg) for d, nm, k, dg in rows if d <= 0))
print("   hypersurface (deficit=1)                      :", sorted((nm, k, dg) for d, nm, k, dg in rows if d == 1))
print("   CM degree >= 4 with deficit <= 0              :", sorted((nm, k, dg) for d, nm, k, dg in rows if d <= 0 and dg >= 4))
assert not [1 for d, nm, k, dg in rows if d <= 0 and dg >= 4]

# m >= 4 only above; the same for each fixed (r, m) of interest
print("\n   fixed (2r, m): minimal deficit over all R, k")
for (deg0, m) in [(2, 6), (2, 8), (2, 10), (4, 4), (4, 6), (6, 4), (8, 4)]:
    best = []
    for name, (degs, fld) in ST.items():
        n = len(degs)
        for k in range(1, 61):
            deg, real = compositum_with_cyclo(fld, k)
            if real or deg != deg0: continue
            ex, ms = min_excess(degs, k)
            s = 2 * n + m - ex
            best.append(((deg // 2) * m * m // 4 - (s - 3), name, k))
    best.sort()
    print("   2r=%d m=%d target=%d :" % (deg0, m, (deg0 // 2) * m * m // 4), best[:6])

# ---------- C. S_N x mu_k, sigma = std (x) chi ----------
# b' scalar points, i-th with scalar of order d_i>=2 and nu_i cycles of length divisible by d_i,
# t transpositions.  m = t + sum(N-1-nu_i) - 2(N-1).  (i) t+b'-3 >= r m^2/4.
# (ii) factorisation through (Y, cyclic cover): 3g_Y-3+b <= 1.5(m+b'-2) - b/2, b >= 0 taken 0 (favourable).
print("\nC. S_N x mu_k (twisted deleted permutation module): cases passing (i) and (ii), N<=40, b'<=8")
ok = set()
for N in range(4, 41):
    for bp in range(2, 9):
        # favourable extreme: every nu_i = N//2 (d_i = 2 is the cheapest order; larger d_i only lower nu_i)
        for nus in cwr(range(0, N // 2 + 1), bp):
            base_c = sum(N - 1 - v for v in nus) - 2 * (N - 1)
            for m in range(4, 21, 2):
                t = m - base_c
                if t < 0: continue
                for r in (1, 2, 3, 4):
                    tgt = Fr(r * m * m, 4)
                    if t + bp - 3 >= tgt and Fr(3, 2) * (m + bp - 2) >= tgt:
                        ok.add((r, m))
print("   (r, m) that survive:", sorted(ok), " -> only imaginary quadratic K with m <= 6")
assert ok <= {(1, 4), (1, 6)}

# ---------- D. cross-check against rStation 75 (m=4 in its notation = rank 8 here, quadratic K) ----------
print("\nD. quadratic K, rank m=8 (target 16): all (R,k) with deficit <= 1")
out = []
for name, (degs, fld) in ST.items():
    n = len(degs)
    for k in (1, 3, 4):
        deg, real = compositum_with_cyclo(fld, k)
        if real or deg != 2: continue
        ex, ms = min_excess(degs, k)
        s = 2 * n + 8 - ex
        if 16 - (s - 3) <= 1: out.append((name, k, 's=%d' % s, 'base=%d' % (s - 3), ms))
for o in out: print("  ", o)
# 75's abstract: W(E_8).mu_k (k=3,4), G_33, G_34.  67's abstract: 18 branch points, 16 reflections + 2 rank-4.
assert sorted(set((o[0], o[1]) for o in out)) == [('G33', 1), ('G34', 1), ('G34', 3), ('G37=E8', 3), ('G37=E8', 4)]
# character-field spot checks: PSL(2,7) 3-dim on an element of order 7; A5 3-dim on order 5
import cmath
z = cmath.exp(2j * cmath.pi / 7); t = z + z**2 + z**4
assert abs(t - complex(-0.5, 7 ** 0.5 / 2)) < 1e-12        # (-1+sqrt(-7))/2 : field Q(sqrt -7), CM
w = cmath.exp(2j * cmath.pi / 5); assert abs((1 + w + w**4) - (1 + 5 ** 0.5) / 2) < 1e-12  # real: Q(sqrt 5)
print("   matches the list in the abstract of rStation 75 and the branch data in the abstract of rStation 67")
