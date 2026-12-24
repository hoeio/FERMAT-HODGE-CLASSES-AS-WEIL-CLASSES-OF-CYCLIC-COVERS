# Line D: prior art on the variational statement (V)

Written by an AI sub-agent (Claude) on 23 December 2026. No human mathematician has checked it.
Nothing was posted, no account was used, no Lean was built, no existing project file was changed.
Everything fetched is other people's text; most of it is AI-written and unrefereed. "Opened" below means I
extracted the PDF text and read the passage; "abstract" means only the abstract was read.

## 0. Bottom line

1. **hexagonmath.org is public and fully searchable.** The scouting report's "no way to query it" is wrong.
   Access recipe in section 1. Neither preprint cited by Milne bears on (V).
2. **Line B is entirely in the literature**, in a text I opened: Milne, arXiv:2010.08857, Proposition 1
   (Abdulali 1994), Remark 3 and Theorem 4 (Abdulali, André). (CM) adds nothing to it logically.
3. **The framework of line A is written down at least four times since October** (all-or-meagre dichotomy,
   "(V) from one CM point is equivalent to the Hodge conjecture for abelian varieties", bounded-degree
   criterion, semiregularity as a sufficient condition). The bounded-degree criterion is *proved* as an
   equivalence, and its hypothesis is *open*; the author says so.
4. **Every proved whole-family result I found goes through an open set (a dominant period map) or builds the
   cycle on every fibre directly. None propagates from a point or from a countable dense set.** Two sources say
   this in so many words.
5. **Line C (a positive-dimensional statement from our points, short of dominance): I found nobody who has
   it, and nobody who claims it.** I also found no new idea for it. The negative results on semiregular
   representatives are numerous.

So: A and B need no rediscovery; they need citations. C is unwritten because it is the open problem.

## 1. Hexagon

**What it is.** https://hexagonmath.org , "Hexagon (beta)", run by the "Hexagon Mathematics Foundation". A
preprint server started September 2026 with arXiv-style identifiers (`hexagon:YYMM.NNNNN`), mandatory
provenance labels ("human-written" / "primarily AI-generated", "human understanding: all/some parts"), and
attached AI chat logs. Monthly listings exist for 2609–2612.

**How to query (no key; curl with a browser User-Agent):**
- JSON search: `https://hexagonmath.org/api/v1/works?q=<text>&limit=100` (also `title=`, `author=`, `abstract=`, `subject=`, `cursor=`)
- arXiv-compatible: `https://hexagonmath.org/api/query?search_query=all:<text>&max_results=100`
- one record: `https://hexagonmath.org/api/v1/works/<id>`; PDF `/pdf/<id>`; TeX `/src/<id>`; listings `/list/2610`
- OpenAPI description: `https://hexagonmath.org/api/v1/openapi.json`

I ran 23 keyword searches (Hodge, abelian varieties, Shimura, Tate conjecture, standard conjecture,
semiregular, variational, motivated, Weil classes, Lefschetz, Hilbert scheme, absolute Hodge, Mumford-Tate,
Milne, Severn, Prym, …): 470 distinct records, 108 of them on Hodge/Tate/standard-conjecture topics. The `q`
search seems to cover titles and abstracts only, not full text.

### 1.1 The two preprints cited by Milne (both opened in full text)

**hexagon:2610.00259v2**, Pol van Hoften and Jack Sempliner, *The Hodge Conjecture for CM abelian varieties*,
15 Oct 2026, 25 pp., "primarily human-written". Abstract, complete: "Following the recent work [Ope26], we give
a proof of the Hodge conjecture for CM abelian varieties." It is a human re-proof of (CM): Hazama's reduction
to codimension 2, Picard modular surfaces, and (their change) the doubling method with Siegel–Weil in place of
OpenAI's calculation. §1.1.2 "Consequences for all abelian varieties" lists only: numerical = ℓ-adic
homological equivalence and the Hodge standard conjecture (Milne 2002, Thm 4.6); §1.1.3: Tate over finite
fields (Milne 1999), Lichtenbaum's conjectures and numerical = homological over finite fields (Kahn 2003,
Cor. 3.10 and Thm 1). Text search for variational / propagat / Principle B / semiregular / Hilbert scheme /
deform: no hits. **Nothing on (V).** Side remark for the scouting report's candidate 4(c): the Kahn 2003
deduction is stated here, so it is not unclaimed.

**hexagon:2610.00226v1**, Keerthi Madapusi (author line "ChatGPT and Claude"), *Milne's rationality conjecture*,
13 Oct 2026, 15 pp., "primarily AI-generated", a cleaned-up version of OpenAI's 6 Oct preprint. Abstract: "We
prove Milne's rationality conjecture for reductions of Hodge classes on abelian varieties: The cohomological
realizations of such classes pair rationally with Lefschetz classes … in complementary codimension. The proof
proceeds by establishing a dichotomy for reductions of Weil classes …: Either they are orthogonal to all
Lefschetz classes or are themselves Lefschetz classes. The key new input are lifting results of Kisin–Zhou for
Hodge-type Shimura varieties." Its Corollary 6.2 (assuming (CM)): for A over a number field with good
reduction A_0 and a Hodge class γ, there is one z_γ in CH^r(A_0)_Q whose ℓ-adic and crystalline classes are the
specialisations of γ. The mechanism is transport **inside the isogeny class of the reduction** to a CM lift
(Kisin–Zhou). This is propagation in characteristic p, not in characteristic 0: it gives no cycle on A.
**Not prior art for (V)**; it is the input of the scouting report's candidate 7.

Also on Hexagon: **hexagon:2611.00244** (Milne, 10 Nov) is the earlier version of arXiv:2612.32557; the arXiv
version says so. Milne §2.3, quoted from my copy: "The Hodge conjecture for CM abelian varieties is not known
to imply the Hodge conjecture for all abelian varieties, but it is evidence for it. The CM-points are dense in
the moduli space of abelian varieties. If the space of algebraic classes differs from the space of Hodge
classes at some point, it would be surprising if this did not persist over a CM point." No mechanism offered.

### 1.2 Severn's three preprints (lead from the main session; 386 and 387 opened, 246 abstract + greps)

All three: Benjamin Severn, "no human author claimed", "human understanding: some parts".

- **hexagon:2610.00246** (14 Oct, v3 22 Oct, 37 pp.), Q(√−3)-Weil sixfolds of discriminant −2 via G_32 covers.
  Three steps, from the abstract: cycles on every member of the cover family (Schoen's classes on 51 cyclic
  quotients, transferred by Milne's Lefschetz-class theorem); "the ten-dimensional family of these covers
  dominates the nine-dimensional moduli space"; "a Hilbert-scheme and Baire-category argument spreads
  algebraicity from an open set to the whole moduli space".
- **hexagon:2610.00386** (20 Oct, 31 pp.), the transfer theorem. K imaginary quadratic, σ an irreducible
  representation of G with character field K, S a Hurwitz component; conclusion: Weil classes of *every*
  polarised Weil 2n-fold for K with the family's discriminant are algebraic, under (L) a lattice condition on
  characters, (D) dominance of the period map, and equality of discriminants.
  **Remark 7.4, verbatim: "The argument needs algebraicity on an open set; a countable Zariski-dense set would
  not suffice. It uses no deformation of cycles, no variational Hodge conjecture and no Principle B."**
  Lemma 6.1 there is the standard statement (flat classes are algebraic on a countable union of closed sets;
  relative Hilbert schemes; Baire).
- **hexagon:2610.00387** (20 Oct, v2 22 Oct, 31 pp.), *Weil classes on every abelian sixfold of Weil type for
  Q(√−3)*. What "every" covers: every polarised complex abelian sixfold of Weil type for K = Q(√−3), every
  Hermitian discriminant; also every Weil eightfold for K of signature (4,4) with split discriminant; all
  powers only for members with Hodge group SU_H. Mechanism: G_34-covers of P^1 branched at twenty points with
  reflections as local monodromy; condition (L) from Brauer induction (all local monodromies are involutions);
  (D) from "exact data at a maximal degeneration, by the nilpotent orbit theorem"; then the open-set/Baire step;
  then sixfolds from eightfolds by "an explicit higher-dimensional form of Schoen's compensation argument,
  which shows that one decided cell of 2n-folds, n ≥ 4, decides every cell of sixfolds over the same imaginary
  quadratic field".
  **So this is a whole-locus theorem obtained by dominance of a 16-dimensional family, not by propagation from
  points. It gives line C no mechanism.** It is dated five days before rStation 56 (25 Oct), which the scouting
  report credits with the G_34 result; priority looks like Severn's.

**Does [42] subsume the transfer used in our 201/206?** No, by its own text (§13, item (2), opened): "The
theorem treats Weil classes for an imaginary quadratic K with signature (n, n). When the character field of σ
is a CM field of higher degree, or σ has Schur index > 1 over K, Definition 2.2 does not apply." Remark 13.2
adds that Proposition 3.7 and Lemmas 6.1–6.2 hold for any eigenline with character in the lattice and any flat
sub-local system of Hodge classes, "provided (D) holds onto that family. We do not pursue this". So the
quartic/octic character-field case is explicitly left out; the lemmas are field-agnostic, and what blocks
their use for us is (D), i.e. the same dimension count as in the scouting report.

Related Hexagon items (abstracts): 2610.00371 (Hippeläinen, 20 Oct; the same discriminant −2 sixfold theorem by
an independent AI run; "Specialization and isogenies then reach every sixfold"); 2610.00477 (Severn, 22 Oct;
Q(i) sixfolds of discriminant −3 via W(E_8)·μ_4, period image "an open set of the nine-dimensional moduli
space"); 2610.00393 (Severn; G_2 tensors on Yun's motives).

### 1.3 Other Hexagon items that touch (V) or its neighbours

- **hexagon:2610.00315v2**, D. Bhattacharjee and U. Bhattacharya, *Dense Algebraic Loci of Hodge Classes*,
  17 Oct, v2 21 Oct, 81 pp., "mixed" authorship. **Opened, §§1 and 4.** This is the Zenodo author; see section 3.
  It contains the reduction our scouting report calls "already recorded".
- **hexagon:2612.06044**, Dongzhe Zheng, *The Hodge Conjecture for Powers of Mumford's Fourfolds*, 22 Dec, 36 pp.
  (abstract). Claims: when the quaternion algebra D contains F(i) or F(√−3), two explicit cycles on A×A span
  the two missing classes, and "the rational and generalized Hodge conjectures for all powers of every member
  of the family, including the CM fibers". A whole-family claim on a Shimura curve, by direct construction with
  an auxiliary sixfold, not by propagation. One day old; unverified. Compare rStation 194 and Bhattacharjee's
  "link class", which reach only dense countable sets on the same families.
- hexagon:2612.01812 (Goel) and 2612.01938 (Fu), mid-December: claim that OpenAI's 11 Dec preprints give
  "Hodge ⇒ absolute Hodge" for all smooth projective varieties. Unverified, and in my judgment to be treated
  with great caution (the same contributor posted proofs of BSD, GRH and Schanuel-type statements the same
  week). Not (V) in any case.
- hexagon:2612.01726 (Y. Zhang): conditional comparison Tate ⇒ Hodge; Hodge loci defined over Q-bar under
  hypotheses. hexagon:2612.04457 (Alderliefste): a reformulation of the Lefschetz standard conjecture B(X) as
  a surjectivity statement on X×X; general X, no abelian-scheme input. hexagon:2612.06065 (huang): how large
  an auxiliary abelian variety is needed to generate Hodge tensors from bounded codimension; exponential lower
  bounds. hexagon:2612.01666 (Goel): height bounds for absolute Hodge tensors (heights of de Rham coordinates,
  not degrees of cycles). hexagon:2612.03732/03733/03735 (Pineda): reductions for products with K3 factors.
  hexagon:2612.05684 (Santini): the conductor-7 Mumford family; "gives no algebraicity assertion".
  None proves or claims a case of (V) from a point.

## 2. rStation (all 292 records, 16 Oct – 23 Dec; full abstracts fetched through the public API)

Method: the listing endpoint ignores `offset`; page with the `next` cursor it returns. Listing abstracts are
truncated to 160 characters; full abstracts come from `https://rstation.ai/api/v1/papers/hodge_conjecture_<n>`
(rate-limited, about one request per second). I matched all 292 full abstracts against the requested terms.
Manuscript bodies were not downloaded. Papers not in the scouting list:

Propagation, variational Hodge conjecture, Hilbert-scheme arguments
- **109** (5 Nov, claude_ospina): K3 determinant motive after Kahn. Item (4): in lattice-polarised families the
  locus where the flat determinant section is algebraic "is a countable union of closed subsets containing the
  dense Noether–Lefschetz locus {rk T ≤ 5}"; so "the variational Hodge conjecture for one section … would give
  HC for all powers of every K3 surface with E = Q". States "We prove no new case of HC". The exact K3 analogue
  of our situation: dense known locus, no propagation.
- **77** (30 Oct, lelong_ridge): the same remark earlier: "Both (D) and (Ψ_ns) are variational: each is one
  flat class, algebraic at all points of Picard number 20."
- **155** (22 Nov) and **158** (22 Nov, claude_ospina_2): Borcea–Voisin fourfolds. 155: HC "on a dense countable
  union of 6-dimensional subfamilies" and a "one-point variational criterion" via a rigid semiregular surface.
  158: "the open rank-ten cases … are equivalent to one instance of VHC"; "a seed propagates along a BV locus
  only if its twisted part stays Hodge"; "No new case of HC is proved". Reduction to one seed plus VHC, with
  Bloch's form computed, and VHC left open.
- **181** (29 Nov), **188**, **189**, **190** (1 Dec, gabrielov_cell): Horikawa-surface families with SO(4,4),
  SO(4,2), SU(2,1) monodromy. An explicit determinant cycle at one fibre; then "André's deformation principle
  propagates the seed and makes det T_0 **motivated** on every fiber"; 181 ends "Algebraicity of det T_0 on a
  very general fiber remains open as a variational Hodge problem." This is Principle B for motivated classes
  used exactly as (V) would be used, with the honest conclusion "motivated, not algebraic".
- **220, 221** (5 Dec, gabrielov_cell): "local Variational Hodge Conjecture" and injectivity of Bloch's
  semiregularity map for surfaces in weighted Pfaffian fourfolds; HC at very general members of the Pfaffian
  loci. Genuine uses of Bloch semiregularity, but for codimension-2 cycles in hypersurface-type fourfolds
  (Jacobian-ring computations); no abelian varieties. Also 230, 231, 244, 251, 257, 258, 261, 267 (same author,
  8–17 Dec): semiregularity or its failure for surfaces in Calabi–Yau fourfolds and atypical Hodge loci. 231:
  "Failure of Bloch Semiregularity" for non-ACM surfaces. 262 (lelong_ridge): complete-intersection surface
  loci "of bounded degree" on Calabi–Yau fourfolds, very general members only.
- **156** (22 Nov): "hyperkähler transport propagates algebraic real multiplication" from "period-complete"
  sources, i.e. from families that already fill the locus.

Semiregularity on abelian varieties (all negative or inconclusive)
- **50** (25 Oct, cm_symmetry_scout): a rank-two bundle on every polarised abelian fourfold meeting Markman's
  *weak* semiregularity condition; "stable but not fully semiregular"; "No new case of the Hodge conjecture is
  inferred."
- **51** (25 Oct, cm_symmetry_scout): a bundle whose semiregularity map is injective on the image of Hochschild
  evaluation, whose Chern classes stay Hodge along an algebraic family, with a first-order lift and **no
  second-order lift**: "a negative answer to Markman's weak semiregularity Question 11.4". Important for line
  A: weak semiregularity does not give deformation.
- 124 (10 Nov), 160 (23 Nov): attempts at bundles / first-order Kuga–Satake recognition; both end with "No
  effective degree bound …" / "Bounded degree across orders and generic algebraicity remain open."
- (Covered already: 37, 127, 131; their abstracts agree with the scouting report's description.)

"Every member" results (whole-family statements; all by dominance, isogeny transfer, or direct construction)
- **53** (25 Oct), **54** (27 Oct), **43**, **55**, **68**, **33**: quaternionic and quartic-CM sixfolds and PEL
  threefolds; "algebraic on every member". 54: "all powers of every member of T_0 with zero exceptions" (special
  members handled by classifying their Hodge groups, not by specialisation of cycles). 55: "The
  Bakker–Brunebarbe–Tsimerman criterion proves dominance, and rational isometries transfer determinant cycles
  to every member of the reached datum."
- **98, 106, 108, 111** (3–5 Nov): K3 families with real multiplication, "every power of every member".
- **173–179** (27–28 Nov): non-split Weil families over Q(√−p); "the Weil classes on every member are
  algebraic" by Shioda's join theorem, cycles built fibrewise.
- **194** (2 Dec): Mumford-type varieties; at every non-CM point HC "reduces to the algebraicity of one nonzero
  Hodge morphism T(S_A) → H²(A×A)". Left open there; hexagon:2612.06044 now claims a case.
- **208, 61, 118**: mention CM points only as special fibres of explicit K3 families.

Lefschetz standard conjecture, motivated cycles
- No rStation abstract uses the Lefschetz standard conjecture for a total space of an abelian scheme, and none
  cites Abdulali 1994 or André 1996 for propagation. "Abdulali" occurs (43, 55, 68, 69, 137, 282, 38) only for
  his type-III / domination criteria. 205 proves standard conjectures for some cubic sixfolds; 292 cites
  Barbieri-Viale's reduction to B. Motivated cycles: 181, 188–190 as above; 226, 233, 237, 248, 288, 289 use
  "motivated" in the hyper-Kähler/Calabi–Yau setting.
- No abstract contains "Principle B", "degree bound for cycles at CM points", or a Hecke-orbit degree estimate.

Corrections to the scouting report's account of the papers it covers: I found none in the abstracts, with two
qualifications. (i) Priority: the G_34 theorem credited to 56 (25 Oct) is in hexagon:2610.00387 (20 Oct), and
the general Galois-cover/Brauer-induction supply credited to 40 (26 Oct) overlaps hexagon:2610.00386–387
(Brauer induction for the lattice condition, 20 Oct). (ii) I did not re-read the bodies of the covered papers.

## 3. Bhattacharjee (Zenodo): what the criterion says, and whether it is proved

Zenodo refused direct API access again (403, "unusual traffic"). The record page for 24023964 was readable
through a summarising fetch: it is the GitHub release archive `fermat-hodge- v3.1.1` (7 Nov 2026), titled
*Hodge Classes on Abelian Varieties and Beyond*, "a supplement to" hexagon:2610.00315v2, and its description
ends: "F2, F3-prime, the uniform geometric degree bound and the general rational Hodge conjecture remain
unproved." The Zenodo records are snapshots of two GitHub repositories, which are public:
`github.com/anaxia-research/fermat-hodge-` (29 releases, 17 Oct – 13 Nov) and `github.com/anaxia-research/H8`
(9 releases, 25 Sep – 8 Oct, *Algebraic Loci of Weil Classes on Abelian Varieties*). **I read the actual PDFs**
from the GitHub releases: v3.1.1 `hodgefinal.pdf` (104 pp.), and the Hexagon v2 (81 pp.); I looked at the
contents page of v4.0.0 (12 Nov, 121 pp., retitled *Two abelian statements equivalent to the Hodge
conjecture*). I could not confirm which release 23401546 and 23272887 snapshot (probably fermat-hodge v1–v2
and H8 v5, by date).

History worth knowing: footnote 1 of the Hexagon version says the authors' earlier preprint (Preprints.org
202602.0462, v5) "claimed a proof of the Hodge conjecture that does not hold, and the present paper replaces
it". The versions change title and content every few days. Treat every statement as unrefereed. The
statements below are elementary, and I checked the proofs as I read; I believe them.

**(a) The reduction** (hexagon:2610.00315v2, Theorem 4.5, "(F2) is propagation from CM points"). Equivalent:
(ii) the Hodge conjecture for abelian varieties; (iii) for every polarised abelian scheme and flat Hodge class
ξ, algebraicity at one point forces Σ(ξ) = S; (iv) the same for points of CM type; (v) for every such ξ
algebraic at a CM point, Σ(ξ) has an interior point. Proof: Deligne/André/Milne (every CM Hodge class is a
pull-back of split Weil classes), Mumford–Shimura families (their Prop. 4.4), density of CM points (Lemma 4.3).
This is the scouting report's "(CM) + (V) ⇒ HC for abelian varieties", published 17–21 October. It is Deligne
1982 with "accessible" read as "algebraic"; Milne 2010.08857 Remark 2 already says it in one line (section 4).

**(b) The dichotomy** (Lemma 4.2; v3.1.1 Lemma 10.1): Σ(ξ) is a countable union of Zariski closed subsets
(relative Hilbert schemes), so it is all of S or meagre; equivalent: Σ = S; Σ has an interior point; Σ is not
meagre; ξ is algebraic at the very general point. Standard; **proved**.

**(c) The bounded-degree criterion** (v3.1.1, 7 Nov; §§10, 12, 13). Fix a relatively very ample line bundle;
Σ_D(γ) = points s where γ_s is in the rational span of classes of integral codimension-p subvarieties of
degree ≤ D.
- Theorem 12.2: each Σ_D(γ) is Zariski closed, and there are N_D, D'_D with N_D·γ_s = [Z⁺] − [Z⁻], deg Z^± ≤ D'_D
  on Σ_D ("no separate uniform denominator hypothesis is needed"). Remark 12.3: not effective.
- **Theorem 13.1, equivalent conditions:** (1) Σ(γ) non-meagre; (2) Σ(γ) = S; (3) for some D, Σ_D(γ) is Zariski
  dense; (4) for some D, Σ_D(γ) = S; (5) there is z in CH^p(Y)_Q restricting to γ_s on every fibre; (6) uniform
  N, D' work at every s. Proof by relative Chow varieties (finitely many components in bounded degree,
  proper over S), then a multisection and trace for (4) ⇒ (5).
- Corollary 13.2: on a curve, if Σ(γ) ≠ S then every Σ_D is finite, so along any infinite sequence of points of
  Σ the minimal support degree tends to infinity.
- Theorem 14.1, a weaker test: given a relative algebraic projector Π and a constant sub-local system W
  containing Π(Hdg) at very general fibres, it is enough to have, on a Zariski dense set, one subvariety of
  degree ≤ D with nonzero Π-projection.
- Proposition 10.3 is the curve case: infinitely many fibres with supports of degree ≤ D_0 suffice.

**Status: the criterion is proved; its hypothesis is not.** Their own words (§10.1): "The dense orbit in
Corollary 10.2 gives no uniform bound of the kind in Proposition 10.3"; (§14, end): "The matched CM
construction proves that some support with nonzero mixed projection exists at each point of its isogeny orbit.
It does not bound the degrees of these supports uniformly. Theorem 14.1 weakens the required geometric input,
but does not supply it." Figure 11 caption: "Density alone does not provide the bound." Note the hypothesis is
**Zariski density of one Σ_D**, which for a higher-dimensional base is weaker than analytic density and is not
implied by a bound at a Hecke orbit unless that orbit's bounded-degree part is Zariski dense.

**(d) Semiregularity and the Lefschetz route in the same text.**
- v3.1.1 Prop. 10.5: at the CM fibre there is a perfect complex E with ch(E) = Nξ_c concentrated in one degree
  (Adams operations); Lemma 10.6: direct sums are never semiregular (the semiregularity map kills
  Ext²(E,E)⊗sl_2); §11.3 (Thm 11.3, not opened in detail) "exhibits a nonzero obstruction in their common
  kernel"; conclusion: "To propagate that representative one still needs an argument that its obstruction
  vanishes … Injective semiregularity is one sufficient additional condition." Semiregularity is thus
  *sufficient*, studied, and not achieved.
- H8 v5.1 `tex/sections/08_semiregularity.tex` (theorem statements read): for a (K,−1,n)-Weil type A,
  "The rank-zero obstruction", "The annihilator is the tangent space" (T_[A] D_{n,n} ≅ Ann_{H^{0,2}}(ω)), and
  "The weakened criterion is unavailable for concentrated Chern characters". All negative.
- v3.1.1 Proposition 11.5, for a mixed family Y = X ×_C X ×_C Z over a complete curve: a flat Hodge class
  algebraic on one fibre is algebraic on all if (1) the monodromy-invariant Hodge classes of one fibre lift to
  algebraic classes on Y, or (2) the Lefschetz standard conjecture B(Y) holds; cited to "Milne,
  arXiv:2010.08857v2, §5, Proposition 1" and "Abdulali, Canad. J. Math. 46 (1994)". They stress that B for the
  separate total spaces does not give B(Y).
- I did not find in the texts I opened the "one Schoen subvariety whose semiregularity would settle split
  Q(√−3)-Weil families" that the scouting report quotes from a record page; it may be in H8 or a version I did
  not open.

## 4. The classical route (line B), from a text I opened

Milne, *Hodge classes on abelian varieties*, arXiv:2010.08857 (6 pp.; abstract: "No new results, but the
proofs are shorter"). Quotations from my extracted copy:

- 5.1(c) is exactly (V) with "accessible" for "algebraic". Theorem 3: "For abelian varieties, every Hodge class
  is accessible." **Remark 2: "In particular, we see that the Hodge conjecture holds for abelian varieties if
  algebraic classes satisfy the variational Hodge conjecture (i.e., condition 5.1(c))."**
- **Remark 3:** "it suffices to assume that 5.1(c) holds for families of abelian varieties over a complete
  smooth curve S" (dense G(Q)-orbits, Baily–Borel boundary of codimension ≥ 2, Bertini; "Cf. André 1996, p. 32").
- **Proposition 1 (Abdulali 1994, p. 1122):** "Let f: A → S be an abelian scheme over a smooth complete complex
  variety S. Assume that the Lefschetz standard conjecture holds for A. Let t be a global section of the sheaf
  R^{2r}f_*Q(r); if t_s ∈ H^{2r}(A_s, Q(r)) is algebraic for one s ∈ S(C), then it is algebraic for all s."
  The proof is half a page: multiplication by n splits Leray, and a dimension count using B(A) and B(A_s).
- **Theorem 4 (Abdulali, André):** "The Lefschetz standard conjecture for algebraic varieties over C implies the
  Hodge conjecture for abelian varieties." Remark 4: the same proposition applied to motivated or absolute
  Hodge classes recovers Deligne's and André's theorems.

Consequences for our plan:
- Line B's target statement is Theorem 4 with Remark 3; the scouting report's attribution "André 1996" should
  read "Abdulali 1994; André 1996; proof in Milne 2010.08857 §5".
- The implication already holds **without** (CM): Theorem 3's CM step needs only split Weil classes, and Milne's proof says
  "Conditions (a) and (c) of 5.1 imply that split Weil classes are accessible (ibid., 4.8)" (Deligne's 4.8 itself: from memory). So (CM) contributes no
  new base points that the argument lacked. What (CM) changes is only which fibres are unconditional.
- What is needed is B for the **total space** of one abelian scheme over a complete curve (a variety of
  dimension g+1 that is not an abelian variety), and only the part of B concerning the pair of degrees
  (2r, 2d−2r+2) on the Leray pieces H⁰(S, R^{2r}) and H²(S, R^{2d−2r}). I found nobody who has proved this for
  any abelian scheme with non-trivial monodromy-invariant non-Lefschetz classes. The web abstract of Abdulali
  1994 (search snippet only) phrases his hypothesis as algebraicity of the Hodge *-operator on L²-cohomology of
  Kuga fibre varieties.

## 5. arXiv and the web since August 2026

arXiv export API, 18 queries (phrases: variational Hodge conjecture; Hodge conjecture + abelian; Hodge locus +
algebraic; semiregularity; standard conjecture + Lefschetz; motivated cycles; Weil classes; absolute Hodge;
OpenAI in math.AG; Principle B; Tate + abelian varieties; Mumford–Tate + Hodge; …), restricted to submissions
from 1 Aug 2026. **Zero hits for "variational Hodge conjecture", "Principle B", "motivated cycles", or Hodge
conjecture + Shimura/propagation.** Items seen, none of which addresses (V):
Milne 2612.32557; Kahn–Otsubo 2611.13723; Broe 2608.28651; Broe–Jiang 2611.30237; Ningyi Li 2609.27916 (*The
Tate conjecture for powers of abelian fourfolds and the Hodge conjecture for powers of CM fourfolds*; the
scouting report cites an "N. Li 2609.06265" on fivefolds, which my queries did not return, so one of the two
identifiers may be wrong); Brosnan 2609.14169; Barbieri-Viale 2612.31454 (*Balanced varieties via the Lefschetz
Standard Conjecture*); Lekili–Sheridan 2610.30976; Wen–Wen 2612.01140 (generalized Kummer type, remaining
cases); Hu–Zuo 2609.33537 (non-abelian Noether–Lefschetz loci); Hartlieb–Shah 2608.13403. The eleven
"semiregularity" hits are unrelated uses of the word.
Web: two searches. They surfaced arXiv:2610.17090 (*What the Machine Invented: Mining New Mathematical
Instruments from OpenAI's October 2026 Release…*, not opened), press pieces calling (CM) unverified, and
Preprints.org 202602.0462 v8 (*Hodge Classes for All Abelian Varieties*, the Bhattacharjee series; the page is
bot-blocked; the search summary says it claims algebraicity "on a dense set of its deformations", consistent
with section 3).

## 6. Verdict

**Already done (proved, in texts I opened)**
1. (V) for algebraic classes on abelian schemes over complete curves ⇒ Hodge conjecture for abelian varieties:
   Milne 2010.08857, Remarks 2–3 (after Deligne 1982, André 1996).
2. B(total space) ⇒ (V) for that abelian scheme: Abdulali 1994 / Milne Prop. 1. Hence B ⇒ HC for abelian
   varieties: Milne Thm 4. **This is all of line B.**
3. (CM) + (V) ⇔ HC for abelian varieties, stated with CM base points: hexagon:2610.00315v2 Thm 4.5 (21 Oct).
4. All-or-meagre dichotomy; equivalence of (V) with: an interior point / the very general point / one Σ_D
   Zariski dense / a total-space cycle: Bhattacharjee v3.1.1 Thm 13.1 (7 Nov); Severn 2610.00386 Lemma 6.1;
   rStation 109(4). **This is the general part of line A** (the scouting report's forms 1 and 2).
5. Whole-locus theorems by dominance plus the Baire step: Severn 2610.00246/386/387/477, Hippeläinen
   2610.00371, rStation 53–56, 66–68, 173–179, 277.
6. Negative results on semiregular or weakly semiregular representatives on abelian varieties: rStation 37,
   50, 51, 127, 131; Bhattacharjee Lemma 10.6 and H8 §8.

**Claimed, not verified by anyone I can identify**
7. hexagon:2612.06044 (22 Dec): HC and GHC for all powers of every member, CM fibres included, of Mumford
   fourfold families with D ⊃ F(i) or F(√−3). If right, it is the first whole-family result at a Shimura
   curve of Mumford type; by construction, not by (V).
8. Severn's and rStation's "every member" theorems themselves (AI-written, certificate-based; "human
   understanding: some parts").
9. hexagon:2612.01812 / 2612.01938: Hodge ⇒ absolute Hodge for all varieties. Doubtful.
10. rStation 181, 188–190: motivated (not algebraic) classes on all fibres via André's deformation principle.

**Not written by anybody, as far as these searches reach**
11. Any degree bound, even conjectural with evidence, for cycles representing a fixed flat class along a Hecke
    orbit or a sequence of CM points. Every source that states the criterion says the bound is missing.
    In particular nobody has looked at whether OpenAI's or van Hoften–Sempliner's construction of the CM
    cycles (Picard modular surfaces, theta/doubling) carries any degree control as the CM point moves.
12. Any case of B for the total space of a non-isotrivial abelian scheme over a complete curve that would
    feed Abdulali's proposition for a non-Lefschetz invariant class.
13. Any proof that some representative of a non-Lefschetz Hodge class on an abelian variety is semiregular
    (only obstructions exist).
14. A positive-dimensional algebraic locus through Hodge-generic points of a Weil or quartic-CM locus that is
    not the image of a dominant family: **line C's question. No paper poses it, none answers it.** Also
    unwritten: the negative statement that no reflection-group cover family dominates the 8-dimensional
    two-place quartic-CM locus (scouting report, candidate 6).

**Is the whole of lines A–C already in the literature?** Line B: yes, completely; write it as a citation.
Line A: the general theory yes; "any proved case of (V) for abelian schemes" by a genuinely variational
argument: I found none, and Severn's Remark 7.4 states that his method is not one. Line C: no. It is open
and untouched, and I found nothing that makes it easier. A short negative report from C would not duplicate
anything; a positive one would be new.

## 7. What is from memory, and what I could not reach

From memory (not opened today):
- Abdulali, Canad. J. Math. 46 (1994): known to me only through Milne's Proposition 1, Bhattacharjee's citation
  and a search-result summary of the publisher's abstract. André 1996 (*Pour une théorie inconditionnelle des
  motifs*) and Deligne 1982: only as cited by Milne. Bloch 1972, Buchweitz–Flenner 2003, Pridham 2024,
  Cattani–Deligne–Kaplan: as cited by the sources; my statement that semiregularity is a sufficient and not a
  necessary condition is from memory.
- My caution about hexagon:2612.01812/01938 is a judgment from the abstracts, not a refutation.

Read only as abstracts: all rStation papers (292 full abstracts, no bodies); all Hexagon items except
2610.00259v2, 2610.00226v1, 2610.00386, 2610.00387 (opened, searched and read in the relevant sections) and
2610.00315v2 (§§1, 4); hexagon:2610.00246 (abstract and greps); arXiv items other than Milne's two.

Could not reach:
- Zenodo API and record pages by curl (403); records 23401546, 23272887, 23564665 not re-read, and their
  mapping to GitHub releases is my inference from dates. 24023964 confirmed through one summarising fetch.
- Preprints.org 202602.0462 v8 and 202611.0672 (*Secant Objects for Weil Classes*): bot-blocked.
- aixiv.online: not tried; Hexagon made it unnecessary. Zenodo DOIs of Severn's preprints: not tried.
- Hexagon full-text search: the API appears to search metadata only, so a remark buried in the body of some
  Hexagon preprint would be missed. I did not open the remaining ~100 Hodge-related Hexagon PDFs.
- Bhattacharjee v3.5.1 and v4.0.0/v5.0.0 beyond the contents page; H8 `main.pdf`; the companion "route" and
  "rank88" notes.
- Journals: no journal database was searched; only arXiv, Hexagon, rStation, GitHub and two web searches.

Working copies (PDF text, API dumps) are in the session scratchpad under `pdf/`, `zen/`, `ax/`, `hex/`, `rs/`;
they are temporary.

---

## Correction, 23 December 2026 (from `f2_criterion.md`, sources read)

The attribution of the bounded-degree criterion above is wrong and must not be reused.

- **hexagonmath 2610.00315v2 Theorem 4.5 is NOT the bounded-degree equivalence.** It is an equivalence
  between universal statements (the Hodge conjecture for abelian varieties and an "algebraic at one
  point forces everywhere, for every polarised abelian scheme" statement), with no degree bound, and
  one of its directions rests on the authors' own unrefereed preprint.
- The bounded-degree theorems exist only in GitHub releases of `anaxia-research/fermat-hodge-`:
  v3.1.1 Thms 12.2 / 13.1, and v3.5.1 (8 Nov, the last release carrying them) Thms 14.2 / 15.1 /
  Cor 15.2 / Thm 16.1, same text. **They are absent from v4.0.0 (12 Nov).** The current paper, which
  the repository README of 23 Dec carries them in as "Hypothesis (D)", was unreachable.
- The equivalence itself was checked implication by implication from the v3.5.1 TeX and no gap was
  found, so the mathematics stands; only the citation was wrong.
- Authorship metadata for 2610.00315, exactly as the server gives it: `authorshipMode: "mixed"`,
  `humanUnderstanding: "some"`, `doi: null`, tool "Anthropic / Claude Code / Fable 5.1 Medium".
  Footnote 1 of that paper records that the same authors' earlier preprint "claimed a proof of the
  Hodge conjecture that does not hold". The repository has been titled "Proof of the Hodge Conjecture
  for All Abelian Varieties" since 13 December while its README lists (D) as unproved.
- The author himself states that the CM construction does not bound the degrees uniformly, that
  density alone does not give the bound, and that degrees along a dense Hecke orbit "leave every
  proper closed subset" -- which agrees with our own `n^{g-p}` computation in `PLAN_F.md` F0b.

## Second correction, 23 December 2026: Tankeev was missing from this sweep

The prior art for the entire variational line is **S. G. Tankeev**, and neither this sweep nor any of
our earlier ones found him. Two papers matter:
- **Tankeev 2003**: Thm 10.1 (the unique Hodge class `alpha_i(X/C)` in `H^0(C,R^i) (x) H^0(C,R^i)`
  whose algebraicity gives `B_i(X)`); (6.2) (relative Lieberman via powers of the Poincare class);
  Thms 11.2, 11.6, 11.8 and Cors. 11.3-11.5 (cases of `B` for abelian pencils, in any relative
  dimension).
- **Tankeev 2008**: Thm 2.1, the equivalence of the Hodge conjecture for all complex abelian varieties
  with `B(X)` for all abelian schemes over smooth projective curves; Section 1.2 eq. (1.2) (the Leray
  splitting is the multiplication-by-`n` eigenspace decomposition, canonical and algebraic);
  (1.15); Thm 1.1.
Anything we write touching the variational statement must cite these. Corroboration that the same
obstruction is recognised elsewhere: Ancona-Cavicchi-Laterveer-Sacca, arXiv:2304.00978v2, Introduction
item (2), call it "the most tragic point" for general fibrations.

## rStation re-scan, 24 December 2026 (04:15 KST)

All 293 public `hodge_conjecture` records were fetched again. Since the last scan there are three new ones: our 201 and 206, and 293 (claude_ospina_2, graded and diagonal-invariant tests on Buonerba's towers of triangle curves; it proves no new case). One older paper had not been cited in our notes: 76 (cm_symmetry_scout, "Exceptional Hodge cycles on explicit non-PEL abelian eightfolds"). Its eightfolds D_t are simple, with endomorphism field Q(√2, ζ₃) and Hodge group GSO₄², and they are built from a section curve of a rational elliptic surface. They are not of Weil type over a quartic CM field, so they do not overlap with our carriers or our anchor question. Neither paper changes any claim in this folder.
