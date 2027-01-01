"""sigma_v(x,y) = int v^vee i_x i_y v (a 2-form) for v in B and for e^g v: both vanish identically (no information)."""
from t_explore import *
def sigma(Mo, v):
    vd = dual(v); out = {}
    for j in range(8):
        for k in range(j+1, 8):
            c = integ(Mo, rw(vd, contract(j, contract(k, v))))
            if c: out[(1 << j) | (1 << k)] = c
    return out
MASK2 = [x for x in range(256) if bin(x).count("1") == 2]
for trial in range(6):
    a = random.choice([0, 0, 1]); b = Fr(random.randint(-5, 5), random.randint(1, 4)); m = (Fr(random.randint(-5, 5), 2), Fr(random.randint(-3, 3), 2))
    v = T.v(a, b, m)
    g = {mk: Fr(random.randint(-3, 3), random.randint(1, 3)) for mk in random.sample(MASK2, 6)}
    s0, s1 = sigma(Mo, v), sigma(Mo, rw(expo(g, 1), v))
    assert s0 == {} and s1 == {}
print("sigma_v = sigma_{e^g v} = 0 on 6 random classes of B: PASS")
