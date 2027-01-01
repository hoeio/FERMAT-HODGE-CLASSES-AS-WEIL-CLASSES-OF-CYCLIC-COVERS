"""r(v) = rank of contraction HT^2 -> H for v = Theta - q Theta^3/6 (q rational) on an abelian fourfold,
Theta = i sum dz_k dzbar_k.  Window test of m_dim4_semiregularity.md: need chi + 14 <= r(v)."""
import sys; sys.path.insert(0, "../o_scripts")
from q_weak_rank import rank_of, _merge
from fractions import Fraction as F
g = 4
def wedge(a, b):
    out = {}
    for (I1, J1), c1 in a.items():
        for (I2, J2), c2 in b.items():
            # dz_I1 dzb_J1 dz_I2 dzb_J2 = (-1)^{|J1||I2|} dz_I1 dz_I2 dzb_J1 dzb_J2
            s1, I = _merge(I1, I2); s2, J = _merge(J1, J2)
            if not s1 or not s2: continue
            s = s1*s2*(-1)**(len(J1)*len(I2)); out[(I, J)] = out.get((I, J), 0) + s*c1*c2
    return {k: v for k, v in out.items() if v}
om = {((k,), (k,)): F(1) for k in range(g)}          # omega = -i Theta
om3 = wedge(om, wedge(om, om))
if __name__ == "__main__":
    for c in (F(1, 8), F(-1, 8), F(1, 24), F(3, 7)):       # Theta - q Theta^3/6 = i(omega + (q/6) omega^3)
        ch = dict(om)
        for k, v in om3.items(): ch[k] = ch.get(k, 0) + c*v
        print("v = omega + %s omega^3 : r(v) =" % c, rank_of(ch, g)[0])
    print("omega alone:", rank_of(om, g)[0], "; omega^3 alone:", rank_of(om3, g)[0])
