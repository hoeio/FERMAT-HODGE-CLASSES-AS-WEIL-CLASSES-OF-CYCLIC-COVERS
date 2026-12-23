#!/usr/bin/env python3
"""Exact checks for step 4 (transfer Fermat class -> Weil classes, and folding).
Python 3.8, stdlib only.  Run: python3 check_combinatorics.py   (exit code 0 = all asserts pass)"""
from math import gcd
from fractions import Fraction
from itertools import combinations

def units(m): return [u for u in range(1, m) if gcd(u, m) == 1]
def frac(x, m): return Fraction(x % m, m)

def report(name, a, m, u, N_expected, n, fixed=()):
    """a: tuple of exponents (branch weights); returns dict of facts. No asserts here."""
    U = units(m); phi = len(U)
    R = {}
    R['sum_mod_m'] = sum(a) % m                         # 0 <=> unramified over t=infinity
    R['gcd_all'] = gcd(m, *a[:1]) if len(a) == 1 else None
    g = m
    for x in a: g = gcd(g, x)
    R['gcd_all'] = g                                    # 1 <=> C irreducible, chi_a surjective (E)
    R['noncoprime_entries'] = [x for x in a if gcd(x, m) > 1]
    # genus by Riemann-Hurwitz on the normalisation (gcd(m,a_j) points over p_j, m points over infinity)
    rh = -2 * m + sum(m - gcd(m, x) for x in a)
    R['genus_RH'] = rh // 2 + 1
    # genus as sum of h^{1,0} over all nontrivial characters k (Chevalley-Weil):
    #   r_k = #{j : k a_j != 0 mod m};  dim H^1_k = r_k - 2 ;  h^{1,0}_k = -1 + sum_j <-k a_j/m>
    h10 = {}; dimH1 = {}
    for k in range(1, m):
        r = sum(1 for x in a if (k * x) % m)
        dimH1[k] = max(r - 2, 0)
        h10[k] = (sum(frac(-k * x, m) for x in a) - 1) if r else Fraction(0)
        assert h10[k].denominator == 1
    R['genus_CW'] = int(sum(h10.values()))
    R['H1_total'] = sum(dimH1.values())                 # must be 2g
    R['eig_dims_units'] = sorted(set(dimH1[k] for k in U))
    R['signatures_units'] = sorted(set((int(h10[k]), dimH1[k] - int(h10[k])) for k in U))
    R['dim_Jnew'] = sum(dimH1[k] for k in U) // 2
    # Fermat side: V(ua) has Hodge type (p, n-p), p = sum_j <u a_j/m> - 1 (Hodge class iff p = n/2 for all u)
    R['fermat_types'] = sorted(set(int(sum(frac(k * x, m) for x in a)) - 1 for k in U))
    # compatibility of types under the transfer: h^{0,1}_k = n - h^{1,0}_k must equal fermat p(k) for every unit
    R['type_match'] = all(dimH1[k] - int(h10[k]) == int(sum(frac(k * x, m) for x in a)) - 1 for k in U)
    # folding data
    ordu = next(e for e in range(1, m + 1) if pow(u, e, m) == 1)
    R['ord_u'] = ordu
    R['u_permutes'] = sorted((u * x) % m for x in a) == sorted(x % m for x in a)
    orbit = [pow(u, k, m) for k in range(ordu)]
    R['orbit_of_1'] = orbit
    R['a_is_orbit_plus_fixed'] = sorted(a) == sorted(orbit + list(fixed))
    R['fixed_ok'] = all(((u - 1) * x) % m == 0 for x in fixed)   # [133] hypothesis (u-1)a_0 = 0
    R['minus1_in_<u>'] = (m - 1) in orbit
    R['deg_K'] = Fraction(phi, ordu)
    R['dim_A'] = Fraction(R['dim_Jnew'], ordu)
    R['dim_K_H1'] = Fraction(2 * R['dim_Jnew'], phi)
    # sigma^5 lift: characters f -> tau_u(f)^n are distinct for distinct u (trivial) ; 2u != 0 mod m:
    R['2u_nonzero'] = all((2 * k) % m for k in U)
    # Schoen 1988 Thm 2.0 hypothesis "simple": tuple splits into pairs {x,-x}
    b = sorted(x % m for x in a); simple = True
    while b:
        x = b.pop()
        if (m - x) in b: b.remove(m - x)
        else: simple = False; break
    R['schoen_simple'] = simple
    # general position of the evaluation forms: any n+1 of n+2 distinct points give independent forms (Vandermonde),
    # nothing to compute; the count of points is what matters:
    R['num_points'] = len(a); R['n'] = n
    print("== %s: m=%d a=%s u=%d" % (name, m, a, u))
    for k, v in R.items(): print("   %-22s %s" % (k, v))
    return R

def good(R, N, n, dimA):
    return (R['sum_mod_m'] == 0 and R['gcd_all'] == 1 and R['genus_RH'] == R['genus_CW']
            and R['H1_total'] == 2 * R['genus_RH'] and R['eig_dims_units'] == [n]
            and R['signatures_units'] == [(n // 2, n // 2)] and R['fermat_types'] == [n // 2]
            and R['type_match'] and R['ord_u'] == N and R['u_permutes'] and R['a_is_orbit_plus_fixed']
            and R['fixed_ok'] and not R['minus1_in_<u>'] and R['dim_A'] == dimA and R['dim_K_H1'] == n
            and R['2u_nonzero'] and R['num_points'] == n + 2)

if __name__ == "__main__":
    R55 = report("xi_55", (1, 31, 81, 91, 71, 55), 110, 31, 5, 4, fixed=(55,))
    assert good(R55, 5, 4, 16) and R55['genus_RH'] == 191 and R55['dim_Jnew'] == 80 and R55['deg_K'] == 8
    R68 = report("xi_68", (1, 13, 53, 77, 157, 161, 169, 185), 204, 53, 8, 6)
    assert good(R68, 8, 6, 24) and R68['genus_RH'] == 609 and R68['dim_Jnew'] == 192 and R68['deg_K'] == 8
    assert not R55['schoen_simple'] and not R68['schoen_simple']   # Schoen's Theorem 2.0 does NOT cover them
    # K for xi_55 is Q(zeta_5, sqrt(-11)): <31> acts trivially mod 5 and as the squares mod 11
    assert all(x % 5 == 1 for x in R55['orbit_of_1']) and sorted(x % 11 for x in R55['orbit_of_1']) == [1, 3, 4, 5, 9]
    # K for xi_68 contains i and sqrt(17): <53> trivial mod 4, and inside the squares mod 17
    assert all(x % 4 == 1 for x in R68['orbit_of_1']) and all(pow(x, 8, 17) == 1 for x in R68['orbit_of_1'])
    # sigma: 31*e_k = e_{k+1} mod 110 for (1,31,81,91,71); 53*e_k = e_{k+1} mod 204 for (1,53,157,161,169,185,13,77)
    e = (1, 31, 81, 91, 71); assert all((31 * e[k] - e[(k + 1) % 5]) % 110 == 0 for k in range(5))
    e = (1, 53, 157, 161, 169, 185, 13, 77); assert all((53 * e[k] - e[(k + 1) % 8]) % 204 == 0 for k in range(8))
    print("\nPOSITIVE CASES: all assertions passed")
    # ---- negative controls (must FAIL the same predicate) ----
    Rn1 = report("NEG1 non-Hodge tuple, same sum", (1, 31, 81, 91, 72, 54), 110, 31, 5, 4, fixed=(54,))
    assert not good(Rn1, 5, 4, 16) and Rn1['signatures_units'] != [(2, 2)] and not Rn1['u_permutes']
    Rn2 = report("NEG2 xi_55 with wrong unit u=21", (1, 31, 81, 91, 71, 55), 110, 21, 5, 4, fixed=(55,))
    assert not good(Rn2, 5, 4, 16) and not Rn2['u_permutes']
    Rn3 = report("NEG3 xi_68 with one entry changed (sum kept)", (1, 13, 53, 77, 157, 161, 170, 184), 204, 53, 8, 6)
    assert not good(Rn3, 8, 6, 24)
    print("\nNEGATIVE CONTROLS: all three fail as required")
