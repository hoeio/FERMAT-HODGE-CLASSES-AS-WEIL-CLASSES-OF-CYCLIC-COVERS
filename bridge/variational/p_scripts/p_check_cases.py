"""Machine check of the finite case analysis in Theorem B of p_window_proof.md.  Exact; exit 0 on success."""
from itertools import product
def isqrt(n):
    r = int(n**0.5)
    while r*r > n: r -= 1
    while (r+1)*(r+1) <= n: r += 1
    return r
def is_sq(n): return n >= 0 and isqrt(n)**2 == n
def sqfree(n):
    """squarefree part of a positive rational num/den given as (num, den)"""
    num, den = n; x = num*den; p = 2
    while p*p <= x:
        while x % (p*p) == 0: x //= p*p
        p += 1
    return x

# ---- Lemma 4: integers m_ij (i<j in 1..4) with m12 m34 = +-n, m13 m24 = +-n, m14 m23 = +-n;
#      then c h_1^2 = m12 m13 / m23, so the square class of c lies in the set computed here.
def lemma4_classes(n):
    divs = [d for d in range(1, n+1) if n % d == 0]
    cls = set()
    for m12, m13, m23 in product(divs, repeat=3):      # signs do not change |c h_1^2|
        cls.add(sqfree((m12*m13, m23)))
    return cls
assert lemma4_classes(1) == {1}
assert lemma4_classes(2) == {1, 2}

# ---- even part.  Constraints on (n1, n2) in Z_{>=0}^2 \ 0 :
#  (E2) n1 n2 != 0  =>  n1 n2 in Nm(q) Q^{x2}
#  (E3) every p with v_p(D) odd divides (n1-n2)(n1-9 n2)
#  (L4) n1 = n2 = n in {1,2} only if n0 or n0*D lies in lemma4_classes(n) Q^{x2}   (biquadratic K, q = n0 g^2)
def even_min(D, ram, normclass, n0, bound):
    """smallest n1+n2 <= bound not excluded; normclass = squarefree class of Nm(q)"""
    best = None
    for s in range(1, bound+1):
        for n1 in range(s+1):
            n2 = s - n1
            if any(((n1-n2)*(n1-9*n2)) % p for p in ram): continue
            if n1*n2:
                if sqfree((n1*n2, 1)) != normclass: continue
                if n1 == n2:
                    assert n0 is not None
                    if n1 in (1, 2):
                        if not ({sqfree((n0, 1)), sqfree((n0*D, 1))} & lemma4_classes(n1)): continue
            best = (s, n1, n2) if best is None else best
    return best
r13 = even_min(13, [13], 13, None, 30); assert r13[0] == 13, r13
r21 = even_min(21, [3, 7], 1, 3, 30);  assert r21[0] == 5 and r21[1:] == (1, 4), r21
r33 = even_min(33, [3, 11], 1, 3, 30); assert r33[0] == 6, r33
print("even part: smallest (n1+n2, n1, n2) not excluded:  D=13 %s   D=21 %s   D=33 %s" % (r13, r21, r33))

# ---- odd part: totally positive algebraic integers theta = (t + s sqrt D)/2 of O_F, D = 1 mod 4, by trace t
def tot_pos(D, tmax):
    out = []
    for t in range(1, tmax+1):
        for s in range(-t, t+1):
            if (t - s) % 2 == 0 and t*t > D*s*s: out.append((t, s))
    return out
# D = 13: theta must lie in the prime above 13, i.e. 13 | Nm(theta) = (t^2 - 13 s^2)/4
c13 = [(t, s) for t, s in tot_pos(13, 13) if ((t*t - 13*s*s)//4) % 13 == 0]
assert min(t for t, s in c13) == 13
# D = 21, 33: theta != 1 (q is not a square) and theta != 2 (see proof); next traces
c21 = [(t, s) for t, s in tot_pos(21, 5) if (t, s) not in ((2, 0), (4, 0))]; assert min(t for t, s in c21) == 5
c33 = [(t, s) for t, s in tot_pos(33, 6) if (t, s) not in ((2, 0), (4, 0))]; assert min(t for t, s in c33) == 6
# theta = 2 would need q = 2^(1-j), 0<=j<=4, in 3 F^{x2}, i.e. 2^(1-j)/3 or 2^(1-j)/(3D) a rational square
for D in (21, 33):
    for j in range(5):
        num, den = (2**(1-j), 1) if j <= 1 else (1, 2**(j-1))
        assert sqfree((num, den*3)) != 1 and sqfree((num, den*3*D)) != 1
print("odd part: min Tr(theta):  D=13: 13   D=21: 5   D=33: 6")
print("lower bounds  4*min(n1+n2, Tr theta):  D=13: %d   D=21: %d   D=33: %d" % (4*min(13, 13), 4*min(5, 5), 4*min(6, 6)))
print("CASE ANALYSIS PASSED")
