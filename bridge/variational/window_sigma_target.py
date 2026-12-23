from math import comb
# On an abelian g-fold, H^j(A, Omega^i) = C(g,i)*C(g,j)  (Omega^i is trivial of rank C(g,i)).
# The Buchweitz-Flenner / Markman semiregularity map lands in  (+)_q H^{q+2}(A, Omega^q).
def target(g): return sum(comb(g,q)*comb(g,q+2) for q in range(0,g-1))
def parts(g): return [(q, comb(g,q), comb(g,q+2), comb(g,q)*comb(g,q+2)) for q in range(0,g-1)]

for g in (2,3,4,6,8,12):
    print("g = %2d : dim (+)_q H^{q+2}(Omega^q) = %d" % (g, target(g)))
print()
print("components for g = 4 :", [(q,v) for q,_,_,v in parts(4)])
print("components for g = 8 :", [(q,v) for q,_,_,v in parts(8)])
print()
# cross-checks against numbers reported independently by two sub-agents
assert target(4) == 28,   "g=4 must reproduce the 28-dimensional target quoted for the fourfold"
assert target(8) == 8008, "g=8 must reproduce the 8008 bound quoted for the eightfold"
print("CHECK: g=4 gives 28  (matches the fourfold target reported on Markman's side)")
print("CHECK: g=8 gives 8008 (matches the ext^2 <= 8008 bound reported from the manuscripts)")
print()
# Serre-duality symmetry check: H^{q+2}(Omega^q) <-> H^{g-q-2}(Omega^{g-q}), same dimension
for g in (4,8):
    d = {q: comb(g,q)*comb(g,q+2) for q in range(0,g-1)}
    for q in d:
        qq = g-q-2
        assert d[q] == d.get(qq, d[q]), (g,q)
    print("CHECK g=%d: component dimensions are palindromic under q -> g-q-2" % g)
print()
print("q=0 component on an abelian g-fold is H^2(Omega^0) = H^2(O), of dimension C(g,2):")
for g in (4,8): print("   g = %d : dim H^2(O) = %d" % (g, comb(g,2)))
