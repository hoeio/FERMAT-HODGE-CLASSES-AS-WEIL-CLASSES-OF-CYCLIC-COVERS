# Changes in the v3 drafts (23 December 2026)

Drafts: `paper/rstation_note_v3.md` (paper 201) and `paper/rstation_note2_v3.md` (paper 206). The current
texts `rstation_note.md`, `rstation_note2.md` are untouched; `diff` them against the drafts. Nothing was
posted, mailed or committed. Titles, structure, theorem statements and existing caveats are unchanged except
where listed. No name, address, affiliation or model identifier was added; the two limitation bullets that
already say the notes were written by an AI system are exactly as they were.

## A. Paper 201 (`rstation_note_v3.md`)

| # | Where | Change | Why |
|---|---|---|---|
| A1 | §1, first paragraph | "(Schoen; [1, Thm 1.1]; [2, Lemma 3.4])" replaced: the reduction is Schoen's [21] (1989), not read by us; statement with proof is [1, Thm 1.1]; [2, Lemma 3.4, Cor. 3.5] give the determinant lines from CM abelian varieties at every configuration. | STATUS §5b. Also corrects a misattribution: [2, Lemma 3.4] does not say "Fermat class algebraic ⇒ Weil class algebraic"; it says the determinant line is CM-supplied. |
| A2 | after Corollary 4 | New remark "Status of the hypothesis": the conclusion also follows from (CM) [23] through [2, Prop. 3.3] or [2, Cor. 3.5]; that deduction is in [2], not ours. The statement of Corollary 4 is unchanged. | Task items 5, 6; STATUS §2. |
| A3 | §2, "What is not new" | First sentence rewritten: exact list of what is attributed to Schoen 1989 (Remark 2.5 and (2.6); Thm 4.1, Prop. 4.2, Lemma 4.4; Thm 3.4; Remark 3.5), stated as taken from rStation 38 §1; bibliographic data confirmed, content not; why Schoen 1988 does not suffice. | Task item 1. |
| A4 | §2, new paragraph "What is already in OpenAI's companion paper" | States that [2] predates the note, what Prop. 3.3 and Cor. 3.5 contain, that Cor. 3.5 is stronger than our transfer, what [2] does not contain (folding, End⁰, split type), and that [2, Thm 1.1] is for Hodge-generic points. "We claim no priority over it for any step." | Task item 5. Statements and numbering read from the LaTeX source and checked in the compiled PDF. |
| A5 | §2, new paragraph "Non-abelian covers" | rStation 40, Thm G (every multiplicity determinant of every finite Galois cover is CM-supplied); our curve with ⟨g, σ⟩ is such a cover; hedged: abstract and statement read, proof not, match with W_K(A′) not checked. | Scouting report §2, candidate 1 and 5. |
| A6 | §2, "General claims we do not use" | "We have not examined it" replaced by exactly: local build, commit `d8a83e9`, Lean 4.34.1, exit code 0 on 23 Dec 2026; axioms `propext`, `Classical.choice`, `Quot.sound`; 15,644 constants, 0 differences, own hash comparison; Comparator not run; no independent kernel. | Task item 4; STATUS §5. Nothing else from STATUS §5 (e.g. the reading of the Lean statement) was added, as instructed. |
| A7 | §4, proof of Corollary 4 | "Schoen's transfer" → "the transfer of [21], in the form proved in [1]". | Item 1. |
| A8 | §6, first bullet | One sentence: the alternative route through [23], [2] rests on a formal proof verified only to the extent of §2 and on unformalised deductions. | Keeps the caveat honest. |
| A9 | §6, second bullet | Parenthesis: the carrier of ξ₆₈ has since been treated in paper 206; ξ₆₈, ξ₆₉ are algebraic if [23] holds, by [2, Prop. 3.3]; otherwise open. | Out of date otherwise; STATUS §6. |
| A10 | References | [2] expanded (dates, URL, statement numbers). New: [21] Schoen 1989 (marked "not read by us"), [22] Schoen 1988, [23] OpenAI CM paper, [24] rStation 40, [25] rStation 206. | — |

## B. Paper 206 (`rstation_note2_v3.md`)

| # | Where | Change | Why |
|---|---|---|---|
| B1 | §1, first paragraph | Pointer to Schoen [11] and §2. | Item 1. |
| B2 | Theorem C | (iii): "that implication is [12, Prop. 3.3] with [6, Thm 1.1] and is not ours". New paragraph "Status of (ii) and (iii) given [6]": with (CM) both hold with no further condition; without it, (ii) conditional on [4], (iii) on ξ₆₈, open. | Item 6; wording taken from the table in STATUS §2. The "if and only if" of (iii) is unchanged (both directions hold, step 4 report §3). |
| B3 | §2, three new items | "The transfer" (Schoen 1989 as in A3; [9] = Schoen 1988 covers simple tuples only); "OpenAI's companion paper" (as A4, plus a hedged pointer to its Companion results 2.2); "Non-abelian covers" (as A5). | Items 1, 5. |
| B4 | Lemma 1 | Statement: "that is, if rank Hg(A) = rank M − 1 = (d−1)r = rank S". Proof: M = G_m·Hg(A), Hg(A) ∩ homotheties finite, so Hg(A) has maximal rank in S. | Item 3; step 5 report §3. Checked: correct, and needed for "a connected reductive subgroup of maximal rank". |
| B5 | Lemma 3, proof | (a) product of the roots: justified by Lemmas 1, 2 in general. (b) (G) passes to every conjugate P^τ since K is Galois; H is transitive on R_τ, so a non-constant v restricted to R_τ is not H-invariant. (c) kernel of H on D_τ = kernel on R_τ, with reason. | Item 3. See C1, C2 below for two deviations from the instruction. |
| B6 | Theorem B, check of (S) | "P and P^γ are both squarefree" added, with reason; the scripts already test it. | Item 3. Verified in `hodge_group.py` l. 63 and `hodge_group6.py` l. 43: non-squarefree reductions are set to `None` and never compared. |
| B7 | Theorem C, proof of (iii) | Rewritten in two directions. Forward: transfer + folding; Lefschetz standard conjecture (Lieberman) is used here, or avoided by rStation 38 §5. Converse: pull back by q = Nε, project to the F-determinant part, **take F-translates**, pull back to C⁶, apply the correspondence of rStation 38 Thm 3.1; no Lefschetz. A sentence records what the earlier version got wrong. (ii): "alternatively, given [6], by [12]". | Item 2. Checked against **step 4** report §3 (the task says step 5, but the converse is refereed in `bridge/step4/report.md`; step 5 does not discuss it). The projector gives only the σ-invariant K-line; the characters f ↦ τ_t(f)⁶ are distinct, so translates span. |
| B8 | §6, first bullet | Status given [6]; the same verification statement as A6. | Items 4, 6. |
| B9 | §6, second bullet | ξ₆₉ is algebraic if [6] holds; says nothing on its carrier. | Item 5. |
| B10 | References | New [11] Schoen 1989 (marked "not read by us"), [12] OpenAI abelian covers, [13] rStation 40. | — |

## C. Corrections I did not apply as instructed, or applied differently

- **C1. "d ≥ 3" in Lemma 3 was not added as a hypothesis.** The step 5 report says the equality of the kernels
  of H on D_τ and on R_τ needs d ≥ 3. It holds for d = 2 as well: the transposition acts by −1 on the line D.
  More generally g(e_i − e_j) = e_{g i} − e_{g j} equals e_i − e_j only if g fixes i and j. The script confirms
  this for d = 2,…,6 and runs the whole lemma at d = 2 (rank 3 = (d−1)r+1). The draft gives the reason in the
  proof and says "this uses d ≥ 2; in our applications d ≥ 4". Adding "d ≥ 3" would be harmless but unnecessary.
  **For the human to decide.**
- **C2. Transitivity is not a new hypothesis.** It follows from (G) (2-transitive ⇒ transitive), applied to every
  P^τ. The draft adds it as a step of the proof, where it was missing, not to the statement.
- **C3. Squarefreeness is added to the verification of (S) in Theorem B, not to (S) in Lemma 3.** (S) in the
  lemma is the abstract condition "different splitting fields"; squarefreeness belongs to the certificate.
- **C4. Remark 2.10 of Schoen 1988** does not simply "leave the rest open": it says the author does not know how
  to construct the cycles for non-simple tuples, and then treats some cases with h = 4 (base of genus one; or
  genus zero with a pair of exponents of sum m). I read the passage (numdam PDF) and worded A3/B3 accordingly.
  a₅₅ has h = 4 but no pair of sum 110 (script), so it is not among those cases; a₆₈ has h = 6.

## D. Changes considered and not made

- Title of 201 ("algebraic Weil classes for an octic CM field…") left as is. See E1.
- "What we add (1)–(4)" in 201 §2 left as is, although (2) "with [6] the algebraicity of its Weil classes" is,
  given (CM), a consequence of OpenAI's two papers. The new paragraphs say so; the list was not rewritten.
- No citation of the Zenodo record (Bhattacharjee, 23401546) or of Deligne–Milne Prop. 6.26 for "(CM) ⇒ Fermat":
  only the record page was read, and 6.26 is about motives for absolute Hodge cycles. [2, Prop. 3.3] is the
  precise source.
- No paragraph on the generalized Hodge conjecture (scouting §3): whether rStation 20 §7 covers our carriers for
  the generalized statement was not checked. 206 §6 already says so.
- Nothing on rStation 56 (see E3).
- The reproducibility sections were not changed; `v3_check_lemma3.py` is not in the repository commit they name.
- STATUS.md was not edited (it still says "Lemma 3: … d ≥ 3").

## E. Possible pre-emption, flagged and not resolved

- **E1.** Given (CM), Corollary 4 of 201 and Theorem C(ii),(iii) of 206 rest on OpenAI's papers of
  30 Sep / 6 Oct 2026 for the algebraicity of the Weil classes. What remains ours there is the carrier, End⁰,
  split type, the Hodge group and the step to all powers at these special fibres.
- **E2.** The "saturated determinant criterion" (Theorem 2.5 of OpenAI's "Weil classes and Hodge classes on
  abelian powers", quoted as Companion results 2.2 in the abelian-covers paper) derives all powers from
  determinant supply plus a lower bound on the Hodge group. With our Theorem B as that bound it may give
  Theorem C(ii),(iii) directly, and with products by CM varieties. I did not check its hypotheses (a)–(d)
  against our varieties. 206 v3 says exactly this. **Worth a check before posting.**
- **E3.** rStation 56 (abstract only, per the scouting report): a family with dominant period image on
  Q(√−3)-Weil eightfolds, Weil classes algebraic at every member for one discriminant datum. Eightfolds (b), (c)
  of 201 have K ⊃ Q(√−3). The classes are different (determinant over Q(√−3), not over K), and whether (b), (c)
  lie in that datum was not checked.
- **E4.** rStation 40, Thm G may give W_K(A′) from (CM) directly (A5, B3). Statement read through a summarising
  fetch of the page; proof not read.

## F. Schoen 1989: what was and was not confirmed

- Confirmed from sources reached today: author, title ("Cyclic covers of P^v branched along v+2 hyperplanes and
  the generalized Hodge Conjecture for certain abelian varieties"), book (Arithmetic of Complex Manifolds, Lecture
  Notes in Mathematics), pages 137–154, year 1989, DOI 10.1007/BFb0095974 — Crossref record of the DOI; volume
  1399 — the author's publication list at scholars.duke.edu and the reference list of rStation 38.
- Not confirmed: the content. zbMATH returned 403; the Springer page needs cookies; three papers that a search
  suggested (Arapura arXiv:1201.6403, Patel–Zhang arXiv:2506.13729, van Geemen–Izadi math/0008170) cite only
  Schoen 1988/1998 or not at all. The description in the drafts is rStation 38's (its §1, read through a
  summarising fetch today), and the drafts say so: "Not read by us; cited for the statements described in …".
- Schoen 1988 (Compositio 65): Theorem 2.0, the definition of "simple", Remarks 1.10 and 2.10 read today from
  the numdam PDF (text layer extracted).

## G. OpenAI's abelian-covers paper: what was read

`<local clone of openai/math>/preprints/Abelian-covers-…-October-6-2026/build/paper.tex` (repository commit `d8a83e9`):
abstract, Theorems 1.1, 1.2, "Earlier work", §2 (Companion results 2.1–2.3), §3 in full (Lemma 3.1, Lemma 3.2,
Proposition 3.3 "Fermat supply", Lemma 3.4 "Faithful cyclic determinants" with proof, Corollary 3.5
"Determinants for abelian covers" with proof), and the proof of Theorem 1.2 in §8. Numbers computed from the
theorem counter and confirmed in the text of `paper.pdf`.
Two points of precision, both reflected in the drafts: Prop. 3.3 and Cor. 3.5 are themselves unconditional
statements about correspondences ("CM-supplied"); algebraicity needs (CM) through Companion results 2.1(i).
Cor. 3.5 places the determinant line on a power of the curve, not on the Jacobian. The identifier
"aiXiv:2610.01020" is kept from the current text; I did not verify it.

## H. Verification run: `paper/v3_check_lemma3.py`

Claim re-derived: the linear algebra of Lemma 3 (206), on which Theorem B and so Theorem C rest: the span of
the Galois translates of the valuation vector has dimension (d−1)r+1 under (G), (N), (S). Exact arithmetic
(`Fraction`), Python 3.8, 0.2 s; the span is computed as the smallest subspace containing v and stable under
generators of the group (H on the blocks R_τ, R_τ̄, a cyclic shift of the τ, complex conjugation). Expected
values were written into the script before the first run; all matched on the first run. Last line `ALL PASS`.

| case | d, r | rank found | (d−1)r+1 |
|---|---|---|---|
| S₄ × S₄ (cases a–d) | 4, 2 | 7 | 7 |
| A₄ × A₄ | 4, 2 | 7 | 7 |
| S₄⁴ (ξ₅₅) | 4, 4 | 13 | 13 |
| S₆⁴ (ξ₆₈) | 6, 4 | 21 | 21 |
| {(a,b) ∈ S₄²: sgn a = sgn b} (subdirect product, kernels differ) | 4, 2 | 7 | 7 |
| S₄ × S₄, valuations (0, 1/3, 2/3, 1) | 4, 2 | 7 | 7 |
| S₂ × S₂ | 2, 2 | 3 | 3 |

Negative controls, each breaking one hypothesis; the rank must drop and does:

| control | rank found | full rank |
|---|---|---|
| (S) broken: S₄ acting diagonally on both blocks | 4 | 7 |
| (N) broken: all valuations 1/2 | 1 | 7 |
| (G) broken: S₂ ≀ S₂, transitive but not 2-transitive | 3 | 7 |
| transitivity broken: v non-constant but H-invariant (H alone) | 1 | 7 |

The last control is the reason for B5(b): (N) alone does not give a non-zero projection. The ranks 7, 13, 21
agree with the last column of the table in 206 §5. Also in the script: no non-identity permutation acts trivially
on D for d = 2,…,6 (C1); a₅₅ and a₆₈ are not simple and have no pair of sum m, while a simple control tuple is
recognised (C4).
Limits: this checks the representation-theoretic step in a model group, not the certificates (G), (N), (S) for
the actual Frobenius polynomials, which are in `hodge_group.py`, `hodge_group6.py` and were not re-run here.

## Added in the main session after review (23 December 2026)

- 206 v3, section 2: "We have not checked whether ... that criterion applies" replaced. The four conditions of the
  saturated determinant criterion were compared with A' by hand and hold given Theorem B; the draft now says that
  C(ii),(iii) given [6] follows from [12] and Theorem B and claims no novelty for it. The criterion's proof was not read.
- STATUS.md: `d >= 3` withdrawn (d >= 2 suffices).
- Reviewed: all changed lines of both drafts; numbering 3.3/3.4/3.5 in the TeX; `v3_check_lemma3.py` rerun, ALL PASS.
- 201 v3: title, abstract and "What we add" rewritten (unconditional eightfolds first; algebraicity on the sixteenfold not
  claimed as a contribution). Submitted packages: `rstation_201v3/`, `rstation_206v3/`. 201 v3 accepted 23 December 2026.
- 206 v3: reference [3] carries the new title of 201; the two wording requests of the last review are carried out.
