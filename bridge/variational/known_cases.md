*Written by an AI sub-agent (line A of `PLAN.md`), 23 December 2026. Checked by no human mathematician.*

# Line A: what is proved about propagating algebraicity in a family

## 0. Verdict first

- **The line is dead as a route from (CM) to a new case of (V).** My odds that the tools surveyed here turn
  the CM theorem into a new case of (V): under 1%.
- Deformation theory of cycles gets exactly this far, and no further:
  1. **Object level (Bloch, Buchweitz–Flenner, Pridham).** If the class at one point is represented by a
     *semiregular* subscheme or sheaf, the whole of (V) follows for that class, with genuine algebraic cycles on
     every fibre. The hypothesis is on the representative, not on the class, and nobody knows how to produce a
     semiregular representative. Bloch, 1972: the problem "remains, however, wide open". It still is.
  2. **Class level (Bloch–Esnault–Kerz 2014).** For abelian schemes the *formal* problem is solved
     unconditionally: a class that stays in the Hodge filtration lifts to a pro-class in K₀ of the formal
     neighbourhood. What is missing is algebraisation of that pro-class, and they give a counterexample to
     algebraisation in general.
- So the step that fails is the same in both: passing from "no cohomological obstruction" to an actual
  coherent object over the formal neighbourhood. Semiregularity is precisely the hypothesis that the two
  obstruction theories agree.
- (CM) contributes base points only. A base point helps only if its cycle is semiregular (no control: section
  1.5), or if the degree of the cycles is bounded over a Zariski-dense set of CM points (no control: section 4),
  or if the point is transcendence-generic (CM points are the opposite extreme: section 3.3).
- **The one proved case of (V) for abelian schemes obtained by deformation** is Markman's: Weil classes on
  sixfolds of split Weil type for imaginary quadratic K, hence all Weil fourfolds. It does not use a CM base
  point and its semiregularity proof is, in his words, "special to genus 3".
- Two small by-products, both my own and unchecked: (a) form 2 of (V) can be sharpened with André–Oort
  (section 4.4); (b) form 3 in the scouting report is listed as "equivalent" but semiregularity is only
  sufficient (section 1.6). Neither is progress on the conjecture.

Convention below: **[opened]** = I read the passage in the text itself this session; **[memory]** = recalled.

---

## 1. Semiregularity

### 1.1 Bloch 1972 [opened: Göttingen digitisation, OCR text of Invent. Math. 17, 51–66; page images did not load]

Setting: X smooth projective over **C**, Z ⊂ X a local complete intersection of codimension p. The
semiregularity map is π: H¹(Z, N_{Z/X}) → H^{p+1}(X, Ω^{p−1}_X); Z is semiregular if π is injective.

Statements, quoted from the introduction (OCR lightly cleaned):

> "Theorem. Suppose Z is semi-regular in X. Then the Hilbert scheme Hilb(X/C) is smooth at the point
> corresponding to Z."

> "Theorem. Let f: X → S be a smooth, projective morphism, with S smooth, connected, and of finite type over
> C. Let o ∈ S and let z ∈ Γ(S, R^{2p}f_*(Ω^•_{X/S})) be a horizontal section of the de Rham cohomology. Suppose
> that z₀ = z|X₀ is algebraic, representing a local complete intersection Z₀ ⊂ X₀ which is semi-regular in
> X₀. Then z_s = z|X_s is algebraic for all s ∈ S."

> "This theorem is related to a conjecture of Grothendieck ([8], note 13). More precisely, it reduces
> Grothendieck's conjecture to the problem of finding semi-regular representatives for a given algebraic cycle
> class."

How the proof runs (his §6–7), which answers the "formal, analytic or algebraic" question:

1. Cor. (6.10): over a square-zero extension S₀ ⊂ S with d: I → Ω¹_S ⊗ O_{S₀} injective, a semiregular Z₀
   lifts to Z ⊂ X **if and only if** the class [Z₀] lifts to a horizontal class in F^p H^{2p}_{dR}(X/S).
2. Thm (7.1): over S = Spec C[[t₁,…,t_r]], lift step by step over S_N; the compatible system of S_N-points of
   the relative Hilbert scheme is an S-point, so Z₀ lifts to a subscheme of X. This is where projectivity is
   used: the Hilbert scheme exists and a formal point of a scheme over a complete local ring is a point.
3. Thm (7.4): Artin approximation turns the formal lift into an analytic family over a complex
   neighbourhood U of o. Then: "A simple argument using the Hilbert scheme shows T = {s ∈ S | z_s is
   algebraic} is [a] countable union of closed subvarieties of S. Since U ⊂ T it follows that T = S."

So Bloch's theorem gives **actual algebraic cycles on every fibre over all of the connected base**, not a
formal or analytic statement. It needs f projective.

His closing remark (7.5): the hypothesis can be weakened to "there exist integers a, b, a ≠ 0, such that
a z₀ + b l₀^p is the class of a subscheme which is semi-regular and a local complete intersection", and then:

> "The problem of constructing semi-regular representatives for algebraic cycle classes of codimension > 1
> remains, however, wide open."

His only examples in codimension > 1 with H¹(N) ≠ 0: (1.3) a non-hyperelliptic genus-3 curve in its
Jacobian; (1.4) a smooth m-fold in a hypersurface section of large degree of a (2m+1)-fold.

Check of (1.3) by dimension count (mine, scripted): N has rank 2, degree 4, χ(N) = 0, h⁰(N) = 3
(translations), so h¹(N) = 3 = h^{1,3}(J). Consistent with π being an isomorphism.

### 1.2 Buchweitz–Flenner [opened: arXiv:math/9912245v1, §1 and §5 in full]

Generalises from l.c.i. subschemes to coherent sheaves (and arbitrary subspaces). For a coherent sheaf E on
a compact manifold X, σ_q: Ext²(E,E) → H^{q+2}(X, Ω^q) is "multiply by (−At(E))^q/q!, then trace". E is
*p-semiregular* if the component Ext²(E₀,E₀) → H^{p+1}(X₀, Ω^{p−1}) is injective.

The key diagram (their introduction): for ξ ∈ H¹(X, Θ_X),
ob(ξ) = ⟨ξ, −At(E)⟩ ∈ Ext²(E,E) is the obstruction to deforming E in direction ξ, and
σ_k(ob(ξ)) = ⟨ξ, ch_{k+1}(E)⟩, the obstruction to ch_{k+1}(E) staying of type (k+1,k+1).

> "Theorem 5.1. Let π: X → S be a deformation of a compact complex algebraic manifold X₀ over a smooth germ
> S = (S,0) and set X_s := π⁻¹(s) for s ∈ S. Assume that (α_p)_{p∈I} is a horizontal section in
> ∏_{p∈I} R^pπ_*(Ω^p_{X/S}). If there is an I-semiregular sheaf E₀ on X₀ with α_p(0) = ch_p(E₀) ∈
> H^p(X₀, Ω^p_{X₀}), p ∈ I, then α_p(s) ∈ H^p(X_s, Ω^p_{X_s}) is algebraic for all s ∈ S near 0 and each
> p ∈ I."

Theorem 5.2 is the same for an I-semiregular subspace Z₀ with α_p(0) = ch_p(O_{Z₀}).

Precise answers to the questions asked:

- **What deforms:** the sheaf E₀ itself (resp. the subspace), not just a cycle class. Prop. 5.9: over an
  extension S ⊂ S′ of artinian germs with d: N → Ω¹_{S′} ⊗ O_S injective, an S-flat E with E₀ I-semiregular
  extends to S′ **iff** ch_I(E) lifts to a horizontal section. Only the components p ∈ I are needed, so for
  (V) in codimension p one needs only p-semiregularity and only ch_p to stay Hodge.
- **Over what base:** a smooth germ. Formal lifts to all orders, then a versal deformation of E₀ and Artin
  approximation give a convergent family F over a neighbourhood ("By Artin's approximation theorem, we can
  find a convergent section"). The result is local-analytic; the global statement follows as in Bloch.
- **In what sense the obstruction is killed:** only *curvilinear* obstructions (their introduction: the
  Abel–Jacobi picture "would show that all obstructions of F vanish under σ and not merely the curvilinear
  ones as we show here"). This is enough for (V), which is tested on arcs.
- **Projectivity:** the deformation π is an arbitrary deformation of complex manifolds; the output is a
  coherent sheaf F on the nearby fibres with ch_p(F|X_s) = α_p(s). That is an *algebraic* class exactly on
  the fibres that are projective. For an abelian scheme over a Shimura variety all fibres are projective, so
  the point is moot for (V).

### 1.3 Iacono–Manetti, Pridham [opened: abstract and introduction of arXiv:1112.0425v4; introduction of arXiv:1208.3111v4 and first page of 1112.6001v2]

- Iacono–Manetti: "the semiregularity map annihilates every obstruction to embedded deformations of a local
  complete intersection subvariety with extendable normal bundle" (L∞ methods).
- Pridham realises the Buchweitz–Flenner map as the tangent of a generalised Abel–Jacobi map on the derived
  moduli stack of perfect complexes. His theorem: for X → Spec A smooth, I ⊂ A square-zero, F perfect on
  X′ = X ⊗_A A/I with obstruction o(F), the horizontal lift of ch_p(F) "lies in F^p H^{2p}(X, Ω^•_{X/A}) if
  and only if o(F) maps to zero under the composite map" σ_{p−1} followed by H^{p+1}(X, IΩ^{p−1}) →
  H^{2p}(X, Ω^{<p}_{X/A}). This removes "curvilinear", allows perfect complexes, singular X, derived stacks,
  and (Remark 2.26, which I did not read beyond its heading) μ_r-gerbes, i.e. twisted sheaves.
- None of these changes the hypothesis. They enlarge the class of objects for which "semiregular ⟹ deforms
  wherever the class stays Hodge" holds. They say nothing about existence of semiregular objects.

### 1.4 The one application to abelian schemes: Markman [opened: arXiv:2502.03415v2 §1.4–1.7; arXiv:2509.23403v2 §1, §2, §11.4–12]

Markman (2509.23403, §2) states the consequence in exactly the form of (V):

> "Assume instead that the base B is a smooth and connected analytic space and the fibers of π are
> projective. The theorem then implies that each class ch_p(E) remains algebraic over the whole of B, since
> the locus where it is algebraic is a countable union of Zariski closed analytic subsets [Vo, Sec. 4.2], and
> it contains the non-empty open subset U over which E deforms."

Result (2502.03415, Theorem 1.5.1): "The Hodge-Weil classes of polarized abelian sixfolds of Weil type with
complex multiplication by K and with discriminant −1 are algebraic", for every imaginary quadratic K; hence
(with Schoen's degeneration and Moonen–Zarhin) the Hodge conjecture for abelian fourfolds, and by the 2025
paper for dimension ≤ 5.

How semiregularity is obtained, and why it does not generalise:

- Base point: X × X̂ with X = Jac(C), C of genus 3 non-hyperelliptic. Not a CM point; no CM hypothesis.
- Object: E = dual of Orlov's equivalence applied to I_{∪C_i} ⊠ I_{∪Σ_i} (ideal sheaves of d+1 translates of
  the Abel–Jacobi curve). The seed is Bloch's Example (1.3).
- "The sheaf E in the theorem is not semiregular." (2502.03415 §1.5.) And 2509.23403 §11.4: "The sheaf E of
  Proposition 11.1(4) cannot be semi-regular for all q ≥ 4, since dim Ext²(E,E) grows quadratically with q
  … while the co-domain of σ_E is independent of q." He repairs this by choosing the translates as orbits of
  finite subgroups and descending to the quotient abelian variety, where only the invariant part of Ext²
  survives, and by passing to μ_r-twisted sheaves so that only κ(E) = ch(E)·exp(−c₁/r), not c₁, must stay
  Hodge.
- "the proof of their semiregularity is special to genus 3" (2502.03415 §1.5).
- For dimension ≥ 8 he asks (Question 11.4) whether the theorem holds when σ_E is injective only on the image
  of HH²(Y) → Ext²(E,E), and says "It is yet to be checked if these secant objects satisfy the weaker
  criterion". The scouting report records rStation manuscripts excluding the known mechanisms for eightfolds;
  I did not re-open them.

### 1.5 Why the CM theorem does not feed this machine (my assessment)

- Semiregularity is a property of a specific object. The CM theorem produces, at each CM point, a
  Q-combination of cycles obtained by composing correspondences that depend on the Galois closure of the CM
  field (OpenAI paper §1.1–1.2 [opened, introduction only]). There is no handle on Ext² of anything.
- **Decomposable representatives are never semiregular for a Weil-type class** (my remark, three lines,
  not checked by anyone). Let E = E₁ ⊕ E₂ and let κ ∈ H¹(T_A) be a direction in S along which ch_p(E) stays
  Hodge but ch_p(E₁) does not. The diagonal block of ob_E(κ) is ob_{E₁}(κ), and σ_{E₁}(ob_{E₁}(κ)) =
  κ⌟ch_p(E₁) ≠ 0, so ob_E(κ) ≠ 0. But σ_{p−1,E}(ob_E(κ)) = κ⌟ch_p(E) = 0. So E is not p-semiregular
  (σ and At are block-diagonal on a direct sum). For a generic point of a Weil locus the Hodge ring is
  divisors ⊕ Weil classes, so at a special point any representative that is a direct sum, or the structure
  sheaf of a disjoint union, of pieces whose classes are individually "more special" than the Weil class
  fails. The representatives one can write down at product points (sums of abelian subvarieties and divisor
  intersections) are of this kind when the pieces can be made disjoint; for unions of pieces that meet, and
  for the cycles (CM) produces, I have no statement either way. I read this as the structural reason
  Markman needs an indecomposable object manufactured by a derived equivalence.
- Counting does not forbid semiregularity (targets h^{n−1,n+1} = 16, 225, 3136 for Weil fourfolds, sixfolds,
  eightfolds against Weil loci of dimension 4, 9, 16; scripted), so there is no cheap impossibility proof
  either. The situation is simply: no construction, no obstruction.
- A CM base point is not needed for the semiregularity route (Markman's is a Jacobian product). So (CM)
  removes no hypothesis from it.

### 1.6 Correction to the scouting report's list

Forms 1 and 2 of (V) are equivalent to (V) (sections 2 and 4). Form 3 ("one representative at one point is
semiregular") is **sufficient only**. No converse is known and I see no reason for one: a cycle can deform in
every direction of S to all orders without σ being injective on H¹(N) or Ext².

---

## 2. What the global invariant cycle theorem gives

[opened: Charles–Schnell, arXiv:1101.3647, §3.1–3.2; Maulik–Poonen, arXiv:0907.4781, §9.3; Voisin,
arXiv:math/0605766, proof of Prop. 0.2; Milne, arXiv:2010.08857, §5]

- Theorem 33 of Charles–Schnell: for π: X → S smooth projective and X̄ a smooth compactification,
  H^k(X₀,Q)^{π₁(S,0)} is the image of H^k(X̄,Q). Their Prop. 34 and Cor. 35: a flat section that is Hodge at
  one point is the restriction of a Hodge class a ∈ (Ker i₀^*)^⊥ ⊂ H^{2p}(X̄,Q), so "The Hodge conjecture
  implies the variational Hodge conjecture".
- Their comment: "Very little seems to be known about the variational Hodge conjecture, see however [5]"
  ([5] is Bloch 1972).
- Exact form of the equivalence (the direction (V) ⟹ lift is my argument, section 4.2): (V) for (S, ξ) holds
  iff **some** algebraic class on X̄ restricts to a non-zero multiple of ξ. It need not be the distinguished
  Hodge class a; that a itself is algebraic is a statement of standard-conjecture type (the projector onto
  (Ker)^⊥ must be algebraic). Charles–Schnell: "this argument could be used to prove that the standard
  conjectures imply the variational Hodge conjecture, see [1]" (André's motivated cycles).
- Is the extension known anywhere without assuming the Hodge conjecture for X̄? From what I opened, only where
  the Hodge conjecture for the relevant classes is already known for other reasons:
  - p = 1 (Lefschetz (1,1) on X̄; equivalently Grothendieck's Pic argument, quoted in Bloch–Esnault–Kerz
    1203.2776 §1 as "a proof for line bundles");
  - classes in the algebra generated by flat divisor classes, and their images under relative correspondences
    (for abelian schemes the Lefschetz operators are relatively algebraic: Künnemann, Lieberman [memory]);
  - classes pushed forward from another family where algebraicity is uniform (the cover-family route already
    in the scouting report).
  I found no case where the extension to X̄ is proved for a class that is not already algebraic fibrewise by a
  uniform construction, other than through semiregularity.
- Reductions of the *scope* of what must be proved (none is a proved case):
  - Milne, Remark 3 [opened]: for the Hodge conjecture for abelian varieties "it suffices to assume that
    5.1(c) holds for families of abelian varieties over a complete smooth curve S", via Baily–Borel boundary
    of codimension ≥ 2 and Bertini, "Cf. André 1996, p. 32". So X̄ can be taken to be the total space itself,
    a smooth projective variety fibred in abelian varieties over a curve. Line B covers this.
  - Voisin, Prop. 0.2 [opened]: "Assume the Hodge conjecture is known for varieties defined over Q̄ and
    (weakly) absolute Hodge classes α on them. Then the Hodge conjecture is true for (weakly) absolute Hodge
    classes." **Warning for our purposes:** the varieties over Q̄ in her proof are the compactified total
    spaces X̄, not fibres at Q̄-points. The statement does not say "Hodge at Q̄-points (e.g. CM points) of the
    base implies Hodge everywhere". It cannot be combined with (CM) to give (V).

---

## 3. Proved cases of (V), and what the Hodge-locus literature does and does not say

### 3.1 List of what I could find

| Case | Mechanism | Deformation argument? | Source status |
|---|---|---|---|
| p = 1, any family | Lefschetz (1,1) / Pic | yes (Grothendieck) | opened (BEK §1) |
| Semiregular l.c.i. or sheaf, any family | Bloch; Buchweitz–Flenner | yes | opened |
| Weil classes, abelian sixfolds of split Weil type, K imaginary quadratic; all Weil fourfolds | Markman, semiregular twisted sheaf | yes | opened |
| Weil fourfolds of split type via generalised Kummers (Markman's earlier proof; Floccari–Fu) | hyper-Kähler geometry; I believe hyperholomorphic sheaves along twistor paths | yes, a different mechanism | cited in Markman 2509.23403 [opened]; mechanism [memory] |
| Schoen, van Geemen, Koike fourfolds and sixfolds; cover families | cycles built uniformly on every fibre | no | scouting report |
| Hypersurfaces: linear / complete-intersection cycles (Otwinowska, Dan, Kloosterman, Movasati–Villaflor) | Noether–Lefschetz locus computations | yes, but for specific cycles | search snippets and title pages only |
| Abelian schemes, formal level | Bloch–Esnault–Kerz 2014 | formal only | opened |

For abelian schemes the only proved instance of (V) by propagation, beyond divisors, is Markman's.

### 3.2 Bloch–Esnault–Kerz in characteristic zero: the exact stopping point [opened: arXiv:1310.1773v2, §1, App. A, start of App. B]

S = Spec k[[t]], X/S smooth projective, X_n = X ×_S Spec k[t]/(tⁿ), Φ: H^*_{dR}(X/S)^∇ ≅ H^*_{dR}(X₁/k).

> "Theorem 1.2. Assume that for the scheme X/S as above the property (CK)^i_{X_η} holds for all even i ∈ Z.
> Then for ξ₁ ∈ K₀(X₁)_Q the following are equivalent: (i) Φ⁻¹∘ch(ξ₁) ∈ ⊕_i H^{2i}_{dR}(X/S)^∇ ∩ F^i
> H^{2i}_{dR}(X/S), (ii) there is an element ξ̂ ∈ (lim_n K₀(X_n)) ⊗ Q such that ch(ξ̂|X₁) = ch(ξ₁)."

(CK) is the Chow–Künneth property, "known for abelian varieties". So **for abelian schemes the formal lift
exists unconditionally.** Then:

> "Conjecture 1.4 is particularly interesting for abelian schemes. Indeed it is known [Ab],[An, Sec. 6] that
> Conj. 1.4 for abelian schemes X/S ⟹ Hodge conj. for abelian varieties. … In order to accomplish this one
> would have to solve an algebraization problem, namely one has to consider the question how far the map
> K₀(X) → lim_n K₀(X_n) is from being surjective (after tensoring with Q). … By considering a trivial
> deformation of an abelian surface we show in Appendix B that the map (1.3) cannot be surjective in
> general."

They leave open Question 1.5 (surjectivity on the eigenspaces of ψ^{ℓ²} − [ℓ]^*) and note "A positive
answer to Question 1.5 would imply the Hodge conjecture for abelian varieties". Remark A.3: "the variational
Hodge conjecture for abelian schemes X/S is equivalent to the infinitesimal Hodge conjecture for abelian
schemes X/S."

Two details matter for us:

- (ii) gives a pro-class whose Chern character restricts correctly, **not** a lift of ξ₁ itself; they say
  they "do not see a good reason to expect" the stronger statement for general k. So even formally, the
  specific cycle at the base point (e.g. the one (CM) provides) is not what deforms.
- The base point plays no role beyond supplying one algebraic class. Nothing in the theorem distinguishes a
  CM base point.

The p-adic analogue (arXiv:1203.2776, introduction [opened]) has the same shape and the same missing step;
the scouting report's "own candidate 7" already records it.

### 3.3 Cattani–Deligne–Kaplan and Principle B: how they differ from (V)

[CDK itself not opened; statement as quoted in Charles–Schnell Thm 41, Voisin's survey, and
Baldi–Klingler–Ullmo's abstract, all opened]

- CDK: the locus where a (multivalued) flat class is of type (p,p) is a countable union of closed
  **algebraic** subsets. It is about the *Hodge* locus. Voisin's survey [opened]: this is what the Hodge
  conjecture predicts, because "algebraic cycles are parameterized over B by a countable union of
  fiber-products of relative Hilbert schemes".
- (V) starts where CDK ends: on a component of the Hodge locus the class is Hodge everywhere, and the
  question is whether the *algebraic* locus T inside it is everything. CDK says nothing about T. For
  Shimura families CDK is not even needed, since the Hodge loci are special subvarieties.
- What CDK does contribute: it is used in BEK's App. A to prove "infinitesimal ⟺ variational", and in
  Deligne's theorem via Principle B.
- Principle B (Charles–Schnell Thm 36 [opened]) is (V) with "absolute Hodge" in place of "algebraic". Its
  proof conjugates the flat section by σ ∈ Aut(C) and uses that being Hodge is preserved (Prop. 34). The
  property propagates because it is a *closed condition tested on cohomology*. Algebraicity is an
  existence statement about an object; there is nothing to conjugate.
- Structure of T (standard; the Q̄ refinement is as in Voisin's (**)): T is a countable union of closed
  subvarieties of S defined over Q̄, images of components of relative Hilbert schemes. Consequences:
  - T contains an analytic open set ⟹ T = S (Baire). This is the step used by Bloch and Markman.
  - T contains one point of transcendence degree dim S over Q̄ ⟹ T = S.
  - T contains all CM points ⟹ nothing: each CM point is by itself a closed Q̄-subvariety. Density of CM
    points, Hecke-stability of T and Galois-stability of T do not help, because a countable union of proper
    closed subvarieties can be dense, Hecke-stable and Galois-stable.
- Baldi–Klingler–Ullmo [opened: abstract, §1–2 headings and p. 2]: results on the distribution of the Hodge
  locus (typical/atypical special subvarieties, finiteness in level ≥ 3) via Ax–Schanuel. The Hodge
  conjecture appears only as motivation ("a positive answer follows easily from the rational Hodge
  conjecture"). I found nothing there constraining the algebraic locus T. The reason is structural: the
  o-minimal and functional-transcendence tools control period maps, and T is not defined by a period
  condition. The components of T are not known to be special subvarieties.

---

## 4. Degree bounds (form 2)

### 4.1 The reduction, written out

Setup. f: 𝒜 → S the abelian scheme (or fibre power), S connected smooth quasi-projective, L relatively ample,
ξ a flat section of R^{2p}f_*Q of type (p,p). For N ≥ 1, d ≥ 1 let

T_{N,d} = { s ∈ S : there are effective cycles Z⁺, Z⁻ of codimension p on 𝒜_s with deg_L Z⁺ + deg_L Z⁻ ≤ d
and [Z⁺] − [Z⁻] = N ξ_s }.

**Claim 1.** T_{N,d} is Zariski closed in S.

Proof. Effective cycles of codimension p and L-degree ≤ d on the fibres are sums Σ m_i V_i of integral
subvarieties with Σ m_i deg V_i ≤ d. Integral subvarieties of bounded degree in the fibres of a projective
morphism form a bounded family [memory: Kleiman, SGA 6 XIII, or Kollár's book], so they are parametrised by
finitely many components of the relative Hilbert scheme, each projective over S. Hence there is a scheme
H_d, projective over S, with finitely many components, and universal cycles 𝒵⁺, 𝒵⁻ over it (take finite
products of Hilbert schemes over S, one for each shape (m_i, Hilbert polynomials)). On each connected
component of H_d the class [𝒵⁺_h] − [𝒵⁻_h] is a flat section of the pulled-back local system, because the
cycle class of the fibres of a flat family is locally constant. So is N ξ. Two flat sections agree on a
closed and open set. So the locus H_{N,d} ⊂ H_d where the class equals Nξ is a union of connected
components, and T_{N,d} is its image under a proper map. ∎

**Claim 2.** T = ∪_{N,d} T_{N,d}, and (V) for (S, ξ) ⟺ T_{N,d} = S for some (N,d) ⟺ there is a
Zariski-dense set Σ ⊂ S and a pair (N,d) with Σ ⊂ T_{N,d}.

Proof. If T = S then S is a countable union of the closed sets T_{N,d}, so one of them is S (Baire, S
irreducible). The rest is Claim 1. ∎

So form 2 is not merely sufficient: **a uniform bound on (N, d) over all of S is a consequence of (V)**,
hence of the Hodge conjecture.

What could go wrong, addressed:

- *The limit is supported in the wrong dimension.* It cannot be. The limit is taken in the Hilbert scheme,
  where the Hilbert polynomial is constant, so the limit subscheme has the same dimension; its fundamental
  cycle is the specialisation of the cycle [memory: Fulton, Ch. 10]. Embedded or lower-dimensional
  components do not enter the fundamental cycle.
- *The class jumps.* It cannot, for the reason in Claim 1: in a flat family over a connected base the class
  is a flat section.
- *Z⁺ and Z⁻ acquire common components in the limit.* Harmless.
- *S is not compact.* Only closedness in S is needed, and H_d → S is proper.
- **What really goes wrong: both N and d must be bounded.** Bounded ratio d/N is not enough, and this is
  not a technicality. Take a CM point s₀ with a cycle Z₀, [Z₀] = N ξ₀, and the Hecke orbit of s₀, which is
  dense in S. For an isogeny φ: A_s → A_{s₀} with φ^*λ₀ = mλ_s one has deg φ = m^g and
  deg_{λ_s}(φ^*Z₀) = m^g deg(Z₀)/m^{g−p} = m^p deg Z₀ (scripted check of the exponent), while φ^*ξ₀ is ξ_s
  scaled by a factor of size m^p (weight argument; exact only up to the unit group acting on the space
  of classes, and checked by me only for p = 1). So along the whole dense Hecke orbit the class Nm^p ξ_s is
  represented with degree m^p d: the *normalised* degree d/N is constant, and N → ∞. The limits of
  (1/Nm^p) φ^*Z₀ exist as closed currents of type (p,p) in the class ξ_t, which is no information. If
  bounded d/N sufficed, (CM) would give the Hodge conjecture for all abelian varieties by this one-line
  argument. It does not.

### 4.2 Form 1 from form 2

If T_{N,d} = S, some component H′ of H_{N,d} dominates S; cut it down to S′ ⊂ H′ generically finite over S of
degree e. The closure in X̄ of the image of the universal cycle over S′ is an algebraic cycle on X̄ whose
restriction to a general fibre is the sum of e cycles each of class Nξ_s, i.e. eN ξ_s; its class restricted
to fibres is a flat section, so this holds on every fibre. So (V) ⟹ an algebraic class on X̄ restricts to
eNξ. The converse is restriction. (My argument; standard in form, cf. Voisin's survey Remark 4.3 [opened].)

### 4.3 Is such a bound known anywhere?

- Wherever (V) is known, yes, a posteriori (Claim 2). That includes Markman's sixfolds and every
  uniform-construction family.
- **I found no family in which a bound on (N, d) at CM points is proved independently and then used to get
  (V).** One extended web search and the texts above; rStation and hexagon were not searched (line D).
- For the CM theorem specifically there is no bound: the construction depends on the Galois closure of the
  CM field and on auxiliary CM factors, and in a positive-dimensional S the CM fields of the CM points are
  infinitely many. Nothing suggests the degrees *must* grow (the Hodge conjecture says they need not); there
  is simply no uniformity in the proof.
- The only adjacent literature my search returned is Urbanik on special subvarieties of bounded degree
  (snippet only, not opened), which bounds degrees of *special subvarieties*, not of cycles in fibres.

### 4.4 A sharpening using André–Oort (mine; unchecked; hand to line C)

Let Σ_{N,d} be the set of CM points in T_{N,d}. By André–Oort for S ⊂ 𝒜_g (Tsimerman; in general
Pila–Shankar–Tsimerman) [memory], the Zariski closure of Σ_{N,d} is a finite union of special subvarieties.
By Claim 1 it lies in T_{N,d}. Hence:

- If for some (N, d) **infinitely many** CM points have representatives of Nξ of degree ≤ d, then ξ is
  algebraic on a **positive-dimensional special subvariety** of S through infinitely many of them.
- (V) fails for (S, ξ) ⟺ for every (N,d), the CM points with (N,d)-bounded representatives lie in finitely
  many *proper* special subvarieties of S.

This turns "positive-dimensional statement short of dominance" (line C) into a counting question about CM
points: exhibit infinitely many, not all on known decomposable loci, with one bound. I see no way to do that
with the present proof of (CM), for the reason in 4.3. It is a reformulation, not progress, and it may well
be known.

---

## 5. Verdict

**Is there a route from the CM theorem to a new case of (V)? No.** Step by step:

| Route | Step that fails | What (CM) adds |
|---|---|---|
| Semiregularity (Bloch, BF, Pridham) | No semiregular representative at the base point. Decomposable representatives (direct sums, disjoint unions) are never semiregular for Weil-type classes (1.5); for the cycles (CM) gives nothing is known. The only construction known (Markman) is "special to genus 3" and starts from a Jacobian, not a CM point. | Nothing: the base point was never the problem. |
| Formal deformation of classes (BEK) | Algebraisation of the pro-class in K₀; counterexample to the general statement; their Question 1.5 open. | Nothing: any algebraic base point serves. |
| Global invariant cycles | Algebraicity of a lift on X̄ is the Hodge or Lefschetz standard conjecture for the total space. | Nothing (André's reduction does not use base points; line B). |
| Degree bounds | The proof of (CM) is not uniform in the CM field; only d/N is controlled along Hecke orbits, and that is insufficient (4.1). | Base points, with no bound. |
| Density / Hecke / Galois / Ax–Schanuel | T is a countable union of Q̄-closed sets; CM points are Q̄-closed points. Functional transcendence controls Hodge loci, not T. | Nothing. |
| Transcendence-generic base point | (CM) gives the least generic points there are. | Negative. |

Odds, mine:

- A new case of (V) from (CM) by any combination of the above: **under 1%** (I would say 0.3–0.5%).
- That the remark in 4.4 is correct as stated: 85%. That it is new: 30%. That it leads to a
  positive-dimensional algebraicity statement not already known: 1–2%, and only through an unforeseen
  uniformity in the CM construction for a special infinite family of CM points.
- That the decomposability remark in 1.5 is correct: 85%. It is a negative remark and of no use except to
  warn that semiregularity cannot be had from sums of simpler cycles.

If the project wants to stay on (V), the only place where a specialist would look is Markman's Question 11.4
(semiregularity relative to the image of HH²) and his candidate secant objects on fourfolds for the
eightfold case. That is Markman's programme, it does not use (CM), and the scouting report already records
negative rStation results on it.

---

## 6. Sources

Opened this session (text extracted and the cited passages read):

- S. Bloch, *Semi-regularity and de Rham cohomology*, Invent. Math. 17 (1972) 51–66. Göttingen digitisation
  `gdz.sub.uni-goettingen.de`, volume PPN356556735_0017, OCR text of all 16 pages; §0, §1, §7 read. OCR is
  poor in formulas; the statements quoted are in running text.
- R.-O. Buchweitz, H. Flenner, *A semiregularity map for modules and applications to deformations*,
  arXiv:math/9912245v1. §1 and §5 read.
- J. P. Pridham, arXiv:1208.3111v4 (introduction) and arXiv:1112.6001v2 (first page; the arXiv abstract page
  for 1112.6001 without version says withdrawn, superseded by 1208.3111).
- D. Iacono, M. Manetti, arXiv:1112.0425v4, abstract and first page.
- E. Markman, arXiv:2502.03415v2 (§1.4–1.7) and arXiv:2509.23403v2 (§1, §2, §11.3–12).
- S. Bloch, H. Esnault, M. Kerz, arXiv:1310.1773v2 (§1, App. A, start of App. B) and arXiv:1203.2776v2
  (introduction).
- F. Charles, C. Schnell, *Notes on absolute Hodge classes*, arXiv:1101.3647, §3.1–3.2.
- C. Voisin, *Hodge loci and absolute Hodge classes*, arXiv:math/0605766 (introduction, proof of Prop. 0.2);
  *Hodge loci* (survey, from her web page), §1.2–1.3 and Remark 4.3.
- D. Maulik, B. Poonen, arXiv:0907.4781v3, abstract and §9.2–9.3.
- J. S. Milne, *Hodge classes on abelian varieties*, arXiv:2010.08857v2, abstract and §5.
- G. Baldi, B. Klingler, E. Ullmo, arXiv:2107.08838v4, abstract, contents, p. 2.
- A. Dan, I. Kaur, arXiv:1612.00754 (abstract); K. Liu, Y. Shen, arXiv:2602.13951 (abstract and §7 headings
  only; it concerns smooth analytic subvarieties and Kuranishi families and I did not evaluate it).
- OpenAI, *The rational Hodge conjecture for CM abelian varieties* (local clone), abstract and §1.1–1.2 only.
- Project files: `bridge/variational/PLAN.md`, `bridge/scouting/report.md` (candidate 3 and neighbours).

Numerical checks run this session (Python, scratch): χ(N) = 0 and h¹(N) = 3 = h^{1,3} for Bloch's example;
the exponent m^p in the Hecke degree computation; the dimension table in 1.5.

## 7. Taken from memory, not from an opened text; and sources not reached

From memory:

- André–Oort: Tsimerman for 𝒜_g, Pila–Shankar–Tsimerman in general (used in 4.4). Not opened.
- Boundedness of integral subvarieties of bounded degree (Kleiman / Kollár), existence and properness of
  relative Hilbert schemes, specialisation of cycles and constancy of the cycle class in flat families
  (Fulton). Used in 4.1.
- Grothendieck's existence theorem and GAGA, as the reason a formal family of subschemes or sheaves
  algebraises while a pro-class in K₀ need not. My gloss on Bloch (7.1) and BEK.
- Künnemann and Lieberman on relative algebraicity of Lefschetz operators for abelian schemes (section 2).
- That Markman's earlier proof for split Weil fourfolds uses hyperholomorphic sheaves and twistor
  deformations. Only the citation "[M1] … use the geometry of hyper-Kähler varieties" was opened.
- The scaling φ^*ξ₀ ≈ m^p ξ_s along Hecke orbits (4.1) is my weight argument, verified only for p = 1.
- The decomposability lemma in 1.5 and the argument in 4.2 are mine and were checked by nobody; in 1.5 I
  used additivity of the trace on diagonal blocks without writing it out.
- Cattani–Deligne–Kaplan, Deligne 1982, André 1996 (both the motivated-cycles paper and "p. 32"), Abdulali,
  Grothendieck's footnote 13, Schoen, Moonen–Zarhin: quoted only as they appear inside the opened texts.
- Otwinowska, Kloosterman, Dan (1404.7519), Movasati–Villaflor (1705.00084), Urbanik (2109.07663): search
  snippets or title pages only.

Not reached or not done:

- Page images of Bloch's paper (server returned HTML); I relied on the library's OCR. The published version
  of Buchweitz–Flenner (Compositio 2003) was not opened; Markman cites its main theorem as "[BF1, Th. 1.5]"
  in one paper and "[BF1, Th. 5.1]" in the other, and I read only arXiv v1, where it is Theorem 5.1.
- Pridham's Remark 2.26 on μ-twisted sheaves: heading only.
- Voisin's book, §4.2 (cited by Markman for the countable-union argument): not opened; I used her survey.
- rStation and hexagonmath were not searched for prior art on (V) or on 4.4 (line D's job). No novelty claim
  is made for anything in this report.
- I did not search systematically for work after 2025 on "algebraicity loci"; one standard and one
  degree-bound web search returned nothing beyond the items listed.
