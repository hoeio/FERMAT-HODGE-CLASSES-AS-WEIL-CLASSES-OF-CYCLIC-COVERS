# The bounded-degree propagation criterion: what the text actually says

Date: 2026-12-23. Sources opened today: Hexagon 2610.00315v2 (TeX source and API record), and the GitHub
releases v3.1.1, v3.5.1 (TeX source and PDF) and v4.0.0 (PDF) of `anaxia-research/fermat-hodge-`, plus the
repository's current README. Scripts and downloads are in the session scratchpad only.

## 0. Headline

1. **The equivalence is real, unconditional, and not weaker than reported.** Its proof is two pages of standard
   Hilbert/Chow-scheme arguments; I checked each implication and believe it.
2. **But it is not in Hexagon 2610.00315v2 at all.** Theorem 4.5 there is a different statement (a chain of
   equivalences between universal statements about all abelian schemes; no degrees). The bounded-degree
   equivalence exists only in GitHub/Zenodo releases v3.1.0 to v3.5.1 (6 to 8 November 2026). It was **removed
   from v4.0.0** (12 November), and the current paper, which carries it as "Hypothesis (D)", is not public in
   any place I could reach.
3. **"Some Sigma_D Zariski dense" is equivalent to the conclusion, not a route to it.** Since Sigma_D is closed,
   dense means equal, and Sigma_D = S is the same as a cycle on the total space. So "bounded degree at a dense
   set of CM points" is a restatement of the variational statement for that family. The author says so himself
   and, in the current work, proves that the known supply of cycles at CM points has degrees that leave every
   bound (section 5).
4. **Your reading in question (4) survives the text**, with three extra requirements listed there.

## 1. The statements, verbatim

### 1a. Hexagon 2610.00315v2, Theorem 4.5 (source label `thm:propagation`)

Definition 4.1: "Let pi : X -> S be a smooth projective morphism to a smooth connected complex quasi-projective
variety, and let xi be a global section of R^{2p} pi_* Q that is a Hodge class at one point. The algebraic locus
of xi is the set Sigma(xi) of s in S at which xi_s in H^{2p}(X_s) is algebraic."

Lemma 4.2 (Dichotomy): "(i) Sigma(xi) is a countable union of Zariski closed subsets of S. (ii) Either
Sigma(xi) = S or Sigma(xi) is meagre in S^an. (iii) The following are equivalent: Sigma(xi) = S; Sigma(xi) has
an interior point; Sigma(xi) is not meagre; xi_s is algebraic for the very general s. If Sigma(xi) is dense they
are equivalent to Sigma(xi) being closed."

Theorem 4.5 ("(F2) is propagation from CM points"): "The following are equivalent. (i) (F2). (ii) AB. (iii) For
every polarised abelian scheme pi : A -> S and every flat Hodge class xi, algebraicity of xi_s at one point s
forces Sigma(xi) = S. (iv) The same for the points s of CM type. (v) For every pi, xi with xi_c algebraic at a
point c of CM type, Sigma(xi) has an interior point."

Here AB is the Hodge conjecture for all abelian varieties and (F2) is the authors' form of it. This is an
equivalence between **universal** statements (all families at once), not a criterion for one family, and it
contains no degree bound. The direction (iv) => (ii) rests on the authors' own unrefereed preprint [BMB26]
(GitHub release H8 v5.0.1), Theorem 1.1(i), for algebraicity of Weil classes at one CM member, and on
Andre/Milne.

### 1b. The bounded-degree theorems (release v3.5.1, the last version that has them)

Numbering by release: v3.1.1 has them as Theorem 12.2, Theorem 13.1, Corollary 13.2, Theorem 14.1 (pp. 77-79).
v3.5.1 (8 November, the last release containing them) has **Theorem 14.2, Theorem 15.1, Corollary 15.2,
Theorem 16.1** (pp. 84-85). The text of the chapter is the same in both. Verbatim from the v3.5.1 source:

Setting: "Let f : Y -> S be smooth and projective, of relative dimension n, where S is a smooth irreducible
complex algebraic variety. Fix a relatively very ample line bundle L, an integer 0 <= p <= n, and a global flat
section gamma in H^0(S, R^{2p} f_* Q). The section may in particular be a flat Hodge class. Degree is measured
using L_s, and cycle classes are in rational cohomology. Write b = dim_Q H^{2p}(Y_s, Q)."

Definition (unnumbered, opens the section): "For an integer D >= 1, let Sigma_D(gamma) be the set of s in S for
which gamma_s belongs to the rational span of the classes of integral codimension-p subvarieties of degree at
most D. Let Sigma(gamma) = union over D >= 1 of Sigma_D(gamma)."

Theorem 14.2 (Closedness and automatic denominators): "For each D, the locus Sigma_D(gamma) is Zariski closed.
There are integers N_D > 0 and D'_D >= 0 such that, at every s in Sigma_D(gamma), there are effective integral
cycles Z_s^+ and Z_s^- of codimension p satisfying N_D gamma_s = [Z_s^+] - [Z_s^-], deg_L Z_s^+, deg_L Z_s^- <=
D'_D. Thus no separate uniform denominator hypothesis is needed once the degrees of the supports are bounded."

Theorem 15.1 (Equivalent propagation criteria): "The following conditions are equivalent.
(1) Sigma(gamma) is nonmeagre in the complex analytic topology.
(2) Sigma(gamma) = S.
(3) For some D, Sigma_D(gamma) is Zariski dense in S.
(4) For some D, Sigma_D(gamma) = S.
(5) There is z in CH^p(Y)_Q whose cohomological restriction to every fibre is gamma_s.
(6) There are fixed N > 0, D' > 0 for which the displayed signed-cycle bounds hold at every s.
In particular, a Zariski dense bounded-degree locus supplies an actual total-space algebraic cycle, not just
separate cycles on each fibre."

Corollary 15.2 (Complexity on a curve): "Suppose S is a curve and Sigma(gamma) != S. Then Sigma_D(gamma) is
finite for every D. Consequently, if s_1, s_2, ... are distinct points of Sigma(gamma), the smallest
support-degree bound needed to span gamma_{s_j} tends to infinity. On a curve algebraicity at an uncountable set
of fibres suffices for all the conditions of Theorem 15.1."

Theorem 16.1 (Bounded-degree detection), a weaker test: given a flat projector Pi on R^{2p} f_* Q induced by a
relative algebraic correspondence, and a constant rational sub-local system W of im Pi containing
Pi(Hdg^p(Y_s)) at very general s, it is enough to have, for one D and a Zariski dense set of s, a single
integral subvariety V_s of degree <= D with Pi_s[V_s] != 0. Conclusion: a nonzero global flat section of W,
algebraic on every fibre, represented by a total-space cycle.

## 2. Answers to the six questions

**(1) Equivalence or hypothesis?** A genuine six-way equivalence; no direction is assumed. Hypotheses, all of
them: f smooth projective; S a smooth **irreducible** complex algebraic variety (quasi-projectivity is not
required in the v3 text; Definition 4.1 of the Hexagon paper does require it); a relatively very ample L on the
total space; p arbitrary, 0 <= p <= n; gamma a **global flat** section of R^{2p} f_* Q. Not required: that the
family be an abelian scheme, that the variation be polarized beyond L, or even that gamma be of type (p,p)
(conditions (1)-(6) each force it). Irreducibility is used twice and is essential: a finite union of proper
closed subsets cannot cover S, and a dominating component exists.

**(2) Degree with respect to what?** "Degree is measured using L_s", where L is one relatively very ample line
bundle on the total space, fixed before D. So "the same D at every CM point" is meaningful. Two points the
summary line hides:
- Sigma_D is **not** "gamma_s is the class of a cycle of degree <= D". It is "gamma_s lies in the Q-span of
  classes of integral subvarieties each of degree <= D", with unrestricted rational coefficients. This is
  weaker and easier to meet: only the supports are bounded. Theorem 14.2 then shows coefficients and
  denominators are bounded automatically (non-effectively; the remark after it says so).
- The polarization is the one the family carries. A cycle built on an isogenous variety must be transported,
  and its L_s-degree grows with the isogeny degree.

**(3) Countability and Baire.** Only (1) => (4) uses Baire, in the Euclidean topology on S(C): Sigma is a
countable union of images of components of fibre products of relative Hilbert schemes (countably many Hilbert
polynomials and rational coefficient tuples); each image is Zariski closed by properness; "If all were proper
subsets of S, their union would be meagre. Therefore one admissible parameter component dominates S." The
closedness of Sigma_D is Theorem 14.2, proved by finiteness rather than countability: "take the product over S
of the relative Chow spaces of effective cycles of these degrees. These are projective S-schemes of finite
type, with finitely many connected components. Only finitely many parameter spaces occur. ... The image of each
admissible component is closed, because the parameter morphism is proper. The finite union of these images is
Sigma_D(gamma)." The reduction to finitely many spaces is "Any spanning collection can be reduced to at most b
classes". The proof cites only Fulton for relative Chow spaces; that is thin for a singular or
non-quasi-projective setting, but the statement is safe: integral subvarieties of degree <= D in the fibres of
a projective bundle have finitely many Hilbert polynomials, so the relative Hilbert scheme (Grothendieck)
does the same job, and the fundamental cycle of a flat limit has components of degree <= D, which is exactly
why the definition uses spans of integral subvarieties.

**(4) "Sigma_D Zariski dense => Sigma_D = S".** Proved unconditionally, in one line: "Theorem 14.2 gives
3 => 4 => 6", i.e. closed plus dense. Then 4 => 5 by taking a dominating irreducible component T -> S, a closed
point of its generic fibre over a finite extension K'/C(S), spreading out, pushing forward along the finite
cover, dividing by [K':K], and taking closures; the class of the closure is a flat section agreeing with gamma
on an open set. I checked this and find no gap. **So the reading is confirmed: a Zariski-dense set of points
carrying degree-<=D spans suffices, and it yields a cycle on the total space.** What it needs in addition:
- The set must be Zariski dense in S, not merely infinite (on a curve, infinite is enough: v3.5.1 Proposition
  12.3). If it is not dense, apply the theorem to each irreducible component of its Zariski closure; for CM
  points that closure is a union of special subvarieties, and one gets the conclusion on those only.
- gamma must be a global flat section over the same S on which L lives (pass to a level cover first).
- The bound is against the fixed L_s, with the family's own polarization at each CM point.
There is no CM-specific content: the theorem does not use that the points are special.

**(5) Any example of a bounded-degree family on a dense set?** None, in the paper, in what it cites, or on the
server. The author's own words, v3.5.1: "The matched CM construction proves that some support with nonzero
mixed projection exists at each point of its isogeny orbit. It does not bound the degrees of these supports
uniformly. Theorem 16.1 weakens the required geometric input, but does not supply it." And: "The dense orbit in
Corollary 12.2 gives no uniform bound of the kind in Proposition 12.3." The figure caption: "Density alone does
not provide the bound." The repository's current README (23 December) goes further and reports negative
results, citing a main paper I could not obtain: "transport along an isogeny of degree d multiplies the degree
of a cycle by at most d, and from one point only finitely many points are reached by isogenies of bounded
degree; in a family whose very general member is simple, the points where a flat Hodge class is a combination
of abelian subvarieties of degree at most D lie in a proper closed subset ... at the dense Hecke orbit of
E_0^{2n} in a Weil family the Weil classes are carried by abelian subvarieties, with degrees that leave every
proper closed subset" (Section 8.7, Propositions 8.13, 8.14, Lemma 8.15, Corollary 8.16 of that paper), and
"statement (D) itself is not proved". It also states that Hypothesis (D) "is equivalent to the Hodge conjecture
for all abelian varieties".
Server search: the Hexagon API matches metadata only. I pulled every record matching Hodge (149), abelian
varieties (77), Tate conjecture (33), Hilbert scheme (15), CM points (13), algebraic cycles (11), Weil classes
(6) and filtered titles and abstracts for bounded degree, Hilbert scheme, Chow, Zariski dense, meagre, Baire,
spread, propagation. The only hits of the right kind are the whole-family theorems already in `prior_art.md`
(2610.00246, 2610.00371, 2612.06044), which construct a family of cycles dominating the moduli space and then
apply the Baire step. That is direction (5) => (3): the bound is a by-product of having the relative cycle. I
found no case where a bound is established at special points first and then used. Corollary 15.2 explains why
none should be expected cheaply: on a curve the bound at infinitely many points is equivalent to the theorem.
So the hypothesis is not vacuous (it holds whenever the conclusion does), but as an independent input it is
empty so far as this literature goes.

**(6) Status.** Posted only; not refereed, not published. Server record for 2610.00315 (API, exact):
`authorshipMode: "mixed"`, `humanUnderstanding: "some"`, `status: "published"` (the server's word for posted),
`doi: null`, `arxivId: null`, `versionNumber: 2`, created 2026-10-17, v2 2026-10-22, 81 pages, license CC BY
4.0, tool `Anthropic / Claude Code / Fable 5.1 Medium`. Provenance field: "Text declaration: A mix of
human-written and AI-generated. Human-understanding declaration: Some parts of this contribution, but not all,
have been checked and understood by a human." The ancillary provenance file adds: "Claude drafted most of the
text and figures under his direction." No v3 exists on the server (404). The bounded-degree theorems have no
server record at all; they are in GitHub releases mirrored to Zenodo, with no declaration of authorship mode
attached to them. Context that bears on trust: footnote 1 of the Hexagon paper says the authors' earlier
Preprints.org paper "claimed a proof of the Hodge conjecture that does not hold, and the present paper replaces
it"; the repository's title since 13 December is "Proof of the Hodge Conjecture for All Abelian Varieties",
while its own README lists (D) and its remaining link as unproved hypotheses.

## 3. Which readings survive

| Reading | Verdict |
|---|---|
| It is an equivalence, not a one-way implication with a hidden hypothesis | Survives. |
| It is "Theorem 4.5 of 2610.00315v2" | Wrong attribution. Theorem 4.5 is a different, universal statement. |
| The current version has it as 12.2 / 13.1 | No. 12.2/13.1 is v3.1.1; 14.2/15.1 is v3.5.1; absent from v4.0.0; current paper unavailable. |
| Degree is against one relatively ample class on the total space | Survives (relatively very ample L, restricted to fibres). |
| Sigma_D means "class of a cycle of degree <= D" | Too strong. It means "in the Q-span of classes of integral subvarieties of degree <= D". |
| Sigma_D is closed, by finite type of the parameter space | Survives; Theorem 14.2. |
| Baire is used over the Euclidean topology | Survives; only for (1) => (4). |
| A Zariski-dense set of CM points with bounded-degree cycles suffices | Survives as a statement. As a strategy it is circular: it is equivalent to the conclusion, and the known CM constructions are shown by the same author to have unbounded degree. |

## 4. Not done

- The current main paper (Section 8.7, Appendix M, "Hypothesis (D)", links (S_W), (S_E), (R_W)) is not in the
  repository and Preprints.org blocks automated access; I report it from the README only.
- rStation was not searched, as instructed.
- I did not check the proof of Theorem 16.1 beyond reading it, nor anything in [BMB26].
