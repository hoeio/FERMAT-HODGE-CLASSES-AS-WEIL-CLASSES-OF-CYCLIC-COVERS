# Overnight run, 23-23 December 2026: the variational statement (V)

Target: candidate 3 of `bridge/scouting/report.md`, the only remaining problem with real leverage.
The CM theorem gives base points; what is missing is propagation from a point to a family:

> (V) Let S be a connected Shimura variety of Hodge type, f: A^n -> S a fibre power of its abelian
> scheme, xi a flat section of R^{2p}f_* Q(p) of type (p,p) at every point. If xi_s is algebraic at one
> point then xi_t is algebraic at every point.

(CM) + (V) => Hodge conjecture for all abelian varieties. Odds of progress: 1-2% (scout's estimate, which
I share). Everything below is to be judged against that.

Four lines, run in parallel, each with its own report in this directory:
- A `known_cases.md` — what is actually proved about the algebraic locus in a family: semiregularity
  (Bloch), Buchweitz-Flenner, Maulik-Poonen style arguments, and any proved case of (V) for abelian schemes.
- B `andre_route.md` — Andre 1996: Lefschetz standard conjecture for total spaces of abelian schemes over
  curves => Hodge conjecture for abelian varieties. Check it, and what (CM) adds.
- C `positive_dimensional.md` — our own leverage: we hold points of the 8-dimensional quartic-CM locus and of
  the 16-dimensional octic one where the Weil classes are algebraic. Is a positive-dimensional statement
  reachable, short of dominance (which dimension counts block)?
- D `prior_art.md` — the literature gap: hexagonmath.org, van Hoften-Sempliner, Madapusi, and prior art on (V).

Rules for every agent: say plainly when a line is dead; a short negative report is a good outcome;
quote sources rather than paraphrase; separate "proved in a text I opened" from "from memory".

## Line E, added 23 December 18:40, in response to line C's interim finding

Line C established (from sources it opened) that Severn's whole-locus results for imaginary quadratic Weil
sixfolds work by dominance plus Baire category: a submersion onto the locus at one member puts a Euclidean-open
subset of the locus inside the algebraic locus, which is a countable union of closed subvarieties, so by Baire
one of them is everything. Without dominance there is nothing to spread, and our own examples are isolated
points, which are meagre. Severn's scope section excludes monomial representations for n >= 4 by dimension, and
OUR constructions are monomial (determinant lines of character spaces). [CORRECTED 23 Dec: the premise below was
wrong. The board's *dominant* families are not monomial -- G_34 of rStation 56, <W(E_8),i> of 66/67, G_31/G_24/G_29
of 58, G_27 of 57/68 are primitive reflection groups, hence non-monomial. See nonmonomial.md.]

Line E therefore asks the one question this leaves: can a non-monomial source dominate? Report in
`nonmonomial.md`. Expected answer is an obstruction, but the question appears not to have been asked.
[CLOSED 23 Dec, negative. The obstruction is neither the endomorphism algebra nor the signature but the same
dimension count, in the form s-3 >= r*m^2/4: for quartic CM K and the 8-dimensional locus every candidate misses
by exactly one (G_27 gives 7 of 8), and none of the candidate fields is one of ours. Odds that a non-monomial
source dominates an uncovered locus: under 2%. Full report nonmonomial.md, counts in e_count.py.]
