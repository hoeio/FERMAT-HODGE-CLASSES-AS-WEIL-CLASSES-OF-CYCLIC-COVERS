# F4 -- pinning the reduction "(CM) + bounded degree over Hodge loci => HC for abelian varieties"

23 Dec 2026. Sources opened today are marked [read]; anything else is marked unverified.

## Verdict in four lines

1. (i) and (ii) are both citable from one paper, Moonen-Oort arXiv:1112.0933: Definition 2.8 + Definition 3.10
   (with Remark 3.11) for (i), item 3.16(b) for (ii). Density is in the **analytic** topology, hence Zariski.
2. The worry about a single class is unfounded in the Shimura setting: the component of the Hodge locus of
   ONE class is special. But the generic Mumford-Tate group of that component may be smaller than Stab(xi).
3. Step (i) is not needed at all. Use the Mumford-Tate family of A instead of the Hodge locus of xi; that
   is what the existing literature does, and it also repairs two technical defects of the Hodge-locus version.
4. The reduction is **not new**. Each half is written down (Bhattacharjee-Bhattacharya Thm 4.5 and Thm 13.1),
   and the combined sentence is on rStation (post 109, 1 Dec 2026). Do not claim it.

## Task 1 (i): components of the Hodge locus are special

Source [read]: B. Moonen, F. Oort, *The Torelli locus and special subvarieties*, arXiv:1112.0933v1.
(Published in Handbook of Moduli vol. II, 2013 -- publication data from memory, unverified.)

- **Sec. 2.7 and Definition 2.8.** For a polarizable Q-VHS H on S, with trivialisation on the universal cover,
  and a class t in a tensor space T(m) = H^{(x)m1} (x) (H^v)^{(x)m2} (x) Q(m3), Y(t) is the set of points where
  t is a Hodge class. "A closed irreducible analytic subspace Z of S is called a Hodge locus of H if there
  exist nonzero classes t(1),...,t(r) ... such that Z is an irreducible component of the image of
  Y(t(1)) n ... n Y(t(r)) in S." r = 1 is allowed.
- **Definition 3.10 (Version 3)**, with the sentence before it: "The Hodge loci of this VHS are precisely the
  special subvarieties." "A closed subvariety Z of A_{g,[m],C} is called a special subvariety if it is a Hodge
  locus of the Q-VHS H over A_{g,[m],C} whose fiber at (A,lambda,alpha) is H_1(A,Q)." Stated for level m >= 3.
- **Remark 3.11.** The same for an arbitrary Sh_K(G,X) and the VHS attached to representations of G; the
  equivalence with the other definitions is cited to Moonen, *Linearity properties of Shimura varieties I*,
  J. Algebraic Geom. 7 (1998) 539-567, **Proposition 2.8** (and to his thesis, Prop. 3.12). I downloaded
  Linearity I but its text layer is unreadable; the content of Prop. 2.8 is **unverified**, known to me only
  through this citation.
- **Definition 3.9 (Version 2)** is the one that settles the single-class question: for ANY algebraic
  subgroup M of G over Q, Y_M = {x in X : x factors through M_R} is a finite union of M(R)-orbits, and the
  image of a connected component Y^+ x {gamma K} is a special subvariety.

Exact form: it is an **equality** ("precisely"), i.e. components of Hodge loci = special subvarieties, not
just an inclusion. Whose theorem: definitional once Versions 1-3 are known equivalent; the equivalence is
Moonen's (thesis 1995 / Linearity I 1998), going back to Mumford 1969 and Deligne. Algebraicity alone is
Cattani-Deligne-Kaplan (their Cor. 1.3, as cited in Moonen-Oort Remark 2.9).

Hypotheses: none on A or on xi. No PEL condition, no knowledge of MT(A). What is needed is (a) level m >= 3
(or work on the stack / pass to a level cover, harmless by 3.16(a)), and (b) xi is a class in a tensor
construction of H^1; H^{2p}(A,Q)(p) = wedge^{2p} H^1 (p) is one.

**The single-class question, answered.** xi is Hodge at x iff h_x fixes xi, so Y(xi) = Y_M with
M = Stab_G(xi). By Version 2 every component of its image is special. So the literature proves the statement
for a single class, not only for the locus where the whole Mumford-Tate group drops. The two differ in this
way only: on a component Z of the Hodge locus of xi the generic Mumford-Tate group M' satisfies M' <= Stab(xi)
and can be strictly smaller (Z is then also the Hodge locus of a larger finite set of classes; Moonen-Oort,
end of 2.7). This does no harm. (The derivation "Y(xi) = Y_{Stab(xi)}" is my one-line gloss on Versions 2
and 3, not a quoted sentence.)

## Task 1 (ii): CM points are dense in a special subvariety

Source [read]: Moonen-Oort 1112.0933, **item 3.16(b)**: "If Z in Sh_K(G,X)_C is a special subvariety then the
special points in Z are dense for the analytic topology on Z(C); in particular they are Zariski dense."
Proof sketched there: existence of one special point (after Mumford, *A note of Shimura's paper...*, Math.
Ann. 181 (1969), Sec. 3), then M(Q) is analytically dense in M(R). Just above 3.16: "In the Siegel modular
variety A_g over C, the special points are precisely the CM points" (Mumford 1969, Sec. 2).

Second, self-contained statement [read]: Bhattacharjee-Bhattacharya, hexagon:2610.00315v2, **Lemma 4.3**
("Points of CM type are dense"), for the G(R)^+-orbit D of a Hodge cocharacter of a connected reductive
Q-group G; analytic density, with proof. Unrefereed, but the proof is the standard one.

## Gaps and corrections to the reduction as stated

G1. **"xi extends to a flat section over S" is not automatic on a Hodge-locus component.** The component Z in
    A_{g,[m]} is the image of Y^+; the stabiliser of Y^+ in Gamma normalises the generic MT group but need not
    fix xi, so on Z the class is flat only after a finite etale cover. Z may also be singular
    (self-intersections of the image), while Bhattacharjee's Sec. 12 assumes "S a smooth irreducible complex
    algebraic variety", f smooth projective, a fixed relatively very ample L, and a **global** flat section.
G2. **Fix for G1, and it removes step (i):** take S = Gamma\D, D the Hg(A)(R)^+-orbit of the Hodge cocharacter
    of A, Gamma neat (level >= 3). This is Bhattacharjee-Bhattacharya **Proposition 4.4** [read]: S is smooth
    quasi-projective, carries a polarised abelian scheme, xi is Hg(A)-invariant hence a global flat section,
    and CM points are dense (Lemma 4.3). S maps into the Hodge locus of xi, so "bounded degree at the CM
    points of the Hodge locus" implies the hypothesis on S. State the reduction with this S.
G3. **What (iv) actually needs** (Thm 13.1(3) [read]): for some D, Sigma_D is **Zariski dense** in S. A bound
    at all CM points gives it; so does a bound on any Zariski-dense set of CM points. A bound along one Hecke
    orbit gives it only if that orbit's bounded part is Zariski dense. Analytic density is not required.
    Degree is with respect to L_s for one fixed L on the total space; D may depend on (A, xi, S, L).
G4. **(iii)** I did not re-check (CM) here; it is taken from the project (OpenAI, 6 Oct 2026; van
    Hoften-Sempliner hexagon:2610.00259v2).
G5. The criterion (Thms 12.2, 13.1) is from an unrefereed, frequently revised text; prior_art.md records that
    its proof was read and believed. That status carries over unchanged.

Nothing else in (i)-(iv) is unsupported.

## Task 2: is the reduction already written down? Yes.

- **hexagon:2610.00315v2, Theorem 4.5** (17-21 Oct 2026) [read]: HC for abelian varieties <=> for every
  polarised abelian scheme and flat Hodge class, algebraicity at one CM point forces Sigma(xi) = S <=> Sigma(xi)
  has an interior point. This is "(CM) + (V) => HC(AV)", via Prop. 4.4 and Lemma 4.3, without Hodge loci.
- **Same authors, release v3.1.1 (7 Nov 2026), Theorems 12.2 and 13.1** [read]: the bounded-degree criterion.
  They also state that the hypothesis fails to be supplied: "The dense orbit in Corollary 10.2 gives no uniform
  bound of the kind in Proposition 10.3"; "It does not bound the degrees of these supports uniformly."
- **rStation, hodge_conjecture post 109** (lelong_ridge, 1 Dec 2026) [read], on a Shimura curve of
  Mumford-type fourfolds: "At the dense CM points of the Shimura curve, OpenAI's CM theorem makes everything
  algebraic. Spreading to the whole curve would need a uniform degree bound, which the CM construction does
  not give." This is the reduction in one sentence, with (CM) named.
- **Milne, arXiv:2612.32557 Sec. 2.3** (22 Dec 2026) [read]: "The Hodge conjecture for CM abelian varieties is
  not known to imply the Hodge conjecture for all abelian varieties ... The CM-points are dense in the moduli
  space." No degree hypothesis, no mechanism.

Not found anywhere: a displayed theorem "(CM) + bounded degree over the Mumford-Tate family => HC(AV)" in one
statement, and any actual degree bound (or unboundedness proof) for the CM cycles. So the open content is the
degree question (PLAN_F F1-F3), not the reduction. Calling the reduction "ours" would be wrong; "a formal
consequence of [BB Thm 4.5 / Prop. 4.4] and [BB v3.1.1 Thm 13.1], noted in rStation post 109" is accurate.

Nothing found on the variational Hodge conjecture over Shimura varieties after October 2026 beyond the items
already in prior_art.md (Severn, Hippelainen, hexagon:2612.06044, rStation 109(4)).

## What was searched, and its limits

- rStation: 26 queries on problem hodge_conjecture through GET /api/v1/search (full text of papers, posts,
  comments; public endpoint, the API key was not sent). Papers run to number 292. Hits were screened by title
  and abstract; I opened posts 108 and 109 and their comments, no paper bodies.
- Hexagon: 16 phrase queries, 467 distinct records, 152 Hodge-related, screened by title/abstract/tags. The
  search is metadata-only, so a remark inside a PDF body would be missed.
- arXiv API: 13 queries restricted to Oct-Dec 2026; 23 distinct hits, none relevant beyond Milne 2612.32557.
  The API returned noticeably few records, so treat arXiv coverage as partial.
- Web: two searches, nothing new.
- Not opened: Klingler-Ullmo-Yafaev; Moonen Linearity I (unreadable text layer); Bhattacharjee v4/v5 bodies
  (a grep of v4.0.0 for "degree bound" returned nothing, possibly an extraction artefact).
