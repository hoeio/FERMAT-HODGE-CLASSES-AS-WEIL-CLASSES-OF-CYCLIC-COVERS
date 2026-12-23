# The anchor of paper 201 as cycles on A′: what can be said (answer to Hodge5, 23 Dec 2026)

Scope: the three quartic eightfolds (b), (c), (d) of paper 201 Thm 5 (manuscript `paper/rstation_201v3/paper.md`).
Script: `o_scripts/q_anchor_sheaf.py`, with output in `q_anchor_sheaf_output.txt` (exit 0, ALL ASSERTIONS PASS).

## Verdict

1. **Feasibility of the requested computation: negative.** Paper 201 does not give the anchor as cycles on A′, so I did not attempt the computation. §1 says why.
2. **Q2 is decided structurally, with no computation.** Every algebraic cycle on A′ has a flat class. So on A′ itself, non-flat classes cancelling in Z⁺ − Z⁻ cannot happen.
3. **Q3/Q4: the single-subscheme route is not closed.** There is a **reduced effective** codim-2 cycle Z on A′ with [Z] = w + N·h², where w ≠ 0 is a Weil class, h is ample and N ≥ 1. This follows from linkage (§3). Q4's premise fails, so there is no structural reason forcing a K-theory class.
4. **For any such Z, ch(O_Z) is flat and rank Ξ_{O_Z} = 112, the maximum.** (PR #1011 already has 112 for I_Z ⊗ L; see §4b. B–B's pure-form no-go does not apply, because ∫ w·NS⁶ = 0 forces [Z] to have an NS² part.) This was computed for 6 choices of higher Chern characters. The kernel is exactly the forced 8-dim tangent T of the Weil family, with no gerby part. So:
   - Markman's weak criterion for O_Z is equivalent to "O_Z extends to first order along all 8 directions of the Weil family";
   - the singularities of Z are invisible to the node lemma.

   The route reduces to a Bloch / Buchweitz–Flenner semiregularity question for a subscheme that exists but has no explicit model.

## 1. Why the paper's cycles cannot be written on A′ in our basis

The minus signs in Thm 5 do not belong to a cycle on A′. They live in the formal group Z[Z/m∖0]/([x]+[−x]) of Fermat characters, as in Aoki's cancellation rule (paper 201 §4, [16, Thm 1–4]). **The minus signs are not even signs.** In this group −[b] = [−b], and −b is the conjugate character, which is again a Hodge character of the Fermat surface. Each identity therefore has an all-plus form. Checked exactly in `o_scripts/q_anchor_signs.py` (exit 0):
  - m = 66: (1,25,44,62) + (64,33,31,4) + (2,37,44,49) + (55,33,22,22);
  - m = 84: (1,42,43,82) + (2,25,67,74) + (79,42,37,10);
  - m = 39: (1,14,27,36) + (3,16,29,30) + (35,22,12,9).

So the "Z⁺ − Z⁻" shape of the anchor is an artefact of notation. Any genuine signs come later, from the rational eigen-projectors in step 2 below.

The actual algebraic class on A′ is produced by a chain of five steps:

1. **Hodge (1,1)-classes on Fermat surfaces of degree m = 66, 84, 39.** They are algebraic by Lefschetz (1,1). No explicit curves are given. Lines are not expected to be enough: all three m are divisible by 3, and for such m Aoki and Shioda need extra cycles beyond lines. I have not checked this for these particular m.
2. **The Shioda–Katsura inductive structure, X² × X² ⇢ X⁴** (a blow-up, then a quotient by μ_m), together with eigen-projectors. Their coefficients lie in Q(ζ_m), and they become rational only after Galois traces. The traces have coefficients of both signs.
3. **The transfer to C⁴ and J^new** (Schoen, in the form of Li [1, Thm 1.1]). It is a correspondence, and the paper gives no explicit form of it.
4. **Folding by ε = (1/N)Σσ^i, then restriction along A′ → A′^N.**
5. Neither `paper/certificate.py` nor `referee3/cert.py` builds cycles. Both verify the identities between characters only. (I checked the paper's §7 description, not the code.)

Writing Z_i ⊂ A′ explicitly would require explicit generators of Pic of three Fermat surfaces of degree up to 84, and explicit models of every correspondence above. That is a project of its own, and it is unnecessary for Q2–Q4.

## 2. Q2: every algebraic cycle on A′ has a flat class

Paper 206, Thm B (via Flapan, Prop. 11.3, once End⁰ = K): Hg(A′) = S := Res_{K⁺/Q} SU_K(V, h).

S is also the Hodge group of a Hodge-generic member of the 8-dimensional split Weil family through A′. A generic member has End⁰ = K and the same hermitian form, so its Hodge group lies in S, and it is not smaller than Hg(A′) = S. Hence:

  {Hodge classes of A′} = (H^*(A′, Q))^S = {classes that stay Hodge on the whole family} = the flat ring.

This holds in every degree. In H⁴ it is Sym² NS ⊕ W_K, where W_K is a K-line, of dimension 4 over Q. Every algebraic cycle on A′, each Z_i included, has a Hodge class and so a flat class. Classes that are Hodge but not flat do not exist on A′. Any cancellation in the anchor happens upstream, on the Fermat surfaces and on C⁴, not on A′.

## 3. Q3/Q4: a reduced effective representative exists (by linkage)

**Lemma.** Let X ⊂ P^M be smooth projective and Z₀ ⊂ X integral of codimension c. For d ≫ 0 there is a reduced effective cycle Z₀′, every component of codimension c, with Z₀ + Z₀′ = (d h)^c as cycles. So −[Z₀] + d^c h^c = [Z₀′] is effective.

*Proof.* Take d large enough that I_{Z₀}(d) is globally generated. Let H₁, …, H_c be general members of |I_{Z₀}(d)|. Off Z₀ the system has no base points, so the H_i meet properly there. Every component of ∩H_i other than Z₀ has codimension exactly c, and ∩H_i contains Z₀. At a general (smooth) point of Z₀, c general elements of a generating set of I_{Z₀} generate I_{Z₀}, so Z₀ occurs with multiplicity 1. Take Z₀′ to be the remaining components. They are reduced by Bertini off Z₀. □

**Applying it to A′.** Take an algebraic class w ≠ 0 in W_K: one exists by paper 201 Thm 5 (not re-verified here). Write w = Σ Z⁺_j − Σ Z⁻_k with integral Z^±. Apply the Lemma to each Z⁻_k, choosing the hypersurfaces generically so that no residual component equals some Z⁺_j. Then Z := Σ Z⁺_j + Σ_k (Z⁻_k)′ satisfies [Z] = w + N h² with N = Σ_k d_k² > 0. If some Z⁺_j repeat, replace them by translates: translation acts trivially on cohomology. Then Z is a **reduced** subscheme of A′. By §2, [Z] and all of ch(O_Z) are flat. The Weil part of [Z] is w ≠ 0.

So positivity puts no constraint here, and Q4's "structural reason" does not exist. The price is that Z is not explicit: N and the Z⁻_k are unknown.

## 4. The weak criterion for O_Z: rank 112, kernel = T, no gerby part (computed)

O_Z with codim Z = 2 has ch₀ = ch₁ = 0 and ch₂ = [Z] = w + N h². Its higher ch_k lie in the flat ring by §2. `q_anchor_sheaf.py` computes rank Ξ on the split quartic-CM eightfold, using the machinery of `q_weil8_rank.py`, with exact arithmetic checked at two primes:

| ch (θ, θ′ two independent NS classes, w = w_c with c generic) | rank Ξ / 120 | ker | blocks [∧²T, T⊗Ob, ∧²Ob] |
|---|---|---|---|
| control: 1 | 28 | 92 | [0, 0, 28] |
| control: e^θ + w | 104 | 16 | [28, 56, 28] |
| w + θ² | **112** | 8 | [28, 56, 28] |
| w + θ² + θw | 112 | 8 | [28, 56, 28] |
| w + θ² + θw + w² | 112 | 8 | [28, 56, 28] |
| w + θ² + θ³ + θw + θ⁴ + θ²w + w² | 112 | 8 | [28, 56, 28] |
| w + θ² + θ′w + w² | 112 | 8 | [28, 56, 28] |
| w + θθ′ + θw + θ′w + w² | 112 | 8 | [28, 56, 28] |

Every case reaches the Griffiths bound of 112 (`q_xi_eightfold.md` Q1). The ∧²T and ∧²Ob blocks have full rank, so the kernel has no gerby part. The kernel is therefore the forced 8-dim T(Weil family) ⊂ H¹(T). Consequences:

- **WC(O_Z) ⟺ ev_{O_Z}|_T = 0 ⟺ O_Z lifts to first order along each of the 8 Weil directions.** The second equivalence is the one Hodge5 checked by hand.
- **The singularities of Z do not matter at this level.** The node lemma (`q_xi_eightfold.md` Q3, `q_node_general.py`) obstructs only bivector (gerby) directions, and Ξ_{O_Z} has none in its kernel. For example, components of Z meeting transversally in codim 4, locally (x₁,x₂)∩(x₃,x₄), would kill a mixed-leg bivector, but no such bivector lies in ker Ξ.
- **The sufficient condition is classical.** Bloch semiregularity, when Z is lci, or Buchweitz–Flenner semiregularity of the perfect complex O_Z in general, gives the lift to all orders: σ: Ext²(O_Z, O_Z) → ⊕H^{q,q+2} injective on the obstruction space. The linkage Z is not lci where Z⁺ and the residuals meet, so the Buchweitz–Flenner form is the one to use.

### 4b. Prior art, and where B–B's no-go stops (added after reading `r_prior_semireg.md`)

- **Not new.** truth-mines PR #1011 already states rank 112 for E = I_Z ⊗ L when Z is a codim-2 regular immersion, through its "Chern–Hankel" hypotheses (`r_prior_semireg.md` §3). The table above recomputes that number for O_Z with flat ch, nothing more.
- **B–B's pure-form theorem** (`thm:cmpurefalse`): σ_E is not injective when ch(E) stays Hodge on every Weil torus of S_F (16-dim) and ch₂ ≠ 0, for example ch = c + Nω. **It does not reach O_Z, because positivity forces an NS part.** Computed: ∫ w·θ⁶ = 0 and ∫ w·θ³θ′³ = 0 for the two NS classes used above (exact, in the `q_weil8_rank` model), so ∫ w·h⁶ = 0 for every NS class h. An effective Z has ∫[Z]·h⁶ > 0 for h ample, so [Z] = w + (non-zero NS² part). On a very general Weil torus NS = 0, so ch(O_Z) is Hodge only along the polarized 8-dim family, where w is Hodge anyway, and B–B's contradiction does not arise.
- So the effective-cycle route sits exactly in the gap B–B leave open. Full semiregularity of some O_Z with [Z] = w + N h² is neither proved nor excluded by any of the four sources in `r_prior_semireg.md`. This is the eightfold counterpart of B–B's own remark for F₂ on the fourfold ("sheaves locally free on smooth divisors ... are not reached").

### 4c. Same test for SURFACES S ⊂ A′, codim 6 (`o_scripts/q_anchor_surface.py`, exit 0)

The cycles that come naturally from the construction are images of subvarieties of C⁴ under C⁴ → J^new → A′. These have dimension at most 4, so they are not codim 2. The Weil class reaches them through the Lefschetz isomorphism, as w·θ⁴ ∈ H¹². Results for O_S:

| ch(O_S) | rank Ξ | ker | blocks |
|---|---|---|---|
| [S] = wθ⁴ + θ⁶ | 112 | 8 | [28, 56, 28] |
| plus ch₇ = θ⁷ + wθ⁵ | 112 | 8 | [28, 56, 28] |
| plus ch₈ = θ⁸ | 112 | 8 | [28, 56, 28] |
| [S] = wθ²θ′² + θ³θ′³ | 112 | 8 | [28, 56, 28] |
| [S] = w²θ² + θ⁶ | **100** | 20 | [28, 44, 28] |
| control: a point, θ⁸ | 28 | 92 | [28, 0, 0] |

- So an effective surface with a Lefschetz–Weil component behaves exactly like the codim-2 case: rank 112, the kernel is T, and there is no gerby part.
- The w² row is a side remark. Rank 100 is a value B–B's family γ = ω + Σc_kθ^k does not take (B–B `thm:quarticrank`). The 12 extra kernel directions lie in H¹(T), so the class w²θ² stays Hodge on a family larger than the Weil family. I did not identify that family.

## 5. What this does and does not change

- It removes one possible structural obstruction: Q4's single-subscheme route is open in principle. It produces nothing algebraic beyond what paper 201 already gives at the single point A′.
- The open step is the same one paper 51 and PR #1011 face, now for a *structure sheaf*: does some reduced Z with [Z] ≡ w (mod Nh²) on A′ extend to first order along the Weil family? Linkage gives no control over this. A Z with an explicit model is needed, for example one whose ideal sheaf comes from the Fermat-surface curves through the correspondences, and that is the computation §1 says is not available.
- **Odds.** I do not see a lever here beyond the reformulation. A useful negative test would be cheap: if some explicit effective Z with nonzero Weil part were ever written down, ev_{O_Z}|_T is a finite computation in Ext²(O_Z, O_Z). Nobody has such a Z.

**Checked by computation:** the table in §4. **Proved here by hand, short:** the Lemma in §3 (standard linkage; it is classical, e.g. Peskine–Szpiro, and I claim nothing new). **Quoted, not re-verified:** Hg(A′) = S (paper 206 Thm B and Flapan), and the algebraicity in paper 201 Thm 5.
