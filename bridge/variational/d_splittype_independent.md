# Split Weil type of carrier (d) (degree 39): independent verification by explicit computation

Date: 23 December 2026. Script: `recheck_split_d.py` (project root, new file; about 15 s). No existing file was edited. The script does not import or reuse `split_type.py`, `split_type2.py` or `paper/recheck_split.py`.

## Verdict

**Carrier (d) is of split Weil type. Confirmed independently. The published Theorem 5 stands for (d); no correction is needed.**

The route is not the paper's hand argument. The script computes the K-hermitian form of A' itself, takes its discriminant δ in K+ = Q(√13), and evaluates the norm-residue symbol of δ for K/K+ directly at every place, including the ramified prime above 13. The product formula is checked, not used.

| degree | tuple, u | verdict here | project's previous status |
|---|---|---|---|
| 39 (d) | (1,29,22,14,16,35), 29 | split | split (hand argument) |
| 66 (b) | (1,25,31,49,37,55), 25 | split | split (control: reproduced) |
| 84 (c) | (1,79,25,43,37,67), 79 | split | split (control: reproduced) |
| 78a, cyclic K | (1,29,61,53,55,35), 29 | split | not established |
| 78b, K = Q(√13,√−3) | (1,43,55,25,61,49), 43 | split | not established |
| 126, K sextic | (1,65,67,71,79,95), 65 | split | not established |

The three last rows are new and go beyond what the project had. They have had no second check; see "Not verified".

## The form, as taken from the paper

`paper/rstation_201v3/paper.md`:
- line 5: C is y^m = ∏(t − p_j)^{a_j}, g(t,y) = (t, ζ_m y), J^new the part where g has primitive eigenvalues.
- line 37: for (c), (d) the six points are the sixth roots of unity; for (b) five fifth roots of unity and 0.
- line 61: σ lifts the rotation with σgσ⁻¹ = g^u and σ^N = 1; A' is the image of ε = (1/N)Σσ^i on J^new "with the polarization induced by the inclusion; H^1(A',Q) is the space of σ-invariants".
- line 75: δ is the discriminant of the K-hermitian form of A'; signature (2,2) at each real place; the Hasse norm theorem reduces to local norms.

So the form is: W = H_1(C,Q)^{new,σ}, a K-vector space of dimension 4, with the intersection form E of C restricted to W, written as E = Tr_{K/Q} h_K. For w, w' in W one has h_K(w,w') = (N/m)·Σ_k E(w, g^k w')ζ^{−k}, which lies in K. This is determined by the paper with no ambiguity that matters:
- H_1 versus H^1 replaces δ by δ⁻¹, the same class modulo norms.
- Rational scalars change δ by a fourth power. Passing from skew-hermitian to hermitian multiplies by ξ⁴ = Nm(ξ²).
- The lift σ: for (d), (g^iσ)^6 = σ^6 for every i because 1+u+…+u^5 ≡ 0 mod 39, and all lifts are conjugate under ⟨g⟩ because gcd(u−1,39) = 1. So every lift gives an isometric W.
- Orientation conventions replace ζ by ζ⁻¹, a Galois conjugation of δ.

One remark on why the computation had to go this way. The F-hermitian form (the Kita–Yoshida determinant (3.1), paper line 69) does not decide the question for (d): δ equals det A times a norm from F, and at the primes above 2 and 13 the local degree [F+_w : K+_v] is 6, so norms from F carry no information there. For example 2δ has the same F-data as δ and is not a norm from K (the script shows this as its negative control). The paper closes this gap by the unimodularity argument at 2 (step ii). I did not use that argument. I computed σ and W explicitly instead.

## What the script does

1. Builds C as an explicit cell complex: the lift of a graph on the sphere through the branch points (arcs of the unit circle; spokes as well for (b)), sheets labelled by Z/m. It checks the monodromy at every branch point, the number of points above each, and the genus (76 for (d)). It finds the lift σ with σgσ⁻¹ = g^u and σ^N = 1 and checks that it is an automorphism of the embedded graph.
2. Intersection numbers of integral 1-cycles by the local formula ½Σ_{i<j}(α_iβ_j − α_jβ_i) over the counter-clockwise half-edges at each vertex. Checks: antisymmetry, boundaries of faces pair to zero with cycles, invariance under g and σ. For (d), the intersection matrix on a basis of the full cycle lattice (rank 229) has rank 152 = 2g modulo each of 2, 3, 5, 7, 13, so the model gives a form on H_1(C,Z) that is unimodular at these primes.
3. Takes six integral cycles in H_1(C)^σ (σ-traces of g^k(1−g^t)e for an edge e), computes the Gram entries Σ_k E(w_i, g^k w_j)ζ^{−k} in Z[ζ_m], checks each lies in K, and takes δ = det of a 4×4 Gram with non-zero determinant. Only the new parts of the cycles contribute, since the sum projects to the ζ-eigenspace. Three different quadruples are used; they must give the same local symbols, and do.
4. Local symbols of δ for K/K+: real places by exact sign (coefficient signs of the characteristic polynomial, all roots real); unramified primes by valuation parity (Newton polygon of the characteristic polynomial); the ramified prime (√13) by the tame symbol with K = K+(√β), β = (η−η̄)² for a Gaussian period η.

All of this is exact integer or rational arithmetic. Floating point (numpy) appears in one printed line only, the signatures, as a sanity check; it gives (2,2) at every real place in all six cases. The exact statement used is δ > 0 at each real place.

## The decisive computation for (d)

For the quadruple (0,1,2,3): δ has characteristic polynomial x² − 1755x + 369603 over Q, and 369603 = 3⁷·13².

| place of K+ = Q(√13) | behaviour in K | δ | symbol |
|---|---|---|---|
| two real places | ramified (K is CM) | δ > 0 at both | +1, +1 |
| 2 (inert in K+) | inert | v(δ) = 0 | +1 |
| the two primes above 3 | split | v(δ) = 3 and 4 | +1, +1 |
| (√13) | ramified, v(β) = 1 | v(δ) = 2; tame symbol δ/β² ≡ 4 mod 13, a square | +1 |
| all other primes | unramified | v(δ) = 0 | +1 |

Every symbol is +1, so δ is a local norm everywhere, hence a norm from K by the Hasse norm theorem. The product of all symbols is 1, as the product formula requires; here that is a check on the code, not an input. The other two quadruples give norms 3⁶·13² and 3⁷·13² and the same symbols.

Two points carry the result and were cross-checked separately:
- 3 splits in K. The valuations 3 and 4 at the primes above 3 are odd, so an inert 3 would have made (d) non-split. Cross-check: a quartic polynomial generating K has four distinct roots in Z_3.
- 2 is inert in K (Dedekind factorization of a generating polynomial mod 2), and v_2(δ) = 0. This agrees with the paper's claim that the lattice is unimodular at 2.

Negative control: for 2δ the script finds symbol −1 at 2 and, by the direct tame computation, −1 at (√13), with the product formula still satisfied, and reports "NOT split". So the tame symbol at 13 is not trivially +1, and it agrees with the product formula in a case where the answer is known.

## Controls

- (b) and (c) come out split, as required. In both K/K+ is unramified at finite primes; the inert primes carry even valuations ((b): 11 with v = 4; (c): 5 with v = 0, 2 in the one basis where 5 occurs).
- Each case has a negative control qδ with q inert, which must be reported "NOT split". This control caught one error in my own first draft (I multiplied the symbols of two inert primes above the same q instead of testing each). It was fixed before any result here was recorded, and no real case was affected.
- An assertion that the lift σ exists caught a wrong cyclic order I had typed for 78b. The order in the table above is the corrected one.

## Degrees 78 and 126

The project had these as "not established" (`split_type2.py`, `REPORT.md` around line 693–726). The explicit computation gives split for all three tuples.
- 78a (cyclic K, same field as (d)): norms 3⁵·13²·29, 3¹⁰·13², 3⁴·13³·29. Symbol at (√13) computed directly, +1 each time, including one basis with v(δ) = 3. The prime 2, where the project's gap was, has v(δ) = 0.
- 78b (K = Q(√13,√−3), ramified at both primes above 3): tame symbols computed directly in Q_3 at each of the two primes, both +1.
- 126 (K+ cubic, K/K+ ramified at the one prime above 7): all other symbols are +1 and the symbol at 7 is taken from the product formula. This is the only place in the script where the product formula is an input.

## Not verified

- The Kita–Yoshida formula (3.1) and the paper's unimodularity and descent argument (step ii) were not used and not checked. My result is consistent with them at 2.
- The unimodularity check of the cell model was run for (d) only, and only modulo 2, 3, 5, 7, 13. For the other degrees the model is validated by the weaker checks in step 2.
- The splitting behaviour of primes comes from the standard decomposition law for cyclotomic fields. That is the same theorem the project's scripts rely on, though coded afresh. It was cross-checked by polynomial factorization only where available: for (d) at 2 and 3. For (c) the split prime 2 had no cross-check.
- Standard theorems are assumed, not checked: the Hasse norm theorem, the formula for the tame norm-residue symbol, valuation parity for unramified extensions.
- For 78 and 126 I assumed the same construction as in Theorem 5 (six points at the sixth roots of unity, in the cyclic order a_{j+1} = u·a_j) with the tuples of `split_type2.py` line 24. Whether those are exactly the carriers the project means at those degrees was not checked against any other file.
- `sympy` is used for the cyclotomic polynomial, integer factorization, Jacobi symbols and the cross-checks. Nothing was formalised.
- That A' has dimension 8, End = K, and that the Weil classes are algebraic are separate claims and were not looked at.

## Suggestion

Section 7 of the paper names no script that settles the split type of (d). `recheck_split_d.py` could be cited there in a later version.
