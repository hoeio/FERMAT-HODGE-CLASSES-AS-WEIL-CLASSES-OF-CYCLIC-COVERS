**Written by an AI sub-agent (Claude), 2026-12-23. Not checked by any human mathematician.**

# Abdulali's theorem: usual HC for powers => general HC

Quotes below are verbatim from PDFs I opened (text extracted with pypdf; I repaired only
ligatures/spacing and wrote a few symbols in ASCII). The PDFs read are not included in this repository (third-party copyright); the sources are cited in full below.

## 0. Bottom line

- The corrected statement **was reached**: the author's own copy of the 2016 chapter is
  online at `https://myweb.ecu.edu/abdulalis/Vancouver.pdf` (14 pp.; linked from his
  publications page as the LMS 427 chapter). The CUP version itself is paywalled; I did not
  see it, so page numbers / wording of the printed version are unchecked.
- The hypotheses are exactly the three the secondary source states: **PEL-type, semisimple
  Hodge group, no factor of type III.** Nothing else (no restriction on the centre of the
  endomorphism algebra, on dimension, or on the number of simple factors).
- Conclusion: general Hodge conjecture (Grothendieck's amended form) **for all powers of A**.
- Caveat: the 2016 text gives only an "Idea of proof" (the generic Sp case). The actual
  argument is 1997 Thm 5.1 (Cases 1, 2) + 2012 JPAA Thm 5 ("Sketch of proof"), i.e. the
  corrected theorem has never been printed with a full proof in one place.

## 1. The corrected statement (2016, author's copy, section 4)

> **Theorem 4.1** (Abdulali [1, Theorem 5.1, p. 348]). Let A be an abelian variety of
> pel-type. Suppose that the Hodge group of A is semisimple and A has no factors of
> type III. Then A is C-dominated by the set of powers of itself. The usual Hodge
> conjecture for A implies the general Hodge conjecture for all powers of A.

Identical wording (as "Theorem 5") in arXiv:1203.4857 = J. Pure Appl. Algebra 216 (2012)
1164-1170, introduced there by: "Propositions 3 and 4 replace Proposition 4.4.1 of [1]
which contains an error (the first sentence of the proof is not correct in general). We now
reformulate part of the main theorem of [1]. Abelian varieties of type III are excluded
here; they have been dealt with in [4]."

Definitions used (2016, sections 2.6, 3):

> We say that an abelian variety A is of pel-type if the semisimple parts of G(A) and
> L(A)^0 are equal. [...] This means in essence that for each k >= 1, A^k has no Hodge
> classes other than those it is required to have by virtue of its endomorphisms.

(G = Hodge group, L = Lefschetz group; 2012: L(A) = Res_{F/Q} U(T) = Res_{F/Q} Aut_D(V,T).
1997 section 4.6 says the same thing as "A is of PEL-type if and only if L^der = G^der".)

> Definition 3.1. A smooth, projective, complex algebraic variety A is said to be
> dominated by a class X of smooth, projective, complex algebraic varieties if, given any
> irreducible Hodge structure V in the cohomology of A, there exists a fully twisted Hodge
> structure V' in the cohomology of some X in X such that V' is isomorphic to a Tate
> twist of V.

> Proposition 3.2 (Grothendieck [17, p. 301]). Let A be a smooth projective variety over C
> which is dominated by X. If the usual Hodge conjecture holds for A x X for each X in X,
> then the general Hodge conjecture holds for A.

("Fully twisted": effective of weight w with V^{w,0} != 0. "C-dominated": same with
G(A)_C-submodules of H*(A,C); Lemma 3.3: F-dominated => dominated.)

## 2. The original statement (Compositio Math. 109 (1997), p. 348)

> THEOREM 5.1. Let A be an abelian variety of PEL-type with semisimple Hodge group.
> Suppose that for every simple factor B of A, if B is of type III, then H^1(B,Q) has odd
> dimension as a vector space over the endomorphism algebra of B. Then the group theoretic
> and rational Hodge filtrations on the cohomology of A coincide, A is dominated by any
> sufficiently large power of itself, and the usual Hodge conjecture for all powers of A
> implies the general Hodge conjecture for A.

In the proof (p. 349), relevant to type IV: "If D is of type IV, our assumption that G is
semisimple implies that p = q (see [Sa3, Chap. IV, (4.14), p. 183])", and Case 2 (p. 350):
"In this case G is the real Lie group SU(m,m) for some m >= 2".

General Hodge conjecture as used (1997, section 2): F^r_a H^n(X,Q) = "the set of
cohomology classes supported on algebraic subvarieties of codimension at least r";
"The rational Hodge filtration is obtained by defining F^r_Q H^n(X,Q) to be the largest
Q-Hodge substructure of F^r H^n(X,C) ∩ H^n(X,Q). We have F^r_a ⊂ F^r_Q. The general Hodge
conjecture [Ho], as amended by Grothendieck [Gr], states that this inclusion is an
equality. The case n = 2r is the usual Hodge conjecture."

## 3. History of corrections

- **Error**: 1997 Proposition 4.4.1 (product of dominated varieties with
  G(A x B) = G(A) x G(B) is dominated by the products) is false. It was used at the first
  step of the proof of Thm 5.1 to reduce to a power of a simple abelian variety.
- **2005** (arXiv:math/0601052, intro): "Chad Schoen and Fumio Hazama have kindly pointed
  out to me an error in the proof of Prop. 4.4.1 of [1]. Consequently, this proposition,
  Theorem 6.1 of [1], and, Theorem 3.1 of [3], are false as stated." (Thm 5.1 is not listed
  as false there.) That paper is CM-only: usual HC for all CM abelian varieties => general
  HC for all CM abelian varieties. Not relevant to a semisimple Hodge group.
- **2012** (arXiv:1203.4857): replacement Propositions 3 and 4 work over C
  ("C-dominated"); Theorem 5 = the reformulated statement of section 1 above, with a
  sketch of proof reducing to 1997 Cases 1 and 2.
- **2016, Appendix B.1** (author's copy), verbatim:
  > (3) Proposition 4.4.1 is false. It should be replaced by [8, Propositions 3 and 4,
  > p. 1166] and [7, Proposition 5, p. 160] (see Theorems 3.4 and 5.3 of this paper.)
  > Consequently, (a) Theorem 5.1 requires the additional hypothesis that there is at
  > most one simple factor of type III. (b) Theorem 6.1 requires the additional hypothesis
  > that the cm-fields corresponding to the factors of cm-type are linearly disjoint.

  Also (1),(2): sign misprints V(-r) -> V(r) on pp. 341, 345.
- **Author's Errata web page** (`myweb.ecu.edu/abdulalis/Errata.html`): "Proposition 4.4.1
  is false. Consequently, Theorem 5.1 remains true (with minor modifications to the proof)
  provided that abelian varieties of type III are excluded. Theorem 6.1 is false."

So the correction changed nothing for abelian varieties without type III factors, except
that the product reduction now runs through C-domination. The only extra hypothesis ever
added to Thm 5.1 concerns type III. (Minor inconsistency between the two errata: "at most
one type III factor" vs "type III excluded"; irrelevant without type III.)

## 4. Answers to the five questions

1. Verbatim statements: sections 1 and 2.
2. Hypotheses = PEL-type (G(A)' = (L(A)^0)'), G(A) semisimple, no simple factor of type
   III. The secondary source is right. With G semisimple, PEL-type reads G(A) = L(A)'.
3. Assumed / concluded:
   - 2016/2012 wording: assumed = usual HC **for A**; concluded = general HC **for all
     powers of A**, Grothendieck's amended form (F_a = F_Q, section 2).
   - 1997 wording: assumed = usual HC for all powers of A; concluded = general HC for A.
   - The gap between "for A" and "for all powers" is closed in the 2012 sketch by one
     sentence: "the usual Hodge conjecture for A implies the usual Hodge conjecture for all
     powers of A. This follows from [2, Theorem 3.1, p. 671]" ([2] = Abdulali, Internat.
     J. Math. 10 (1999) 667-675, a statement about PEL-type). I did NOT read [2]. If you
     have HC for every power anyway, you do not need it: use Prop. 3.2 directly.
4. Powers needed: the mechanism is Prop. 3.2, so what is actually used is usual HC for
   B x B^m where B is the power of A in question and B^m ranges over the dominating
   powers. 1997 says "dominated by any sufficiently large power of itself"; no explicit
   bound is stated in any of the three texts (the proof builds, for each irreducible
   constituent, a fully twisted copy in H^n(A_0^m) with m = sum of m_alpha over real
   places, so a bound could be extracted but is not written down). To get general HC for
   all powers one needs usual HC for all powers.
5. Hazama 1994 (numdam, opened): "THEOREM 5.1. Let A be a stably nondegenerate abelian
   variety all of whose simple components are of type I or II. Then the Generalized Hodge
   Conjecture holds for A." Stably nondegenerate = Hodge ring of every A^n generated by
   divisor classes. So indeed it does not cover type IV, nor varieties with exceptional
   (Weil) classes.

## 5. Remarks on the intended application (not verified, only read against the text)

- Type IV simple, G = Res_{K^+/Q} SU_K(V,h) semisimple and equal to the derived group of
  L = Res U: this is literally the hypothesis set; the 1997 proof's remark that
  semisimplicity forces p = q at every place matches signature (d/2,d/2), and Case 2
  covers SU(m,m), m >= 2 (your m = 2, 3). Nothing in the statement restricts K to be
  imaginary quadratic.
- But note the only type IV examples the author himself lists as covered (2016 Appendix A
  (1)(b)) have D(A_0) = Q(sqrt(-d)); and in the 2012 sketch the type IV case with
  [K^+:Q] > 1 is handled by tensoring the per-place constructions W' = (x)_alpha W'_alpha
  inside H^n(A_0^m, C). That step is a three-line sketch; it is the place to check by
  hand for K of degree 4 or 8.
- The 1997 Case 2 text I extracted is garbled in the formulas; I did not check the
  representation theory (weights of SU(m,m) on exterior powers), only read the statement.

## 6. Not reached / from memory

- NOT reached: the published CUP chapter (LMS LNS 427, pp. 292-307) - paywalled. All
  "2016" quotes are from the author's posted PDF `Vancouver.pdf`, which numbers the
  theorem 4.1 and the erratum B.1 as the literature cites them, but may differ in detail
  from print.
- NOT reached/read: Abdulali, Internat. J. Math. 10 (1999) [2, Thm 3.1] (HC for A => HC
  for powers, PEL-type); Math. Z. 246 (2004); Crelle 534 (2001); Satake's book [Sa3].
- NOT done: Google Scholar; Wayback Machine was offline for most queries.
- numdam does not carry Compositio 1997 (only Hazama 1994 came from numdam); the 1997
  paper was read from Cambridge Core, which serves it freely.
- From memory: nothing in sections 1-4. Section 5 is my reading, not a verification.
