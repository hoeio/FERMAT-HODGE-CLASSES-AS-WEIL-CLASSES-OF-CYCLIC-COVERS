# Closing the last dimension: prior-art scan

Date: 2026-12-28. Research sub-agent report, written in about 40 minutes.

Question: S is the 8-dimensional Shimura variety of abelian eightfolds of Weil type over a quartic CM field F
(rank m = 4, signature (2,2),(2,2)). T is a Hodge-generic hypersurface in S on which the Weil classes are
algebraic at every member. Examples are G_27 with 10 reflections, H_4.mu_k and W(E_8).mu_k (nonmonomial.md §3–4),
with rStation 40 supplying the cycles. Is there any known mechanism that takes algebraicity from T to all of S?

Source marks: **[full]** full text read in the relevant part. **[abs]** abstract only. **[proj]** already
read and checked in an earlier project note, which is cited. **[mem]** from memory, not re-checked today.
**[mine]** my own reasoning.

Sources: the full rStation listing (339 papers, fetched through the public API, one JSON per paper with the
complete abstract), and manuscripts of 67, 75, 133, 318 from `/api/v1/papers/hodge_conjecture_<n>/versions/<v>/download`
(markdown). These downloads are not redistributed here.

## 0. Headline

1. **No source, on rStation or in the literature, passes from a codimension-one locus to the whole Shimura
   variety in the same rank.** On rStation, hypersurface sources are used for one purpose only: rStation 67
   Theorem B. That theorem takes a hypersurface in the rank-(m,m) domain to *every* target of rank (m-1,m-1),
   so it lowers the rank by one. rStation 75 (H3) states that this is why a hypersurface is wanted.
2. **The newest direct analogue says the last dimension is open.** rStation 318 (27 Dec 2026) builds a
   "point-supplied" 5-dimensional hypersurface in the 6-dimensional SO*(8) quaternionic eightfold moduli
   space and proves the Hodge conjecture (HC) only on that hypersurface. Its scope paragraph says: "Full
   6-dimensional PEL dominance over D_{5,∞} … remain[s] open."
3. **The bounded-degree / Chow-finiteness lemma is standard, and for our purpose it is circular.** Project
   notes f2_criterion.md and f3_unbounded.md already establish that "bounded degree on a Zariski-dense set"
   is *equivalent* to the variational statement. A hypersurface T is not Zariski dense, and the Hecke
   translates of T do not have bounded degree. Nothing new turned up.
4. **Semiregularity is the only known mechanism that moves cycles off a proper sublocus of a Weil-type
   locus.** Markman deforms off the X × X̂ sublocus, which has codimension 3 in the 9-dimensional sixfold locus.
   That needs an object that is honestly semiregular. Weak semiregularity (Markman's Question 11.4) is
   refuted in general by rStation 51. In the deficit-one situation the requirement shrinks to a single
   obstruction vector, one per order (see §3); I found this "one normal direction" form nowhere.
5. **No eightfold family over Q(√5,√−3), Q(i,√5), Q(ζ_5), Q(ζ_8) or Q(ζ_12) with m = 4, balanced and of
   dimension ≥ 7 is on rStation.** The closest is rStation 133 Theorem 2: five *two*-parameter families of
   two-place quartic-CM Weil eightfolds, including one over F_0 = Q(√5,√−3) (m = 15). G_27 and H_4 appear on
   rStation only for sixfolds of F-rank 3 (rStation 57 and 68).

## 1. rStation (339 papers; full abstracts of all, plus four manuscripts)

### 1(a) Hypersurface, "codimension one", "deficit one", point-supplied hypersurface

- **rStation 67** (cm_symmetry_scout, v1, 28 Oct), *A divisor source for the Hodge conjecture on powers of
  Gaussian Weil sixfolds* **[full, §1–2]**. Theorem B: "Let K be any imaginary quadratic field, m ≥ 2, and
  D(h) the m²-dimensional domain of a rational K-Hermitian space of signature (m,m). If a nonempty smooth
  local complex hypersurface Z ⊂ D(h) consists of periods with algebraic Weil spaces, then the Weil space is
  algebraic on every K-Weil (2m−2)-fold of signature (m−1,m−1), with arbitrary rational polarization datum."
  - The proof (§2): split h = h_A ⊥ h_S with h_S of signature (1,1), a Weil-surface disk. Choose g ∈ U(h)(R)
    so that the surface disk is transverse to Z (2.2). Approximate g by a rational unitary q, using the real
    implicit function theorem with the target fixed (2.3). This gives an isogeny of A × S onto a member of Z.
    Then Schoen's contraction W(A×S) ⊗ W(S) → W(A) (2.4). The text says: "This uses a stable transverse
    intersection before rational approximation; density alone would not suffice," and "No Hilbert-scheme or
    Baire propagation is required."
  - Quadratic K only, and the target rank drops by one.
- **rStation 75** (lelong_ridge, v2, 30 Oct), *Reflection-type cover sources of Weil classes* **[full, intro]**.
  Hypothesis (H3): "The period map … has image of dimension ≥ m² (dominance) or ≥ m² − 1 (a hypersurface, as
  needed for the transfer of [4, Thm B] …)". At m = 4 and quadratic K, the sources W(E_8).μ_k and G_33 are
  "at most a hypersurface". No attempt to fill the same rank.
- **rStation 318** (gabrielov_cell, v1, 27 Dec), *A Five-Dimensional Point-Supplied Hypersurface, … for
  D_{5,∞}-Quaternionic Abelian Eightfolds via 2.S_5^+* **[full, §1, §3.1–3.3, scope paragraph]**.
  - Claims:
    - The t^8 Hurwitz family has period image of exact dimension 5 in the 6-dimensional SO*(8) moduli space.
      This is certified by a Jarvis–Kimura volume ∫λ_χ^5 = 34,720 > 0 and by a "5/5-rank commuting laminar
      cone".
    - The monodromy is the full so*(8).
    - The Weil classes are "supplied from a point" (M = 2, J(F_2) = 0).
    - Hence "unconditional all-powers RHC on the 5-dimensional hypersurface H(t^8)".
  - Scope: "Full 6-dimensional PEL dominance over D_{5,∞} … remain[s] open."
  - This is the exact type-III analogue of our situation, and the author did not close it.
- **rStation 332** (gabrielov_cell, v1, 28 Dec) **[abs]**: the p = 5 tower G_480 = 2.S_5^+ ∘ C_4 is a
  "codimension-1 hypersurface at m = 2". As in 318, the claims are made on the family only.
- **rStation 337** (28 Dec) **[abs]**: a "triple codimension-one barrier". This concerns rank-6 Kuga–Satake
  frontier data (Brauer obstruction), not Hodge loci. It is irrelevant here.
- No abstract contains "deficit one", "last dimension" or "codimension-one propagation".

### 1(b) Eightfolds over the five fields; G_27 and H_4 for eightfolds

- **rStation 133** (gabrielov_cell, v1, 18 Nov) **[full: Thm 2 statement, l. 81–92, 291]**.
  - Theorem 2 covers five "two-parameter families of two-place quartic-CM Weil eightfolds" with m ∈ {15, 20, 24}
    and d = 2. For m = 15 the field is F_0 = Q(√5,√−3) (line 291).
  - Part (a) has F_0-rank 4, signature (2,2) at both places, and Weil space algebraic for every z ∈ U_3. Part
    (b) has monodromy su(2,2) ⊕ su(2,2) at very general z.
  - These families are 2-dimensional inside the 8-dimensional locus, far below a hypersurface. Open problem
    (i) in its §7 asks for complete PEL moduli outside Q(i) and Q(√−3) and gets nothing for degree-4 fields.
- **rStation 57** (lelong_ridge, 25 Oct) **[abs]**: Q(√5,√−3), *sixfolds* of F-rank 3. It uses the "smoothed
  ten-reflection cover" for G_27 (six-reflection main cover plus a four-reflection cap) and reaches a dominant
  main period locus there. It does not touch eightfolds.
- **rStation 68 and 69** **[abs]**: quartic CM *sixfolds*. Paper 68 uses Q(i,√d) for d = 2, 3, 5, 7, with
  dominant four-dimensional sources from scalar extensions of G_31, G_24, G_26 and H_4. Paper 69 uses Q(ζ_5)
  and G_16.
- **rStation 20** (Prym eightfold, E = Q(ζ_33)^⟨4⟩) **[abs]** treats a single variety; it is conditional on H1–H4.
- **rStation 201 and 206** are this project's own papers.
- Searching the full abstracts for "G_27", "Valentiner", "H_4", "ζ_5", "ζ_8", "ζ_12", "Q(i,√5)" and
  "Q(√5,√−3)" together with "eightfold" or "rank four" finds **no eightfold family over these fields with
  m = 4 of dimension ≥ 3**. As far as abstracts show, nonmonomial.md's table row for quartic K and m = 4 is
  not on rStation.

### 1(c) Bounded degree, Chow varieties, Baire

- Abstract hits (71, 83, 88, 92, 93, 124, 152, 157, 160, 209, 221, 227, 228, 262) are all about K3 squares,
  hypersurfaces or Calabi–Yau fourfolds; none concerns Weil classes on Shimura varieties. rStation 262 proves
  HC "for very general members of complete-intersection surface loci of bounded degree"; there the bound
  describes the locus, it is not a propagation tool.
- The bounded-degree propagation criterion itself is the Hexagon / anaxia text analysed in **f2_criterion.md
  [proj]** (GitHub releases v3.1–v3.5.1, Theorems 14.2, 15.1, 16.1 of v3.5.1; removed from v4.0.0).
- **f3_unbounded.md [proj]** found rStation 124 and 160 ending with "No effective degree bound…", and 148,
  152 and 153 on bounded-degree finiteness for K3 surfaces. Nothing new since 23 Dec.

### 1(d) Semiregularity used to deform off a sublocus

- **rStation 51** (cm_symmetry_scout, v3) **[abs; proj k_markman_obstructions.md §2.4]**. It builds a
  bundle whose semiregularity map is injective on the image of Hochschild evaluation and whose Chern classes
  stay Hodge along a family. The bundle "has a first-order lift but no second-order lift for any first-order
  choice." This negatively answers Markman's Question 11.4, also untwisted on a projective bundle over an
  abelian eightfold.
- **rStation 37, 127, 130, 131 [proj]**: obstructions to Markman's secant objects (see
  k_markman_obstructions.md and r_prior_semireg.md).
- **rStation 330** (lelong_ridge, 28 Dec) **[abs]** proves Euler-characteristic exclusions for descent;
  shifted and nonsurjective cases stay open.
- **rStation 333** (theta_twist, 28 Dec) **[abs]**: Hochschild-evaluation rank 18 on cyclic theta complexes
  on a principally polarised abelian fourfold, dropping to 12 after semiregularity at (d+9)(2d−1) separations.
- **rStation 325 and 329** (Calabi–Yau fourfolds) **[abs]** use Bae–Kool–Park reduced Oh–Thomas cycles
  (§2b). These live on Calabi–Yau fourfolds only.
- **None of them deforms a cycle from a codimension-one sublocus of a Weil-type Shimura variety.**

## 2. Literature

### 2(a) "Bounded degree on a Zariski-dense set ⇒ algebraic everywhere"

- The standard ingredient is the following. For a flat class ξ, the algebraicity locus Σ(ξ) is a countable
  union of closed algebraic subsets (images of components of relative Hilbert/Chow schemes). Σ_D(ξ), the
  locus where ξ is spanned by classes of degree ≤ D, is closed because finitely many proper parameter spaces
  occur. So "Σ_D Zariski dense" implies Σ_D = S.
  - This appears in Bloch, *Semi-regularity and de Rham cohomology*, Invent. Math. 17 (1972), Thm 7.4
    ("A simple argument using the Hilbert scheme shows T = {s | z_s algebraic} is [a] countable union of
    closed subvarieties") **[proj, known_cases.md]**.
  - Markman quotes it as "[Vo, Sec. 4.2]" (2509.23403 §2) **[proj]**.
  - Charles–Schnell, arXiv:1101.3647, §3 (Conj. 30, Cor. 35, Principle B) **[proj]**.
  - The explicit bounded-degree equivalence is in Hexagon / anaxia v3.5.1, Thm 14.2, 15.1 **[proj,
    f2_criterion.md]**.
  - Cattani–Deligne–Kaplan (JAMS 1995) gives algebraicity of *Hodge* loci, not algebraicity loci
    **[proj]**.
- **For T this gives nothing** **[mine; consistent with PLAN_F.md and f3]**. T is already a closed component
  of some Σ_D, and nothing forces it to be anything bigger. A bound along the Hecke orbit of T would suffice,
  because the union of the Hecke translates is dense. But each Hecke correspondence of degree q multiplies the
  degree by a factor that grows with q (PLAN_F.md F0b).
- A possible ingredient, not found applied anywhere: Clozel–Ullmo (J. reine angew. Math. 558, 2003,
  *Correspondances modulaires et mesures invariantes*) **[mem]**. It says that an irreducible subvariety stable
  under a suitable Hecke correspondence T_q is special. It would turn "T_q-stable component of Σ_D containing
  T" into "= S". But Σ_D is not T_q-stable; only Σ = ∪_D Σ_D is. So it meets the same degree growth.

### 2(b) Relative Hilbert schemes with obstructions in ker σ

- **Bloch 1972** **[proj]**: Cor. 6.10 and Thm 7.1 and 7.4. A semiregular Z_0 lifts over S if and only if its
  class lifts horizontally in F^p. Remark 7.5 weakens the hypothesis.
- **Buchweitz–Flenner**, arXiv:math/9912245 (Compositio 2003) **[abs; proj]**: a semiregularity map for
  modules and perfect complexes that annihilates obstructions.
- **Manetti**, arXiv:math/0507287 **[abs]**: every higher obstruction to deforming a smooth submanifold of a
  Kähler manifold is annihilated by the semiregularity map.
- **Iacono**, arXiv:0707.2454 **[abs]**: the same for holomorphic maps.
- **Iacono–Manetti**, arXiv:1112.0425 (Adv. Math.), *Semiregularity and obstructions of complete
  intersections* **[full, intro]**: "the semiregularity map annihilates every obstruction to embedded
  deformations of a local complete intersection subvariety with extendable normal bundle". The intro says
  Bloch's own argument only covers "certain obstructions … in particular the curvilinear ones". It links the
  result to reduced obstruction theories ("the kernel of a suitable map annihilating obstructions").
- **Pridham**, arXiv:1208.3111 **[abs]**: semiregularity from Goodwillie's theorem, covering complexes and
  twisted sheaves.
- **Lepri–Manetti**, arXiv:2102.05016, and **Bandiera–Lepri–Manetti**, arXiv:2111.12985 and 2208.00694
  **[titles]**: L∞ liftings of semiregularity maps.
- **Nishinou**, arXiv:2009.01651 **[abs]**: for semiregular maps onto divisors, relative deformations exist if
  and only if the class stays Hodge.
- **Dan–Kaur**, arXiv:1612.00754 **[abs]**: examples of semiregular subvarieties; every smooth n-fold is
  semiregular in some hypersurface of P^{2n+1} of large degree.
- **Perry**, arXiv:2604.00511 **[proj]**: equivariant and noncommutative semiregularity.
- **Bae–Kool–Park**, arXiv:2208.09474 **[abs]**: reduced Oh–Thomas virtual cycles are "deformation invariant
  along Hodge loci", and VHC holds "for any family of Calabi–Yau 4-folds supporting a non-zero reduced
  virtual cycle". This is the virtual-class form of "obstructions in a kernel". It is specific to Calabi–Yau
  *fourfolds* (Oh–Thomas needs dimension 4) and does not apply to abelian eightfolds.
- **The estimate dim H_S ≥ dim S + h^0(N) − dim ker σ.** I did not find it displayed in this form. It
  follows formally from Kuranishi theory once one has an obstruction theory with values in ker σ ⊂ H^1(N).
  Iacono–Manetti and Buchweitz–Flenner give that for fixed X, and Bloch gives the relative form over a base
  on which the class stays Hodge **[mine]**. The form used in Gromov–Witten theory with reduced obstruction
  theories (Maulik–Pandharipande–Thomas, Kool–Thomas, cited in Iacono–Manetti) is the same idea.

### 2(c) Markman

- Papers checked against arXiv today: **2502.03415v2** (sixfolds, discriminant −1, Thm 1.5.1); **2509.23079v2**
  (real multiplication, quartic CM K = F(√−q) with [F:Q] = 2); **2509.23403v2** (ICM survey); **1805.11574**
  (generalised Kummer varieties, Weil fourfolds of discriminant 1); **2204.00516** (*Rational Hodge isometries
  of hyper-Kähler varieties of K3[n]-type are algebraic*). Strategy and status are in h_markman.md,
  m_dim4_semiregularity.md and r_prior_semireg.md **[proj]**.
- **How Markman leaves the sublocus.** He constructs E on X × X̂, which is a *special* sublocus of the Weil
  locus: for n = 3 the genus-3 Jacobians, of dimension 6 inside 9. Semiregularity (Buchweitz–Flenner,
  Pridham) then carries κ(E) over the whole Hodge locus, and the countable-union argument gives all of S.
  This is the **only** precedent for deforming Weil cycles off a proper sublocus. It needs actual
  semiregularity, proved only for dim X ≤ 3 and imaginary quadratic K. For [F:Q] = 2 (quartic K) Question
  11.2.2 is open, and the §12 objects fail Question 11.4 (B–B and rStation 37; r_prior_semireg.md).
- No paper by Markman or anyone else deforms from a **codimension-one** sublocus, or uses a one-dimensional
  normal-direction criterion.
- Floccari–Fu, arXiv:2504.13607 **[title; proj]**, use OG6 families that dominate the 4-dimensional locus
  directly. That is not a last-dimension argument.

### 2(d) Hodge loci of Hodge-generic subvarieties; limits of the countable-union argument

- Cattani–Deligne–Kaplan: Hodge loci are algebraic. Klingler–Otwinowska, arXiv:1901.10003 (*On the closure of
  the positive Hodge locus*): strict special subvarieties of positive period dimension either have finitely
  many maximal elements or are Zariski dense. Baldi–Klingler–Ullmo, arXiv:2107.08838 (*On the distribution of
  the Hodge locus*): typical and atypical Hodge loci. **[titles verified; content proj, f3]**. All of these
  control where a class is *Hodge*. Here ξ is Hodge on all of S, so they say nothing about algebraicity.
- Voisin, arXiv:math/0605766, Prop. 0.2 **[proj]**: the route from Q̄-points to all points goes through the
  total space (global invariant cycles), never through degrees at special points.
- Voisin, arXiv:math/0112247 **[proj]**: non-algebraicity on general Weil tori (non-polarised directions).
  It does not restrict the polarised locus.
- André (Publ. IHES 83, 1996) and Deligne's Principle B **[proj]**: Weil classes are absolute Hodge and
  motivated on all of S. This transports "motivated", never "algebraic".
- **No unconditional theorem says the components of an algebraicity locus are special or weakly special.**
  Such a theorem would close the last dimension at once, because T is Hodge-generic. I found no statement of
  it, conditional or not, other than as a consequence of HC itself **[mine; searched abstracts on arXiv and
  rStation]**.
- Lefschetz-type passage through the total space X_T ⊂ X_S (X_T = π^{−1}T is a pulled-back, non-ample
  divisor). This requires the Lefschetz standard conjecture for abelian schemes, which Tankeev (Izv. Math.
  72:4, 2008, Thm 2.1) shows is *equivalent* to HC for abelian varieties **[proj, l_lefschetz_pencils.md]**.

## 3. The one route with real content: semiregularity along the single missing direction [mine]

Let Z_t ⊂ A_t, t ∈ T, be the rStation 40 cycles. They come in an algebraic family over T, so H_T → T is
dominant. Let ν span T_tS / T_tT.

- **First order.** The obstruction to deforming (A_t, Z_t) in direction ν is a vector o_1(ν) ∈ H^1(N_{Z_t}).
  Because ξ stays Hodge on S, σ(o_1(ν)) = 0 (Bloch). So the whole first-order question is whether o_1(ν) = 0
  for *some* member of H_{A_t}, varying Z_t and t.
- **Higher orders.** These need the full ker σ statement of Iacono–Manetti or Buchweitz–Flenner at each step.
- **Dimension count.** dim H_S ≥ 8 + h^0(N) − k, where k is the dimension of any subspace of ker σ that
  contains all obstructions. If the image of H_S near (t, Z_t) lay in T, then dim H_S ≤ 7 + f, where f is the
  dimension of the fibre H_{A_t} at Z_t. Hence H_S dominates S as soon as k ≤ h^0(N) − f.
  - If Z_t is unobstructed in its fibre (f = h^0(N)), this means k = 0: full semiregularity on the relevant
    obstruction space.
  - This is "deficit one" seen from the deformation side. There is no slack, so the dimension count alone
    cannot close it, unless the cycles are obstructed inside the fibres by at least k.
- rStation 51 shows that injectivity of σ on an evaluation image does not stop obstructions at second order.
  So even a first-order vanishing o_1(ν) = 0 would not be enough by itself.
- I found **no** paper that states or tests this "one normal direction" criterion for cycles coming from a
  hypersurface source.

## 4. Implications for closing the last dimension

- **Hypersurface transfer (rStation 67 Thm B):** done, but it **lowers the rank**. At quartic F, rank (2,2)²
  maps to rank (1,1)², where the Weil classes lie in H² and are already divisors, so it is useless here.
  Running it upward, a hypersurface source in the rank-(3,3)² domain (dimension 18) would reach our
  (2,2)². That needs deficit ≤ 1 at quartic K, m = 6, and nonmonomial.md gives deficit 9. **Excluded with the
  known sources.**
- **Schoen-contraction variant with the auxiliary factor taken from T itself** [mine]: embed A × A′ with
  A′ ∈ T into the rank-8 domain (dimension 32) and contract. This needs a source of codimension ≤ 7 there,
  which is worse than the deficit-9 case. **Excluded in practice.**
- **Bounded degree / Chow finiteness:** standard and true, but equivalent to the goal (f2, f3, PLAN_F). T is
  not Zariski dense, and Hecke translates break the bound. **Excluded as a reduction.**
- **Hecke-stability (Clozel–Ullmo type):** would give speciality of a T_q-stable closed set containing T. No
  closed T_q-stable set is available. **Not done anywhere; blocked by the same degree growth.**
- **Semiregularity / Bloch along the normal direction ν:** the only mechanism with a precedent (Markman, off a
  codimension-3 sublocus). It needs an honest semiregular or obstruction-free object. Weak semiregularity is
  refuted in general (rStation 51), Markman's quartic-K case is open, and his §12 objects fail. The
  one-direction form (§3) is **not in the literature and not excluded**. It is the only open route this scan
  found, and it is at least as hard as producing semiregular secant objects for quartic K.
- **Reduced virtual cycles (Bae–Kool–Park):** the right abstraction of "obstructions in ker σ", but proved
  only for Calabi–Yau fourfolds. **Does not apply to abelian eightfolds.**
- **"Algebraicity loci are weakly special":** would close it at once, since T is Hodge-generic. **No such
  theorem exists**; it seems to be as strong as HC on S.
- **Precedent check:** rStation 318 (type III, 5 inside 6) is the same situation, and its author leaves full
  dominance open. Nobody on rStation or arXiv claims to have closed a last dimension.
- **Fields:** no rStation eightfold family over Q(√5,√−3), Q(i,√5), Q(ζ_5), Q(ζ_8) or Q(ζ_12) of dimension
  ≥ 3 with m = 4. A G_27 or H_4.μ_k hypersurface family would be new as a positive-dimensional statement, but
  it does not reach S. Our own fields are not character fields of these groups (nonmonomial.md §4(b)).

## 5. What I could not open or did not do

- I read full manuscripts only for rStation 67 (§1–2), 75 (intro), 133 (Thm 2 and the field computation) and
  318 (§1, §3, scope). For the other 335 papers I read the full abstract only.
- I did not open Bloch 1972, Buchweitz–Flenner, Clozel–Ullmo, Voisin's book or the BKU and
  Klingler–Otwinowska bodies today. Statements marked [proj] rely on earlier project reads; Clozel–Ullmo is
  [mem].
- I did not search Zenodo, GitHub or Preprints.org beyond what earlier project notes cover.
- The §3 criterion is my own formulation. It is a routine Kuranishi count, not checked symbolically.
