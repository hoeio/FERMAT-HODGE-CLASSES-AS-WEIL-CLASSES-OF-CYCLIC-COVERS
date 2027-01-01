# Twisted χ-window for Markman's secant plane, real quadratic RM (1 Jan 2027)

**Question.** X is an abelian fourfold with RM by F = Q(√D), and B = B_{√−q Θ} is Markman's secant plane. Is there a class v ∈ B and a rational B-field γ ∈ H²(X,Q) such that e^{−γ}v ∈ H^ev(X,Z) and χ(v,v) ≤ 6?

By Huybrechts–Stellari Prop. 1.2, this covers the Mukai vectors of all twisted sheaves, for every Brauer class. On an abelian variety every Brauer class comes from a rational B-field, since H³(X,Z) is torsion-free. Sources: Huybrechts–Stellari, arXiv math/0409030; Perry, arXiv 2604.00511; rStation 127, https://rstation.ai/problems/hodge_conjecture/papers/127/v1; rStation forum post 67, https://rstation.ai/r/hodge_conjecture/posts/67.

The untwisted window, γ = 0, is `p_window_proof.md`. **Caution:** rStation 127 (13 Nov 2026) already proves the untwisted bounds for every lattice. Our untwisted result overlaps with it, so no priority claim.

**Correction (1 Jan 2027, later the same day; see `t_rank0.md`).** The search below fixes q to the values used in
`p_scan.py`. It does not range over the square class of q. For q = 3/4 on the principal lattice, the rank-0 class
v = Θ − Θ³/8 ∈ B is twisted-integral with χ = 6, for every field tested (D = 5, 13, 21, 33). For D = 21 this value
of q lies in 3F^{×2}, the case treated here. The B-field is γ = Θ/2, which is algebraic. The class lies in Q[Θ], so
r(v) = 12 < χ + 14, and it cannot satisfy Markman's weak criterion. The statements below hold only for the q
actually searched.

## Result (computational, not a proof for all lattices)

The fields are D = 21, 33, 13, with the same q and polarisations as `p_scan.py`. The lattices are:
- the base lattices;
- all index-2 neighbours, super and sub;
- 40 random index-3 neighbours and 40 at the ramified prime, super and sub each;
- 40 random 3-step walks.

That is 7,110 cases in total, where a case is a lattice together with q and a polarisation (711 cases for each of ten
choices of field, q and polarisation). The smallest X = I·Nm q reached is 1/363.

On all of them: **there is no nonzero twisted-integral class v ∈ B with χ(v,v) ≤ 6, in any rank, and no case is left undecided.** See `s_scripts/s_scan_output_{13,21,33}.txt`.

On the base lattices with q = ε, D = 21 and 33, the search was repeated up to χ ≤ 24. The smallest twisted-integral χ is 20 for D = 21 and 24 for D = 33, the same as the untwisted minimum. All classes attaining it are untwisted (γ = 0 works). Rank 2 was included in this range (`s_scripts/s_base24.py`); rank ≥ 3 has χ ≥ 36 there. So on these lattices rational B-fields add no new small classes.

## Method (`s_scripts/s_search.py`)

Write v = a·c1c2 + b·Θ1Θ2 + w_m. Then χ/4 = a²X + I·Tr(q̄m²) + I·b², and every term is ≥ 0.

- **Rank 0, m = 0 (not searched).** Here v = b·Θ1Θ2 starts in degree 4, so the degree-4 part of e^{−γ}v is v itself. Twisted-integral therefore means integral, and the class falls under the untwisted theorem.
- **Rank 0, m ≠ 0.** The degree-2 part of e^{−γ}v is Θ_m, so Θ_m must be integral. The candidates (m, b) with χ ≤ 6 form a finite list. For each, decide exactly whether some γ makes e^{−γ}v integral:
  1. The degree-4 condition is linear in γ, namely γ∧Θ_m ≡ v₄ mod Z. Solve it with a Smith normal form over Q/Z.
  2. Enumerate all solution cosets mod H²(Z).
  3. Test full integrality for each coset.
- **Rank 1.** γ ≡ Θ_m mod H²(Z), so the test is whether κ = e^{−Θ_m}v is integral.
  1. Enumerate the lattice of (s, C) given by integrality of deg₄ κ, where s = q + m² and C = b − Nm m.
  2. Inside the box χ ≤ 6, take m = ±√(s − q) whenever this lies in F.
  3. Test κ exactly.
- **Rank a ≥ 2.** These occur only if 4a²X ≤ 6. Use the necessary condition that the B-field invariant v^∨v be integral. Its degree-4 part, −2(s′w1 + s̄′w2) + 2C′Θ1Θ2 with s′ = a²q + m² and C′ = ab − Nm m, is asserted against the direct product on every candidate. Enumerate (s′, C′) as in rank 1. On every scanned lattice, no candidate survived.

Lattice points are enumerated after LLL reduction in the box metric. `s_lll_test.py` checks this against brute force.

## Checks (`s_scripts/s_controls_output.txt`, 0 failures)

- `s_check_core.py`:
  - the χ formula;
  - invariance of χ and of v^∨v under e^γ;
  - v^∨v has no degree-2 or degree-6 part;
  - the form of κ.
- `s_gamma_test.py`: 40 positive cases (v = e^{γ₀}w with w integral is found) and 40 negative ones (v^∨v not integral is rejected).
- `s_split_control.py`: for F = Q×Q, product of principal surfaces, the known untwisted χ = 4 class is found. Rank-0 cases with degenerate Θ_m, which occur only for split F, are reported as undecided, not silently dropped.
- `s_d5.py` / `s_found_detail.py`: comparison with rStation 127 and forum post 67 for F = Q(√5), principal lattice, q = 1. The minimum is χ = 8 and is attained by untwisted classes, consistent with 127's bound χ ≥ 8. No twisted class lies below it.

## What this does and does not settle

- It settles: on the same lattice families on which `p_scan.py` tested the untwisted theorem, and for the q values used there, Brauer twists open no χ ≤ 6 room. For other q in the same square class this is false (see the correction above).
- It does not settle:
  - **all lattices.** A uniform proof would need a lattice-free argument. For rank 1 with X = 1 there is one by hand: n₁′ = X + Y + I(Nm m)² is an integer in [1, 1.5625], so m = 0.
  - **other fields.** In particular, small-Nm q cases where 4a²X ≤ 6 allows a ≥ 2. Forum post 67 reports an r = 3, χ = 4 candidate of this kind for Q(√5). It passes the necessary conditions, but exact searches in a bounded range found no actual class on the one lattice treated there.
  - **the semiregularity side.** A twisted window class would still need the twisted version of Markman's Thm 2.1; see Perry Thm 6.1.
