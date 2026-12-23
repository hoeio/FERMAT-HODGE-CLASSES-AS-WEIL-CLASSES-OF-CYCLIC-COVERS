# Line F -- the degree of the CM cycles (opened 23 Dec 2026)

## Why this and nothing else

Lines A-E are closed, all negative. What survives from line D is one question that the
prior-art sweep found written down by nobody:

> any degree control on the CM cycles as the CM point or the Hecke orbit moves,
> including in OpenAI's or in van Hoften-Sempliner's construction.

It matters because of a theorem that is *proved*, not conjectural. Bhattacharjee
(hexagon:2610.00315v2 Thm 4.5; release v3.1.1 Thms 12.2, 13.1): for a family f : X -> S and a
flat section xi of R^{2p}f_* Q(p),

    Sigma non-meagre  <=>  Sigma = S  <=>  some Sigma_D Zariski dense  <=>  some Sigma_D = S
                       <=>  a cycle on the total space induces xi.

Sigma = the locus where xi is algebraic, Sigma_D = the sublocus where it is algebraic by a cycle
of degree <= D. The hypothesis "some Sigma_D is large" is what is open. The CM points are Zariski
dense in a Shimura variety. So: **if the CM construction produces cycles whose degree is bounded
independently of the CM point, (V) follows for that family, and with (CM) the Hodge conjecture for
abelian varieties follows.** That is not a new equivalence of ours; it is reading a proved theorem
against a proved theorem. The only unexamined input is the degree.

## Why it is inspectable now, and was not in October

OpenAI's proof is 15,644 constants of Lean; the cycle it yields is not something one reads off.
Since 15 Oct there is a 25-page human proof (van Hoften-Sempliner, hexagon:2610.00259v2) whose
cycle is explicit: Hazama's reduction to codimension two, Pohlmann's Hodge classes, four auxiliary
CM abelian varieties B_1..B_4, a smooth projective surface S with h : S -> B = B_1 x ... x B_4 and
non-zero fourfold cup product, S a Picard modular surface, H^1(S) spanned by theta lifts,
non-vanishing by the doubling method. The cycle is h_*[S], a surface class pushed into an abelian
fourfold-of-fourfolds. Its degree against a fixed polarization is in principle a number.

## The three questions, in order of what would kill the line fastest

F1. **What exactly is the cycle, and what does its degree depend on?** Read their SS1.2, 1.3 and the
    construction sections. Identify: the level of the Picard modular surface S; the isogeny
    parameters of B_1..B_4; the multiplicity with which h_*[S] enters. Does the level needed for the
    doubling-method non-vanishing depend on the CM point, and how?

F2. **What does Bhattacharjee's degree mean, precisely?** Degree with respect to which polarization,
    on which total space, and is the family required to be one algebraic family (so that "the same D"
    is even a meaningful condition across CM points)? Restate the criterion in the exact form line F
    needs, and name every hypothesis that is not automatic for a Shimura family of abelian varieties.

F3. **The expected killer.** Along a Hecke orbit the level grows; line A already saw N growing like
    m^p in the bounded-degree form, and that is why line A died. Is the growth here the same growth,
    or is it growth in a parameter that does not enter the degree? If the four auxiliary B_i can be
    chosen from a bounded set (they are "as in Deligne's absolute-Hodge proof", which is a finite
    recipe), the degree may not see the Hecke level at all. This is the crux and it is a yes/no.

## Honest odds, stated before the work

- The degree is provably unbounded, line closes negative: 55%.
- The degree is bounded for a sub-family only, not enough for Baire: 25%.
- Nobody can tell from the written proofs, needs the authors: 15%.
- The degree is bounded and (V) follows for a positive-dimensional family: 5%.

The 5% is not small for this problem. No other open line on this board has a proved theorem waiting
on one computable input.

## Rules

Verify from the sources, not from memory. Quote the statement you rely on with its number. If a
claim cannot be checked against a retrieved document, say so and mark it unverified.

---

## Added 23 Dec, my own work, before the sub-agents reported

### F0. The reduction, and why it escapes line B's blocker

Line B died because Andre's route from the variational statement to the Hodge conjecture for abelian
varieties needs the Lefschetz standard conjecture B for compact abelian pencils, known only in
relative dimension <= 3. Line F does not need it. The chain is:

1. Let xi be a Hodge class of codimension p on a complex abelian variety A, and let S be the
   component through [A] of the Hodge locus of xi in a fine moduli space of polarized abelian
   varieties. xi extends to a flat (p,p) section over S by construction.
2. In a Shimura variety the components of the Hodge locus are special subvarieties. [TO PIN -- this
   is the step I am least sure of, and the one I have asked to be checked: Cattani-Deligne-Kaplan
   gives algebraicity for a general VHS, and in the Shimura setting the components should be special,
   but I want it in the form "component of the Hodge locus of a SINGLE class", not only "locus where
   the Mumford-Tate group drops".]
3. CM points are dense in a special subvariety -- the easy direction of Andre-Oort, and in fact
   analytically dense, not merely Zariski dense.
4. (CM), now proved twice, makes xi_s algebraic at every CM point s of S.
5. If those cycles can be taken of degree <= D for a single D, Bhattacharjee's criterion gives
   xi algebraic on all of S, hence at [A].

So: **(CM) + bounded degree over Hodge loci ==> the Hodge conjecture for abelian varieties**, with no
Lefschetz standard conjecture and no Andre. Every input but the last is a theorem. That is why this
line is worth the night.

### F0b. Hecke transport cannot supply the bounded degree -- my computation

The cheapest conceivable route to step 5 is to construct the cycle at one CM point and move it along
the Hecke orbit, which is itself dense in S. It fails, quantitatively.

Let K be a maximal isotropic subgroup of A[n], so |K| = n^g, and phi : A -> A' = A/K the quotient.
Then theta descends in the sense that A' carries a principal polarization theta' with
phi^* theta' = n theta (Birkenhake-Lange, descent of polarizations along isotropic subgroups).
For a codimension-p cycle Z on A, the projection formula gives

    deg_{theta'}(phi_* Z) = int_{A'} [phi_* Z] . theta'^{g-p}
                          = int_A [Z] . (phi^* theta')^{g-p}
                          = n^{g-p} . deg_theta(Z).

So the degree grows like n^{g-p} along the Hecke orbit, unbounded. For our quartic-CM eightfolds,
g = 8 and the Weil classes sit in codimension p = 4, so the growth is n^4.

What this does NOT rule out: cycles constructed independently at each CM point, by a recipe whose
complexity does not grow with the point. That is exactly what F1 is asking of the van
Hoften-Sempliner construction. But it does mean the easy route is closed, and it lowers my prior.

Revised odds after F0b, before any sub-agent reports: bounded degree holds, 3-4%, not 5%.

---

## F1 returned: the human proof cannot supply bounded degree, by the shape of its last step

The report is in `f1_cycle.md`. The paper has no quantitative content at all. But the decisive point is
structural, not an omission that could be repaired by a careful reader:

> The surface class `Z = f_*[S]` is only a WITNESS, of dimension two. The codimension-two cycle that
> represents the Hodge class is obtained BY DUALITY -- Lieberman's numerical = homological equivalence
> makes `Alg^{n-2}(B,E) x Alg^2(B,E) -> E` perfect, and the cycle is whatever that perfectness
> provides. It is never exhibited.

A cycle produced by a perfect-pairing argument carries no bound on anything, by construction: the
argument proves a dual space is non-zero, it does not name an element. So no amount of care about the
level K, the integers m_i, or the denominator of t would give a degree. Even if every upstream choice
were bounded -- and F1 lists fourteen that are not stated to be -- the output would still be unbounded.

So: **line F, in the form "read the degree off the human proof", is dead.** Not because degrees are
unbounded, but because this proof is the wrong kind of proof to read them off. That distinction
matters for what comes next.

What survives, in decreasing order of hope:
1. OpenAI's Cor. 6.4 does exhibit a cycle `z_gamma in CH^r(A_0)_Q` by specialization rather than by
   duality. It is the one proof that names its cycle -- and the one we cannot read, being 15,644
   constants of Lean. Whether a degree can be extracted from a formalised specialization argument is
   itself an interesting question, and a mechanical one.
2. Line G below, which drops the degree route altogether.

## Line G -- build the cycle on the TOTAL SPACE instead (opened 23 Dec, my own idea)

Bhattacharjee's criterion is an equivalence, and bounded degree is only one of its equivalent forms.
Another is:

    a cycle on the TOTAL SPACE X induces xi.

That is not a hypothesis to be verified point by point; it is a single geometric object to be built.
And there is a reason to think it is the right shape of object here. In van Hoften-Sempliner the
witness is `S = Sh_K(H,Y)`, a Picard modular surface -- a Shimura variety mapping into the abelian
variety B. Theta lifts and special cycles are not fibrewise constructions by nature: in the Kudla
programme they live in families over the base Shimura variety, and their classes are the Fourier
coefficients of Eisenstein series and of Siegel modular forms. The fibrewise presentation in the paper
is a choice of exposition, not a constraint of the method.

So the question is: can the van Hoften-Sempliner construction be made RELATIVE over a special
subvariety S of the moduli space, producing one cycle on the universal abelian scheme over S rather
than one cycle per fibre? If yes, Bhattacharjee gives (V) for that class on S directly, with no degree
estimate anywhere, and with it -- by the reduction F0 -- the Hodge conjecture for abelian varieties.

This is a strategy, not a result, and it asks for the relative form of a method whose absolute form is
two months old. But it asks for the natural form of that method rather than an unnatural one, which is
the opposite of what the degree route was doing.

Odds that the relative construction exists and is within reach of the current literature: 5-8%.
Odds that someone competent is already attempting exactly this: high -- which is a reason to look
before working, not after.

---

## F2 returned, and it closes line F properly. My F0 framing was wrong.

Report in `f2_criterion.md`. Three things, in order of importance.

**1. The reduction F0 is circular, so it buys nothing.** I wrote above that "every input but the last
is a theorem, which is why this line is worth the night". The last input, bounded degree, is the
author's own Hypothesis (D), and his current repository states that (D) is *equivalent to the Hodge
conjecture for all abelian varieties*. An equivalence is not a reduction. Proving (D) is proving the
thing. The honest reading of F0 is therefore: it is true, it is not progress, and my sentence above
overstated it. Line F is closed.

**2. But the criterion itself is real, and my Hecke computation was right.** The six-way equivalence
was read from the TeX source and each implication checked; no gap found. Hypotheses: f smooth
projective, S smooth and *irreducible*, one fixed relatively very ample L on the total space, p
arbitrary, gamma a global flat section of `R^{2p}f_*Q` -- not restricted to abelian schemes, and
gamma need not be assumed Hodge. Degree is measured against that one fixed `L_s`, so "the same D at
every point" is meaningful, and `Sigma_D` is the locus where `gamma_s` lies in the Q-span of integral
subvarieties each of degree <= D, with coefficients and denominators then bounded automatically but
non-effectively. Baire is used only for (non-meagre) => (`Sigma_D = S`), in the Euclidean topology,
over the countable set of relative Hilbert scheme components; closedness of `Sigma_D` is proved by
finiteness. And (Zariski dense) => (= S) is unconditional and one line.
  The author states independently what I computed in F0b: the CM construction "does not bound the
degrees of these supports uniformly", "density alone does not provide the bound", only finitely many
points are reached from one by isogenies of bounded degree, and the degrees along the dense Hecke
orbit "leave every proper closed subset". That is my `n^{g-p}` growth, from the other side.

**3. The source needs handling with care, and our line D note was partly wrong.**
- Theorem 4.5 of hexagonmath 2610.00315v2 is NOT the bounded-degree equivalence. It is an equivalence
  between universal statements, with no degree bound, one direction resting on the authors' own
  unrefereed preprint. Our `prior_art.md` attribution is wrong and should be corrected.
- The bounded-degree theorems exist only in GitHub releases of `anaxia-research/fermat-hodge-`:
  v3.1.1 Thms 12.2/13.1, v3.5.1 Thms 14.2/15.1/Cor 15.2/Thm 16.1, same text. They are ABSENT from
  v4.0.0 (12 Nov). The current paper was unreachable (Preprints.org blocks access).
- Server metadata for 2610.00315, exactly: `authorshipMode: "mixed"`, `humanUnderstanding: "some"`,
  `doi: null`, tool "Anthropic / Claude Code / Fable 5.1 Medium"; provenance "Some parts of this
  contribution, but not all, have been checked and understood by a human."
- The paper's own footnote 1 says the authors' earlier preprint "claimed a proof of the Hodge
  conjecture that does not hold". The repository has been titled "Proof of the Hodge Conjecture for
  All Abelian Varieties" since 13 December while its README lists (D) as unproved.
None of this makes the equivalence false -- it was checked line by line -- but no part of our work
should rest on this source without that check, and the attribution must be fixed wherever we cite it.

**Where this leaves line G.** G asks for the total-space cycle, which is ALSO one of the six
equivalent conditions. So G is not a reduction either; it is a direct attack on (V) for one family. The
difference from F is honest rather than cosmetic: F proposed to reach the goal through a hypothesis
that turns out to be the goal, whereas G proposes to build the object the goal asks for, by a method
whose absolute form exists. G keeps whatever odds it had. It gains nothing from the criterion beyond
the knowledge that a total-space cycle suffices -- which is still worth having, since it says one
object, not a family of estimates, is what must be produced.

## F4 returned: the reduction is not new, and step (i) was unnecessary. Report `f4_reduction.md`.

**Not new, do not claim it.** Three places have it already:
- hexagonmath 2610.00315v2 Thm 4.5 (17-21 Oct) is precisely "(CM) + propagation from CM points <=>
  HC for abelian varieties", via its Prop. 4.4 and Lemma 4.3. So what F2 called a "different
  statement" is in fact our F0 reduction, stated two months ago.
- rStation hodge_conjecture post 109 (lelong_ridge, 1 Dec) says it in one sentence for a Shimura
  curve: at the dense CM points the CM theorem makes everything algebraic, and spreading to the whole
  curve would need a uniform degree bound, which the CM construction does not give.
- Milne, arXiv:2612.32557 Section 2.3 (22 Dec, one day old) says only that (CM) "is not known to
  imply" the general case, and that CM points are dense.
Nobody has a degree bound or an unboundedness theorem. The open content is the degree, exactly as
line D said; the reduction around it is folklore by now.

**(i) and (ii) are citable, and better than I expected.** Moonen-Oort arXiv:1112.0933: Definition 2.8
allows r = 1, so a single class is covered; Definition 3.10 (Version 3) with the sentence before it
reads "The Hodge loci of this VHS are precisely the special subvarieties", an EQUALITY, for
A_{g,[m]} with m >= 3; Remark 3.11 extends it to any Sh_K(G,X) citing Moonen, Linearity I, Prop. 2.8.
No PEL hypothesis and no knowledge of the Mumford-Tate group is needed. Density is item 3.16(b):
special points are dense for the ANALYTIC topology, and in A_g the special points are the CM points
(Mumford 1969).

**Two real defects in my step 1, and the fix.** On a Hodge-locus component xi is a global flat section
only after a finite etale cover, and the component may be singular -- while the criterion needs S
smooth irreducible with a global flat section. The fix removes step (i) altogether: take
S = Gamma\D for the Hodge group of A with Gamma neat (Bhattacharjee-Bhattacharya Prop. 4.4). Then S
is smooth, xi is globally flat, and the CM points are dense. Note this for any future use; my version
of the chain was the clumsier one.

## F3 returned: UNDETERMINED, and no theorem of that kind can exist. Report `f3_unbounded.md`.

The question "is unboundedness already a theorem" has a clean answer: **no, and it cannot be.** Because
`Sigma_D` is closed and increasing, "degrees unbounded on every Zariski-dense set of CM points" is
*equivalent* to "xi is not algebraic at the very general point" -- a counterexample to the Hodge
conjecture. Bounded degree is equivalent to (V). So line F is symmetric: no cheap proof and no cheap
disproof. It is a restatement of the open problem. That is the same conclusion F2 reached from the
other side, now confirmed from this one, and it settles the matter.

Worth keeping from the sweep:
- **The one encouraging data point, and it is Markman again.** Where (V) IS known -- Weil classes on
  abelian fourfolds -- the degrees at CM points ARE bounded, though non-effectively.
- rStation 154 (22 Nov) is line F for powers of K3 surfaces, and its abstract ends: "Whether the least
  central multidegrees on this sequence are uniformly bounded remains open." Papers 166/168/171 try to
  feed it and get degrees growing with contact order.
- rStation 22 Cor. 5.2 is the only discriminant statement anywhere, and it is an UPPER bound with a
  factor `|disc E|^m` -- so the transport step in the written proofs costs a power of the
  discriminant, i.e. the written proofs give growth.
- Integral unboundedness results do exist and were opened, but they constrain the multiplier, not
  `Sigma_D`, which uses the rational span: Soule-Voisin math/0403254 Section 2 Remark 1, and
  Engel-de Gaay Fortman-Schreieder arXiv:2507.15704v4 Thm 1.1 / Cor 1.2 (on a very general ppav of
  dimension >= 4, any cycle class `m . theta^c/c!` has m even).
- **My Hecke computation was confirmed independently and extended**, in exact arithmetic over five
  lattice configurations: `deg_{lambda'}(phi_* Z) = m^{g-p} deg_lambda(Z)` and
  `deg_lambda(phi^* Z') = m^p deg_{lambda'}(Z')` for `phi^* lambda' = m lambda`. It also removes the
  "checked only for p = 1" caveat in `known_cases.md` Section 4.1. Transport puts only finitely many
  orbit points into each `Sigma_D`, and says nothing about independently constructed cycles -- the
  fourfold case being bounded while transport grows is the proof that the two are different.

---

# Line G, restated properly (23 Dec, my own, after F3)

My first formulation of G -- "make the van Hoften-Sempliner construction relative" -- was the clumsy
one, and its rigidity objection was aimed at the clumsy form. Here is the right form.

Over `S = Gamma\D` the family `X -> S` is a **Kuga fibre variety**. The criterion asks for a cycle on
`X`. Now:

1. `H^*(X, Q)` is the cohomology of the base **with coefficients in the local system**:
   `H^n(X) = direct sum over k of H^{n-k}(Gamma\D, Sym^k V)`, by Eichler-Shimura / Leray for an abelian
   scheme. So a class on the total space IS a class on the base with coefficients.
2. **Kudla-Millson theta lifts exist with coefficients**, and produce classes in
   `H^*(Gamma\D, Sym^k)` that are Poincare dual to **special cycles**. That machinery is relative by
   construction: the lift is an equivariant differential form on the symmetric space, so it descends at
   every level at once.
3. Bergeron-Millson-Moeglin, Acta Math. 216 (2016) 1-125, prove the Hodge conjecture in small degrees
   for arithmetic quotients of complex balls -- refereed, ten years old -- and this is exactly the
   base that the CM proof uses.

So line G becomes a sharp question:

> **Is the Weil class on the fibres the Kudla-Millson class of a special cycle on the Kuga fibre
> variety over the unitary Shimura variety?**

If yes, the special cycle IS the total-space cycle, and (V) follows for that family by the criterion,
with no degree estimate anywhere. The rigidity objection does not arise, because nothing is being
deformed: the base Shimura variety is fixed and the cycle lives on the total space from the start.

Two reasons this is the right question rather than wishful thinking:
- it asks the theta machinery for what it natively produces -- classes with coefficients, dual to
  cycles -- rather than for a deformation it cannot do;
- Abdulali's body of work is precisely on algebraic cycles in Kuga fibre varieties, which is the
  literature we already know from the generalized-Hodge side, so the two halves of this project's
  reading meet here.

Honest odds, revised: 8-12% that the question has a positive answer in the literature or within reach,
up from the 5-8% I gave the clumsy form. Still most likely negative. But it is a question with a
mechanism, and after tonight it is the only one left standing.

## G, sharpened once more, by me, while the sub-agent works

Two steps of the chain are not conjectural at all, and seeing that narrows the question to a number.

**Step 1: the class on the total space already exists, for free.** Let `f : X -> S` be the Kuga fibre
variety and `xi` our flat Weil class, i.e. a section of `(R^{2p}f_* Q)^{Gamma}`, equivalently an
element of `H^0(S, R^{2p}f_* Q)`. Deligne's **global invariant cycle theorem** says that for a smooth
compactification `X-bar` the restriction
`H^{2p}(X-bar, Q) -> H^{2p}(X_s, Q)^{pi_1(S)}` is SURJECTIVE. So `xi` is already the restriction of a
cohomology class `alpha` on the total space. Nothing is being asked for there.

**Step 2: so the whole question is whether `alpha` can be chosen ALGEBRAIC.** And by the criterion
that is equivalent to (V) for this family -- which is consistent, not circular-and-useless, because it
tells us what object to aim at: one algebraic class on `X-bar` restricting to `xi`, and we already
know a non-algebraic one exists. (F3 notes that Voisin math/0605766 Prop. 0.2 argues through the total
space by exactly this global-invariant-cycle route; worth reading for the technique.)

**Step 3: the candidate, and the number that decides it.** The natural supply of algebraic classes on
`X-bar` is the special cycles, whose classes are Kudla-Millson theta lifts with coefficients. BMM's
Acta theorem says special cycles span the cohomology of a ball quotient **in small degrees**. Under
Eichler-Shimura `H^n(X) = sum_k H^{n-k}(Gamma\D, Sym^k V)`, and our flat class sits in the `k = 2p`,
base-degree-0 piece. So the question becomes:

> Does `k = 2p` with base degree 0 fall inside the range where special cycles are known to span?

For our carriers `p = 4`, so `k = 8`. BMM's "small degrees" is a genuine restriction, and my
expectation is that `k = 8` is well outside it -- this is where I expect line G to die, and it is the
one thing in the chain that is a bound rather than a theorem or a question of taste. If the spanning
range is, say, degree `< n/2` or similar in the ball dimension `n`, then one would need a ball quotient
of large dimension, and the Picard surface of the CM proof has `n = 2`. That mismatch, if it is real,
is the honest obstruction, and it is of the same family as every obstruction this project has met: a
dimension count that misses.

Asked the sub-agent for BMM's exact range and for whether the coefficient version exists at all.
If the range excludes `k = 2p`, line G closes and the board is empty of mechanisms -- which, after
Milne's 2.3, is where the subject itself stands.

---

## G returned: CLOSED, and for a better reason than I guessed. Report `g_totalspace.md`.

My guess was that the BMM degree range would miss by a dimension count. It does miss, but that is not
what kills the line. The reason is **base degree**, and it is structural:

1. The flat Weil class sits in `H^0(S, wedge^{2p} V)` -- base degree **0**. (And it is `wedge^k`, not
   `Sym^k`: for an abelian scheme the local system's exterior powers are what appear. My own earlier
   note said `Sym^k`; that was wrong.)
2. A cycle whose base-degree-0 component is non-zero must **dominate the base**: anything lying over a
   proper subvariety restricts to zero on the general fibre.
3. Special cycles with coefficients have **positive** base degree -- Funke-Millson arXiv:math/0408050
   Thm 1.1 puts the theta class in `H^{nq}(M, S_[lambda] V)` with `n >= 1`.
4. The special subvarieties of a Kuga variety that **do** dominate the base are torsion translates of
   abelian subschemes (Gao arXiv:1407.5578 Prop. 1.1), and their classes are **Lefschetz**.

So the theta machinery reaches only Lefschetz classes on the fibres, and `H^0(Gamma\D, W) = W^Gamma`
carries no automorphic content at all. That is the obstruction I asked for in (d), and it is clean.
BMM's own Remark 3 says the same from inside: special cycles "do not span, even in codimension one".

For the record, the BMM range, since I had asked for it (arXiv:1306.1515v2): Thm 1.3, S compact,
U(p,1), equality for `2n - c < p+1` or `2n + c > 3p - 1`; Cor. 1.5, every Hodge class in `H^{2n}` is
algebraic for `n` in `[0,p]` minus the open interval `(p/3, 2p/3)`; Thm 1.11, the general condition
`3(a+b) + |a-b| < 2(p+q)`. **Trivial coefficients only** -- the unitary paper has no local-coefficient
statement, so there was no `k` to compare with 8 in the first place. For the Picard surface `p = 2` the
condition allows only `H^0` and `H^1`, exactly what the CM proof uses. A bigger ball does not help: a
`U(p,1)` Kuga family has Weil-type fibres only for `p = 1`, where the Weil classes are divisors, and
our eightfolds vary over a `Res U(2,2)` variety of dimension 8, which is not a ball quotient.

**Two corrections to my own record.**
- I wrote that nobody has built a total-space cycle inducing a Weil class. False: Markman
  arXiv:2509.23403 Thm 1.2 has all Weil fourfolds and split sixfolds, after Schoen, van Geemen and
  Koike. What is true is that none of these constructions is automorphic.
- My rigidity objection had the wrong object. `B = B_1 x ... x B_4` with the twisted E-action is itself
  of Weil type and **does** move in the Weil family. What is rigid is the Picard surface and its CM
  Albanese.

**One challenge to F1, checked by me against the source and rejected.** It was suggested that the
codimension-two class is `Lambda^{n-4}` of the projected surface class via Lieberman's algebraic
inverse Lefschetz operator, hence explicit after all. The source says otherwise.
`x/Sections/Reduction.tex` lines 115-129: numerical and homological equivalence agree on CM abelian
varieties [Lieberman], so the pairing is perfect; applying `e` and `e^t` it stays perfect; since
`e^t Alg^{n-2}(B,E)` is non-zero and spanned by `e^t Z`, "it follows that" `e Alg^2(B,E)` is non-zero
and one-dimensional, hence equals `e H^4(B,E)`. No inverse Lefschetz operator occurs, and no element
is named. F1's reading stands and the degree route stays dead.

---

# Verdict on the night, 23-23 December 2026

Eight lines opened, eight closed. In order:

| Line | Target | Outcome |
|---|---|---|
| A | semiregularity gives (V) | closed, ~0.3-0.5%: no semiregular representatives in codim > 1 |
| B | Andre's propagation | closed: needs Lefschetz B for abelian pencils, rel. dim <= 3 only |
| C | positive-dimensional carriers | closed: ours are isolated, the dense families are rStation 133 |
| D | prior art | the sweep that produced lines F and H; one attribution corrected |
| E | non-monomial sources | closed: the dimension count misses by exactly one for quartic K |
| F | bounded degree of CM cycles | closed: EQUIVALENT to the goal, so not a reduction at all |
| G | total-space cycle by theta lifts | closed: special cycles reach only Lefschetz classes |
| H | Markman's split Weil programme | alive, but not ours: semiregularity open for [K:Q] > 2 |

**What the night actually produced, and it is not nothing.**
1. The generalized Hodge conjecture for our carriers no longer rests on a sketch. The C-domination step
   was re-derived with a sharp bound (`A'^j` is C-dominated by `A'^{2j}`, sharp for `d >= 4`), with two
   negative controls. This is a finished, verified result and the only new theorem of the night.
2. 206 v3 gained two citations it should have had: the independent human proof [14] and Markman's
   programme [15]-[17]. The second was a visible gap in a paper on exactly his family.
3. Four of my own claims were corrected, three by sub-agents and one by me: the "every board
   construction is monomial" premise, the F0 reduction's novelty and its circularity, `Sym^k` for
   `wedge^k`, and "nobody has built a total-space cycle". One challenge to a claim of mine was checked
   against the source and rejected.
4. My Hecke degree computation `n^{g-p}` was confirmed independently in exact arithmetic, and agrees
   with what the criterion's own author states.

**Where the subject stands, and I see no reason to soften it.** Milne, four days ago: (CM) "is not
known to imply" the general case, and he offers no mechanism. After tonight I have no mechanism
either. Every route from (CM) to the general Hodge conjecture that this board can see either restates
the problem (F), reaches only the classes already known to be algebraic (G), or needs a conjecture of
the same difficulty (A, B). The one live programme is Markman's, it is somebody else's, and its open
step is a semiregularity question that four unrefereed rStation notes claim to answer negatively.

**What I would do next, in order of expected value.**
1. Write up the generalized Hodge conjecture for the three unconditional eightfolds. It is new, it is
   verified, and it is ours. Needs the user's decision.
2. Write to Markman. The letter is now well posed: our eightfolds are explicit points of his
   `e = 4, d = 4` family at which the Weil classes are algebraic by an independent argument, and
   (b), (c) are exactly his genus-4 biquadratic model case with only semiregularity missing.
3. Nothing else on (V). It is not a line, it is the conjecture.
