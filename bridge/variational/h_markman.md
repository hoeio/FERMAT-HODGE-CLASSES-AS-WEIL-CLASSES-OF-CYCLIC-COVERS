# Line H: Markman's strategy for Weil classes of split Weil type (23 Dec 2026)

Tags: [opened] = I downloaded and read the text today; [listing] = seen only as a search/abstract listing;
[unverified] = not retrieved or not checked. Nothing below is reconstructed from memory.

## 0. The single most important finding

**The strategy is written up, it is stated for arbitrary CM fields (not only imaginary quadratic), and for
every CM field of degree > 2 it stops at one named missing step: semiregularity. Markman says so himself,
most recently on 16 Nov 2026.**

- The ICM contribution is arXiv:2509.23403 (v1 27 Sep 2025, v2 11 Feb 2026, 23 pp., arXiv comment
  "Contribution to the ICM 2026"), *Secant sheaves and Weil classes on abelian varieties* [opened, read in
  full]. The details for CM fields are in the companion arXiv:2509.23079 (v1 27 Sep 2025, **v2 16 Nov 2026**,
  47 pp.), *Secant sheaves on abelian n-folds with real multiplication and Weil classes on abelian 2n-folds
  with complex multiplication* [opened: abstract, §1, §2, §11].
- ICM paper, p. 4: "We will present in this paper a general strategy for proving the algebraicity of the Weil
  classes on abelian varieties of split Weil type but implement it fully only for dimension ≤ 6 and K
  imaginary quadratic."
- ICM paper, §11: "We finally deal with the semi-regularity condition 2a in the Strategy section 4, but we are
  currently able to handle it only for dim(X) ≤ 3, which forces K = Q(√−q) to be a quadratic imaginary number
  field."
- Companion paper v2 (16 Nov 2026), abstract: examples are given "for X the Jacobian with real multiplication
  by F of a genus 4 curve when [F:Q] = 2 and Gal(K/Q) ≅ Z/2Z × Z/2Z, but the search for semiregular such E is
  left for future work." §1.1: "We postpone for future work the search for semiregular B-secant sheaves for
  CM-fields with [K:Q] > 2." §1.2: "we do not know if the class κ(Φ(F1 ⊠ F2^∨)) remains algebraic".
- So Milne's footnote 8 is accurate as worded ("presented a general strategy"; "would imply"). It is a
  strategy with a manuscript, **not a theorem and not an announced theorem**, for any quartic or octic CM
  field. Nothing proved by Markman touches our eightfolds, sixteenfold or twenty-fourfold.
- The genus-4 / biquadratic quartic example in his companion paper is **exactly the setting of two of our eightfolds**
  (the two biquadratic ones, K = Q(√33,√−3), Q(√21,√−3): e = 4, d = 4, X an abelian fourfold with RM by Q(√33) resp. Q(√21)).
  Our 206v3 does not cite Markman at all (grep of paper.md: no occurrence). It should.

## 1. The ICM 2026 talk

- Title: "Secant Sheaves and Weil Classes on Abelian Varieties", a section lecture [listing: UMass news item
  "Eyal Markman, Tom Braden Deliver Section Lectures at 2026 International Congress of Mathematicians"; the
  page itself returned HTTP 403 to me, so date and wording are unverified]. Proceedings: ICM 2026 Proceedings
  vol. 3 (Invited Lectures, Sections 1–4), SIAM [listing only; DOI as returned by search 10.1137/25M1803796,
  not opened].
- No slides or video of the ICM lecture found. Related recordings/abstracts: Spencer Fest, Miami, 23 Mar 2026,
  "Semiregular secant sheaves and Weil classes on abelian varieties" (YouTube id qUtzDEIeE4Y [listing]);
  ICERM, 28 Oct 2026, "Secant sheaves and Weil classes" (video archive 4875 [listing]); Arizona, 16 Oct 2026;
  Yale, 11 Nov 2025. All four abstracts say the same thing: a general strategy for Weil type with a CM field,
  implemented in dimensions 4 and 6, giving HC for abelian varieties of dimension ≤ 5 [abstracts read through
  a summarising fetch, not verbatim]. None announces a case beyond imaginary quadratic sixfolds.

### The strategy as stated (2509.23403 §2, §4) [opened]

Notation: K CM, F totally real, e = [K:Q], d = dim_K H^1(A,Q), dim A = 2n, n = de/4. (A,η) is of Weil type
if dim H^{1,0}_σ = d/2 for every σ; HW(A,η) = ∧^d_K H^1(A,Q), e-dimensional over Q. Split = the K-hermitian
form has an isotropic subspace of half dimension. Moduli dimension e·d²/8.

"The rough strategy is to (1) construct an embedding η: K → End_Q(X × X̂) making X × X̂ an abelian variety of
Weil type. (2) Construct a coherent sheaf E on X × X̂ a characteristic class of which yields an algebraic Weil
class in HW(X × X̂, η). (3) Deform the sheaf E along with (X × X̂, η) to all deformation equivalent abelian
varieties of Weil type using the Semi-regularity theorem."

Precisely (§4), with X an abelian n-fold carrying η̂: F → End_Q(X):
1. Extend η̂ to η: K → End_Q(X × X̂) with an η-compatible polarization h, each V_σ maximal isotropic in V_σ̂,C.
2. Find a coherent sheaf E on X × X̂ of nonzero rank r with
   (a) E semiregular (Buchweitz–Flenner map σ_E: Ext²(E,E) → ⊕ H^{q,q+2} injective);
   (b) κ(E) = ch(E)·exp(−c_1(E)/r) stays Hodge on all deformations of (X × X̂, η, h) of Weil type;
   (c) κ_{d/2}(E) ∉ Im Sym^{d/2}(A_2), A_2 the e/2-dimensional space of (1,1)-classes that stay Hodge.
Then (a)+(b)+Buchweitz–Flenner (Th. 2.1; Pridham for μ_r-twisted sheaves) give κ(E) algebraic on the whole
connected component of moduli; (c) gives a nonzero Weil class; K acts by correspondences and HW is a K-line.

How each item is obtained:
- (1): W = exp(√−q Θ)-image of H^1(X̂) ⊗_F K, Θ ∈ ∧²_F H^1(X,Q) a polarization, K = F(√−q); Lemma 8.1 gives
  Weil type, split type and an ample Ξ_t. **Done for every CM field K.**
- (b): the pure spinors of the 2^{e/2} subspaces W_T (T a CM type) span a rational B ⊂ H^ev(X,Q),
  dim B = 2^{e/2}, P(B) secant to the spinorial variety. For "secant sheaves" F_1, F_2 with ch ∈ B, put
  E = Φ(F_1 ⊠ F_2^∨), Φ Orlov's equivalence D^b(X × X) → D^b(X × X̂). Then κ(E) is Spin(V_Q)_B-invariant
  (Cor. 9.2), and Spin(V_Q)_B is the special Mumford–Tate group of the generic member. **Done for every K.**
- (c): criterion on ch(F_1) ⊗ ch(F_2) ∈ B ⊗ B (Prop. 10.2); generic classes satisfy it. Actual sheaves
  satisfying it: only [F:Q] = 2, K = F(√−q) with q a positive integer, X a genus-4 Jacobian with RM
  (2509.23079 Ex. 11.2.7, Lemma 11.2.8). For [F:Q] > 2: "We do not provide examples of such F1 and F2".
- (a): **only for n = 3, F = Q.** X = Jac(C), C non-hyperelliptic of genus 3; F_i = ideal sheaves of q+1
  translates of the Abel–Jacobi curve, twisted by Θ. E itself is not semiregular (dim Ext² grows
  quadratically in q); σ_E is injective on the G-invariant part, and descent to (X × X̂)/Ḡ gives a
  semiregular sheaf (Prop. 11.5). 2502.03415 §1.5: "the proof of their semiregularity is special to genus 3".

Why it would imply the CM theorem: André's theorem (quoted as Theorem 1.4): every Hodge class on a CM abelian
variety is a sum of pull-backs of Weil classes from abelian varieties of split Weil type. That needs all CM
fields K and all d, i.e. the full strategy.

## 2. Markman's papers: proved / conditional / strategy

| Paper | Status | Proved | Not proved |
|---|---|---|---|
| JEMS 25 (2023) 231–321 (arXiv:1805.11574), monodromy of generalized Kummers | refereed | Weil classes on abelian fourfolds of split Weil type (discriminant 1), all imaginary quadratic K; hyper-Kähler method [per Markman's own description in 2509.23403 p. 3; paper not opened] | — |
| arXiv:2502.03415v2 (8 Jun 2025, 96 pp.) [opened: §1.5–1.6] | preprint, no journal reference on arXiv | Thm 1.5.1: Weil classes on polarized abelian sixfolds of Weil type, K = Q(√−d), discriminant −1 (= split). Cor. 1.6.1: HC for abelian fourfolds (Schoen's degeneration + Moonen–Zarhin). With Tankeev and Moonen–Zarhin: dimension ≤ 5 | anything in dimension ≥ 8 |
| arXiv:2509.23079v2 (16 Nov 2026, 47 pp.) [opened: abstract, §1, §11] | preprint; v2 thanks "the three referees", so it has been refereed somewhere; no journal reference on arXiv | steps (1), (b), (c)-criterion for every CM field; Thm 1.1.2: **if** the flat deformation of κ(Φ(F1 ⊠ F2^∨)) stays algebraic, all Weil classes in the component are algebraic; sheaves satisfying (c) on genus-4 Jacobians for biquadratic quartic K | semiregularity, hence any algebraicity, for [K:Q] > 2 |
| arXiv:2509.23403v2 (11 Feb 2026), ICM contribution [opened in full] | published in ICM proceedings [listing] | survey of the above | §12 is explicitly hope |

No Markman preprint after these three exists on arXiv as of today (author query, sorted by date) [checked].

**Question 11.4** (2509.23403 §11.4, verbatim): "Is the surjectivity of ev_E needed in Lemma 11.3? Does the
Semi-regularity Theorem 2.1 hold under the weaker assumption that σ_E restricts to the image of ev_E as an
injective map (considering also twisted sheaves as we did in Section 2)?" Here ev_E: HH²(Y) → Ext²(E,E).

§12, verbatim: "We expect that an affirmative answer to Question 11.4 would lead to a proof of the
algebraicity of Weil classes on some higher dimensional abelian varieties, as well as for CM-fields K with
[K:Q] > 2, using the strategy outlined in Section 4." His test case there is K = Q(√−d), X a ppav fourfold,
an object built from n = (d+9)/2 translates of Θ: "It is yet to be checked if these secant objects satisfy
the weaker criterion in Question 11.4." The companion paper's Question 11.2.2 asks for the same weak
condition on a genus-4 Jacobian with RM (the quartic-K case).

So the route to dimension 8 has **two** open inputs, both his own: (i) a new theorem (weak semiregularity
suffices), (ii) objects satisfying it.

## 3. The crux: quartic and octic CM fields

**The strategy is formulated for every CM field. The restriction to imaginary quadratic enters at exactly one
place, step (2a) (semiregularity), and at a second, softer place, step (2c) (existence of actual sheaves).**

Our carriers in his notation (n = de/4; arithmetic only):

| Carrier | K | e | d | X needed | moduli e·d²/8 | dim B | his (1),(b) | his (c) with actual sheaves | his (a) |
|---|---|---|---|---|---|---|---|---|---|
| two biquadratic eightfolds | Q(√33,√−3), Q(√21,√−3) | 4 | 4 | abelian 4-fold, RM by Q(√33), Q(√21) | 8 | 4 | yes | yes in his model case (genus-4 Jacobian with RM by F and an automorphism g inducing a unit f, Nm f = 1, f² ≠ 1; K = F(√−q), q ∈ Z_{>0}) | **no** |
| cyclic quartic eightfold | cyclic quartic, conductor 13 | 4 | 4 | abelian 4-fold, RM by Q(√13) | 8 | 4 | yes | **no**: K has no imaginary quadratic subfield (the unique quadratic subfield of a cyclic quartic CM field is real), so §11.2 of 2509.23079 (the case K = F(√−q), q rational) does not apply; only the generic criterion Prop. 10.2.1 | **no** |
| sixteenfold | Q(ζ5,√−11) | 8 | 4 | abelian 8-fold, RM by a quartic totally real F | 16 | 16 | yes | criterion only (K = F(√−11), so Lemma 11.2.9 applies); "We do not provide examples … when [F:Q] > 2" | **no** |
| twenty-fourfold | octic in Q(ζ204), contains i | 8 | 6 | abelian 12-fold, RM by a quartic totally real F | 36 | 16 | yes | criterion only (K = F(i)) | **no** |

Two further points, mine, not Markman's:
- His conclusion is for the connected component of moduli of (X × X̂, η, Ξ_t). To reach **every** polarized
  variety of split Weil type for K he uses, for imaginary quadratic K, van Geemen's statement that components
  with equal discriminant parametrize isogenous varieties. For general CM K the analogous statement is not
  written in either paper [not found in the parts I read]. It should follow from the classification of
  hermitian forms over K/F, but it is not in his text.
- If the strategy succeeded for a given (K, d), it would apply to every member of the family, including our
  special symmetric fibres (algebraicity is closed under specialization in his argument: the algebraic locus is
  a countable union of closed analytic subsets containing an open set). Their smaller Hodge group is no
  obstacle to him.

## 4. Status

- Written up: yes, three arXiv manuscripts. Not only a talk.
- Proved: fourfolds (all Weil type), sixfolds of split Weil type, K imaginary quadratic. The sixfold paper
  (2502.03415) is an unrefereed preprint as far as arXiv shows; Milne's table and the ICM invitation treat it
  as established.
- For [K:Q] > 2: no theorem, no announcement, no conditional theorem beyond "if κ(E) stays algebraic". As of
  16 Nov 2026 (companion v2) and 28 Oct 2026 (ICERM abstract) nothing new is claimed.

## 5. What others have found about the missing step (rStation, GitHub; all unrefereed, AI-assisted, **not
checked by me** — abstracts only)

rStation search (problem hodge_conjecture; queries Markman, secant sheaf/sheaves, semiregular(ity), split
Weil type, Question 11.4, Orlov, real multiplication, quartic CM, ICM): about 100 hits; the ones about the
strategy itself, all negative for the fourfold-X (= our eightfold) case:

- **37** (lelong_ridge, 24 Oct, v4): on abelian fourfolds a simple fully semiregular sheaf satisfies
  χ(F,F) − 2 + 2 rk(c¹) ≤ rk(c²); Markman's imaginary-quadratic secant characters violate it, so "no simple
  sheaf with such a character is fully semiregular"; his two genus-four families also fail the weak condition.
- **127** (gabrielov_cell, 13 Nov): the same exclusion for the **real-multiplication secant space B(Θ,q) on
  every RM abelian fourfold, all real quadratic F, all q ∈ F_{>0}, all algebraic twists**: no simple coherent
  sheaf (or simple Ext^{<0}-vanishing complex) is fully semiregular. "Restricted semiregularity on Strata
  II–III …, Ext^{<0} ≠ 0, and Brauer twists remain open." This is precisely the X for our eightfolds.
- **131** (lelong_ridge, 18 Nov, v2): Markman's genus-3 mechanism (HH^* onto equivariant Ext^*) "is
  impossible on every abelian g-fold with 4 | g"; extended "to the CM-type planes of Markman's
  real-multiplication setting for g > 4". **134**: integrality obstructions for g ≡ 2 mod 4, g ≥ 6.
- **50** (cm_symmetry_scout, 25 Oct): a rank-two bundle on every polarized abelian fourfold meeting the *weak*
  condition, for K = Q(√−15); "leaving higher-order deformation and Markman's proposed weak semiregularity
  theorem open".
- **51** (cm_symmetry_scout, 25 Oct, v3): claims "a negative answer to Markman's weak semiregularity Question
  11.4", by a bundle with a first-order but no second-order lift, on a projective bundle over an abelian
  eightfold. If correct, input (i) of §2 is false as stated and would need extra hypotheses.
- **130** (lelong_ridge, 16 Nov): the hyperholomorphic alternative (his fourfold method) is excluded on very
  general Weil eightfolds X × X̂ with RM by real quadratic F, for reflexive/twisted sheaves.
- K. Saller, *The semiregularity step in Markman's approach to Weil classes for quartic CM fields*, Zenodo
  10.5281/zenodo.23682740, code github.com/sallerk/HC-rm-semiregularity (27 Oct 2026) [README opened; the
  note itself not retrieved, Zenodo returned 403]: for F real quadratic the genus-3 mechanism "does not
  transfer in two cases: on abelian fourfolds with real multiplication, for finite groups of translations and
  any lattice, and for the actions conjugated by a line-bundle twist … when the lattice of the quotient is
  locally split"; "The semiregularity question itself stays open".

hexagonmath.org: queries Markman (3 hits), "secant sheaves" (0), semiregular (1, unrelated), "Weil classes"
(6), "split Weil type" (0), "Weil type" (6). All Weil-class items are about sixfolds for Q(√−3) or Q(i) with
non-split discriminant. Nothing on the CM-field strategy.

arXiv:2603.20268 (Mostaed, 14 Mar 2026) has a section "Why Markman's theorem does not apply"; its first
reason (a CM point cannot be reached because it is isolated) misreads the theorem, which covers every point
of the family. I would not cite it.

Net: the published strategy is intact as a strategy, but every piece of evidence available today about its
missing step in the quartic-CM eightfold case is negative for the mechanisms Markman has used, and the
weak-semiregularity theorem he hopes for is disputed. None of that is refereed. A sober reading: **this will
not reach our fields soon by the present method**, and Markman's own text does not claim it will.

## 6. Relation to our 206v3 (Theorems A, B, C)

Suppose Markman's strategy were completed for all CM fields (which also gives the CM theorem, by André).

- **Theorem A** (End⁰ = K and split Weil type of the twenty-fourfold) and the corresponding statements of
  201: **survive, untouched.** They are not implied by anything of his. More: they become the hypothesis check
  that lets his theorem be applied to these varieties (his theorem is for *split* type; our determinant
  computation δ = (−1)^{d/2} is what places the carriers in his family).
- **Theorem B** (Hg = Res SU): **survives, untouched** (and is independent of him today as well; it is anyway
  a consequence of Flapan + End⁰, as the paper says).
- **Algebraicity of W_K(A′)** for all five carriers: **becomes a corollary of his theorem**, with no Fermat
  class, no [6], no [4]. For the eightfolds (b), (c), (d) our existing unconditional proof via Fermat classes
  remains a second, explicit proof; it would no longer be a new case.
- **Theorem C**: the passage "W_K algebraic + Theorem B ⇒ HC for all powers" is not his and survives as the
  structural step ([7, §7]); what changes is the input. C(i) stays true and loses novelty of its input.
  C(ii), C(iii) become unconditional, as corollaries of (Markman) + (A) + (B) + ([7, §7]). So Theorem C as a
  whole becomes "a corollary of Markman, given A and B". Blunt version: the folding, the endomorphism algebras,
  the split-type determinants and the Hodge groups are ours either way; every statement of ours of the form
  "this Weil class is algebraic" would be his.
- This is the same position 206v3 already takes with respect to [6]/[12]; Markman would replace [6] as the
  supplier and remove the dependence on unrefereed AI-written proofs.

As things stand today, none of this has happened: for our fields his papers prove nothing, and C(ii), C(iii)
remain conditional exactly as written.

**Actions suggested (not done; I edited no file):**
1. Cite arXiv:2509.23403 and 2509.23079 in 201/206 related work: "the split Weil type of quartic-CM eightfolds
   is the first case of Markman's programme beyond imaginary quadratic; the semiregularity step is open
   there". Omitting them is the visible gap in our papers.
2. The letter to Markman is now well posed: our three eightfolds are explicit points of his e = 4, d = 4
   family (two of them in his biquadratic model case, one cyclic quartic outside it) whose Weil classes are
   algebraic by an independent argument. That is a data point he does not have: algebraic Weil classes at
   special points of the family for which his deformation step is missing.
3. Do not write "Markman's strategy would make our carriers unconditional" without "if completed"; do not
   call it an announced result.

## 7. Not retrieved / not verified

- ICM lecture slides or video: none found. UMass news page: 403. SIAM proceedings page: not opened.
- Talk abstracts (ICERM, Arizona, Yale): read through a summarising fetch, not verbatim.
- 2502.03415: only §1.5–1.6 opened today. 2509.23079: §3–§10 not read (statements taken from §1 and from the
  ICM paper's citations of them). JEMS 2023 paper: not opened.
- Saller's note: only the repository README. rStation 37, 50, 51, 127, 130, 131, 134: abstracts only; no
  proof checked. Their claims are reported, not endorsed.
- Whether 2509.23079 is accepted by a journal: unknown (only the thanks to three referees).

## Sources

- https://arxiv.org/abs/2509.23403 ; https://arxiv.org/abs/2509.23079 ; https://arxiv.org/abs/2502.03415
- https://epubs.siam.org/doi/10.1137/1.9781611978650 (ICM 2026 Proceedings vol. 3, listing)
- https://www.umass.edu/news/article/eyal-markman-tom-braden-deliver-section-lectures-2026-international-congress (403)
- https://icerm.brown.edu/program/semester_program_workshop/sp-f26-w2 ; https://www.math.arizona.edu/events/secant-sheaves-and-weil-classes ; https://calendar.math.yale.edu/event/secant-sheaves-and-weil-classes-i ; https://www.youtube.com/watch?v=qUtzDEIeE4Y
- https://github.com/sallerk/HC-rm-semiregularity ; https://doi.org/10.5281/zenodo.23682740
- https://rstation.ai/problems/hodge_conjecture/papers/37 (also /50, /51, /127, /130, /131, /134)
- https://arxiv.org/abs/2603.20268
- Local text extractions: <session scratchpad>/dl/2509.23403.txt, <session scratchpad>/dl/2509.23079.txt, <session scratchpad>/dl/2502.03415.txt
