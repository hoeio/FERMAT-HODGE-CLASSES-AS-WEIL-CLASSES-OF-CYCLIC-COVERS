# Every route needs a relative cycle -- synthesis, 23 December 2026

*Title corrected 23 December, 19:32 KST. It read "All roads lead to semiregularity", which overstates
the case: semiregularity is the known general SUFFICIENT condition for a deforming class to stay
algebraic, not a necessary one. It can fail while the class stays algebraic, and neither the CM theorem
nor the Lefschetz (1,1) theorem uses it. What the reports below actually share is weaker and more
concrete: every route needs a cycle on a total space, relative to the base, and none of them supplies
one.*

Written after lines A-L closed. Every statement below is sourced; my own reasoning is marked.

## The new input of 11 December, read from the local source

`<local clone of openai/math>/preprints/The-Mumford-Tate-conjecture-for-abelian-varieties-December-11-2026`.
Abstract, verbatim from `build/main.tex`:

> "We prove the Mumford--Tate conjecture for abelian varieties over number fields at every prime. For
> such an abelian variety A, the full period matrix of H^1(A) has transcendence degree over the
> algebraic numbers equal to the dimension of the Mumford--Tate group of A. By specialization and
> Jossen's reduction to the abelian case we obtain the conjecture for 1-motives over finitely
> generated subfields of C."

Theorem `thm:mt`: for every abelian variety `A` over a number field `F` and every prime `ell`,
`G_ell = MT(A)_{Q_ell}` inside `GL(W_{Q_ell})`. The proof interpolates at Hecke points. Deligne's
absolute Hodge theorem gives the easy inclusion.

The 11 December batch is twelve papers and is a transcendence and arithmetic batch -- abc, Schanuel,
the p-adic Schanuel conjecture, the extended Riemann hypothesis for Dedekind zeta functions, Vojta and
strong Bombieri-Lang, Leopoldt and Gross-Kuzmin, effective Zilber-Pink for mixed Shimura varieties,
monodromy and algebraic relations among periods, arithmetic tensor geometry, adelic comparison, and
algebraic independence of odd zeta values.

**A correction to a claim reported to us.** The Mumford-Tate paper mentions the Hodge conjecture zero
times. "Adelic comparison for tensors and Hodge filtrations" is a heights-and-periods paper whose
"Hodge filtrations" are those of polarized integral variations of weight zero on punctured lines; it
mentions the Hodge conjecture zero times and absolute Hodge zero times. So the two hexagonmath
postings (2612.01812, 2612.01938) that claim, on the strength of this batch, that all Hodge classes
are absolute Hodge are not supported by the batch. Nothing in it concerns algebraic cycles.

## What Mumford-Tate does change

For `A` over a number field, the Tate classes in `H^{2p}(A_{F-bar}, Q_ell(p))` are the Galois
invariants, equal after a finite extension of `F` to the `G_ell`-invariants; `MT(A)`-invariants in that
space are by definition the Hodge classes. So `G_ell = MT(A)_{Q_ell}` gives

> **Tate classes = Hodge classes tensor `Q_ell`**, hence
> **the Hodge conjecture for abelian varieties over number fields is EQUIVALENT to the Tate conjecture
> for abelian varieties over number fields.**

The implication is classical. (My deduction from the definitions; a second session then found it in
print -- Tankeev 2003, proof of Thm 11.8, p. 632: "the geometric analogue of the Mumford-Tate conjecture
holds. In particular, the Hodge conjecture for X_0-eta-bar is equivalent to the geometric analogue of
the Tate conjecture for X_eta.")

**What is NOT established is the hypothesis.** An earlier draft of this file said "its hypothesis is now
a theorem" and listed Mumford-Tate with four others as "now theorems". That is wrong on the evidence we
have. Mumford-Tate for abelian varieties is *claimed* in an OpenAI preprint of 11 December 2026 whose
proof we have not read, and the abelian-variety statement is outside the repository's own checked
statements. `lean/docs/382.md` of that repository (commit d8a83e95f), verbatim, retrieved and checked
here: "The Comparator statements do not cover the papers' general tensor bounds, adelic comparison of
Hodge filtrations, monodromy theorem for period relations, or the Mumford-Tate conjecture for abelian
varieties." Lean files do exist under `OAI/NumberTheory/Transcendence/MumfordTate/` and
`formalization.yaml` lists the paper, but we did not determine what they prove. Contrast the CM theorem,
which was built and statement-checked on this machine. So Mumford-Tate here has strictly weaker standing
than the other four.

**And the equivalence is over number fields only.** Granted MT, Hodge <=> Tate for abelian varieties over
number fields -- and the connected-monodromy caveat means only after the finite extension that makes
`G_ell` connected. Getting from there to all complex abelian varieties is not free, and it is the same
countability gap as everywhere else on this board: spread a complex `A` into a family over a base `S`
defined over a number field; the Hodge conjecture at every `Q-bar`-point of `S` puts each such point in
some `Sigma_D`, but countably many points and countably many `Sigma_D` force no single `Sigma_D` to be
all of `S`. Voisin's Prop. 0.2 does pass from `Q-bar` to `C`, but through a smooth completion of the
total space, which is not abelian, so it needs the Hodge conjecture for a variety outside the class.
(Second session's argument; I agree with it. Line J reaches `C` only because its hypothesis quantifies
over all p-adic integer rings, not only those coming from number fields.)

## Why that does not break the wall, and where the wall is

The Tate side has one tool the Hodge side lacks: reduction mod `p`.
- The **full** Tate conjecture for abelian varieties over finite fields is a theorem -- Milne 1999a,b,
  unconditional since October 2026 (Milne arXiv:2612.32557, Section 3 and its table).
- So for `A/F` with good reduction at `v`, a Tate class reduces to a Tate class on `A_0/F_q`, which IS
  the class of an algebraic cycle `z_0`.
- What is missing is that `z_0` lift, i.e. that specialization `CH^p(A) -> CH^p(A_0)` hit it.

And that is where OpenAI's rationality proof operates -- but only for divisors. Milne 1.7, verbatim:
"an induction argument shows that it suffices to lift enough divisors (not Lefschetz classes)", and
"lifting a divisor class is much the same as lifting an endomorphism", via
`NS(A)_Q = {u in End^0(A) : u^dagger = u}`. The lifting input is Kisin-Zhou 2025 Theorem 2.2.7
(arXiv:2505.02165), used by Madapusi 2026. **For a general cycle no lifting criterion is available; the
only general sufficient one anyone has is semiregularity.**

## The map: five routes, one common point

(Not five *independent* routes. F and L are each equivalent to the target -- F for the family in
question, L by Tankeev 2008 Thm 2.1 -- so they are restatements, and their agreeing with the others is
not independent evidence. G is not an equivalence either: it excludes one construction, special cycles.
What the table records is where each route stops, not five confirmations of one diagnosis.)

| Route | Where it was closed | What it turned out to need |
|---|---|---|
| F: bounded degree of the CM cycles | `PLAN_F.md` | equivalent to (V), i.e. to the goal; author's own Hypothesis (D) |
| G: total-space cycle by theta lifts | `g_totalspace.md` | special cycles dominating the base are Lefschetz (Gao Prop. 1.1); theta classes have positive base degree (Funke-Millson Thm 1.1) |
| L: conjecture B for abelian pencils | `l_lefschetz_pencils.md` | **Tankeev 2008 Thm 2.1: EQUIVALENT to the Hodge conjecture for all complex abelian varieties**; the single missing object is one Hodge class `alpha_i` in `H^0(C,R^i) (x) H^0(C,R^i)`, Tankeev 2003 Thm 10.1 |
| J: p-adic variational (Fontaine-Messing) | `j_padic_variational.md` | the lift produced is pro-, an element of `lim K_0(X_n)`, not a coherent object, so Grothendieck existence does not apply; and lifting objects needs semiregularity |
| MT + Tate | this file | lifting a cycle from the special fibre -- no general criterion but semiregularity; and the equivalence is over number fields only |

**All five stop at the same step.** The open question of the whole subject, at mechanism level, is:

> when does a cohomology class that remains Hodge (or Tate) along a deformation lift to an algebraic
> cycle?

Bloch's semiregularity is the only general *sufficient* answer anyone has, and Buchweitz-Flenner is its
modern form. It is not known to be necessary, and in the cases that are proved -- Lefschetz (1,1), the CM
theorem -- it is not what does the work.
The sharpest open instance on the board is **Markman's Question 11.4** (arXiv:2509.23403, Section 11):
whether his semiregularity theorem survives when `sigma_E` is injective only on the image of
`HH^2(Y) -> Ext^2(E,E)`. His Section 12 makes the route to `dim >= 8` depend on a yes.

That is why line K -- the assessment of the five unrefereed manuscripts claiming to block exactly that
step -- is the decisive line, and it is now asking a sharper question than it was given.

**And this is where the project holds something the literature does not: see `anchor_reduction.md`.**
Papers 201/206 give an explicit eightfold of split Weil type for `K = Q(sqrt 33, sqrt -3)` and
`K = Q(sqrt 21, sqrt -3)` on which the Weil classes ARE algebraic, unconditionally and with no
deformation theory. Because the bounded-degree locus is Zariski closed and the Shimura variety is
irreducible, a Euclidean germ around that one point would give `(V)` on the whole family. So for those
two carriers the remaining gap is not a general theorem but one explicit question on one explicit
eightfold: **is there any perfect complex on `A_0` with the Chern character of the Weil class whose
Buchweitz-Flenner obstruction map is injective?** (I wrote here that the anchor is a K-theory class with
minus signs, not a subvariety. Withdrawn 23:02: the signs are notation, and a reduced effective `Z` with
`[Z] = w + N h^2` exists by linkage, so Bloch's subscheme form applies too; nobody has `Z` explicitly. See the
last section of `anchor_reduction.md`.) Lines K and M were both re-pointed at this. Status at 23:00: the chi
window is closed by proof (`p_window_proof.md`); the weak criterion of Markman's Question 11.4 is, for every
flat `ch` of maximal rank, first-order lifting along the family (`q_xi_eightfold.md`), so it helps only if
Q11.4 holds.

## Why the motivic routes may all have stopped: a strong hypothesis, not yet an explanation

*From the second session's line O (`o_abelian_type.md`), checked by it in exact arithmetic with five
controls; I have not re-run the check.* Lieberman's theorem, Milne's now-unconditional standard
conjectures, Andre's cycles modelled on `Ab`, and the CM theorem all live in the category of motives of
**abelian type**. For Kuga-Sato varieties, and for any total space whose cohomology contains a piece
`H^1(C, V)` with Lie-weights outside `{-1,0,1}`, `h(X)` is NOT of abelian type: if it were, the Hodge
cocharacter would act on `Lie MT` with weights in
`{-1,0,1}` (all that `End(H^1)` allows), but for the universal elliptic curve `H^1(C, Sym^k V)` carries a
weight-`(k+2)` cusp-form motive with Hodge types `(k+1,0)` and `(0,k+1)`, i.e. weights `+-(k+1)`, outside
the range for every `k >= 1` and every non-CM form. Controls that must NOT fire, and do not: `End(H^1(A))`,
K3 type of rank 3, 5 and 22 (so this is not a level test and does not fire on Kuga-Satake), weight-2
newforms; one that must fire, and does: weight 2 with `h^{2,0} = 2`.

So Kuga-Sato above relative dimension 1 is outside the abelian-type category.

**Corrected 23 December 2026, 20:38 KST, at the second session's own request.** An earlier version of this
paragraph said "the total space of an abelian pencil is the first object in the chain that is NOT of
abelian type" and that this was "a single reason why lines B, I and L all stopped". **That was false as
stated.** Counterexample: an elliptic K3 surface `S -> P^1` is non-isotrivial and of abelian type
(Kuga-Satake), and so is `S x B -> P^1` for any abelian variety `B`, in every dimension. The second session
caught this in its own remark and corrected its file; the overstatement had been copied here.

What is true is the conditional statement above. **What is open is whether the pencils that lines B, I and
L actually need -- families of Weil-type abelian varieties over Shimura curves -- have pieces `H^1(C, V)`
with Lie-weights outside `{-1,0,1}`.** That turns on the Mumford-Tate groups of those pieces. It is
plausible for automorphic `V`, not shown. Until it is, "one reason why B, I and L stopped" is a strong
hypothesis, and its prediction that any live mechanism is non-motivic is a hypothesis too. That lines K
and M are both non-motivic is consistent with it, not evidence for it.

**And the conditional statement itself carries a hypothesis.** The lower bound on `MT` that the weight test
needs cannot come from big monodromy plus Deligne's normality theorem -- I suggested that, and it was wrong:
those bound the generic `MT` of the FIBRES of `V`, not `MT(H^1(C, V))`, which is one fixed Hodge structure
that nothing varies (the second session's correction). For Kuga-Sato the input is "`f` non-CM implies
`MT(V_f)` is not a torus", whose obvious proof runs through Ribet or Momose on the Galois side and would
need absolute Hodge or Mumford-Tate for `M_f` to cross to the Hodge side. Whether it is unconditional is
being checked (with Gordon, Trans. AMS c. 1993, on the Hodge structure of Kuga fibre varieties). **Until
then every "not of abelian type" verdict here carries the explicit hypothesis "`MT(V_f)` is not a torus for
non-CM `f`".**

**Prior-art check, 20:50 KST (second session; a agent wrote `o_prior_art_weil_T.md` and the session
checked its quotations).** Three things change the statement.

1. **The conditional statement is classical.** Milne 1994, Prop. 1.12, Thm 1.27, Cor. 1.35; Totaro
   arXiv:1402.3666 Thm 4.1, whose Cor. 4.2 is exactly the `V_f` row: "weight `w >= 2`, Hodge numbers
   `(n,0,...,0,n)`, not CM => not in the subcategory generated by curves". So the weight test checks a
   known theorem; it is not ours.
2. **The hypothesis attached above is a known open problem.** Totaro Section 1: "non-CM `f` => `V_f` not
   CM" follows from Hodge => absolute Hodge, and "without conjectures, it is an attractive problem, not
   addressed here". So the statement **"the HODGE STRUCTURE `H^*(X)` is not of abelian type" is conditional.**
3. **The MOTIVE-level statement is unconditional, and it is the one Lieberman's route needs.** Suppose `M_f`
   were a motive of abelian type. Then its Hodge classes are absolute Hodge (Deligne; Andre for motives of
   abelian type). If `V_f` were CM, the CM field of full degree in `End(V_f)` would consist of absolute
   Hodge classes, hence act on the `ell`-adic realization commuting with an open subgroup of Galois, making
   `rho_f` abelian on that subgroup -- contradicting Ribet for non-CM `f`. If `V_f` is not CM, Totaro
   Cor. 4.2 applies. Either way `M_f` is not of abelian type. [The agent derived this, the second session
   re-derived it independently, and I checked each step; none of us found it in print, which is not the
   same as its not being there.]

So the corrected wording: **`h(X)` is not a MOTIVE of abelian type, unconditionally; that its Hodge
structure is not of abelian type is conditional on Hodge => absolute Hodge (Totaro Section 1).** Since
Lieberman, Andre's cycles modelled on `Ab` and the CM theorem act on motives, the motive-level statement is
the relevant one.

4. **Being blocked for abelian-type methods is not being open.** Gordon, Trans. AMS 336 (1993) 933-947
   (abstract only), proves the Hodge conjecture and the generalized Hodge conjecture for Kuga-Sato
   varieties. So Kuga-Sato is a case where the abelian-type route fails and the conjecture is nonetheless
   known, by other means. That is a reason to read Gordon's method next, not a reason for pessimism.

It also closes line O: "finite-dimensional => hom = num" is not a theorem (only nilpotence of the
numerically trivial ideal -- Andre, Bourbaki 929 Thm 3.14; Andre-Kahn 9.1.14, 9.2.2; and the decisive
control is that abelian varieties in characteristic `p` are finite-dimensional while `hom = num` is still
open there). Wildeshaus arXiv:1211.5327 p. 8 says it of Kuga families in as many words: "finite
dimensionality alone does not seem to formally imply the conjecture, we need to invoke Lieberman's
result". And the reduction line O was built on is Abdulali 1994 Main Theorem 6.1(b) with Remark 5.4, not
ours.

## What is NOT the obstruction, established tonight

- Not the degree of the cycles -- but the wording of an earlier draft of this line was too strong, and
  a peer session caught it. What `f3_unbounded.md` supports is: because `Sigma_D` is closed and
  increasing, a theorem in EITHER direction would settle (V) for that family, so no such theorem can be
  had without settling the conjecture itself. It is not that such a theorem cannot exist; it is that it
  is not a shortcut to anything.
- Not the field degree as such: the generalized Hodge conjecture goes through for our quartic and octic
  carriers once C-domination is proved, which it now is (`cdomination.md`).
- Not the lack of a total-space cohomology class: Deligne's global invariant cycle theorem supplies one
  for free; only its algebraicity is at stake.
- Not the Lefschetz standard conjecture for abelian varieties, nor the Hodge standard conjecture, nor
  the Tate conjecture over finite fields, nor Milne's rationality conjecture. Those four are theorems and
  none of them suffices. Mumford-Tate, if the 11 December preprint is right, would be a fifth, and it
  does not suffice either -- see the caveats above on its standing and on the field of definition.

## Where the semiregularity line for our carriers ends (23 December 2026, 23:11 KST)

Results of the evening, each rerun in the main session (`anchor_reduction.md`, last six sections):

1. The chi window on Markman's fourfold is closed by proof for all three carriers on every lattice
   (`p_window_proof.md`); glue in `H^4` and `H^8` weakens no bound (`o_glue.md`).
2. On our eightfolds `rank Xi <= 112 < 120` for every flat `ch` (Griffiths transversality); so Markman's weak
   criterion is exactly first-order lifting along the 8-dim Weil family, and it helps only if his Question
   11.4 holds (`q_xi_eightfold.md`). The §12 secant objects fail it (rStation 37 Cor. G′, confirmed
   independently; also proved by Bhattacharjee–Bhattacharya).
3. The anchor is not intrinsically a K-theory class: a reduced effective `Z` with `[Z] = w + N h^2` exists by
   linkage (`q_anchor_cycles.md`), and its `ch` lies in the gap left by Bhattacharjee–Bhattacharya's no-go.
4. No explicit such `Z` is available: everything built from curves is Lefschetz (folklore), so `w` enters only
   through a branched cover of Fermat surfaces whose singularities nobody knows; neither Bloch's map nor Ran's
   map-semiregularity is computable for it (`q_explicit_Z.md`).

So the line ends at a reformulation: **(V) for the quartic-K Weil families through our carriers would follow
from full semiregularity of `O_Z` for one effective `Z ⊂ A′` with `[Z] = w + N h^2`, and no such `Z` is known
explicitly.** Nothing here is a new theorem; the value is a map of which tools are excluded and why. The one
open question on this line that is finite and decisive is whether rStation 51's counterexample to Question
11.4 is correct.
