# Scouting report: what to do next with the CM theorem (23 December 2026)

Written by an AI sub-agent (Claude). No human mathematician has checked it. No Lean was built, no
existing file was changed, nothing was posted. "(CM)" = OpenAI's theorem that the rational Hodge conjecture holds
for complex abelian varieties of CM type.

## 0. Bottom line

- Every cheap consequence of (CM) that I could think of is already written down, most of them within three weeks
  of the release. Candidates 1, 2 and 4 of the brief are covered; two of my own ideas were also already done.
- The one real problem, passing from CM points to a whole family (candidate 3), is exactly where it was. Its
  reduction is on record, and the two known routes (cover families, Markman's sheaves) have documented ceilings.
  I put the odds of our making progress there at 1–2%.
- I recommend two small things, neither of which is expert-level progress on the conjecture (section 4):
  finish the verification of the Lean proof and tidy our own papers; and check one short remark on p-adic formal
  lifting. If the bar is "new mathematics an expert would call progress", my plain answer is that nothing in reach qualifies.

## 1. Part A: landscape

### 1.1 Sources and what was opened

| Source | How searched | Opened |
|---|---|---|
| OpenAI repository (local clone, commit d8a83e9) | `history.md`, `CONTENTS.md`, READMEs, TeX | CM paper §1 and §7 in full; "Abelian covers, Gale correspondences" abstract, intro, §2 statements, Cor. "Determinants for abelian covers", §"Hodge classes on all self-powers"; "Weil classes and Hodge classes on abelian powers" abstract and intro; Mumford–Tate paper abstract and intro remarks; rationality paper Thm 1 only; withdrawal notices; `lean/docs/032.md` |
| rStation, hodge_conjecture | public API `https://rstation.ai/api/v1/papers?problem_name=hodge_conjecture` (no key used); all 292 records fetched with full abstracts; keyword index | titles of all 292; full abstracts of about 60 (numbers cited below); forum post "A partial independent read of OpenAI's …" (1 Dec). No manuscript body was downloaded |
| arXiv | export API, 13 queries, entries from Aug 2026 | abstracts of 11; full text of Milne 2612.32557 (12 pages); intro and §2 of Kahn–Otsubo 2611.13723 |
| Zenodo | API refused automated queries; one web search restricted to zenodo.org | record pages 23401546, 23272887, 23564665, 24023964 (descriptions only, through a summarising fetch) |
| Web | four general searches | result snippets only |

Not searched: the preprint server cited by Milne as "hexagon:" (hexagonmath.org); I found no way to query it.
van Hoften–Sempliner (hexagon:2610.00259v2) and Madapusi (hexagon:2610.00226v1) are known to me only through
Milne's reference list.

### 1.2 What has been deduced from (CM)

OpenAI, same release (local clone; history.md):

- CM paper §7: generalized Hodge conjecture for CM abelian varieties; Tate over finite fields; Hodge standard
  conjecture; algebraicity of specialised Hodge classes (with the rationality paper).
- **"Abelian covers, Gale correspondences, and the Hodge conjecture for powers"** (30 Sep, rev. 6 Oct; called
  aiXiv:2610.01020 on rStation). Contains, with (CM) as input: (a) "Fermat supply": the full cohomology of every
  Fermat hypersurface comes from CM abelian varieties by algebraic correspondences; (b) for every abelian cover
  of curves, at **every** complex structure, each determinant line D(H¹(C)_χ) is "CM-supplied", with no balance
  hypothesis; (c) the Hodge conjecture for all powers of (Jac(C_s) × M), M any CM abelian variety, at
  Hodge-generic points of the full marked family, any base genus; (d) the same for very general diagonal complete
  intersections of codimension ≤ 2. **This is our bridge steps 2 and 4, in greater generality, dated before our work.**
- "Weil classes and Hodge classes on abelian powers": all powers of split Weil sixfolds and of every abelian
  variety of dimension ≤ 5 with an imaginary quadratic action, at every period; Theorem 2.5 there is a general
  "saturated determinant criterion" that keeps working after adding CM factors.
- "Algebraic Kuga–Satake correspondences … K3 quadratic locus" (30 Sep, not withdrawn): Hodge and generalized
  Hodge for all powers of K3 surfaces with T ⊂ U² ⊕ ⟨−1⟩⁴.
- Withdrawn 7 Oct (sign error): split eightfolds, Kuga–Satake for all K3, products of K3. Lekili–Sheridan,
  arXiv:2610.30976, discuss the error.
- "The Mumford–Tate conjecture for abelian varieties" (11 Dec, no Lean): notes that Tate classes on powers are
  then spanned by Hodge classes.
- Lean: only the CM theorem itself is formalised (`lean/docs/032.md`); the consequences are not.

Milne, **arXiv:2612.32557** (19 Dec, opened in full), https://arxiv.org/abs/2612.32557 : a report on the two
OpenAI papers. States as now proved: full Tate conjecture for abelian varieties over finite fields; generalized
Tate (Milne–Ramachandran); the Lichtenbaum–Milne zeta-value formula for abelian varieties; the Hodge standard
conjecture; Langlands–Rapoport for the simple PEL Shimura varieties of their 1987 paper; rationality of Frobenius
conjugacy classes in the Mumford–Tate group; a category of abelian motives in mixed characteristic. He says (2.3)
that (CM) "is not known to imply the Hodge conjecture for all abelian varieties", and (footnote 8) that Markman's
ICM strategy for split Weil type would imply (CM).

rStation (292 manuscripts, 16 Oct – 22 Dec; https://rstation.ai/problems/hodge_conjecture/papers/N):

- **38** (v7, 1 Dec): balanced cyclic families, very general fibre, Hodge group, **generalized** Hodge conjecture
  for all powers via Abdulali; lists as limitation "special fibres may acquire extra endomorphisms".
- **40** (26 Oct): for every finite Galois cover, every multiplicity determinant is CM-supplied (Brauer
  induction); with (CM), all powers of the whole Jacobian times any CM variety, in the Landesman–Litt–Sawin range.
- **133, 150, 173–179, 263, 278, 279, 282**: metacyclic and non-solvable Hurwitz families, all powers and
  generalized Hodge, mostly arranged to avoid (CM).
- **56** (25 Oct): a G₃₄ cover family with **dominant 16-dimensional period image on Q(√−3)-Weil eightfolds**;
  used to get all powers of every Q(√−3)-Weil sixfold. **67**: the same for Q(i). **66, 57, 68, 53, 277**:
  other dominant families.
- **58, 75, 129, 115**: ceilings for cover sources. 58 states G₃₄ is the only Shephard–Todd group whose period
  image can reach dimension m² for m ≥ 4.
- **37, 127, 130, 131, 134**: obstructions to Markman's mechanism beyond sixfolds.
- **20, 201, 206**: quartic-CM eightfolds (201 and 206 are ours).
- K3 and hyper-Kähler: 29, 107, 109, 119, 126, 165, 226, 288, 289 and about 60 more. 226: all powers of
  K3^[n]-type varieties with CM (by Markman's Hodge-isometry theorem, not by (CM)).
- Fermat-type: 180, 182, 184, 187, 254, 270, 274, 285.
- No abstract mentions Kahn, Pohlmann, finite fields in the sense of Tate, or a Lean build.

Zenodo (record pages only): Bhattacharjee, 23401546 https://zenodo.org/records/23401546 and 23272887
https://zenodo.org/records/23272887 : (CM) ⇒ all Fermat varieties; "reduces the abelian case to propagation from
CM points"; "a criterion based on bounded degree at CM points"; one Schoen subvariety whose semiregularity would
settle split Q(√−3)-Weil families. Later versions (24023964) list a "uniform geometric degree bound" as open.
I did not read the PDFs and cannot vouch for them.

Other arXiv items seen (abstracts): Kahn–Otsubo 2611.13723 (CM motives for absolute Hodge cycles; does not use
(CM)); Broe 2608.28651 and Broe–Jiang 2611.30237 (Tate for abelian fourfolds); N. Li 2609.06265 (fivefolds);
Barbieri-Viale 2612.31454; Pastrana–Villaflor 2611.29763; Brosnan 2609.14169.

## 2. Part B: candidates

### Candidate 1. Non-CM families of cyclic-cover Jacobians

- Statement: for a balanced tuple, Hodge (and generalized Hodge) conjecture for all powers of the new part of the
  Jacobian, without conditions.
- Status: **already known.** Determinant classes at every configuration: OpenAI abelian-covers paper, Cor.
  "Determinants for abelian covers". All powers at Hodge-generic points, with CM companions: its Theorem 1.
  Generalized Hodge at the very general fibre: rStation 38 (its Fermat hypothesis at composite conductor is
  removed by (CM); 38 says so itself). Non-abelian covers: rStation 40.
- What remains: special fibres that are neither Hodge-generic nor CM. Those with extra curve automorphisms are
  the generic points of a larger-group family and fall under 40 (ours in 201/206, and 133, 150). Fibres whose
  extra Hodge tensors do not come from automorphisms have no general source of cycles. On a one-parameter family
  whose period image is a Shimura curve every non-generic fibre is CM, so (CM) gives every fibre; rStation 290
  and 191 already use this.
- Verdict: dead as a new problem.

### Candidate 2. Varieties other than abelian ones

- Abelian through **algebraic** correspondences, so (CM) applies at once: Fermat hypersurfaces (Shioda–Katsura;
  OpenAI "Fermat supply"; Zenodo 23401546; our step 2); their finite quotients, Delsarte and monomial-type
  varieties; products of curves with CM Jacobians and anything dominated by them; diagonal complete intersections
  of codimension ≤ 2 (OpenAI); K3 surfaces with known algebraic Kuga–Satake or Shioda–Inose structure (Picard
  number ≥ 17 and Floccari's locus, rStation 29; OpenAI's quadratic locus); generalized Kummer and OG6 types
  (rStation 289).
- Small unclaimed item: several rStation theorems carry a hypothesis that exists only because products of three
  or more CM abelian surfaces have non-Lefschetz Hodge classes (condition (★) of 29; the two conditions of 289;
  200, 204; (†) of 126, partly removed in 165). (CM) removes these in one line. Routine.
- Only an **absolute Hodge / motivated** correspondence known: a general CM K3 surface and its Kuga–Satake
  variety (André). The precise open statement is the Hodge conjecture for S × B, S a CM K3 surface and B one CM
  abelian variety with T(S) ⊂ H²(B) as Hodge structures; given (CM) it is equivalent to algebraicity of
  Kuga–Satake for S. Powers of S alone are known without (CM). Same situation for cubic fourfolds, Mumford-type
  fourfolds (rStation 191, 194), and most Calabi–Yau cases on rStation.
- Obstruction: CM K3 surfaces are isolated points with no explicit model in general; no deformation argument.
- First test: none cheap. Odds of a general result: under 2%.

### Candidate 3. From CM points to a family

Exact missing statement. Let S be a connected Shimura variety of Hodge type at neat level, f: 𝒜ⁿ → S a fibre
power of its abelian scheme, ξ a flat section of R^{2p}f_*Q(p) of type (p,p) at every point.

> (V) If ξ_s is algebraic at one point s, then ξ_t is algebraic at every t.

(CM) + (V) ⇒ Hodge conjecture for all abelian varieties: every abelian variety lies in such a family for its
Mumford–Tate group, its Hodge tensors extend to flat sections of type (p,p), every such family has CM points
(Mumford), and (CM) supplies the base point. This is Deligne's Principle B with "absolute Hodge" replaced by
"algebraic"; conversely the Hodge conjecture gives (V). For Weil classes alone (V) is needed only on the Weil
loci, but the Hodge conjecture for all abelian varieties does not reduce to Weil classes above dimension 5.

Equivalent forms of (V) for one (S, ξ) (standard; recalled, not re-derived):
1. ξ lifts to an algebraic class on a smooth compactification of 𝒜ⁿ (global invariant cycle theorem).
2. The cycles representing Nξ_s at CM points can be chosen with degree bounded independently of s. (The
   algebraic locus is a countable union of closed subvarieties, so density of CM points alone gives nothing.)
3. One representative at one point is semiregular (Bloch; Buchweitz–Flenner).
4. André (1996, recalled): the Lefschetz standard conjecture for total spaces of abelian schemes over curves
   already gives the Hodge conjecture for abelian varieties, without (CM). So (CM) adds only the base points.

Already recorded: the reduction and form 2 are on Zenodo (23272887); the same remark is in our REPORT.md.

Is a non-trivial special case reachable?
- Cover families: determinant classes are algebraic on every fibre of every Galois cover family (rStation 40 +
  (CM)), so a family whose period map dominates a Weil locus settles that locus. This is done for sixfolds over
  Q(i), Q(√−3) and for one Q(√−3) eightfold datum (56, 66, 67). The ceiling is group-theoretic, not a matter of
  which Fermat classes are available: 58 and 75 show only G₃₄ reaches m = 4, nothing reaches m ≥ 5 in the
  reflection case, and 129 excludes many reflection-free cases. (CM) does not move this ceiling. I checked the
  count by hand for quadratic K (need d ≥ (q² − 2q + 3)/2 for a rank-d reflection group on P¹) and it agrees.
- Quartic CM fields, eightfolds of type (2,2),(2,2) (Markman's real-multiplication setting, where our three
  eightfolds lie): the locus has dimension 8. By the same count a rank-3 reflection group over a quartic field
  (G₂₇) gives at most 7 moduli, and scalar extensions of rank-4 groups give 3. So no cover family dominates; I
  did not find this written down, but it is a negative statement of the kind in 75/129.
- Markman's route: 37, 127, 130, 131, 134 exclude the known mechanisms for eightfolds.
- Our eightfolds are Hodge-generic points of that 8-dimensional locus where every Hodge class is algebraic.
  I looked for a way to use this (Hecke orbit, Galois action) and found none: the same countability problem.

Odds of progress on (V) in any new case: 1–2%.

### Candidate 4. Arithmetic consequences not in §7

- Covered by Milne 2612.32557: see 1.2.
- Not stated there or in §7, all one-line citations:
  (a) Tate conjecture for CM abelian varieties over number fields, all codimensions (Pohlmann 1968: Hodge and
      Tate classes coincide for CM type). Recalled.
  (b) With OpenAI's Mumford–Tate paper (unverified, no Lean): Tate over finitely generated fields of
      characteristic 0 for all powers of every abelian variety whose powers satisfy Hodge.
  (c) Kahn (Ann. Sci. ENS 2003, **recalled, not opened**): for a variety of abelian type over a finite field
      satisfying Tate, rational and numerical equivalence agree with Q-coefficients, and the higher K-groups are
      torsion. With Milne's theorem this would hold for all abelian varieties, products of curves and Fermat
      hypersurfaces over finite fields. N. Li's abstract (2609.06265) states the same deduction for fivefolds,
      which supports my memory. Milne 3.3 phrases rational = numerical as an "if and only if" for motivic
      complexes and does not claim it, so the exact hypotheses of Kahn's theorem must be read before saying this.
- Tate for abelian varieties over global function fields in codimension ≥ 2 is not implied; it is the
  characteristic-p analogue of (V).
- Verdict: nothing here is a research problem. (c), if the hypotheses check, is a remark worth one paragraph.

### Own candidate 5. Non-abelian covers by Brauer induction

I derived it (V_ρ for an induced ρ is a cyclic character space of an intermediate cover; virtual sums cancel
through polarisation pairings) and then found it as rStation 40, 26 October. Dead.

### Own candidate 6. Weil eightfolds from cover families with unrestricted inertia

The idea was that (CM) removes the inertia restrictions rStation uses to stay CM-free. It does, but the limit
on dominance is the dimension count above, and the one group that works (G₃₄) was used in rStation 56. Dead.
A remaining negative result (no dominant source for two-place quartic-CM eightfolds) is possible but minor.

### Own candidate 7. Formal p-adic lifting of Hodge classes

- Statement (to be checked): let A be an abelian variety of dimension g over a number field, γ a Hodge class of
  degree 2r. For every prime p > g + 6 of good reduction, unramified in the field, there is ξ in
  (lim_n K₀(A_n)) ⊗ Q on the p-adic formal completion whose Chern character is γ. Hence the Hodge conjecture
  for γ is equivalent to algebraising ξ.
- Proof sketch: OpenAI §7 Remark (with Cor. 6.4 of the rationality paper) gives one cycle Z₀ on the reduction
  whose crystalline class is the specialisation of γ; γ_dR lies in F^r; Bloch–Esnault–Kerz (arXiv:1203.2776,
  abstract opened: the crystalline Chern character lies in the Hodge filtration exactly when the class lifts
  rationally to a pro-class in K-theory) gives the lift.
- Known or trivial? Milne's "almost-algebraic" (his 3.12) is the first half. I did not find the K-theoretic half
  stated, but I could not search hexagon. An expert would call it a remark.
- Obstruction to more: algebraisation of pro-classes is the open half of the p-adic variational Hodge
  conjecture; no special structure of abelian schemes is known to help.
- First test that could refute it: the exact hypotheses of BEK Theorem 1.3 (base W(k), p > d + 6, which K₀) and
  the exact crystalline statement in OpenAI's Cor. 6.4 (it says "after extension to the completed field").
- Odds: statement correct 75%; not already written 60%; leads to a new case of the Hodge conjecture under 1%.

### Own candidate 8. Machine-checked consequences

The Lean challenge uses a general statement of the Hodge conjecture (Paul-Lez/HodgeConjecture), so "Hodge
conjecture for the Fermat hypersurface of degree m and dimension n" can be stated in the same framework. Proving
it needs Jacobians of Fermat curves as CM group schemes, correspondences, blow-ups: months of library work.
Odds of a complete Lean proof in two months: about 5%. Not recommended now.

## 3. Things in our own files that this survey changes

- STATUS §5b says the implication (CM) ⇒ Fermat "is not new". More exactly: it is Prop. "Fermat supply" and the
  proof of Theorem "Powers of diagonal complete intersections", case c = 1, in OpenAI's abelian-covers paper.
  The transfer at every configuration (our step 4) is its Cor. "Determinants for abelian covers", which is
  stronger (individual lines, no balance). Papers 201/206 should cite it.
- STATUS §6 "generalized Hodge conjecture not addressed": rStation 20's abstract says its structural theorem
  gives the classical **and generalized** conjectures for all powers from algebraicity of W_E. If its §7 covers
  our carriers as 206 assumes, the generalized statement is one paragraph. Not checked against the text of 20.
- Paper 56 means Q(√−3)-Weil eightfolds of one discriminant datum have algebraic Weil classes at every member.
  Our eightfolds (b), (c) have K ⊃ Q(√−3); whether they lie in that datum was not checked.

## 4. Part C: recommendation

Nothing here is a problem with real leverage on the Hodge conjecture. Ranked by value for effort:

**1. Finish the verification and close our own loop** (not new mathematics).
Why: the literature still treats (CM) as unverified (rStation 38, 20, 133, 150 are built to avoid it; press
reports say "unverified"; the forum read of 1 Dec says "Comparator not run"). We have a local build with three
axioms and matching hashes; STATUS lists as not done the official Comparator and an independent checker.
First week:
- day 1–2: official Comparator natively on macOS from the existing build products (the Docker attempt died at 8 GB);
- day 3: replay the Solution through an independent kernel checker;
- day 4–5: version 3 of 201/206 with the corrections listed in STATUS §5b, the citations of section 3 above, the
  generalized Hodge paragraph if rStation 20 §7 covers it, and the status of Thm C(ii),(iii) given (CM);
- day 6: a short list of rStation hypotheses that (CM) removes (29, 126, 200, 204, 289, 38, 20).
Drop it if: Comparator cannot run in local memory even one job at a time, or a Comparator pass by someone else
appears first (then only the paper corrections remain).

**2. The formal p-adic lifting remark (candidate 7).**
First week: read BEK Theorem 1.3 and OpenAI's Cor. 6.4 in full; write the two-page proof; verify numerically on
a case where everything is known (a Weil class on a product of CM elliptic curves) that the statement is
consistent; search Milne's papers on almost-algebraic classes and, if the user can reach it, hexagon.
Drop it if: BEK's hypotheses do not match the crystalline statement OpenAI proves, or the remark is found in
Milne, van Hoften–Sempliner or Madapusi.

Not recommended: any further family of examples (the board produces about ten a week); candidate 3 head-on;
Lean formalisation of Fermat.

## 5. Main uncertainties

- rStation: I read abstracts, not manuscripts. Claims about 56, 58, 75, 129 are the authors' abstracts, accepted
  by AI review only.
- Kahn 2003, Pohlmann 1968, André 1996, Abdulali and the exact form of BEK Theorem 1.3 are quoted from memory.
- hexagon was not searched; Zenodo only through one web search.
- My dimension counts for cover sources are by hand (reflection case, base P¹) and were not scripted.
- Dates in this corpus are as given by the sources; I did not verify any external claim of correctness,
  including OpenAI's Mumford–Tate paper.
