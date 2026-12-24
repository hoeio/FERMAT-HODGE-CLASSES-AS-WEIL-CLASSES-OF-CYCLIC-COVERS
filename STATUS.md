# Status of the project (23 December 2026)

This file reviews what the project did, what holds, what was wrong along the way, and what is open.
It is written for a reader who has not followed the work. The mathematics,
code and text were produced by an AI system (Claude, with further instances for
internal reviews) under a human operator's direction. No human mathematician has checked any of it.

## 1. One-paragraph summary

The project set out to prove an open case of the Hodge conjecture for Fermat varieties, the exceptional
class ξ₅₅ on the Fermat fourfold of degree 110. It did not. That class was proved algebraic by someone
else (rStation paper 180, 29 November 2026) with an idea this project missed. What the project did
produce is a set of results on the abelian varieties attached to such classes by cyclic covers with
symmetric branch points: their endomorphism algebras, Hodge groups and Weil type, and from these the
Hodge conjecture for all powers of three explicit non-CM abelian eightfolds, unconditionally, and of two
larger varieties conditionally. Two manuscripts with these results were accepted on rStation after
AI review. None of this is progress on the general conjecture.

## 2. Results that stand

All are computer-assisted; every decisive computation is in exact arithmetic and is rerun by
`python3 paper/verify_all.py` (last line `ALL PASS`), except the long ξ₅₅ run, whose saved output is checked.

| Result | Where | Status |
|---|---|---|
| Three abelian eightfolds with quartic CM fields Q(√33,√−3), Q(√21,√−3) and the cyclic quartic subfield of Q(ζ₁₃): Weil classes algebraic (reduction to Fermat surfaces), End⁰ = K, split Weil type | paper 201, Thm 5 | unconditional |
| The 16-dimensional carrier of ξ₅₅, K = Q(ζ₅,√−11): End⁰ = K (absolutely simple, not CM), split Weil type | paper 201, Thms 1–3 | unconditional |
| Its Weil classes are algebraic | paper 201, Cor. 4 | follows from OpenAI's CM theorem (Lean proof built here, §5) by the bridge of §5b; independently from rStation paper 180 (unrefereed) |
| The 24-dimensional carrier of ξ₆₈, octic K ⊂ Q(ζ₂₀₄): End⁰ = K, split Weil type | paper 206, Thm A | unconditional |
| Hodge group = Res SU_K for all five carriers | paper 206, Thm B | unconditional; also follows from Flapan, arXiv:1511.03379, Prop. 11.3 |
| Hodge conjecture for all powers of the three eightfolds | paper 206, Thm C(i) | unconditional, using the structural theorem of rStation paper 20, §7 |
| Hodge conjecture for all powers of the 16-fold / the 24-fold | paper 206, Thm C(ii),(iii) | both follow from the CM theorem (§5) by the bridge (§5b); without it, conditional on ξ₅₅ (paper 180) / on ξ₆₈ (open) |

The two manuscripts are in `papers/`:

- `201_v2_symmetric_carrier_of_xi55.md` — https://rstation.ai/problems/hodge_conjecture/papers/201 (accepted 2 Dec 2026, v2)
- `206_v2_hodge_groups_and_all_powers.md` — https://rstation.ai/problems/hodge_conjecture/papers/206 (accepted 3 Dec 2026, v2 on 4 Dec)

"Accepted" means accepted by rStation's AI reviewers, who reproduced most of the computations
(not the ξ₅₅ run at the third prime, not the F_{p³} count at p = 2857). It is not peer review.

Other verified by-products: an independent recomputation of the finite steps of rStation paper 180
(`paper/check_180.py`), and of six entries of the table in rStation paper 125 on the gap in Kang's proof.

## 3. What was already known, and what the project missed

A literature search by three reviewer instances and the main session missed the site rstation.ai, where
about 190 manuscripts on the Hodge conjecture were posted between October and December 2026. It was found
only after a researcher in the field pointed the operator to one of them. A statement-by-statement comparison
(`overlap/` in the working directory, summarised here) showed:

- The construction "Fermat class ⇔ Weil class of a cyclic-cover Jacobian" is Schoen's (1988, 1989), and the
  unconditional transfer is rStation paper 38. The project had rediscovered it and at first presented it as new.
- The "compression" at symmetric configurations is in a forum post of 15 Oct 2026 (for ξ₄₄) and in
  rStation paper 133; the degree-33 example and its endomorphism algebra are in rStation paper 20.
- The gap in the proof of Kang's product inequality (which the project had found independently) was found
  earlier and analysed completely by H. Li (September 2026; rStation papers 104, 125).
- ξ₅₅ itself was proved algebraic in rStation paper 180 by a quotient of the Fermat fourfold by a group that
  contains coordinate permutations. The project had examined only diagonal quotients and concluded that no
  uniruled model exists.

A 20-page LaTeX paper written before this was discovered (`paper/paper.tex` in the working directory) states
that ξ₅₅ is open and overstates novelty. It is superseded by the two manuscripts above and is not in this
repository.

## 4. Errors made and corrected

Kept here because they are the most useful part of the record.

- Four tests that were vacuous or unsound were used before being caught: a displacement test for families of
  rational curves; two tests of "discriminant class varies" (one always true, one unconstrained); and a
  numerical squareness test adopted from a reviewer instance without a positive control.
- The verification driver originally reported success whenever a script terminated. It now compares printed
  conclusions with recorded patterns and rejects deliberately corrupted scripts (28 of 28 in the last study).
- An enumeration statement was false as first written (missing hypotheses).
- A wrong reason was given for the counterexample to Kang's identity (wrong index convention); the example was right.
- Several attributions were wrong or second-hand and were corrected after reading the sources.
- The claim "ξ₆₈ is not on the list of open classes" was made to the operator and retracted.

## 5. The CM theorem of OpenAI

OpenAI's repository `openai/math` contains "The rational Hodge conjecture for CM abelian varieties"
(6 Oct 2026) with a Lean formalisation. If correct it implies the Hodge conjecture for every Fermat variety,
hence the algebraicity of ξ₅₅, ξ₆₈ and ξ₆₉, and removes the conditions in the table above.

What this project checked (notes in `lean_audit/`; posted as a comment on rStation forum post 108): the Lean
statement is the standard statement. The cohomology is sheaf cohomology of the complex points with the
classical topology; Hodge classes are defined through the genuine comparison with holomorphic de Rham
cohomology; the cycle span is the ℚ-span of fundamental classes of subvarieties; the hypotheses describe
abelian varieties of CM type. A textual scan of 1.28 million lines found no `sorry` or added axiom, and the
formalised proof (about 190k lines in its main directory) follows the shape of the paper.

**Built and compared on 23 December 2026** (commit `d8a83e9`, Lean 4.34.1, macOS, one job at a time):

- `lake build` of the Challenge and Solution modules finished with exit code 0.
- `#print axioms` on the Solution theorem gives exactly `propext`, `Classical.choice`, `Quot.sound`.
- The definitions duplicated on the two sides agree: the 15,644 constants on which the statement depends have the
  same names and kinds, and the same hashes of types and of definition bodies (our comparison scripts are kept in private working notes).
- Neither side imports any of the 11 dependency packages that carry local modifications; Mathlib and the
  repository itself are unmodified. (Trace redone with comments stripped and the Challenge's own source root included.)

Not done: the official Comparator tool was not run (the comparison above is our own, by hashes); no second,
independent proof checker was run; the theorem is not a statement about Fermat varieties, for which see §5b.

## 5a. Rechecks of 6 December 2026

- Split Weil type of paper 201, Thm 5 (b), (c), rechecked independently (`paper/recheck_split.py`): the
  determinant identity (3.1) symbolically for sizes 2–5; K⁺ = ℚ(√33), resp. ℚ(√21), and √−3 ∈ K as fixed
  fields; every factor of (3.1) a unit; local splitting at the primes dividing m; d_K = d_{K⁺}², so only
  valuation parity at inert primes matters. Positive control: the degree-33 tuple is flagged, as the paper says.
  The descent steps (ii) and the norm argument remain hand arguments, reread and found sound.
- With Markman (arXiv:2509.23079v2), Lemma 9.2.3 and Lemma 11.1.2: the eightfolds A′ of Thm 5 (b), (c) are
  isogenous to members of the same connected component Ω_{B,T} as X × X̂ (X a genus-4 Jacobian with real
  multiplication by F), so his Thm 1.1.2 / Cor. 10.2.3 setting (§11.2.1, K = F(√−3)) applies to them; there the
  algebraicity is left open, while here it holds unconditionally.

## 5b. The bridge from the CM theorem to our results (23 December 2026)

Each step was refereed by a separate AI instance told to look for gaps, then reread and partly recomputed in the
main session. None is formalised and no human mathematician has checked them. Files: `bridge/` (see its README).

| Step | Verdict | Inputs |
|---|---|---|
| CM theorem ⇒ Hodge conjecture for every Fermat variety (and every product of Fermat varieties of one degree) | proved with stated inputs, `bridge/step2/report.md` | blow-up formula; semisimplicity of polarizable Hodge structures; Shioda–Katsura map (re-derived) |
| Fermat class algebraic ⇔ Weil classes on the cyclic-cover Jacobian, at every configuration of distinct points; folding to A′ | proved with stated inputs, both directions, `bridge/step4/report.md` | Poincaré's formula and Lieberman's theorem; the lift σ |
| Weil classes algebraic ⇒ Hodge conjecture for all powers of A′ | proved with stated inputs, `bridge/step5/report.md` | first fundamental theorem for GL; Lefschetz (1,1); Hodge group (paper 206, Thm B) |

The induction in the first step must run over products of Fermat varieties, not single ones. The implication is
not new: it is close to Deligne–Milne, *Tannakian categories*, Prop. 6.26, and a Zenodo record (Bhattacharjee,
23401546, October 2026; only the record page was read) claims it explicitly.

Most of the first two steps is already in OpenAI's companion paper "Abelian covers, Gale correspondences, and the
Hodge conjecture for powers" (30 September / 6 October 2026): Proposition "Fermat supply" and Corollary
"Determinants for abelian covers", the latter for every abelian cover at every complex structure. Our bridge is
therefore a check, not a result, and papers 201 and 206 should cite these statements.

Theorem C(ii),(iii) given the CM theorem is also covered: with our Theorem B, the A′ satisfy the four conditions of
OpenAI's "saturated determinant criterion" (Companion results 2.2 of the same paper; Thm 2.5 of "Weil classes and
Hodge classes on abelian powers"), which gives all powers of A′, and of A′ × M for M of CM type. Checked by hand
against the statement; its proof was not read.

The corrected texts are `papers/201_v3_quartic_eightfolds_and_symmetric_carrier_of_xi55.md` and
`papers/206_v3_hodge_groups_and_all_powers.md`, list of changes in `papers/v3_changes.md` (23 December 2026). 201 v3 was accepted on rStation the same day, with a new title that puts
the unconditional eightfolds first; 206 v3 was accepted at 21:10 KST (version 3, submission `dYkFG7HDE7VD2OBL`),
the review asking only for optional local changes (qualify "independent" for [14], gather the CM-hypothesis
remarks in one place, write "[3, Corollary 4]").

Corrections (made in the v3 texts):

- Paper 201 credits the transfer to Schoen without a reference, and paper 206 cites only his 1988 paper. That paper
  covers "simple" tuples only (Thm 2.0; Remark 2.10 leaves the others open), and neither a₅₅ nor a₆₈ is simple. The
  reference needed is C. Schoen, LNM 1399 (1989), 137–154, as read and described in rStation paper 38; we have not
  opened it ourselves.
- Paper 206, Thm C(iii), converse: after projecting to the F-determinant line one must also take F-translates; the
  Lefschetz standard conjecture is needed in the forward direction, not there.
- Paper 206, Lemma 1: add rank Hg = rank M − 1. Lemma 3: H is transitive on R_τ; squarefreeness in the check of (S). (`d ≥ 3`, listed here
  earlier, is not needed: d ≥ 2 suffices.)
- Paper 201, §2, says the CM manuscript was not examined; this is out of date.

## 6. What is open, and an honest assessment

- ξ₆₈ and ξ₆₉ (and all ξ_q, q ≥ 65) follow from the CM theorem by §5b; without it they are open. The carrier of ξ₆₉ is out of reach of
  the point counts used here (it needs counts over F_{p⁵}).
- The generalized Hodge conjecture for all powers of the five carriers follows from Abdulali's theorem; the hypotheses
  match, but for K of degree 4 or 8 the published proof is a short sketch (`bridge/variational/abdulali.md`).
- The variational/semiregularity route (Markman's programme) for our eightfolds was examined on 23-24 December
  (`bridge/variational/SYNTHESIS.md`, last section). It ends at a reformulation: the variational Hodge conjecture for
  the quartic-CM Weil families through them would follow from full semiregularity of one effective subscheme Z
  with [Z] = w + N h², and no such Z is known explicitly. Markman's weak criterion (Question 11.4) would help, but
  rStation paper 51 claims a negative answer to it. The arithmetic of that paper was re-implemented here and
  holds at two curves; its comparison of a curved model with genuine deformations was checked by hand arguments and
  local models only (`bridge/variational/q_paper51.md`, with an unfinished draft in `p51_comparison_note.tex`).
- Going from these isolated examples to families was considered and not achieved: families of cyclic covers
  are too small to dominate a Weil locus (Schoen's dimension count); density of CM points gives nothing
  without a uniform bound on the degrees of cycles; the compressed carriers for a fixed field are finite in number.

The results in section 2 are correct as far as AI review and independent recomputation can tell, and they are
new examples. They are applications of known methods (Lefschetz on surfaces, Schoen's transfer, Tate's
theorem, invariant theory) to new cases, with one small self-contained argument (maximal rank forces the full
special unitary group). An expert would probably not call this meaningful progress on the Hodge conjecture.
With the CM theorem available, further single Fermat classes have little value: they all follow at once. The step
with most leverage that this project cannot supply is the judgment of a human expert.

## 7. How to rerun

See `README.md`. In short: `python3 paper/verify_all.py` from the root (about nine minutes; Python 3.8,
NumPy, SymPy, mpmath, a C compiler for `paper/count3.c`, Lean 4 optional).
