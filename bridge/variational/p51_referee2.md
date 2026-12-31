# Second referee report on `p51_comparison_note.tex` (version of 28 Dec 2026)

Referee: an AI instance, asked to be hostile. No human has checked this report. 30 Dec 2026.
What I did: read every proof line by line and redid the sign and gauge computations by hand. I re-ran `o_scripts/q_p51_gaps.py` (exit 0, all assertions pass, same output as the saved file). I checked the abstract of Yekutieli's arXiv 1103.1035. I did not re-read Lowen–Van den Bergh, Keller or Mukai, and I did not open paper 51 itself. Inputs labelled "paper 51 §x" are taken on trust, as the note says.

**Short verdict.** I found no error that breaks a proof. Every lemma I checked is correct, or correct up to a gap that one or two sentences close. The weak points are not in the long computations. They are in three places:
- definitions that are used before they are fixed: what `ev` means in (I4), and which identification of HH² stands behind "first-order class u";
- one false sentence in Lemma dolb(b), whose conclusion still holds;
- the hand-over of inputs in the final section, item 4: the symmetry group behind p for F_g, and the step from F₂^∨ to V^∨.

---

## 1. Item by item

### Section 1–2 (set-up, Lemma Onu, Def. twisted, curved base of the model)
- **Right-linearity of K_P and [∇,K] = 0**: correct. I checked ∇²(s⋆f) = ∇²s⋆f + s⋆[c,f]. The right-module sign convention K = ∇² + R_c is consistent with c being the curvature of the base.
- **Lemma Onu**: correct. ∂̄'(f₀+tf₁+t²f₂) = ∂̄f₀ + t∂̄f₁ + t²(∂̄f₂ + Wf₀). The local inverse f ↦ f − t²Σω_jD_jf is right.
- **β_i, f_ij, b_ijk**: correct. b represents the de Rham class of B_t, because ∂β_i = 0 and ∂f_ij = 0. It is central and is killed by W.
- **Curved base (𝒜₂, ⋆_π, d+t²V, −tB_T)**: correct. The Moyal commutator is [B,f]_⋆ = t{B,f} + O(t³): the t² terms are symmetric and cancel. So d'² = t²[d,V] = −t²{B_T,·} = [c,·].

### Lemma res — correct (one expository gap)
- The local computation of G → T_i(G) is right. A degree-1 form h(u)du is the coboundary of (0, ∫₀¹h, ∫₀ᵘh), using V∩U¹ ⊂ U⁰¹.
- The terms of 𝒞 are fine sheaves (modules over C^∞).
- *Gap (cosmetic).* It is asserted, not argued, that the map on global sections is the GAGA comparison map. Fix: one sentence. Both complexes are resolutions of G and G^an, and the map T(G)^an → 𝒞⊗G^an is compatible with the augmentations, so the induced map on hypercohomology is the canonical one.

### Lemma hom — correct
- (a): D²g = ∇_Q²g − g∇_P², and the R_c terms cancel by right-linearity.
- (b): the t-adic filtration has fine graded pieces sHom_𝒞(P₀,Q₀). Local lifting holds because P is locally free.
- (c): *cosmetic.* State that P₀ = 𝒞⊗G carries the tensor differential, not merely an isomorphic underlying module.

### Lemma gauge — correct
I redid the computation: (∇^a)²s = ∇²s − s⋆(d'a + a⋆a). The Leibniz rule for d' + [a,·] checks, and K is unchanged.

### Prop. move — correct
- αα = 0. [tα,f]_⋆ = t²{α,f} + O(t³). The new curvature −tB₀ is central, so d''² = 0, which forces dv_j = 0 (evaluate on z_j).
- φ = 1 − t²Z: φ⁻¹(d+t²V')φ = d + t²(V' − [d,Z]) = d + t²W⁰. The twisted action s·f = s⋆φ(f) satisfies the Leibniz rule for d + t²W⁰. K is unchanged.

### Lemma ambient — correct
- Associativity of ⋆'' at order t²: checked.
- Leibniz defect: (t²/2)π₂^{ij}[∇₀,∇_i]s·D_jf = (t²/2)π₂^{ij}A_is·D_jf, cancelled by −(t²/2)π₂A_i∇_j. A_i is right-linear (checked).
- Curvature: [∇₀, w_j∇_j] = −w_jA_j (uses dw_j = 0 and the left action of odd forms). [∇₀, −½π₂A_i∇_j] = +½π₂A_iA_j (uses ∇₀A_i = −A_i∇₀).
- The new base is a curved base, since −B_t is constant and W has constant coefficients.
- *Fixable gap (definitions).* "lie in the images under ev_{E₀}" presupposes a definition of ev_{E₀} on HH²(X). The note never gives one in Part I. The formulas match the arity-0 components of the cup products of Lemma dolb (β̂β̂', β̂θ_j, θ_iθ_j). Fix: in §1 define ev on HH² = H²(𝒪) ⊕ H¹(T) ⊕ H⁰(∧²T) by (B, W, π) ↦ [B·id − Σw_jA_j + ½π^{ij}A_iA_j], or forward-reference Lemma dolb. Then state (I4) for this map. Only the image matters, so signs are irrelevant, as the note says.

### Lemma perfect — correct
- Flatness of S gives exactness of both sequences, including injectivity of t: M/t²M → M.
- Lifting cocycles works because H⁰(M) → F_x is onto.
- The five-lemma induction is right, and local freeness spreads to a neighbourhood because the cone mod t is a complex of coherent sheaves.

### Prop. geom — correct
- 1⊗∂̄' is well defined on 𝔉_i ⊗_{𝒪_ν} 𝒟_ν, because ∂̄' is left 𝒪_ν-linear.
- Gauge by a = −β_i: [β_i,·]_⋆ = 0, and the curvature is −∂̄β_i − t²Wβ_i + β_i∧β_i = −B_t.
- The glueing identity was checked in degree 0. It extends to all degrees by right-linearity, and the cocycle closes.

### Lemma adjust, Lemma key, proof of Theorem main — correct
- In Lemma adjust: D₀r₁ = 0 follows from Lemma hom(a). The correction g − th̃, ∇ + tã works. Changing the lift ã changes O by D₀θ.
- The last claim of Lemma adjust: conjugation by e^{th̃} gives ∇ + t(ã + [∇,h̃]) + t²(·), and ã + [∇,h̃] is a right-linear lift of a + D₀h. This is right.
- Main proof:
  - (E''₍₀₎)^{a₀} and E''_{a₀} have the same sheaf and action: α, ζ_j and ∇_j do not depend on a, and tã₀ stays right-linear modulo t³ for the modified actions (checked for ⋆'').
  - Their connections agree mod t² and satisfy the same Leibniz rule, so they differ by t²θ.
  - The contradiction then follows.
- *Cosmetic.* p is defined on Ext²(F,F), while the classes live in Ext²(E₀,E₀). Say once that they are compared through g₀, and that ev is natural under this identification.
- **Verdict on Theorem main: correct, given (I1)–(I4) and the ev definition above.** It is a theorem about the particular model (𝒪_ν, B_t) of geometric deformations, and it claims nothing more.

### Section "Where the inputs come from"
- (I3): the character argument is sound.
  - Cross terms a_χa_χ' with χ ≠ χ' are not invariant.
  - Each a_χ² vanishes because a_χ is itself tangent to a family.
  - The O-class depends only on [a], so a can be taken with pure characters (average over Γ).
- (I4): *fixable gap.* The text omits that ev_F is Γ-equivariant (F is Γ-linearised). That is what sends the non-invariant part of HH² into the kernel of p. Add the sentence.

### Section abstract

**Lemma sub — correct.**
- [φ,ψ]₀(M) only involves φ₁(ψ₀(M)).
- [φ,ψ]₁(e) involves exactly the listed terms.
- The quotient C/K_e is the stated cone; e ≠ 0 and M ≠ N are what allow φ₁(e) to be prescribed freely.
- The projection of the cone to 𝒜(M,M) has kernel cone(∘e), which is acyclic.

**Lemma liftMC — correct.**
- The iterated bracket with arity-0 δ is (φ{δ}){δ} = 2φ{δ,δ}, so exp(ad δ) gives Σ_n (m+μ)_n(δ,…,δ).
- The factorisation e^γ = e^κe^δ is right. g⁰⊗𝔪 = K_M⁰⊗𝔪 ⊕ Δ⊗𝔪 is a vector-space sum of subalgebras in a nilpotent Lie algebra, so the product map is bijective by induction on the 𝔪-adic filtration. The note says only "as 𝔪 is nilpotent"; one sentence would make it explicit.

**Lemma GM (filtered Goldman–Millson) — correct.**
- The base case N = 1 is not written. It is trivial: L is abelian, MC(L) = Z¹, and gauge classes are H¹.
- The induction step is right. I checked:
  - centrality of I = F^N;
  - closedness of c = dx̃ + ½[x̃,x̃];
  - the surjectivity construction;
  - in the injectivity step: Stab(x) = exp Z⁰(L,d_x) (the operator (e^{ad g} − 1)/ad g is invertible); B⁰ is an ideal in Z⁰, so exp(a+b) = exp(a)exp(b'') with b'' ∈ B (by BCH modulo the ideal); and the order of the factors is harmless because e^{w'} is central and acts by translation by −dw'.
- No boundedness is used, as claimed.
- Citation: arXiv 1103.1035 (Yekutieli, "MC elements in pronilpotent DG Lie algebras"). Its abstract says it extends Goldman–Millson "to the unbounded pronilpotent case". So the citation is used within its scope. It is not needed anyway, since the note's own proof covers g⊗𝔪.

**Prop. inv — correct, given Keller's theorem.**
- The restrictions are strict maps of dg Lie algebras (𝒢(A',A) = 0).
- The K_M(𝒢) → K_M(𝒜) comparison is right.
- e∘ and ∘e being quasi-isomorphisms follows from e inducing an isomorphism of modules (with RHom computed against the representable).
- Hypotheses of Keller / Lowen–Van den Bergh 4.1.1–4.1.3 (from memory, not re-read here): these are statements about the product-totalised Hochschild complex of a dg category over a field, for a bimodule that is derived fully faithful on both sides. That is the situation here. Bar resolutions over a field make cofibrancy unnecessary.
- *Expository gap (medium).* "Categorical deformation of Perf(X)" is defined only up to the bijections of (a), and these depend on the bimodule. Autoequivalences act non-trivially on HH². So "first-order class u" in Theorem abstract has a meaning only after one fixes the identifications by bimodules that induce the identity functor (GAGA / extension of scalars). Fix: one sentence after Prop. inv.

**Def. Ob / Lemma Obgauge — correct.**
- (a): checked the four t² terms. [κ₁,μ₁] and ½[κ₁,[κ₁,m]] stay in K_M, and [κ₂,m] contributes ±dκ₂,₀(M).
- (b): correct, but the last step is terse. Write e^{t dh} = g·s, with s = exp([m+μ, th]) in Stab(μ) and g = exp(−t[m₂,h] + t²Y) in exp(L_M⁰). Then e^{ta'} = (e^{ta} g e^{−ta}) e^{ta} s, and Ad(e^{ta})g is still in exp(L_M⁰): its order-t part is unchanged. Write this out; "differ, up to exp(L⁰_M), by …" hides the conjugation.
- (c): correct.
- The remark "o_M(e^{ta}·μ) = [O_{E^a}]" is right: twisting by δ = tã gives curvature K + Dδ + δ², which is Σ(m+μ)_n(δ,…) in the splitting.

**Lemma ob — correct.**
- (a): both inclusions hold. The reverse one uses GM surjectivity for L_M and then GM injectivity for g⊗𝔪.
- (b): correct up to a sign. The t² arity-1 equation on e gives O_N e ∓ e O_M ± dr = 0. The sign between the two O-terms is the one in the cone differential of Lemma sub ((x,y) ↦ ex − ye). Under that convention it is a minus, so e takes o_M to o_N. State this, or say "up to a universal sign": non-lifting only needs 0 ∉ Ob.

**Theorem abstract — correct, given (I1)–(I4) and the identification of HH² above.**
- The gauge to tμ₁ + t²μ₂', and ν = [μ₂' − μ₂], are right. μ ∈ MC(L_{E₀}) because E is first-order flat.
- Obgauge(b) gives the set {[O_{E^a}] + ev_{E₀}(ν)}.
- The claim "the L^m, m odd, generate Perf(X)" needs one line: {(L²)^{−k}} is an ample sequence, and tensoring by L^{−1} is an autoequivalence.
- *Precision.* (I4) is used here for the abstract characteristic map HH²(𝒜∪{E₀}) → Ext²(E₀,E₀). Its image is intrinsic: restrictions commute with ev, by the arity-1 equation on e at first order. So (I4) should be stated as "p kills the image of the characteristic map", which makes it independent of any HKR choice.
- *Optional robustness remark.* The lifting notion of Def. abstract uses a twisting cochain on M itself. A lift as a twisted complex over the deformed category reduces to it: add the reduced twisted complex as an object and use the last clause of Prop. inv and Lemma ob(b). Worth a remark, since paper 51 and Markman may mean the broader notion.

### Section classes

**Lemma dolb — (a) correct; (b) conclusion correct but one sentence wrong; (c) correct.**
- (a):
  - Existence of P_G and of connections: the obstructions lie in cohomology of fine sheaves.
  - The base (𝒜^{0,•}[t]/t³, ⋆_π, ∂̄+tW, −tB) is a curved base (W constant, W² = 0).
  - *Missing remark:* the gauge class does not depend on the choice of the P_G. Put two choices in one category, and both restrictions correspond to it by the last clause of Prop. inv, through the identity bimodule.
- (b):
  - I checked by hand that g̃ = g + (t/2)π(∇_ig)∇_j is right-linear for the modified action. ⋆ is associative mod t² without the ∇_i commuting.
  - The arity-2 component is ½π(∇_ig)(∇_jh). The arity-0 component is −B − w_jA_j + ½πA_iA_j.
  - The script `q_p51_gaps.py` Part 1 confirms all three arities exactly in a free algebra.
  - **Wrong sentence.** "Given the component of arity 2, the cocycle condition determines the coefficients in arity 1, and then the one in arity 0" is false as stated. It determines them only up to a cocycle with vanishing arity-2 part, i.e. up to H¹(T)- and H²(𝒪)-type classes.
  - Fix: delete it. Say instead that the three formulas are exact cochain identities (by hand and by the script), so the structure *equals* the stated combination of cup products for the sign conventions used. Any other convention changes only the overall sign of each type.
- (c): the glued category built from a strict curved functor is right. The functors induce the identity on Perf(X), so this is the canonical identification required above.

**Lemma HH1 — correct, with one missing case.**
- (i) and (iii) are right. For (iii), on G⊗N the cocycle θ_j minus Ψ_*θ_j is the scalar ĥ_j.
- (ii) uses Mukai's relations over C[ε]. These are identities of kernels that hold over any base by the theorem of the square / biextension property of the Poincaré bundle. Fine.
- *Fixable gap.* Prop. class applies (ii) to the *partial* transform in the z-factor (id_{X_a} ⊠ FM_{X_z}), not to the full transform of an abelian variety. Fix: state (ii) for id ⊠ Ψ. It follows from (ii) by external product of kernels, plus compatibility of Ψ_* with external products (Künneth for HH¹ of a product).

### Section product

**Theorem product — correct, given (J1), (J2).**
- The Moyal product of a block-diagonal bivector factorises exactly (the mod-t³ cross term π_xπ_y/4 matches). So the extension of scalars along 𝒜_X ⊗ 𝒜_X → 𝒜_{X×X} is a ring map.
- K = K_P ⊗ 1 + 1 ⊗ K_{P'}.
- Changes a⊗1 + 1⊗b̃ give the curvature of the pair, because the cross terms are graded commutators of operators on different factors.
- ρ kills 1 ⊗ Ext²(F₂').
- The translation by ev_Q(ν) is right.
- Used without citation: Künneth for HH*(X×X), and ev_{F⊠G}(α⊠β) = ev_F(α) ⊠ ev_G(β). Both are standard: write HH* = Ext(𝒪_Δ, 𝒪_Δ) and take external products of kernels. Give a reference.
- *Notation clash.* O₁, O₂ here are the obstruction classes of the two factors, but O₁ earlier means the order-t curvature. Rename them O^{(1)}, O^{(2)}.

**Prop. family — correct.**
- Generation is right: T is a summand of (T⊗𝓗₀^∨)⊗𝓗₀ via tr/rk, in characteristic 0.
- The TW–Čech category of 𝒴₍₂₎ is R-flat and strict (μ₀ = 0).
- The first-order class is c(0,W,0).
- *Precision.* "𝓑 lifts along μ(𝒴)" must be read in the category 𝒜∪{𝓑}, with the unique extension of μ(𝒴) given by the last clause of Prop. inv. Say so; it is what the proof does.

**Prop. class — correct, one inaccuracy, one redundancy.**
- I checked the coordinate change, the θθ expansion and the β expansion.
- No θθ survives after the z-transform. ξ is antisymmetric in 1↔2 for all signs (the script, Part 2).
- b' = 0 by the trace, and ξ⌟ch_k = 0 by cyclicity. Here Σw_jA_j = 0 in Ext², times At^{k−1}, traced, gives (1/k)·ξ⌟tr At^k.
- *Inaccuracy.* The value of v on L^n ⊠ 𝒪 is not "±λβ̄₁β̄₂ ± n²h₁h₂". There is also the term ∓λβ^y₁β^y₂ from B₀' = −B₀ on the second factor. It lies in the Künneth summand H⁰ ⊗ H², is non-zero for every n, and alone gives v ≠ 0.
- *Redundancy.* ξ ≠ 0 also follows directly: its N_a-coefficient is ±1, whatever the signs. Either keep the argument and correct the formula, or replace it by this remark.

**Theorem family — correct, given (J1)–(J3).**
- The rescaling t ↦ s⁻¹t is right.
- Prop. inv(b) applies through the composite equivalence.
- The first-order class is compatible with R → C[t]/t².
- *Cosmetic.* 𝓑 is "the image of Q up to shift". Say that lifting is invariant under shift, or apply Prop. inv(b) to 𝓑[k].

### Final section, item 4 — fixable gaps in the hand-over of inputs
1. *Symmetry for F_g.* (I3) and (I4) for F_g "as for F" need:
   - the group used by p (Γ, "and two transpositions") to act on F_g, for the g used in §6.2 (generic, and dense in PGL₅ for stability);
   - Ψ, or the rank test, to be defined there.
   The project's §6.3 review asserts "g∘f is Γ⋊S₄-invariant because f is". That needs g to commute with the action of Γ⋊S₄ on the five sections. For diagonal g, or if Γ acts by scalars on the five sections, the Γ part is fine. Transpositions of factors generally do not commute with a dense g. Fix: state exactly which group acts on F_g for general g. Define p as the Γ-invariant projection only, if the transpositions are not needed; check that (I2) by openness and the functional used are for that p.

   Caveat: the full obstruction was computed only at diagonal g (project table). I cannot settle this without paper 51. It is a referee question, not a found error.
2. *F₂' versus V^∨.* The text argues with Ext²(V^∨, V^∨), but F₂' = F₂^∨ is V^∨ twisted by a line bundle on the S-factor. Add the step:
   - u' is pulled back from A, so by Künneth ev_{F₂'}(u') = ev_{V^∨}(u'_A) ⊠ 1;
   - the trace of ev_{V^∨}(u'_A) is rB₀ − π⌟ch₂(V^∨), using B₀' = −B₀ and π' = −π;
   - it vanishes because π⌟ch₂ "along A" agrees with that of F₁, for which the trace of ev(u) = 0;
   - the twist by L_S^N does not change π⌟ch₂, since c₁(L_S) has no A-components and c₁(V) = 0.
3. *(J3) first part.* The script argument is correct.
   - P_ξ is linear in ξ, and P_{N_a} + P_{N_b} = 0 at 7 points with degree ≤ 4 in N (θ_S³ = 0). Hence it vanishes identically.
   - So xN_a + yN_b kills ch(𝓑) iff (x−y)P_{N_a} = 0.
   - P_{N_a} has the coefficient −24300000 − 108000N⁴, which has no real zero.
   - It rests on the cohomological transform in `q_p51_sec67_orlov.py`, which is taken as given.
4. Other items in this section: §6.2 stability, §7.4 existence of the family, Gabber. These are cited, which is acceptable for a note that lists its inputs.

### Citations, other
- Lowen math/0407019, Lowen 0707.2602, Block math/0509284 and Baranovsky–Huey 2607.12910 appear only in the comparison paragraph and are not used in proofs. I did not verify the theorem numbers.

---

## 2. Do the statements claim more than is proved?
Mostly no. The abstract, Theorem main, Theorem abstract, Theorem product and Theorem family are each conditional on listed inputs, and the proofs deliver exactly those statements. Three places overreach slightly:
- **Theorem abstract**: "every categorical deformation μ of Perf(X) … with first-order class u" is meaningful only after the identification of HH² is fixed (see Prop. inv above).
- **Final section, item 3**: "Theorem abstract is the non-lifting clause of Theorem 1 of paper 51". This holds only if paper 51's notion of lift and of categorical deformation matches Def. abstract. Add the twisted-complex remark, and say "with the notion of Def. abstract".
- **Lemma dolb(b)**: the false "determines" sentence (above).

---

## 3. Overall estimate (subjective; an AI review of an AI proof in the same project, so errors may be correlated)

| part | correct as written, modulo the fixes listed | after the fixes |
|---|---|---|
| Part I: Theorem main (geometric deformations), given (I1)–(I4) | 93% | 95% |
| Section abstract: GM, Prop. inv, Ob, Theorem abstract | 88% | 92% (the residual risk is the citation of Keller/LVdB and the definitional match with paper 51) |
| Theorem product and Theorem family, given (J1)–(J3) | 85% | 90% |
| Item 4 (the inputs handed over from paper 51) | 75% | depends on resolving the symmetry question for F_g |

These are statements about the note's logic. They are not estimates for paper 51's computational inputs.

---

## 4. Prioritised list of required changes
1. **(High)** Fix the meaning of ev and of "first-order class u":
   - define ev_{E₀} on HH²(X) in Part I;
   - restate (I4) as "p kills the image of the characteristic map";
   - add to (I4) in Section inputs that ev_F is Γ-equivariant;
   - after Prop. inv, fix the identification of HH² across enhancements by bimodules inducing the identity.
2. **(High)** Item 4: say which group acts on F_g for the general g of §6.2, and that p, (I2), (I3) and (I4) are meant for that group. Add the Künneth step from F₂^∨ to V^∨.
3. **(Medium)** Lemma dolb(b): delete "the cocycle condition determines …". Replace it by "exact cochain identities (by hand and `q_p51_gaps.py`)".
4. **(Medium)** Lemma HH1(ii): state and justify the relative (partial) Fourier–Mukai version used in Prop. class.
5. **(Medium)** Lemma Obgauge(b): write out the conjugation argument for independence of the representative a.
6. **(Low)** Prop. class: correct the value of v on L^n ⊠ 𝒪 (the missing second-factor term), or replace the argument by "the N_a-coefficient of ξ is ±1".
7. **(Low)** Lemma ob(b): fix the sign, or say "up to a universal sign".
8. **(Low)** Add short remarks:
   - the twisted-complex notion of lift reduces to Def. abstract;
   - independence of P_Z(B,W,π) from the choice of P_G;
   - "𝓑 lifts along μ(𝒴)" means the extension to 𝒜∪{𝓑};
   - the shift in Theorem family;
   - generation of Perf(X) by the odd powers of L;
   - the base case N = 1 of Lemma GM;
   - the factorisation e^γ = e^κe^δ by induction on the 𝔪-adic filtration;
   - Künneth for HH* and multiplicativity of ev in Theorem product, with a reference;
   - the GAGA comparison sentence in Lemma res.
9. **(Low)** Rename O₁, O₂ in Theorem product.

---

## 5. Theorem B: what it would take, and whether it is feasible

Theorem B in paper 51 (§7.5) has three parts:
- an ordinary vector bundle E = F(𝓑) on a Brauer–Severi (projective) bundle P₀ → Y over the abelian eightfold;
- E is weakly semiregular and its ch stays Hodge along the family P → C;
- E has no second-order lift.

**(a) The non-lifting clause: easy and feasible (about half a page; ≈ 95% given Theorem family).**
- Take P = ℙ(𝓗) → 𝒴, the projectivisation of the twisted bundle 𝓗 that Prop. family already assumes. 𝒪_P(1) is twisted by χ^{−1}, so F(T) = π*T ⊗ 𝒪_P(1) sends χ-twisted complexes to ordinary ones.
- F is fully faithful by the projection formula and Rπ_*𝒪 = 𝒪. Its right adjoint is R(G) = Rπ_*(G ⊗ 𝒪_P(−1)).
- Both are defined relatively over 𝒴, and hence over 𝒴₍₂₎. Rπ_* commutes with base change because π is flat and proper.
- Argument: if E = F(𝓑) had a flat lift E₂ on P₍₂₎, then R(E₂) would be a perfect twisted complex on 𝒴₍₂₎ with R(E₂) ⊗^L C ≅ R(E) = 𝓑. By the commutative version of Lemma perfect it is a locally free flat lift of 𝓑. That contradicts Theorem family.
- This needs no further categorical machinery, and it does not need Bernardara's full semiorthogonal decomposition. It works for every first lift.

**(b) The weak semiregularity clause: harder, but feasible as a separate section with new inputs.** It needs:
- **(b1)** A definition of the semiregularity map (Buchweitz–Flenner; or Perry's categorical version via HH_*). Theorem A(1) and Theorem B(1) are both stated with it. The note treats neither.
- **(b2)** Theorem A(1) for 𝓑. This consists of:
  - the weak condition for F₁ (rank 12/16, computed);
  - Künneth for the product (70 = 12 + 48 + 10, computed);
  - transport along Φ, which needs functoriality of HH_* and of the semiregularity map under Fourier–Mukai (Perry 2.3 and 2.5).
  The computations exist in the project. The transport needs the same kind of argument as Lemma HH1, but for Hochschild homology and the Mukai pairing.
- **(b3)** Lemma 6 of paper 51:
  - ev_{F(𝓑)} factors through the restriction HH²(P) → HH²(Perf(𝒴₀)_χ);
  - F_* is injective on HH_* because R_*F_* = 1;
  - so weak semiregularity passes from 𝓑 to E. This needs no surjectivity of the restriction.
  This is half a page once (b1) is in place.
- **(b4)** The Hodge clause: ch(E_t) stays Hodge along P → C. This is §§7.3–7.4 of paper 51 (period computation, Cattani–Deligne–Kaplan) plus ch(F(𝓑)) = π*ch(𝓑)·ch(𝒪(1)) with the twisted Chern character. It can be taken as a listed input, as (J3) is.

**Assessment.**
- Adding (a) is cheap and safe. I recommend it, since it turns "Theorem family" into the non-lifting clause of both Theorem A and Theorem B.
- Covering all of Theorem B, which is what a negative answer to Markman's Question 11.4 for ordinary bundles requires, needs (b1)–(b3) as a new section of about 3–4 pages, with (b4) as an input. It is feasible. The main risk is the sign and normalisation conventions of the semiregularity map under Φ. As in Prop. class, this can be avoided by arguing with kernels and images rather than with explicit HKR formulas, since weak semiregularity is a statement about injectivity on an image.
- Rough odds that a careful write-up succeeds without finding a real obstruction: ≈ 85%.
