# Lean audit, hypothesis side and proof-chain integrity (openai/math, Hodge for CM abelian varieties)

Date: 2026-12-03. Reading-only audit; nothing was built or run. Paths relative to
`<scratchpad>/oai_lean/math/lean/`. `C/` = `ComparatorChallenges/HodgeConjectureCMAbelianVarieties/`.
Pinned Mathlib rev d13f23b723b8a846827a245b89c10fc7d3f11612 (lake-manifest.json), Lean v4.34.1.

## Structure found
- The challenge side has its OWN definitions library: lake lib `HodgeConjecture` with srcDir `C/`
  (lakefile.lean:130-132), 257 files / ~52k lines, a modified copy of Paul-Lez/HodgeConjecture
  (Formal Conjectures authors; docs/032.md, C/NOTICE). Its declarations are placed in `_root_.OAI.…` names.
- The solution side (`OAI.AlgebraicGeometry…`) re-declares the same names (e.g.
  OAI/AlgebraicGeometry/ComplexMultiplication/Definitions.lean vs C/CM.lean;
  OAI/AlgebraicGeometry/Foundations/ProjectiveSpaceIs.lean vs C/HodgeConjecture/Definitions/AlgebraicGeometry/ProjectiveSpace.lean).
  I diffed these two pairs: identical up to namespace qualification/doc punctuation. Equality of all
  other duplicated definitions is what Comparator is supposed to check; not verified by me.

## (A) Class of X
- `IsProjective` (C/HodgeConjecture/Definitions/AlgebraicGeometry/ProjectiveSpace.lean:152):
  `class IsProjective (f : X ⟶ T) : Prop where nonempty_presentation : Nonempty (ProjectiveSpace.Presentation f)`
  with `structure Presentation (f) where ambientDimension : ℕ; immersion : X ⟶ ℙ(Fin (ambientDimension + 1); T);
  [isClosedImmersion : IsClosedImmersion immersion]; immersion_toBase : immersion ≫ toBase … = f`.
  `ProjectiveSpace n S := pullback (terminal.from S) (terminal.from (Proj ℤ[n]))`. = closed immersion into P^d_T over T. Standard.
- `Smooth` = Mathlib `AlgebraicGeometry.Smooth` (Morphisms/Smooth.lean:62). `IsIntegral X.left` = Mathlib scheme integrality.
- `↧ℂ` = Mathlib notation for `CommRingCat.of ℂ` (Mathlib/CategoryTheory/ConcreteCategory/Notation.lean; the challenge's own Notation.lean is an empty namespace importing it).
- `GrpObj X` = Mathlib `GrpObj` w.r.t. Mathlib's global instance in Mathlib/AlgebraicGeometry/Pullbacks.lean:711
  `instance : CartesianMonoidalCategory (Over S) := Over.cartesianMonoidalCategory _`. No competing monoidal instance in C/ (grep).
- Verdict: integral + smooth + projective + group object over Spec C = abelian variety over C. Faithful. Docstring in Variants.lean says the same.

## (B) CM hypothesis (C/CM.lean)
- `h1Comparison : ℂ ⊗[ℚ] H^1(X; ℚ) →ₗ[ℚ] H_dR^1(X) := TensorProduct.lift ((Algebra.lsmul ℚ ℚ H_dR^1(X)).toLinearMap.compl₂ (fieldToDeRhamCohomologyLinear ℚ X 1))`, i.e. z ⊗ v ↦ z • cmp(v).
- `fieldToDeRhamCohomologyLinear` (C/HodgeConjecture/Definitions/AlgebraicGeometry/Hodge/Filtration.lean:754) has
  `toFun := fieldToDeRhamCohomology K X n`, which is `(hypercohomologyMap X (fieldToHolomorphicDeRhamComplexInt K X) n).comp (hypercohomologyAddEquivConstantCohomology K X n).symm` -
  the map induced by K[0] → Ω^• (holomorphic de Rham complex on X(C) analytic). Genuine comparison map, not arbitrary/zero
  (subject to the other auditor confirming H^n, H_dR^n themselves).
- `hodgeFiltrationComplexSubmodule X p n` (Filtration.lean:839): `(p n : ℤ) : Submodule ℂ H_dR^n(X)`, carrier `hodgeFiltration X p n`
  = `(filteredToDeRhamCohomology X p n).range` = image of ℍ^n(F^p Ω^•) → ℍ^n(Ω^•), F^p = stupidTrunc ≥ p. So `X 1 1` = F^1 H^1_dR. Correct.
- `CMH1Data`: factors : ℕ; field : Fin factors → Type with Field, NumberField, NumberField.IsCMField; model : H^1(X;ℚ) ≃ₗ[ℚ] ∏ field i;
  preserves_hodgeFiltration : ∀ a z, h1Comparison X z ∈ F^1 → h1Comparison X ((id ⊗ diagonalAction a) z) ∈ F^1. `HasComplexMultiplication := Nonempty (CMH1Data X)`.
- `NumberField.IsCMField` (Mathlib CMField.lean:71): `[IsTotallyComplex K] [IsQuadraticExtension (maximalRealSubfield K) K]`,
  maximalRealSubfield = {x | ∀ φ : K →+* ℂ, star (φ x) = φ x}. Standard CM field.
- Mathematical reading (by hand, not Lean-checked): since cmp⊗C is an iso for smooth projective X, the condition says each a ∈ E = ∏K_i acts on
  H^1(X,Q) by a morphism of Hodge structures (rational ⇒ commutes with conjugation ⇒ preserves conj F^1 too). So E ↪ End_HS(H^1) = End^0(A)^(op),
  E commutative semisimple of Q-dimension dim H^1 = 2g. Conversely if End^0(A) ⊇ commutative semisimple E of dim 2g, A is isogenous to a product of
  isotypic CM pieces and E can be re-chosen as a product of CM fields (standard, e.g. Milne CM notes), and a faithful E-module of Q-dim = dim E is free of rank 1.
  Hence the hypothesis is EQUIVALENT to "A has CM (sufficiently many complex multiplications)". Requiring CM fields does not shrink the class of varieties.
  factors = 0 allowed (then H^1 = 0, A = point).
- Universe: `field i : Type` (Type 0) is harmless: every number field has a Type-0 model; X lives in Scheme.{0}.
- Verdict: faithful.

## (C) Vacuity
- No declaration in the local tree constructs a `CMH1Data X` or proves `HasComplexMultiplication X` for any X; the only 11 files mentioning them consume it.
  The final theorem is never applied. No concrete X with all four instance hypotheses was found (GrpObj instances exist for torsion/kernels/moduli objects, not paired with a CM proof).
- Mathematically the hypotheses are satisfiable (the point Spec C with factors = 0; any CM abelian variety), so no reason to think vacuous, but non-vacuity is not Lean-witnessed.
- The hypothesis is consumed constructively (ComplexMultiplication/Reference/CMDecomposition.lean `originalCMInput_hasCMH1`: `obtain ⟨d⟩ := hCM; exact ⟨originalCanonicalH1 X, rfl, rfl, ⟨d.canonicalDecomposition X⟩⟩`), not to derive False.

## (D) Integrity scan (textual)
Coverage: import closure from Solution.lean restricted to locally present files: 15,237 files, 1,279,253 lines
(15,236 under OAI/AlgebraicGeometry + Solution.lean). NOT covered: 740 directly imported OAI modules outside AlgebraicGeometry
(OAI.AlgebraicTopology, RepresentationTheory, Analysis, ArithmeticGeometry, Geometry, Algebra, NumberTheory, CategoryTheory, Topology, LinearAlgebra) and their transitive imports; Mathlib; other lake deps.
Counts (files/hits):
- `sorry`: 4/6, all inside doc comments ("sorry-free"); one comment (SheafCohomology/Projective/PullbackTensorMonoidal.lean:58) says two general-f statements "both remain `sorry`" in `Picard/InvertibleSheaf.lean` - that file does not exist in the local tree. No tactic/term sorry.
- `admit`: 60/63, all English "admit(s)" in comments.
- `axiom` declarations: 0 (1 hit is prose "sheaf axiom", DivisorClass/Chern/Rational/SectionGluing.lean:16).
- `opaque`, `unsafe`, `implemented_by`, `extern`, `native_decide`/`ofReduceBool`/`trustCompiler`, `#exit`: 0.
- `decide`: 250/440, sampled: small arithmetic facts (`0 < 2`, `(1 : WithBot ℕ∞) ≠ 0`) and Bool `decide (…)` terms.
- meta code: 1 `run_cmd Lean.modifyEnv (… LibrarySuggestions.nameDenyListExt.addEntry …)` (DivisorClass/Chern/HolomorphicGreen/NearAllOrders.lean:69, benign-looking); 19 files `import Lean.Util.CollectAxioms` / `Lean.LibrarySuggestions.Basic` / `Lean.Elab.Tactic.Omega` with no visible `#print axioms`. No `macro`/`elab`/`syntax` definitions.
- `set_option`: 8,871 in 3,862 files: 4,523 `backward.isDefEq.respectTransparency false`, 2,894 `…respectTransparency.types false`, 1,440 `backward.defeqAttrib.useBackward true`, 5 `cleanup.letToHave false`, 4 `warningAsError true`, 4 `autoImplicit false`, 1 `quotPrecheck false`. None disables kernel checking. Only `warningAsError false` is in Challenge.lean (needed for the `sorry`).
- `instance … : Subsingleton`: 2 (PEL flag recursion base cases, empty list index) - not cohomology.
- `attribute [-instance]`: 74 in 60 files (e.g. removing `schemeComplexPoints.instTopologicalSpace`); `attribute [local/scoped instance]` 1,445.
- `Classical.choice` 326 hits, `.choose` 550: ordinary usage in a classical development; not individually reviewed.
- Oddity: OAI/AlgebraicGeometry/HodgeConjecture/MainSubmission.lean exists only to import `Mathlib.CategoryTheory.Abelian.Monomorphisms` first, with a comment about two modules exporting "two proof instances with the same names and types". Unexplained; not obviously harmful.
- Stale docstring: ComplexMultiplication/CMCore.lean:16 "`cmHodgeClaim` below is a proposition, not a proved theorem. The required geometric realization of the four-factor switch has not been supplied." It is later proved (HodgeConjecture/CMReduction/Core.lean `cm_hodge`) from `Established.switches`.

## (E) Route
- Size: OAI/AlgebraicGeometry/HodgeConjecture: 1,939 files in closure, ~190k lines (HeckeCycles 842 files/67k, CMExtraction 557/45k, ThetaCycle 325/32k, DegreeTwo 301/28k, CMVariety 62, CMReduction 59, 65 top-level). Closure touches 36 OAI/AlgebraicGeometry subdirectories (AbelianScheme 1852, Divisors 1242, Resolution 1183, CycleClass 1086, HilbertScheme 991, DivisorClass 968, Picard 944, IntersectionTheory 926, AbelianModuli 854, ComplexMultiplication 592, PELModuli 564, Isogenies 528, …) plus 10 other OAI top-level areas.
- Top level: MainSolution → `originalHodgeClass_nativeThomAlgebraic` → `CMReduction.Core.cm_hodge : cmHodgeClaim` (∀ CM abelian A, p ≤ dim: geometricAlgebraicClasses p = rationalHodgeClasses p) = `four_factor_switches_imply_cm` applied to "Established" inputs: scalar trace descent, connectivity by pair switches, proper pushforward / graph pullback / exterior product of cycle classes, polarized pairing, Riemann realization of CM types for Galois CM E, algebraicity of rational H^1 maps and Lefschetz (1,1) (DegreeTwo), exterior cohomology of abelian varieties, cycle classes are Hodge (via `resolution_of_singularities` and Hodge decomposition), and `switches` = four-factor switch algebraicity from `SurfaceConstruction CycleCoefficientsP.p54_input`.
- Keyword presence in closure (files by content): Theta 963, Hecke 1389, ball 824, unitary 295, PEL 1674, Frobenius 994, Tate 788, crystalline 29, slope 43, weakly admissible 1, Kudla/Millson 0, Shimura 2.
- Not a short route. Reduction to monomials/"switches" then theta/Hecke cycles on PEL/ball-type moduli with Frobenius/Tate comparison is visibly there; "Kudla-Millson" by name and slopes/weak admissibility are essentially absent by keyword (may be named differently or routed otherwise). I did not match Lean lemmas to paper sections.

## (F)/(G) see handback report. Docs: ComparatorChallenges/README.md is 7 lines (install comparator, landrun, lean4export; `lake env comparator <json>`), no statement of guarantees or of human audit; docs/032.md gives scope and credits Paul-Lez/HodgeConjecture for the statement.
