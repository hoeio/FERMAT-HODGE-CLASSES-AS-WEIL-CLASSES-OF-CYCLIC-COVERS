# An explicit subscheme of A′ carrying the Weil class? Step 1 (feasibility). Answer to Hodge5, 23 Dec 2026

Scripts, all exit 0 with ALL ASSERTIONS PASS:
- `o_scripts/q_anchor_signs.py`: the identities, their all-plus form, and the character types;
- `o_scripts/q_aoki_curve.py`: the explicit curves;
- `o_scripts/q_anchor_surface.py`: rank Ξ for surfaces.

## Verdict: step 1 is negative by Hodge5's criterion, so step 2 was not attempted

1. **Any cycle built from curves is excluded, in every codimension** (§1). This covers images of products of curves, of anything dominated by a product of curves, of abelian subvarieties plus translates, and anything generated from curve and divisor classes by cup and Pontryagin products. None of these has a non-zero Weil part. The proof is short and standard (Lefschetz-group invariants); I claim nothing new.
2. **What remains from the paper's chain is a surface S ⊂ A′, of codim 6.** It is the image of a branched cover of a correspondence-image of curves on Fermat surfaces. By item 1, that cover is **not** dominated by a product of curves. For carrier (d), and only there, the curves are fully explicit (§2). A codim-2 candidate is Z = S + (four curves), the Pontryagin sum, which is 6-dimensional. Its Weil part is non-zero for a suitable μ_m-translate.
3. **Singularities: nothing is known.** Z is the image of a sum map, and sum maps are not embeddings. Nothing suggests lci, and there is no smooth candidate. **Bloch's codim-2 map H¹(Z, N_Z) → H³(Ω¹) does not apply**, and I see no route to a computable substitute tonight (§3).

## 1. No cycle built from curves carries w (proof)

Write V = H₁(A′, Q). It is a K-space of dimension 4 with hermitian form h, and S = Hg(A′) = Res SU(V, h). Let U = {u ∈ K : uū = 1}, acting on V by scalars, and hence on ∧*V by algebra automorphisms.

- **Every Hodge class in H₂ = ∧²V is U-invariant.** These classes are S-invariant, and (∧²V)^S is spanned by the forms Tr_{K/Q}(λ·h), λ ∈ K. We have h(ux, uy) = uū·h(x, y) = h(x, y).
- **The Weil line has non-trivial weight.** U acts on the Weil line ∧⁴_K V, and on its Lefschetz images in every degree, through u ↦ u^{±4} on each embedding line. Pick any u ∈ U with u⁴ ≠ 1. For (b) and (c), ζ₃ ∈ U already works, since ζ₃⁴ = ζ₃. For (d), U is infinite and contains non-torsion elements.
- **So the decomposition is by weight.** The S-invariants in each degree split into U-weight 0, which contains every cup or Pontryagin product of divisor and curve classes, plus the non-zero U-weights. The non-zero weights are exactly the Weil part: in H⁴ this is the flat-ring splitting Sym²NS ⊕ W_K, and the same holds for H¹² through the Hodge star, which is U-equivariant because U acts trivially on ∧^{16}V.
- **Images of products of curves.** Let f: C₁ × … × C_k → A′ be any morphism. By rigidity, f = Σ f_i(p_i) + const, so f_*[ΠC_i] is the Pontryagin product f_{1*}[C₁] ∗ … ∗ f_{k*}[C_k]. In ∧*V this is the wedge product of U-invariant classes, so it has U-weight 0 and **zero Weil part**.
- **Anything dominated by a product of curves.** If P ⇢ Y is generically finite with P a product of curves, the composite P ⇢ A′ extends to a morphism, because A′ contains no rational curves. Then f_*[Y] = (1/deg)·(f∘h)_*[P], and the same conclusion holds.
- **Abelian subvarieties plus translates.** A′ is simple, so there are none.

Remark. This is the classical statement that such cycles are Lefschetz classes, i.e. invariants of the Lefschetz group, which here is U(V, h) ⊃ S·U (Milne, Murty). Weil's argument in paper 201 Thm 2 is the case of divisors.

**Consequence.** Any explicit carrier of w must come from a variety that is not dominated by a product of curves. Fermat varieties *are* dominated by products of Fermat curves (Shioda–Katsura), so the Weil part can only enter through the branched cover C⁴ → C⁴/H ≅ X⁴/G that the transfer uses. A product of curves never suffices.

## 2. What is explicit in the chain (carrier (d) only)

- **The surface characters, classified exactly** (`q_anchor_signs.py`). In the all-plus form:
  - (d), m = 39: all three are of **cubic type** {a, a+13, a+26, −3a}, with a = 1, 3, 9.
  - (c), m = 84: two are of quadratic type {a, 42, a+42, −2a}; **(2,25,67,74) is of neither type.**
  - (b), m = 66: two are quadratic; **(1,25,44,62) and (2,37,44,49) are of neither type.**
- **Explicit curves for the cubic type** (`q_aoki_curve.py`, exact identity). For m = 3k, D_η = {X^k + Y^k + Z^k = 0, W³ = η·XYZ} with η^k = −3 lies on X^m + Y^m + Z^m + W^m = 0. The reason is that a + b + c = 0 implies a³ + b³ + c³ = 3abc. That these curves realize the cubic-type eigenclasses is Aoki's theorem (paper 201 [16]), which I have not re-verified.
- **The rest of the chain for (d).** The rank-4 character a is assembled from the three surface characters by one single-pair join, (36, 3) via X² × X² ⇢ X⁴, then one **two-pair** join with the third character, at (27, 12) and (30, 9). The second join is a correspondence X⁴ × X² ⊢ X⁴, not a rational map. So T ⊂ X⁴ is an intersection-theoretic image p_*(q*(T₁₂ × D₃) · Γ) and not an image of D × D′ × D″. Then S̃ is the H-cover T ×_{X⁴/G} C⁴, and S = φ(S̃) ⊂ A′ under the sum map composed with ε.
- **No eigen-projector is needed.** By `q_anchor_cycles.md` §2, every algebraic class on A′ is flat. So any raw cycle whose class has a non-zero V(ua)-component for the relevant u gives a non-zero Weil part. Some μ_m-translate of the raw cycle does, with positive coefficients only.
- **Codim 2.** Z = S + Γ + Γ + Γ + Γ (Pontryagin sum, 6-dimensional), where Γ is a complete-intersection curve of an ample class θ, so [Γ] ∝ θ⁷. Its class is [S] ∗ [Γ]⁴. Pontryagin product with [Γ] is, up to a scalar, the dual Lefschetz operator, so ∗[Γ]⁴: H¹² → H⁴ is an isomorphism (dual Hard Lefschetz). It is also U-equivariant. So the Weil part of [Z] is non-zero iff that of [S] is. `q_anchor_surface.py` gives rank Ξ = 112 with kernel T for ch(O_S) of this shape, the same as for the codim-2 case.

## 3. Step 2: what would be computable, and what is not

- **Bloch's semiregularity** H¹(Z, N_Z) → H³(A′, Ω¹) needs Z lci. Z is the image of the sum map S̃ × C⁴ → A′, which is not an embedding: it is already non-injective on the C⁴ factor through the symmetric group. Its singular locus is unknown and almost surely not lci. Not applicable.
- **Semiregularity for the map** f: Y = S̃ × C⁴ → A′ instead (Ran's theory of deformations of maps). The C⁴ factor is harmless, because curves follow A′_t. So the question reduces to deforming g: S̃ → A′ along the Weil family. Two things are needed:
  - H¹(S̃, N_g), from 0 → T_S̃ → O⁸ → N_g → 0 (if g is an immersion), which needs q(S̃) and H²(T_S̃);
  - the semiregularity map out of it, which needs the global derivative of g.

  S̃ is an H-cover, branched along explicit loci, of a surface built from the degree-39 curves D_η (smooth plane curves of genus 66 under a triple cover). Its invariants are computable in principle, but the cover, the two-pair correspondence and g are not available in explicit form. **Not feasible tonight; nothing here is computed.**
- **A structural remark on S̃.** S̃ has to deform together with A′_t. A fixed S̃ would need Hom(Alb S̃, A′_t) ≠ 0 along a positive-dimensional family, and there are only countably many quotients of a fixed abelian variety. So the test is a genuine Hodge-locus question for the pair (S̃, A′), the same difficulty in another form.

## 4. Prior work

I grepped all 294 rStation papers (Hodge5's download) for: Pontryagin, product(s) of curves, Lefschetz class, Aoki, and m/3-type curves. I found no explicit Weil cycle for quartic K, and no statement of §1 in this form. Papers 133 and 151 (gabrielov_cell) and paper 38 use Aoki's cycles on the Fermat side only. Item 1 is folklore (Lefschetz classes); I do not call it new.

**Checked by computation:** the identities and character types, the curves D_η lying on the surface, and the ranks Ξ. **Proved by hand:** §1 (short). **Quoted, not verified:** Aoki's realization of the cubic-type eigenclasses, and Hg(A′) = S (paper 206).
