"""r(v) = rank of contraction HT^2 -> H for classes v of B on an abelian fourfold with real multiplication
(V1 = <z1,z2>, V2 = <z3,z4>, Theta_1 = i(dz1dzb1 + dz2dzb2), Theta_2 = i(dz3dzb3 + dz4dzb4)); rank is unchanged by
the scalar i's, so omega_k = dz dzb sums are used with the matching powers of i absorbed into real coefficients."""
import sys, random; sys.path.insert(0, "../o_scripts")
from q_weak_rank import rank_of
from t_rank_qtheta import wedge
from fractions import Fraction as F
o1 = {((0,), (0,)): F(1), ((1,), (1,)): F(1)}; o2 = {((2,), (2,)): F(1), ((3,), (3,)): F(1)}
def lin(*t):
    out = {}
    for c, x in t:
        for k, v in x.items(): out[k] = out.get(k, 0) + c*v
    return {k: v for k, v in out.items() if v}
one = {((), ()): F(1)}
w1 = lin((F(1, 2), wedge(o1, o1))); w2 = lin((F(1, 2), wedge(o2, o2)))
# Theta_k = i o_k, w_k = Theta_k^2/2 = -o_k^2/2.  v = a c1c2 + b T1T2 + m1 T1 c2 + m2 c1 T2,  c_k = 1 - q_k w_k.
# In o-variables: T1T2 = -o1o2, T1 c2 = i(o1 + q2 o1 w2'), with w' = o^2/2  (c_k = 1 + q_k w_k').
def v_class(a, b, m1, m2, q1, q2):
    c1 = lin((1, one), (q1, w1)); c2 = lin((1, one), (q2, w2))
    even = lin((a, wedge(c1, c2)), (-b, wedge(o1, o2)))
    odd = lin((m1, wedge(o1, c2)), (m2, wedge(c1, o2)))       # times i: rank unchanged only if even = 0 or odd = 0
    return even, odd
random.seed(1)
def rnd(): return F(random.randint(1, 9), random.randint(1, 5))
q1, q2 = rnd(), rnd() + F(1, 7)
for lab, (a, b, m1, m2) in [("rank0, b=0 (odd part only)", (0, 0, rnd(), rnd())), ("rank0 generic b", (0, rnd(), rnd(), rnd())),
                            ("rank1, m=0", (1, rnd(), 0, 0)), ("generic", (1, rnd(), rnd(), rnd()))]:
    even, odd = v_class(a, b, m1, m2, q1, q2)
    if even and odd:
        # v = even + i*odd: contraction is C-linear, rank over C of the combined map = rank of the real 2x2 block system
        import sympy
        from q_weak_rank import hh2_images, keep_target
        ims_e, _ = hh2_images(even, 4); ims_o, _ = hh2_images(odd, 4)
        keys = sorted(set().union(*[set(keep_target(f)[0]) for f in ims_e + ims_o]))
        M = sympy.Matrix([[sympy.Rational(keep_target(fe)[0].get(k, 0)) + sympy.I*sympy.Rational(keep_target(fo)[0].get(k, 0)) for k in keys] for fe, fo in zip(ims_e, ims_o)])
        r = M.rank()
    else:
        r = rank_of(even or odd, 4)[0]
    print("%-28s r(v) = %s" % (lab, r))
