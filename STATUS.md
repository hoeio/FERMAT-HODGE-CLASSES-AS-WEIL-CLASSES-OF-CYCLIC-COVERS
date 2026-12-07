# Status of the project (7 December 2026)

This file reviews what the project did, what holds, what was wrong along the way, and what is open.
It is written for a reader who has not followed the work. The mathematics,
code and text were produced by an AI system (Claude; Mythos 5.2 in the main sessions, Fable 5.2 for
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
| Its Weil classes are algebraic | paper 201, Cor. 4 | assumes rStation paper 180 (unrefereed) or OpenAI's CM theorem |
| The 24-dimensional carrier of ξ₆₈, octic K ⊂ Q(ζ₂₀₄): End⁰ = K, split Weil type | paper 206, Thm A | unconditional |
| Hodge group = Res SU_K for all five carriers | paper 206, Thm B | unconditional; also follows from Flapan, arXiv:1511.03379, Prop. 11.3 |
| Hodge conjecture for all powers of the three eightfolds | paper 206, Thm C(i) | unconditional, using the structural theorem of rStation paper 20, §7 |
| Hodge conjecture for all powers of the 16-fold / the 24-fold | paper 206, Thm C(ii),(iii) | conditional on ξ₅₅ (paper 180) / on ξ₆₈ (open without the CM theorem) |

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

What it did not check: whether the development compiles under Comparator. A Comparator run was attempted
(Docker, Ubuntu arm64, Lean 4.34.1): the challenge-side build ran out of memory at module 4680 of 4758 under an
8 GB VM and was abandoned. Also not checked: about 740
imported modules outside the directory fetched; that the definitions duplicated on the solution side equal
those of the challenge beyond spot checks. The operator has chosen to take the theorem as correct for
planning purposes. This project has not verified it.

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

## 6. What is open, and an honest assessment

- ξ₆₈ and ξ₆₉ (and all ξ_q, q ≥ 65) are open without the CM theorem. The carrier of ξ₆₉ is out of reach of
  the point counts used here (it needs counts over F_{p⁵}).
- The generalized Hodge conjecture for the powers was not addressed.
- Going from these isolated examples to families was considered and not achieved: families of cyclic covers
  are too small to dominate a Weil locus (Schoen's dimension count); density of CM points gives nothing
  without a uniform bound on the degrees of cycles; the compressed carriers for a fixed field are finite in number.

The results in section 2 are correct as far as AI review and independent recomputation can tell, and they are
new examples. They are applications of known methods (Lefschetz on surfaces, Schoen's transfer, Tate's
theorem, invariant theory) to new cases, with one small self-contained argument (maximal rank forces the full
special unitary group). An expert would probably not call this meaningful progress on the Hodge conjecture.
The steps with real leverage are outside what this project could do: a Comparator run of the CM theorem on a
Linux machine, and the judgment of a human expert.

## 7. How to rerun

See `README.md`. In short: `python3 paper/verify_all.py` from the root (about nine minutes; Python 3.8,
NumPy, SymPy, mpmath, a C compiler for `paper/count3.c`, Lean 4 optional).
