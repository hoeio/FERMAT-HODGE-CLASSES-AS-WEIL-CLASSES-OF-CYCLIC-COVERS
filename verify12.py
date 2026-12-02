# Twelfth session: verification of section 0000000.6.
# (A) The explicit map.  For points p_0..p_{n+1} on the line put lam_j = 1/prod_{k != j}(p_j - p_k) and
#     M_j(t_1..t_n) = lam_j * prod_i (t_i - p_j).  Claim: sum_j M_j = 0 identically, so (t_i) -> (M_j) maps (P^1)^n to the
#     hyperplane sum M = 0 in P^{n+1}, i.e. to P^n with its n+2 coordinate hyperplanes, and
#     prod_j M_j^{a_j} = prod_j lam_j^{a_j} * prod_i f(t_i),  f(t) = prod_j (t - p_j)^{a_j}.
import sympy as sp
for n in (3,4):
    p=sp.symbols('p0:%d'%(n+2)); t=sp.symbols('t1:%d'%(n+1))
    lam=[1/sp.prod([p[j]-p[k] for k in range(n+2) if k!=j]) for j in range(n+2)]
    M=[lam[j]*sp.prod([ti-p[j] for ti in t]) for j in range(n+2)]
    print("n =",n,": sum of M_j simplifies to",sp.simplify(sp.together(sum(M))))
# (B) degree of the map for n = 3: number of ordered triples over a general point is 3! times the number of cubic divisors,
#     and the map (P^1)^3 -> Sym^3 = P^3 has degree 6.  Check that M determines the unordered triple: the t_i are the roots of
#     the cubic g with g(p_j) = M_j/lam_j (four of the five values determine a cubic; the fifth is the relation).
import numpy as np
rng=np.random.default_rng(0); pp=rng.normal(size=5)+1j*rng.normal(size=5); tt=rng.normal(size=3)+1j*rng.normal(size=3)
lam=np.array([1/np.prod([pp[j]-pp[k] for k in range(5) if k!=j]) for j in range(5)])
Mv=np.array([lam[j]*np.prod(tt-pp[j]) for j in range(5)])
V=np.vander(pp[:4],4); coef=np.linalg.solve(V,Mv[:4]/lam[:4]); rec=np.roots(coef)
print("recovered triple from four coordinates:",np.sort_complex(np.round(rec,8)),"original:",np.sort_complex(np.round(tt,8)),"| leading coefficient",np.round(coef[0],8),"| sum M =",abs(Mv.sum()))
print("recovered = original:", bool(np.allclose(np.sort_complex(rec),np.sort_complex(tt),atol=1e-8)), "| sum M < 1e-12:", bool(abs(Mv.sum())<1e-12))
