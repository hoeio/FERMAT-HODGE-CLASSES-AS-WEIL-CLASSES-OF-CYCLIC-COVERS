# A human-written proof of the CM theorem exists (verified in the main session, 23 December 2026)

Found by line D, then verified here directly from the LaTeX source, which is public under CC BY 4.0.

P. van Hoften (Zhejiang University) and J. Sempliner (UCLA), *The Hodge Conjecture for CM abelian varieties*,
hexagonmath.org 2610.00259v2, submitted 15 October 2026, v2 of 18 October, 25 pages, MSC 14C30, 14K22, 11F27,
14G35. Record: `https://hexagonmath.org/api/v1/works/2610.00259`; source: `https://hexagonmath.org/src/2610.00259`.
The server's metadata gives authorshipMode "human" and humanUnderstanding "all"; §1.4 of the paper says
"This article is entirely human written", and documents extensive use of ChatGPT Pro, naming which lemmas the
model suggested.

Abstract, in full: "Following the recent work [Ope26], we give a proof of the Hodge conjecture for CM abelian
varieties."

Structure (their §1.2): Hazama's reduction to codimension two; Pohlmann's description of the Hodge classes
as a sum over subsets Delta of the embeddings; a separate argument for each Delta ("a key new idea of [OAI]");
four auxiliary CM abelian varieties B_i as in Deligne's absolute-Hodge proof and in André; reduction to the
existence of a smooth projective surface S with maps H^1(B_i,Q) -> H^1(S,Q) whose cup product is non-zero;
S a Picard modular surface for a hermitian space over E of signature (2,1) at the distinguished embedding and
(3,0) elsewhere; first cohomology spanned by theta lifts (Bergeron-Millson-Moeglin); non-vanishing of the
fourfold cup product by the doubling method and Siegel-Weil.

Their §1.3, verbatim: "Our proof of Theorem 1.1 is heavily inspired by the proof given in [OAI]. Nevertheless,
we do not claim to understand (or even to have read) the details of the arguments written in [OAI]. The goal of
this note is to give a variant of the proofs in [OAI] that relies as much as possible on the written literature.
... To the best of the authors' knowledge, the argument for Theorem 1.9 is a departure from the argument for the
analogous statement in [OAI]. We leave the task of a careful exegesis of the original proof to others."

They also record that Wei Zhang had considered the same strategy years ago, lacking the non-vanishing result.

## Why this matters to us

Our manuscripts treat the CM theorem as an unverified assertion supported only by our own local Lean build. That
was the right description in early December; it is no longer the whole picture. There is now a short, human-written,
openly licensed proof by two named mathematicians at known institutions, which does not depend on reading the
formalised argument. It is still a preprint, not a refereed paper, and it is a variant rather than a check of
OpenAI's text — the authors say outright that they have not read the details of [OAI]. But for the purposes of
our papers 201 and 206, the hypothesis is now supported by ordinary mathematics in the literature.

Consequences they list that bear on our files (their §1.1.1-1.1.3, each by citation, not proved there):
generalized Hodge conjecture for CM abelian varieties (Abdulali, *Hodge structures of CM-type*); Tate for CM
abelian varieties over finitely generated fields of characteristic zero (with Pohlmann's Mumford-Tate);
numerical = l-adic homological equivalence and the Hodge standard conjecture for abelian varieties over any
algebraically closed field (Milne); Tate over finite fields (Milne) and thence the Lichtenbaum conjectures (Kahn).

## What we should do

- 206 v3 line "both are unrefereed" and 201's §2 account of what we checked should cite this paper. 201 v3 is
  already published; 206 v3 has not been submitted yet. Neither text is wrong as written, but both are now
  incomplete on this point. Asked the user before changing the submission package.
- `bridge/padic/report.md` candidate 7 rests on OpenAI's Cor. 6.4; Madapusi's hexagon:2610.00226 is a cleaned-up
  human-readable version of that same rationality paper, per line D. Worth citing there too.

## Correction, 23 December 2026 (from `f1_cycle.md`, source read)

The account above omits the shape of the last step, which matters more than anything else in it.

- The surface class is `Z = f_*[S]` in `CH^{n-2}(B)`, of DIMENSION two, not codimension two (proof of Thm 2.3.4;
  the introduction's `h_*[S]` is the same object under another name). `n = dim B = 2[E:Q]`.
- Z is only a witness: it pairs non-trivially with the target line after the projector `e^t`.
- The codimension-two cycle that actually represents the Hodge class is then produced **by duality** -- numerical
  equals homological equivalence (Lieberman) makes the pairing `Alg^{n-2}(B,E) x Alg^2(B,E) -> E` perfect, and
  the cycle is whatever that perfectness provides. **It is never exhibited.**
- It is pulled back to A by `t` in `Hom^0(A,B)` (Lemma 2.3.2); descent to Q is called "obvious" (Section 2.1.5);
  codimension > 2 is Hazama's theorem as a black box (Thm 2.2.1).
- The paper contains no quantitative statement of any kind: "height", "bound", "effective" do not occur,
  "degree" only as cohomological or field degree, "discriminant" only in a bibliography title.
