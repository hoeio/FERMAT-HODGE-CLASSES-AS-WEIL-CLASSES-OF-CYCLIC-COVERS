# Milne, "On the Hodge, Tate, and standard conjectures for abelian varieties"

arXiv:2612.32557v1, posted 19 December 2026, dated 22 December, 12 pages. Expanded notes for a talk at
Michigan, Ann Arbor, 5 November 2026; an earlier version was hexagon:2611.00244. Dedicated to the
memory of John Tate. I read the whole text myself from the arXiv PDF.

## What it is

A report on OpenAI's two October releases -- the rationality conjecture and the rational Hodge
conjecture for CM abelian varieties -- placing them in context, and drawing the consequences.

## The consequences Milne draws, and their status

His own table (Section 3) now reads, for general abelian varieties:
- Hodge 1950: CM abelian varieties, 2026 (OpenAI).
- Tate 1963: all abelian varieties over finite fields, 1999 (Milne) -- **previously conditional on the
  Hodge conjecture for CM abelian varieties, now unconditional**.
- Grothendieck 1968 (standard conjecture of Hodge type): all abelian varieties, 2002 (Milne) --
  **likewise previously conditional, now unconditional**.
Plus: the Langlands-Rapoport conjecture for the simple PEL Shimura varieties that Langlands and
Rapoport treated in 1987 under three hypotheses, all three of which are now theorems (Section 3.13);
and the rationality of Frobenius conjugacy classes in the Mumford-Tate group (Section 1.13).

**This does NOT revive line B.** Milne's Lefschetz-type statement (2.6, 3.4) is for an abelian variety
itself -- `L^{g-2r} : D^r(A) -> D^{g-r}(A)` -- which was already Lieberman's. What Andre's route needs
is conjecture B for the TOTAL SPACE of an abelian pencil, a Kuga fibre variety, which is not an
abelian variety and is not covered by anything in this paper. Line B stays closed. (Worth a separate
look: Abdulali has a body of work on algebraic cycles in Kuga fibre varieties, and we already know
that literature from the generalized-Hodge work. But even a revived line B only gives
(V) ==> HC, and (V) is precisely what we do not have, so it would not be progress.)

## Milne on our actual question, verbatim (2.3)

> "The Hodge conjecture for CM abelian varieties is not known to imply the Hodge conjecture for all
> abelian varieties, but it is evidence for it. The CM-points are dense in the moduli space of abelian
> varieties. If the space of algebraic classes differs from the space of Hodge classes at some point,
> it would be surprising if this did not persist over a CM point."

So the leading authority, four days ago, states the gap exactly where our lines A-F found it, and
offers no mechanism for closing it. That is a sanity check on the whole night: we have not been
missing a known bridge.

## THE ITEM THAT MATTERS FOR OUR OWN PAPERS -- footnote 8, verbatim

> "In his 2026 ICM talk, Markman presented a general strategy for proving the algebraicity of the Weil
> classes on abelian varieties of **split Weil type**. This would imply OpenAI's result and be much
> stronger."

Split Weil type is exactly the subject of our 201 and 206: three quartic-CM eightfolds of split Weil
type, the sixteenfold of xi_55, the twenty-fourfold of xi_68. If Markman's strategy goes through it
subsumes (CM) and gives our carriers unconditionally rather than conditionally. We need to know what
the strategy is. We had already identified Markman as the right correspondent and drafted a January
reminder; this raises its priority sharply. Opened as line H.

## One more lead, for line G

Milne says van Hoften-Sempliner draw on **Bergeron, Millson and Moeglin, "The Hodge conjecture and
arithmetic quotients of complex balls", Acta Math. 216 (2016) 1-125** -- which "proves the Hodge
conjecture in small degrees for some arithmetic quotients of complex balls". That is a refereed Acta
paper in which cycles ON A SHIMURA VARIETY represent cohomology classes, by special cycles. Line G's
literature base is therefore better than I assumed when I opened it: the relative-by-nature machinery
is not two months old, it is ten years old and refereed. Noted for `g_totalspace.md`.

## Other details worth keeping

- The rationality conjecture's proof route (1.6-1.10): lift `(A_0, gamma_0, delta)` to characteristic
  zero; it suffices to lift divisors, not Lefschetz classes, and a divisor class is much the same as an
  endomorphism via `NS(A)_Q = {u in End^0(A) : u^dagger = u}`. OpenAI's choice of the set S of
  Lefschetz classes is `{D_u^r . xi^{g-2r} : u invertible in U}` with
  `U = {u in End^0(A_0) : u = u^dagger, ue = e-bar u for all e in E}`. Given S, "it only takes a page"
  for condition (a) and a couple of pages to get (b) from Kisin-Zhou's lifting theorem
  (arXiv:2505.02165, Thm 2.2.7). See Madapusi, hexagon:2610.00226v1.
- Hazama's reduction (2.5) is to codimension 2 and is combinatorial, via the CM abelian variety
  `A(S,S^+)` built from the connected regions of `R^m` minus the coordinate hyperplanes.
- The Picard surface in 2.7 has signature (2,1) at one embedding and (3,0) at the others, matching
  what `f1_cycle.md` read off the source. Milne adds that the proof in fact works with a CM abelian
  variety of Weil type, "as in (c) of the proof of Proposition 5.1, Deligne 1982".
- Milne's own remark on the expert he asked in July who said nobody had serious ideas for approaching
  the rationality conjecture, and who "three months later was kicking himself".
