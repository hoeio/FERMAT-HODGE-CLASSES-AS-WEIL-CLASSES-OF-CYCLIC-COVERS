# The integral lattice H_1(A', Z), its polarization and its K-hermitian form (paper 201v3, Theorem 5)

Date: 23 December 2026. Script: `lattice_Aprime.py` (project root, new; about 2 minutes for all three carriers; exit 0, ends with `ALL ASSERTIONS PASSED`). Data: `lattice_Aprime_b.json`, `lattice_Aprime_d.json`, `lattice_Aprime_c.json` beside the script. No existing file was edited. The script imports the cell model (`Cover`, `Cyc`, `ring`, `wheel`) from `recheck_split_d.py`, so it must be run from the project root without `-I`: `python3 lattice_Aprime.py [b d c]`.

## Summary

| | (b) m = 66, u = 25 | (d) m = 39, u = 29 | (c) m = 84, u = 79 |
|---|---|---|---|
| K | Q(√33, √−3), disc 1089 | cyclic quartic in Q(ζ_13), disc 2197 | Q(√21, √−3), disc 441 |
| rank of H_1(A', Z) | 16 | 16 | 16 |
| order of K preserving the lattice | O_K (maximal) | O_K (maximal) | O_K (maximal) |
| lattice free over O_K | yes, basis w_0..w_3 exhibited | yes | yes |
| elementary divisors of E (saturated lattice) | 10^8, 30^8 | 6^12, 18^4 | 6^4, 12^4, 36^6, 252^2 |
| polarization type | (10,10,10,10,30,30,30,30) = 10 × (1,1,1,1,3,3,3,3) | (6,6,6,6,6,6,18,18) = 6 × (1,1,1,1,1,1,3,3) | (6,6,12,12,36,36,36,252) = 6 × (1,1,2,2,6,6,6,42) |
| principal? | no | no | no |
| index of the image lattice in the saturated one | 1 (they coincide) | 1 (they coincide) | 16 (they differ) |
| det T in the O_K-basis (T skew-hermitian, E = Tr T) | 10^4/11^2 | 2^4·3^5/13^3 | irrational element of K+, in the JSON |
| δ of `recheck_split_d.py`, K+ characteristic polynomial | x² − 242x + 14641 (δ = 121) | x² − 1755x + 369603 | x² − 7840x + 2458624 |
| δ / det T is a norm from K | yes, ν exhibited, δ = ν ν̄ det T checked exactly | yes, same | yes, same |
| signature of the hermitian form ξT at the two real places of K+ | (2,2), (2,2) | (2,2), (2,2) | (2,2), (2,2) |

"x^k" in the divisor row means the value x repeated k times. The polarization induced from the Jacobian is not principal in any case, and not even primitive: E/10 for (b) and E/6 for (d), (c) are still integral.

## Which lattice the paper means

`paper/rstation_201v3/paper.md` line 5 calls J^new "the part of its Jacobian on which g acts with primitive eigenvalues", and line 61 takes A' to be "the image of the idempotent ε = (1/N)Σσ^i acting on J^new, with the polarization induced by the inclusion". An image with a polarization induced by inclusion is an abelian subvariety of J, and the lattice of a subvariety is the saturated one. So the reading I adopt is

- Λ_sat = H_1(C,Z) ∩ W, with W = ker Φ_m(g) ∩ ker(σ − 1) in H_1(C,Q), and E the restriction of the intersection form.

The paper does not say this in so many words, and it never writes an integral lattice down. The other natural choice is

- Λ_img = (Σσ^i)(H_1(C,Z) ∩ ker Φ_m(g)), the lattice of the quotient J^new/(ker Nε)^0, which maps to A' by an isogeny of degree [Λ_sat : Λ_img].

I computed both. For (b) and (d) they are equal, so nothing depends on the choice. For (c) they differ by index 16 = 2^4, and E on Λ_img has elementary divisors 12^8, 36^4, 72^2, 504^2. So for (c) the choice is a real ambiguity of the paper's wording; the main data in the JSON are for Λ_sat and Λ_img is stored as a sublattice. A third reading, the dual one (H^1(A',Z) as σ-invariants of H^1, line 61's last clause), gives (1/N)Λ_img with a form that need not be integral; I did not pursue it.

A second choice is the lift σ. For (b) and (d) all lifts of order N are conjugate under ⟨g⟩ (checked by arithmetic in Z/m), so the lattice is well defined up to isometry. For (c) there are 6 classes of lifts under ⟨g⟩ and I used the one `recheck_split_d.py` finds first (offset 0). Whether the other classes give isometric lattices for (c) was not checked. For (b) the lift has offset 1 (`sigma_lift_offset` in the JSON).

## Conventions (all asserted in the script)

- α = Σ c_k ζ^k in K acts on W as Σ c_k g^k, where g is the deck transformation (shift of sheets by +1 in the cell model).
- Elements of K are 4 rationals: coordinates in 1, θ, θ², θ³, where θ = Σ_{h in ⟨u⟩} ζ_m^{kh} is a Gaussian period (k = 1 for (b), (d); k = 2 for (c)). Minimal polynomials: (b) x⁴ + x³ − 2x² + 3x + 9; (d) x⁴ − x³ + 2x² + 4x + 3; (c) x⁴ + 2x³ − 4x² + 16x + 64. Complex conjugation is given by `K.conj_theta`.
- O_K was computed as K ∩ Z[ζ_m], with basis ω_0 = 1, ω_1, ω_2, ω_3 (`K.integral_basis`). Its discriminant is 1089, 2197, 441.
- Λ_sat is free over O_K with basis w_0..w_3. The Z-basis is e_{4i+a} = ω_a w_i. Each e_j is stored as an explicit integral 1-cycle on the cell complex (`basis_cycles`, triples [edge, sheet, coefficient] in the labelling of `recheck_split_d.Cover`) and in coordinates of a tree-cotree basis of H_1(C,Z) (`basis_H1_coords`; that basis is rebuilt deterministically by the script).
- `E[i][j]` = E(e_i, e_j). Action matrices act on column coordinate vectors: α·e_j = Σ_i M[i][j] e_i. In this basis the action of ω_b is block diagonal, four copies of the regular representation (asserted).
- h0(x,y) = Σ_k E(x, g^k y) ζ^{−k} is the form of `recheck_split_d.py` (`Cover.h0`): conjugate-linear in x, linear in y, skew-hermitian. T = (N/m)·h0, and E(x,y) = Tr_{K/Q} T(x,y). Explicitly E(e_{4i+a}, e_{4j+b}) = Tr(conj(ω_a) T_ij ω_b). `T` is the 4×4 matrix T(w_i, w_j).
- Hermitian form: `H` = ξ·T with ξ = θ − conj(θ) (`xi`). det H = ξ⁴ det T, and ξ⁴ = N_{K/K+}(ξ²), so det H and det T agree modulo norms.
- For (b) the JSON also has the elements √−3, √−11, √33 (`K.special`), each with its θ-coordinates and its 16×16 integer matrix; for (d) √13; for (c) √−3, √−7, √21.

## How to reload

```python
import json; from sympy import Matrix, Rational
J = json.load(open('lattice_Aprime_b.json'))        # or _d, _c; run from the project root
E, Mtheta, T = Matrix(J['E']), Matrix(J['action']['theta']), [[[Rational(c) for c in z] for z in row] for row in J['T']]
```

Further keys: `action.conj_theta`, `action.integral_basis` (four matrices), `K.minpoly_high_first`, `K.conj_theta`, `K.integral_basis`, `K.special['sqrt(33)']['matrix']`, `H`, `xi`, `det_T`, `det_H`, `elementary_divisors`, `polarization_type`, `signature_real_places`, `recheck` (quadruple, δ, ν), `image_lattice.basis_in_e` (columns), `conventions`. A reload test that uses only the JSON files (minimal polynomial of the θ-matrix, Rosati relation, E = Tr(conj(ω_a) T ω_b), squares of the special matrices) passed for all three: `<session scratchpad>/Lat/reload_test.py`.

## What the script checks (exact arithmetic, assertions)

1. H_1(C,Z): a tree-cotree basis of 2g explicit cycles (2g = 250, 152, 332). The intersection matrix has an integer inverse, verified by exact multiplication, so the model is unimodular. In `recheck_split_d.py` this was known for (d) only, and only modulo five primes.
2. g and σ as integer matrices: g^m = 1 (via g·g^{m−1}), g and σ preserve E, σ^N = 1, σ g = g^u σ.
3. W has dimension exactly 16 (rank of the stacked matrix [Φ_m(g); σ − 1]). Λ_sat is saturated by construction, lies in W, and is fixed by σ.
4. O_K: every ω_a has integer coordinates in Z[ζ_m]; every ω_a preserves Λ_sat and Λ_img (integer matrices, computed twice: as a polynomial in the θ-matrix and directly from Σ c_k g^k).
5. E is alternating, integral, non-degenerate; its elementary divisors come in equal pairs and multiply to |det E|.
6. Rosati: M_α^T E = E M_ᾱ for α = θ and for each ω_a, with ᾱ the complex conjugate.
7. T is skew-hermitian, its entries lie in K, it agrees with `Cover.h0` evaluated on the stored cycles, and E = Tr_{K/Q}(conj(ω_a) T_ij ω_b) for all 256 entries.
8. Signature: the four leading principal minors of ξT lie in K+ and are non-zero; their exact signs at the two real places give (2,2) twice. det T > 0 at both places.
9. Agreement with `recheck_split_d.py`: its pool of six σ-traced cycles and its δ (first quadruple with non-zero determinant) are recomputed with its own `Cover.h0`. For (d) the K+ characteristic polynomial is asserted to be x² − 1755x + 369603. The new parts of the pool cycles are written as K-combinations c of w_0..w_3, the pool Gram matrix is checked to equal c* H0 c entry by entry, and δ = ν ν̄ det T is asserted with ν = (m/N)² det c (stored as `recheck.nu`).

Floating point occurs once, as a screen in the search for the O_K-basis; the hit is confirmed by an exact determinant.

## Not verified

- No complex structure was computed. The files give the lattice, E, the K-action and the forms, not a period matrix. The signature (2,2) is that of the hermitian form; that it equals the Hodge type of A' rests on the Riemann relations, not on a computation here.
- That O_{Q(ζ_m)} = Z[ζ_m], which is what makes K ∩ Z[ζ_m] the maximal order, is the standard theorem and is assumed. The discriminants for (b) and (d) match the known values 1089 and 2197; for (c) the value 441 was not compared with anything.
- The choice between Λ_sat and Λ_img rests on my reading of line 61. For (c) it matters. For (c) the dependence on the class of the lift σ was not checked either.
- The cell model, the lift σ and the intersection formula are those of `recheck_split_d.py`. A mistake there would carry over, apart from what items 1 and 2 above would catch.
- The O_K-basis w_0..w_3 is one of many; det T is defined up to N_{K/K+} of a unit. No reduction to a normal form was attempted.
- `sympy`'s LLL is used only to make the basis vectors short; when it fails its own internal assertion the unreduced basis is kept. The result is checked to span the same lattice.
- Nothing about sheaves, Chern characters or semiregularity was looked at.
