# The anchor reduction: what this project has that the literature does not

23 December 2026, 19:40 KST. Mine, written after lines A-L closed, from this project's own files; the
three literature inputs it leans on are marked and were each read earlier in this project (not
re-opened tonight). Nothing here is new mathematics; it is a reorganisation that makes the remaining gap
one explicit computation instead of a general theorem, and it is worth stating plainly because the
synthesis file was obscuring it.

## The asset

Papers 201/206 prove, unconditionally and with no deformation theory, that there is an explicit
polarized abelian eightfold `A_0` of split Weil type with multiplication by `K`, for

- `K = Q(sqrt 33, sqrt -3)` (degree 33 and 66 characters), and
- `K = Q(sqrt 21, sqrt -3)` (degree 84, conditional on the block argument),

on which **the Weil classes are algebraic** -- by Shioda's classes or the cubic fourfold, pulled back and
pushed forward along one explicit correspondence (`REPORT_before_v3_drafts.md` section 5). These are
exactly the fields of Markman's section 11.2.1, where his paper leaves algebraicity open, and by his
Lemma 9.2.3 each eightfold is isogenous to a member of his family.

So on the Shimura variety `S` parametrising eightfolds of split Weil type for `K`, with its flat Weil
class `xi`, **we hold a point `s_0` with an explicit algebraic cycle `Z_0` representing `xi_{s_0}`.**
Line C established that this is an isolated point of what we hold: no positive-dimensional sublocus.

## The reduction

Write `Sigma_D` for the locus of `s` in `S` at which `N xi_s` is the class of a cycle of degree at most
`D`, some `N`. Three inputs, all already in this project's files:

1. `Sigma_D` is Zariski CLOSED (Bhattacharjee v3.1.1 Thm 12.2; read and proof-checked in
   `prior_art.md` section 3, re-derived in `f3_unbounded.md` line 43: for fixed degree the condition is
   closed because the relevant Hilbert/Chow components are proper).
2. Some `Sigma_D` Zariski dense `<=>` `Sigma_D = S` `<=>` `Sigma = S`, i.e. `(V)` for `(S, xi)`
   (Bhattacharjee v3.1.1 Thm 13.1/14.2, same source; `f2_criterion.md` items (3) and (4)).
3. `S` is irreducible on the component containing `s_0` (Shimura variety for `SU(V, phi)`), and in an
   irreducible complex variety a Euclidean-open subset is Zariski dense.

Hence, since a flat family of cycles over a connected base has constant degree and constant class:

> **If `Z_0` deforms, as an algebraic cycle, over ANY Euclidean neighbourhood of `s_0` in `S`, then the
> Weil classes are algebraic on EVERY eightfold of split Weil type for `K`.**

A germ suffices. This is the same as `f3_unbounded.md` line 215 -- "`Sigma_D` contains every
positive-dimensional sublocus on which `(V)` is known" -- read in the direction that uses what we have.

## What that buys, and what it does not

It does not weaken the obstruction; it localises it. The gap for `(b)` and `(c)` is now exactly:

> ~~**is our explicit `Z_0` semiregular at `s_0`?**~~ -- **not well posed; corrected below.** The right
> question is whether SOME perfect complex with the right Chern character is semiregular at `s_0`.

-- one semiregularity map for one cycle we constructed ourselves, not Markman's general theorem for
`dim X <= 3`, and not a statement about all abelian varieties. Bloch's theorem then gives the germ,
because the Hodge locus of `xi` is all of `S` (the class is flat on the whole Weil-type family), so there
is no Hodge-locus condition to impose: semiregularity alone yields the deformation over the germ.

Dimensions do not forbid it. [Corrected 19:51 KST: I first wrote `p = 4` here. The Weil classes of our
eightfolds are `W_K = wedge^4_K H^1 in H^4` (paper 201, Theorem 5: `dim_K H^1 = 4`; NOT Theorem 2, which
is the octic sixteenfold -- my mis-citation, caught by the second session), so they are in CODIMENSION 2, `p = 2`,
the classical range of semiregularity. The count below is redone for `p = 2`.] Bloch's map would be
`H^1(Z, N_{Z/A}) -> H^3(A, Omega^1_A)`, and the target has dimension `8 x 56 = 448`; nothing is
numerically squeezed. [Mine, a count only -- it shows the question is not vacuous, not that the answer is
yes. And see the correction: for us it is the Buchweitz-Flenner map that matters, not this one.]

## The two cheap routes to a germ are closed, for a reason worth recording

A cycle can deform for free when it is cut out by objects that deform for free. Both such shapes are
excluded here by construction, not by ignorance:

- **A complete intersection of divisors.** If `Z_0` were one, its class would be a product of divisor
  classes, i.e. a Lefschetz class. The eigenvalue-pair test of `weil_quartic_check.py` was run precisely
  to exclude that ("none at 331, 661, 991, 1321" for degree 33, and so on): where two Frobenius
  eigenvalues of the rank-4 part multiply to `p` times a root of unity at every prime, the endomorphism
  algebra is larger than `K` and the Weil class IS a product of divisor classes -- the trivial instance,
  which the test finds in four rows and rejects in ours.
- **A translate of an abelian subvariety.** Those classes are Lefschetz too (Gao arXiv:1407.5578
  Prop. 1.1 is the family version of this, used to close line G).

So the construction that gives us the anchor is the same construction that denies us a free germ. That is
not a coincidence and it should temper any optimism: `Z_0` is a push-forward along a correspondence that
exists only at `s_0`.

## Consequence for the lines still running

- **Line K** (the five unrefereed manuscripts claiming negative results on semiregular representatives on
  abelian varieties: rStation 37, 127, 131, 51, 130) is now the decisive line, not merely the most
  informative. One of them -- per `prior_art.md` line 273 -- is reported to contain "Lemma 10.6: direct
  sums are never semiregular". Our `Z_0` is a push-forward of a sum of Shioda blocks, so if that lemma is
  correct and applies, it kills the anchor route for our cycle specifically, and the honest conclusion is
  that a different representative of the same class would be needed. **That is the single most important
  thing for line K to check: not whether the manuscripts are right in general, but whether their
  negative results apply to a push-forward of Shioda's classes along our correspondence.** I have sent
  this to the line K agent.
- **Line M** (why Markman's semiregularity step needs `dim X <= 3`) is the other half: if his obstruction
  at `dim X = 4` is the same `Ext^2` injectivity that our `Z_0` would have to satisfy, the two lines meet
  at one computation.

## Honest odds

Unchanged by this note, because nothing was proved: `(V)` for our carriers by this route remains the
`~0.3-0.5%` that line A gave it. What changes is the shape of the remaining work -- a single explicit
semiregularity computation on a cycle we own -- and that is worth more than a smaller number on a vaguer
statement. If line K reports that the negative results do not reach our representative, this is where I
would spend the rest of the night.


## Correction, 19:43 KST, same evening: the anchor is a K-theory class, not a subvariety

*Withdrawn 23:02 KST, see "The minus signs are notation" at the end: the reason given here is wrong, and an
effective subscheme carrying the Weil class exists.*

I wrote the above and then read our own Theorem 5 again. **The anchor is not an effective cycle.** Paper
201 section 4 proves algebraicity through an identity in the character group
`Z[Z/m \ {0}]/([x]+[-x])`, and the identities carry MINUS SIGNS -- verbatim from the paper, for the
`m = 66` carrier:

    [a] = [1,25,44,62] - [2,33,35,62] + [2,37,44,49] - [11,33,44,44]

and likewise `[a] = [1,42,43,82] + [2,25,67,74] - [5,42,47,74]` at `m = 84` and
`[a] = [1,14,27,36] + [3,16,29,30] - [4,17,27,30]` at `m = 39`. Algebraicity then comes from the
Shioda-Katsura inductive structure and the Shioda-Ran cancellation rule. So what we hold at `s_0` is a
cycle class `Z^+ - Z^-`, equivalently a class in `K_0`, and NOT a subscheme.

**Three consequences, and they tighten the picture rather than spoiling it.**

1. **"Is `Z_0` semiregular" is not well posed.** Semiregularity in Bloch's form is a property of a
   subscheme through `H^1(Z, N_{Z/X})`, and a class with negative coefficients has no canonical
   subscheme representative. The well-posed question is the Buchweitz-Flenner one, about a sheaf or a
   perfect complex `E` with `ch(E)` hitting the class, and its obstruction map `sigma_E` on
   `Ext^2(E,E)`. That is exactly the form Markman uses -- and this is why he uses it.
2. **The obvious `E` at our anchor is decomposable, and that is fatal if the reported lemma is right.**
   A formal difference of push-forwards of Shioda blocks gives a direct sum (or a two-term complex of
   direct sums), and `prior_art.md` line 273 records one of the manuscripts as proving "direct sums are
   never semiregular (the semiregularity map kills ...)". If that is correct, it does not merely fail to
   help -- it says the natural representative of our anchor is precisely the kind that cannot work.
3. **So our anchor does not plug into Markman's machine, and his machine is built the way it is for this
   reason.** He constructs secant sheaves because he needs an INDECOMPOSABLE object with the right Chern
   character; a decomposable one with the same character is useless to him. I am stating this as a
   prediction before lines K and M report, so that it can be scored: *I expect line M to find that the
   semiregularity hypothesis is imposed on his sheaf `E` and is not a property of the class, and line K to
   find that the "direct sums" lemma is about sheaves and does reach any naive `E` built from our
   anchor.*

**The germ reduction itself survives verbatim with `E` in place of `Z`.** A flat family of perfect
complexes over a Euclidean germ has constant Chern character, so by Grothendieck-Riemann-Roch it gives
algebraic classes of bounded degree over the germ; the germ is Zariski dense; `Sigma_D` is closed; hence
`Sigma_D = S`. And there is no Hodge-locus hypothesis to check, because `xi` is flat on all of `S`.

**What this leaves as the real question, and it is still ours.** Not "is our representative semiregular"
-- almost certainly no -- but:

> **is there ANY perfect complex on `A_0` with the Chern character of the Weil class whose
> Buchweitz-Flenner obstruction map is injective?**

`A_0` is explicit, `End^0(A_0) = K` is known (Theorem 2), and the Chern character to be hit is explicit.
That is a concrete existence question on one explicit abelian eightfold, and I have not found it asked
anywhere. It is the right target for the rest of the night if line K reports that the negative results
are about sheaves of Markman's shape rather than about all perfect complexes.


## Results of lines K and M, 19:51 KST, and the score on my prediction

**Line K (`k_markman_obstructions.md`):** no manuscript rules out all perfect complexes with a given
Chern character. Each closes a particular mechanism or object and says so in its own scope section. The
"direct sums are never semiregular" lemma is a correct trace identity about complexes (off-diagonal
`Ext^2(E_1,E_2)` lies in `ker sigma`), passes the Lefschetz (1,1) sanity check, and its title overstates
its content. The nearest "all complexes" statement (H8 Section 8) needs `ch(E)` to be EXACTLY a
multiple of the Weil class; with a rank or Lefschetz term it gives nothing.

**Line M (`m_dim4_semiregularity.md`):** `dim X <= 3` is not a hypothesis of any lemma; it is the range
where Markman has an example, because on a threefold Serre duality makes `Ext^2 = (Ext^1)^*` and the
obstruction map surjective. On a fourfold `ext^2 = chi(F,F) + 2 ext^1 - 2` and `chi > 0` on the secant
space, so his published sheaves are numerically excluded. One window remains: classes with `chi = 4`
and contraction rank 18, realised for split `F = Q x Q` by `I_p (x) I_p'` on a product of abelian
surfaces, open for a field.

**My prediction, scored.** I predicted: (i) the hypothesis is on the object, not the class -- RIGHT
(M quotes "Let E be a semi-regular coherent sheaf"); (ii) the direct-sum lemma is about sheaves, correct,
and kills the naive complex -- RIGHT (K); (iii) it says nothing about other complexes with the same
character -- RIGHT (K); (iv) Markman's construction is built to make `sigma_E` injective -- **WRONG** (M:
it is built so that `kappa(E)` stays Hodge and is not in `Sym(A^2)`, and in dimension 4 it works AGAINST
injectivity through `chi > 0`); (v) so our anchor does not plug into his machine -- **WRONG in principle**
(M: any semiregular object plugs in, perfect complexes included by Perry arXiv:2604.00511). Three right,
two wrong, and the two wrong ones were the pessimistic ones.

**Two conditions to add, from both reports.** The Buchweitz-Flenner form needs (a) EVERY `ch_k(E)` to
stay Hodge along `S`, not only the Weil component, and (b) `sigma_E` injective on all of `Ext^2(E,E)`,
including the 28-dimensional image of `H^2(O_{A_0})`. Condition (a) kills `O_{Z+} (+) O_{Z-}[1]` unless
each piece's class is separately flat on `S` (testable, expected to fail); condition (b) kills any complex
purified by Adams operations to Chern character exactly the Weil class. So the residual problem, as K
states it: **a perfect complex on `A_0`, not a direct sum, with `ch` = Weil class + Lefschetz terms, every
`ch_k` flat on `S`, `sigma_E` injective on an `Ext^2` containing `H^2(O)`.** A construction problem, not a
refuted one.

## And one fact of mine that reopens M's window for OUR fields, verified in exact arithmetic

M wrote that for our fields `q = 3` gives `chi = 36` for the rank-one class, "far outside the window. One
would need `K = F(sqrt(-q'))` with `q'` in `F` of norm 1", and that Markman's worked biquadratic section
assumes `q` in `Q`, so this "leaves its worked example". **It does not leave our field.** In both real
subfields the prime above 3 is principal and its square is 3 times the fundamental unit:

| `F` | `pi` | `Nm(pi)` | `pi^2` | `eps` | `Nm(eps)` | `eps` totally positive |
|---|---|---|---|---|---|---|
| `Q(sqrt 21)` | `(3 + sqrt 21)/2` | `-3` | `3 eps` | `(5 + sqrt 21)/2` | `1` | yes (4.79, 0.21) |
| `Q(sqrt 33)` | `6 + sqrt 33` | `3` | `3 eps` | `23 + 4 sqrt 33` | `1` | yes (45.98, 0.022) |

(`window_norm_one.py`, exact `Fraction` arithmetic; every identity printed `True`.) Hence
`-eps = -3 (pi/3)^2`, so **`F(sqrt(-3)) = F(sqrt(-eps))`: our quartic CM field IS `F(sqrt(-q'))` with `q' = eps`
a totally positive unit of norm 1.** M's field-level condition is met by both biquadratic carriers.

What this does NOT show: that the `chi = 4` class built from `q' = eps` is rational and integral on the
fourfold `X` for our lattice, or that a simple object in that class with `ext^1 = 8` exists. Changing the
generator of `K/F` from `sqrt(-3)` to `sqrt(-eps)` changes the normalisation of the secant classes, so
whether `chi` drops from 36 to 4 for a class that actually lives on our `X` is a lattice question, and M
already flagged integrality as unverified. I have sent this back to the line M agent.


## Numbers for the eightfolds, corrected 23 December 2026, 20:09 KST

I handed the second session "NS rank 4 and an eight-dimensional `W_K`" from paper 201 Theorem 2. **Both are
wrong for the eightfolds and the mistake was mine.** Theorem 2 is about the sixteenfold of `xi_55`, whose
`K = Q(zeta_5, sqrt -11)` is OCTIC; its own proof gives `NS (x) Q = K^+`, so the rank is `[K^+:Q]`, and
`W_K` is a `K`-line, so `dim_Q W_K = [K:Q]`. For the quartic eightfolds of Theorem 5 that means

> **`NS` rank 2** (not 4) and **`dim_Q W_K = 4`** (not 8).

What survives unchanged: `dim_K H^1 = 4` for the eightfolds too (Theorem 5 states it), so
`W_K = wedge^4_K H^1 in H^4` and the Weil classes are in codimension 2. The `28 = dim H^2(O_{A_0})` used
above is also unaffected.

**Flat Hodge classes, computed by the second session** (`o_scripts/flat_hodge_ring.py`, two independent
methods -- Schur and exact Weyl integration -- agreeing for `n = 2,3,4,5`), `dim H^{2k}` of flat Hodge
classes:

| carrier | `k = 0, 1, 2, ...` |
|---|---|
| quartic eightfolds (`n=4, r=2`) | 1, 2, 7, 8, 13, 8, 7, 2, 1 |
| sixteenfold of `xi_55` (`n=4, r=4`) | 1, 4, 18, 44, 107, 180, 292, 352, 405, mirrored |
| twenty-fourfold of `xi_68` (`n=6, r=4`) | 1, 4, 10, 28, 59, 104, 188, 284, 389, 532, 622, 688, 743, mirrored |

Checks it reports as passing: palindromic, zero in odd total degree, monotone below the middle,
`NS` rank `= [K^+:Q]` in all three, and `H^4 = Sym^2(NS) + W_K` exactly where `W_K` is in `H^4` --
`3 + 4 = 7` on the eightfolds, `10 + 8 = 18` on the sixteenfold. **On the twenty-fourfold `W_K` is in
`H^6`, not `H^4`**, since `dim_K H^1 = 6` there, and `H^6 = 28 = 20 + 8` confirms it. I checked paper 206:
it is correct on this point throughout -- it defines `W_K(A') = wedge^d_K H^1` with `d = dim_K H^1` and
uses `wedge^6_F` for the twenty-fourfold everywhere -- so no correction is needed before submission.

**Consequence for condition (a) of the trap.** Flatness of every `ch_k` is NOT numerically tight on the
eightfold: the admissible components live in spaces of dimensions 1, 2, 7, 8, 13, 8, 7, 2, 1, so there is
room, and that condition alone excludes nothing. With line K's `ext^2 <= 8008` on the eightfold, nothing
numerical obstructs the construction there. That is a point in favour of the construction side.

## The chi = 4 window is closed for all three carriers, and my test of it was void

*23 December 2026, 20:17 KST.* The line M agent corrected its own formula: not `chi = 4 Nm(J)` but
**`chi = 4 D_F Nm(J)`**, with `J = mu c_1 c_2 D`; it had dropped a factor `Nm(D) = D_F`. So the
square-ideal table I built on it does not test anything, and my carrier-(d) hope was void. My arithmetic
was right -- `Nm(q) = 13`, `q` totally positive, `v_{p_13}(q) = 1` odd, `(q) D = (13)` a square ideal, all
of it exact -- but it was the wrong criterion, taken from the agent's erroneous identity. The lesson is
one this project has recorded before and I did not apply here: **a number computed exactly against a
formula I did not derive is not a verified claim.**

With the factor restored the conclusion is simpler and worse. An integral class in the rank-one direction
has `chi >= 4 D_F`, equality iff `J = O_F`. The window needs `chi <= 6`, so it forces `D_F = 1`, i.e. the
SPLIT case `F = Q x Q`. No real quadratic field can enter. Computed minima:

| `F` | `D_F` | min `chi` on `B ∩ H^ev(X,Z)` | needed |
|---|---|---|---|
| `Q(sqrt 21)` | 21 | 20 | `<= 6` |
| `Q(sqrt 33)` | 33 | 24 (28 on the scan grid) | `<= 6` |
| `Q(sqrt 13)` | 13 | **52**, every value a multiple of 52 | `<= 6` |

For `Q(sqrt 13)` integrality now SUCCEEDS -- `q/13 = u/sqrt 13` with `u = (3 + sqrt 13)/2` of norm `-1`, so
`mu` is a totally positive generator of `D^{-1}` and `J = O_F` exactly -- and the failure moves to the size
of `chi`. The agent's sharp way of putting it: integrality needs `Nm(q) >= D_F`, and `chi = 4 Nm(q)` on a
principal polarization, so **`Nm(q) = 13 = D_F` being forced is itself the obstruction**. Lowering `Nm(q)`,
which is what `q' = eps` did for the other two fields, destroys integrality by the same factor. For carrier
(d) a simple object with `ext^1 = 8` then has `ext^2 >= 66`, against 18 for Markman's proven criterion and
28 for bare semiregularity on `X`. **The "find an object in the chi = 4 window" route is struck for all
three carriers** -- *scope added 21:27 KST:* as a proof only for the rank-one direction on lattices
`O_F e1 + c1 f1 + O_F e2 + c2 f2`; for the rest of `B` the minima 20/24/52 are scan results (560 lattices
for `Q(sqrt 13)`), and lattices stable only under non-maximal orders were not covered
(`m_dim4_semiregularity.md`, lines 274 and 335). A proof for all of `B` is being sought (`p_window_proof.md`).
**Update 22:05 KST: proved.** For every full Z-lattice (any order, any polarization type) and every `q` giving
the carrier's `K`, `chi(v,v) >= 20, 24, 52` on `B ∩ H^ev(X,Z)` for `Q(sqrt 21), Q(sqrt 33), Q(sqrt 13)`, all
attained; so the scan minima were the true minima and the window is closed by proof. (For other `K`, e.g.
`F(i)`, the minimum can be 8.) The quantity is `chi(E,E)`, not `int ch_4`. I reran `p_check_formula.py`,
`p_check_cases.py`, `p_check_T.py`: all exit 0. The proof's formula reproduces the earlier scan numbers, which
were computed by a different agent and not derived from it.
Only Question 11.4 could use these classes.

## What does survive, mine, verified: the rank makes the `H^2(O)` obstruction free

On an abelian `g`-fold `Omega^i` is trivial of rank `C(g,i)`, so `dim H^j(Omega^i) = C(g,i) C(g,j)` and the
Buchweitz-Flenner map lands in a space of dimension `sum_q C(g,q) C(g,q+2)`. Computed exactly
(`window_sigma_target.py`, with assertions):

| `g` | 2 | 3 | 4 | 6 | 8 | 12 |
|---|---|---|---|---|---|---|
| `dim (+)_q H^{q+2}(Omega^q)` | 1 | 6 | **28** | 495 | **8008** | 1961256 |

This reproduces, from first principles and independently of both agents, the two numbers they reported:
**28**, the target on Markman's fourfold, and **8008**, the bound line K quoted on our eightfold. The `g = 8`
components are `28, 448, 1960, 3136, 1960, 448, 28`, palindromic under `q -> g-q-2` as Serre duality
requires; both checks are assertions in the script. The `g = 3` value 6 also reproduces Markman's rank-6
threefold count. I take the agreement as a check that I have the right map, not as evidence about any
object.

**The consequence.** The `q = 0` component of the target is `H^2(Omega^0) = H^2(O_A)`, of dimension
`C(g,2) = 28` for `g = 8`. On the subspace `H^2(O_A) . id_E` of `Ext^2(E,E)` the map is
`sigma_E(z . id_E) = z . ch(E)`, whose `q = 0` component is `z . ch_0(E) = r z`. So

> **if `E` has non-zero rank, `sigma_E` is injective on the 28-dimensional `H^2(O) . id_E` automatically,**

since `r z = 0` forces `z = 0`. That is the whole of the H8 Section 8 obstruction, which needs `ch(E)` to be
EXACTLY a multiple of the Weil class -- i.e. rank zero -- and then has `z . ch(E) = N z . omega` with a
large annihilator. Line K's "`ch(E)` must carry a rank or a Lefschetz term" is this; what I add is that the
rank version costs nothing, because `ch_0 = r` is flat on `S` for free, whereas a Lefschetz term commits
one to a divisor class. **So the cheap half of the injectivity condition is genuinely cheap, and the
residual requirement is about `Ext^2(E,E) / H^2(O) . id_E` alone, with the necessary numerical condition
`ext^2(E,E) <= 8008`.**

This does not produce an object. It narrows what to look for: non-zero rank, not a direct sum, `ch_2`
containing the Weil class, `ext^2 <= 8008`.

## Semi-homogeneous bundles are excluded outright, and the reason says where to look

*23 December 2026, 20:19 KST. Mine; the two inputs are Mukai's structure theorem (from memory, uncited)
and paper 201's own Theorem 2 argument, which I re-read.*

Mukai's theorem: a simple semi-homogeneous bundle on an abelian variety has

    ch(E) = r exp(c_1(E)/r),   so   ch_k(E) = c_1^k / (k! r^{k-1}).

**Every component of its Chern character therefore lies in the subalgebra generated by divisor classes.**
And paper 201 rules that out for our carriers: the proof headed "Theorem 2 and the corresponding part of
Theorem 5" shows that `U = {u in K^x : u u-bar = 1}` is infinite and acts on the `K`-line `W_K(A')` by
`u -> u^4`, so **the divisor subalgebra meets `W_K(A')` in 0** (Weil's argument). The proof is written to
cover Theorem 5, i.e. the eightfolds, not only the sixteenfold, and it only needs `End^0 = K`, which
Theorem 5 gives.

Hence: **no semi-homogeneous bundle on `A_0` has a non-zero Weil component in `ch_2`**, so none can serve.
The same kills anything of vanishing discriminant, and anything whose Chern character is a polynomial in
divisor classes: line bundles, their tensor and exterior powers, Fourier-Mukai transforms of structure
sheaves of abelian subvarieties.

Consistency with the second session's flat-Hodge count: on the eightfolds `NS` has rank
`[K^+:Q] = 2`, so `Sym^2(NS)` has dimension 3, `W_K` has `dim_Q = 4`, and `3 + 4 = 7` is exactly its
computed `dim H^4` of flat Hodge classes. The candidate's `ch_2` must have a non-zero component in that
4-dimensional Weil summand, and semi-homogeneous bundles live entirely in the 3-dimensional one.

**Where that leaves the search, and it is not nowhere.** The one mechanism that demonstrably produces a
Weil component is push-forward along an isogeny or a correspondence: `pi_*` does NOT preserve the divisor
subalgebra, which is precisely how Weil classes arise in the first place, and how our own anchor arises.
So the construction problem is sharper than "find a sheaf":

> find a push-forward, along an isogeny or correspondence into `A_0`, of a sheaf on another variety, whose
> total Chern character has a non-zero Weil component, non-zero rank, and is not a formal difference.

Our anchor fails only the last clause -- it is `Z^+ - Z^-` -- and Markman's construction fails on
`sigma_E` for `dim X = 4`. Those are the only two instances anyone has. I record this as the shape of the
remaining problem, not as progress on it.

## Two results from other agents that shape the construction problem, 23 December 2026, 20:31 KST

**Carrier (d) is of split Weil type, confirmed independently** (`d_splittype_independent.md`,
`recheck_split_d.py`; I ran it myself, exit code 0). The script builds the curve as an explicit
cell complex, computes the `K`-hermitian form on `W = H_1(C,Q)^{new,sigma}`, takes its discriminant
`delta in Q(sqrt 13)` (characteristic polynomial `x^2 - 1755 x + 369603`, `369603 = 3^7 . 13^2`), and
evaluates the norm-residue symbol at EVERY place directly, the ramified prime above 13 included, so the
product formula is a check and not an input. All symbols are `+1`. It reproduces "split" for (b) and (c),
and its negative control `2 delta` fails at 2 and at `(sqrt 13)` as it should. The degree-39 "not
established" in the working notes was stale (superseded in `REPORT.md`'s 1 December wrap-up; a pointer is
now in place). Published Theorem 5(d) stands. Not checked by this script: the Kita-Yoshida formula (3.1)
and the paper's descent step (ii). As a by-product it also reports "split" for degrees 78 (both tuples)
and 126, which the project lists as not established; for 126 the symbol at the prime above 7 does come
from the product formula. Those have had no second check and I do not record them as settled.

**Weil-class intersection numbers on the eightfold** (second session, `o_weil_intersection.md`, all exact,
all assertions passing, controls on an abelian surface and Weil's fourfolds for `Q(i)` and `Q(sqrt -3)`).
Model `K = Q(sqrt 33, sqrt -3)`, split form. Invariant under rescaling `theta -> lambda theta`, `w -> mu w`:
- `int w_c M = 0` for every degree-6 monomial `M` in the divisor classes: `W_K` is orthogonal to the
  divisor subring, hence primitive.
- `int w_c w_c' theta^4 = A . Tr_{K/Q}(c c-bar')/2`, Gram `A . diag(1, 33, 3, 99)`, **definite**, which
  Hodge-Riemann predicts independently.
- `int w_c^4 = 4! kappa N_{K/Q}(c)`: **the quartic form on `W` is the norm form of `K`.**
- Flat Gram ranks 7 on `H^4 x H^12` and 13 on `H^8 x H^8`, confirming the `1, 2, 7, 8, 13, 8, 7, 2, 1`
  table by an unrelated method. `H^8_flat = (U + Z) (+) V`, `U = Sym^4 NS` (dim 5), `Z = Sym^2 W` (dim 6),
  `U ∩ Z` of dim 2, `V = W . theta^2` (dim 4, carrying the definite form).

What that says for `chi(E,E) = sum (-1)^k int ch_k ch_{8-k}`:
- **The Weil part of `ch_2` pairs ONLY with the `W . theta^4` part of `ch_6`.** If `ch_6` lies in the
  divisor subring, the Weil content of `ch_2` is invisible to `chi`. That is the structural reason behind
  every "pure Weil `ch_2` contributes nothing" observation tonight.
- The `W . theta^2` part of `ch_4` enters through a definite form orthogonal to everything else, so it
  cannot be cancelled and `chi` bounds it one-sidedly.
- **`Sym^2 W` inside `ch_4` is the one channel where Weil and Lefschetz content mix** (its rank-2 overlap
  with `Sym^4 NS`). If a construction exists, that is where it must put its content.

Combined with the exclusions above (non-zero rank is free; semi-homogeneous bundles excluded; direct sums
excluded; Adams-purified complexes excluded; `ext^2 <= 8008`), this is now a fairly sharp specification of
what an object would have to look like. It is a specification, not an object.

## Two further consequences, no lattice needed (second session, `o_weil_intersection.md` sections 7-8)

- **(B) Twisting by line bundles is blind to Weil content.** `chi(E (x) L) = int ch(E) e^l`, and the Weil
  parts of `ch_2` and `ch_6`, and the `W . theta^2` part of `ch_4`, all drop out; only `Sym^2 W` in `ch_4`
  survives, through its overlap with `Sym^4 NS`. So **no argument by line-bundle twists -- index theorem,
  vanishing, the Euler polynomial -- can see or obstruct a Weil `c_2`.** An obstruction must use
  `chi(E,F)` with Weil content on BOTH sides. This also explains why every negative result on the fourfold
  went through `chi(F,F)` rather than twists.
- **(D) The `W`-pairing is a trace form**, so on an `O_K`-lattice its dual is the inverse different.
  Discriminants: `Q(sqrt 33, sqrt -3)` has `1089 = 33^2`, `Q(sqrt 21, sqrt -3)` has `441 = 21^2`, so
  `K/K^+` is unramified at every finite prime for both biquadratic carriers and the only discriminant
  that can enter through `W` is `D_F`; the cyclic carrier (d) has `2197 = 13^3`, so `N(d_{K/K^+}) = 13`,
  ramified at `p_13` only. [I checked the three discriminants by the conductor-discriminant formula:
  `33 . 3 . 11`, `21 . 3 . 7`, and `p^3` for a cyclic quartic field of prime conductor `p`.] Its hypothesis
  that this is the source of M's `D_F` factor is plausible and unchecked.
- A by-hand proof of the norm-form statement for every `K`, `n`, `phi` (multidegree count over the
  embeddings), with a prediction -- the Gram for `theta_u` is `Tr((u')^4 c c-bar')` -- tested exactly for
  three `u` and confirmed. The second session notes `d = 2` is classical and has not checked rStation; no
  novelty is claimed.

The eightfold integrality step itself was NOT run, rightly: it needs `H_1(A',Z)` as a module over the
order of `K` and the induced polarization, and a model lattice like `O_K^4` would be a guess with a number
attached. That is mine to pin down.

## Glue in flat H^4 is trivial (Hodge6, question G; rerun by me)

*23 December 2026, 21:24 KST.* For carriers (b) and (d), on the true lattices,
`H^4(A,Z) ∩ (Sym^2 NS ⊕ W_K)_Q = (H^4 Z ∩ Sym^2 NS_Q) ⊕ {w_c : c ∈ d_K^{-1}}`: no integral flat class has a
fractional Weil part. Also `c_1^2/2` is integral on a torus (divided powers in `∧H^1`), so `ch_2` of a perfect
complex runs over the same lattice; the minimum `∫w^4 = 24|d_K|` (26136, 52728) stands. Rerun here:
`o_scripts/glue_H4.py` and `glue_controls.py`, both exit 0, controls fire (toy glue 2, 2, 3; split 1).
They import sibling modules, so they must be run from `o_scripts/` and without `python -I`.

Bearing on the chi window: none needed. That bound lives on the fourfold `X` and was computed over
`B ∩ H^ev(X,Z)`, the full integral lattice, so it never assumed a pure Weil part. Its weak point remains the
one recorded above: the formula `chi = 4 D_F Nm(J)` is M's, re-derived by M after a correction, not by me.
Not covered: carrier (c); `H^8` (`ch_4`, still running at Hodge6); realizability (integrality is necessary only).

## Glue in H^8 and on carrier (c) (Hodge6, addenda to o_glue.md; rerun by me)

*23 December 2026, 22:11 KST.* `H^8` (degree of `ch_4`): the glue of `L8 = H^8(A,Z) ∩ H^8_flat` over
`sat U ⊕ sat U^perp` has order `D_F` (33 for (b), 13 for (d)), and every generator has zero component on the
definite part `V = W_K·theta^2`; so no fractional `w·theta^2` occurs and no positivity bound on `V` is weakened.
The glue lies in the Lefschetz/`W_E` channel. Carrier (c): `H^4` glue is trivial on both the saturated and the
image lattice; min `∫w^4 = 24|d_K| = 10584` on both. Rerun here: `glue_H8.py` (exit 0) and `check_c_min.py`
(exit 0). `glue_H4_general.py` needs arguments (`path which...`), and `check_c_min.py` calls it.
One correction to the peer's message: `[Lef : products]` is 16 on the saturated lattice but **4** on the image
lattice (the saved output says the same); the conclusion, glue 1 on both, is unaffected.
Open curiosity, low priority: in (d) the order-13 `H^8` glue is generated by no product of `H^4` classes, while
in (b) it is; the peer guesses ramification of `K/K^+`, and a test on (c) was asked for.

## Markman's Question 11.4 for the §12 secant objects: step 1 (Hodge6, `q_weak_criterion.md`; rerun by me)

*23 December 2026, 22:31 KST.* By the identity `sigma_E ∘ ev_E = ⌟ch(E) ∘ HKR` (proof of Markman's Lemma 11.3)
and `ker ev_E ⊂ ker ⌟ch` (Huang 2021), the weak criterion is `rank ev_E = rank Xi`, with `Xi` depending on
`ch` alone. For the corrected §12 class `ch = (1,3,-d,-3d,d^2)` (twist `3Theta`, as rStation paper 37 has it),
`rank Xi = 12` of 28 for `d = 3,...,11`, as paper 37 and forum post 198 also find. `q_weak_rank.py` reran
here, exit 0. The decisive half, `rank ev_E` (Ext^1 and Yoneda products at the nodes), is claimed negative by
paper 37 v4 Cor. G′, which is unrefereed; Hodge6 is now checking it by the local node computation. Prior art
(Zenodo 23885393, the Bhattacharjee–Bhattacharya preprint; sallerk/HC-rm-semiregularity; truth-mines
PR #1011) is being read by a sub-agent, report `r_prior_semireg.md`. Carrier (c) `H^8`: glue `21 = D_F`, misses
`V`; the ramification prediction held for all three carriers. The glue line is closed.

## Question 11.4 for the §12 secant objects: the weak criterion FAILS (rStation paper 37 v4 Cor. G′ confirmed)

*23 December 2026, 22:37 KST.* Hodge6, `q_weak_criterion.md` §6, `o_scripts/q_node_obstruction.py` (rerun here,
exit 0, controls pass). At an un-normalized node the object is locally `m1 ⊠ m2` in `C^4`; `Ext^2_loc = I/mI = C^4`;
pure bivectors (`∧^2 P1`, `∧^2 P2`) lift, the four mixed ones (`P1 ⊗ P2`) map onto `Ext^2_loc`. My own check of
the shape, independent of the script: `pd m_i = 1` gives `Ext^2_loc(m_i,m_i) = 0` (pure directions free), and
Künneth puts `Ext^1(m1,m1) ⊗ Ext^1(m2,m2) = C^2 ⊗ C^2` in `Ext^2_loc`, hit by `∂_a⌟at ⊗ ∂_b⌟at` (rank 4). Globally
`ker Xi` (dim 16) projects onto `∧^2 T`, so some `z` with `Xi(z) = 0` has a mixed bivector part at a node and
`ev_F(z) ≠ 0`: `sigma` is not injective on `im ev`, for every `d`, and the transport to `X × X^` by Orlov's
equivalence preserves this. This is an independent confirmation of an unrefereed claim, not a new result.
Inputs used without re-proof: `ev(beta) = beta⌟at^2/2` locally, the Moyal deformation, Căldăraru's compatibility.

Bearing on us: the failure is local and structural (any un-normalized transversal crossing of two components,
in any ambient dimension, times a smooth factor). Whether the natural objects for our anchor class have such
crossings is the next question (asked of Hodge6).

## Xi on our eightfolds: never injective; the weak criterion is first-order lifting along the family

*23 December 2026, 22:49 KST.* Hodge6, `q_xi_eightfold.md`; `q_weil8_rank.py`, `q_xi_forced_kernel.py`,
`q_node_general.py` rerun here, all exit 0. Prior-art read: `r_prior_semireg.md` (sub-agent).

- `rank Xi <= 112` of `dim HH^2 = 120` for every flat `ch`, attained generically (e.g. `e^{th1} + e^{th2} + w_c`,
  `e^th + w_c + w_c^2`); `w_c` alone gives 80, `theta + w` 88, `e^theta + w_c` 104. The forced kernel is one fixed
  8-dim subspace `T ⊂ H^1(T_A)`, the tangent space of the Weil family. Reason (checked by me): a class that stays
  Hodge along the family has `v⌟ch_k = 0` for `v ∈ T` by Griffiths transversality, and that is `Xi(v)`.
- Not new: 80/88/112 are Bhattacharjee–Bhattacharya's contraction ranks (Zenodo 23885393), formalised in
  truth-mines PR #1011; Hodge6 computed before reading them, and the numbers agree. The "spinor rank" law on
  the fourfold is in rStation 37 v4 (Hankel rank of the moments). B–B's §12 failure proof is a second,
  different proof of Cor. G′.
- Consequence (logic checked by me): for a rank-112 `ch`, `ker(sigma ∘ ev) = ker Xi = T`, so the weak criterion
  `ker ev = ker Xi` says exactly that `ev_E` vanishes on `T`, i.e. `E` deforms to first order along the Weil
  family. Question 11.4 then asks whether first order suffices. rStation 51 claims a counterexample of exactly
  that shape (first-order lift, no second-order lift); line K gave ~85% that Q11.4 fails as printed and 55-60%
  that 51's construction is correct.
- Dimension-free node lemma: a constant bivector acts on `Ext^2_p` of `m_x ⊠ m_y ⊠ R_z` iff it has a mixed leg with
  both codimensions `>= 2`, or a leg inside one component of codimension `>= 3`. For rank-112 characters the kernel
  of `Xi` has no bivector part, so local singularities never matter at first order for them.

So for our carriers the semiregularity route needs, beyond Q11.4 (probably false), an object with Weil `ch_2`
whose obstructions vanish to all orders along the family, which is full semiregularity again. The weak
route helps only if Question 11.4 holds (about 15% on line K's estimate), and then it needs a first-order lift
of a specific object, which nobody has constructed.

## The minus signs are notation; an effective subscheme carries the Weil class (correction of 19:43)

*23 December 2026, 23:02 KST.* Hodge6, `q_anchor_cycles.md`, `o_scripts/q_anchor_signs.py` and
`q_anchor_sheaf.py` (both rerun here, exit 0). In `Z[Z/m∖0]/([x]+[-x])` one has `-[b] = [-b]`, and `-b` is the
conjugate character, again a Hodge character of the Fermat surface; so every identity of Theorem 5 has an
all-plus form, e.g. at `m = 39`: `-[4,17,27,30] = [35,22,12,9]` (I checked the negation and the cancellation
`27+12 = 36+3 = 30+9 = 39` by hand). My 19:43 inference "minus signs, hence a K-theory class, not a subvariety"
was wrong. Independently: Hg(A′) is the generic Hodge group of the Weil family (206 Thm B), so every Hodge class
of A′ is flat, and by generic linkage there is a reduced effective `Z ⊂ A′` with `[Z] = w + N h^2`, `w ≠ 0`
(not explicit). Since `∫ w h^6 = 0` for every NS class `h`, the `NS^2` part is forced nonzero, so `ch(O_Z)` is
Hodge on the 8-dim polarized family only, which is the case Bhattacharjee–Bhattacharya's pure-form no-go
leaves open. For such `ch`, `rank Xi = 112` (the maximum, no bivector kernel), so the node lemma is silent
and the weak criterion is first-order lifting of `O_Z` along the family. Bloch's form of semiregularity is
back on the table, for a subscheme nobody has written down.

## rStation 51 (claimed counterexample to Question 11.4): independent checks so far

*23 December 2026, 23:55 KST.* Hodge6, own code (`o_scripts/q_p51_curvature.py`, `q_p51_hm.py`,
`q_p51_firstlift.py`), all rerun here, exit 0:
- curvature formula (10), `A^2 = L_{t(m^2+15)F1F2} + R_{tB_T} mod t^3`, is a structural identity (controls: 14 in
  place of 15 fails; dropping `V` fails);
- the Horrocks-Mumford monad rebuilt: `qp = 0`, `d^2 = 0`, `(rk, c1, c2) = (2, 5, 10)`;
- the first-order lift along `u = (B, 0, pi)` exists in an independently written Thom-Whitney model at
  `(g2, g3) = (4, 1)`: `D_0 Q_1 + O_1 = 0` exactly with the paper's 13 coefficients; sizes (132 entries, 952
  monomials; 859 entries, 80,001 monomials) match the paper; changing one coefficient breaks it.
So the first-order half of the counterexample is confirmed independently. The decisive half, no second-order
lift, is being reproduced by running the paper's own supplement (user approved; safety read clean), which
is reproduction, not independent verification. The conceptual steps (§2 independence of the first lift; §5
TW model vs Lowen's categorical deformations) are untested by any code.
*00:27 KST, 24 December, interim (Hodge6, `q_paper51.md` §2(iii)).* The weak equality for `F` (rStation 50 §§2-4)
was re-derived step by step by Hodge6: on the 10 polarized directions `F` deforms (sections lift, base-point-free
is open), so `kappa⌟At(F) = 0`; on the 6 bivector directions `det F = O`, rank 2, so `At(F)^2 = ch_2·id = -15 theta^2 id`
by `sl_2` Cayley-Hamilton (I checked this step: for `M ∈ sl_2`, `M^2 = ½ tr(M^2) id`), and Huang's
`ev = B·I + kappa⌟At + ½ pi⌟At^2` vanishes for `B = (15/2) pi⌟theta^2`. Peer's confidence: 92%, the residual being
conventions in Huang's Theorems A and B. §§6-7 read in full, no gap found (75%); the weakest link remains §5,
the TW model against Lowen's categorical deformations (60%). An independent second-order recomputation in
Hodge6's own code is running, about 1.5 h to go.
*01:58 KST.* Second order (Hodge6, `o_scripts/q_p51_second.py`, own TW model and HM complex, no supplement code
imported; 6867 s, peak ~2.7 GB): `P_D O_2` at `(g2,g3) = (4,1)` is identical to the paper's reference file (80
entries, 2705 monomials, compared mod 2^61-1), and the pairing `Psi = 40`. Not yet independent: that `Psi`
annihilates the boundary space (rank 1818 of 2215 columns), which is what makes 40 a non-zero CLASS; Hodge6
is checking that next. Not rerun by me yet: deferred because system memory was at ~27% free with other
projects' processes resident; to be rerun after Hodge6's check.
*02:08 KST.* Boundary annihilation, independently (Hodge6, `o_scripts/q_p51_boundary.py`, own harmonic
representatives and contraction; rerun here, exit 0, 9 s): degree-0..3 dimensions 354/2215/2880/1000 as in the
paper, `D_P^2 = 0`, `rank D_P^1 = 1818`, `H^2 = 62`, `Psi = 0` on every boundary column, `Psi(P_D O_2) = 40`;
controls fire (raising any of the 7 phi-weights breaks annihilation; adding a basis element breaks the cocycle).
I checked `3(-4) + 141/4 + 67/4 = 40` and `H^2 = 2880 - 1000 - 1818 = 62`. `D_P` has no `g`-derivative, so
annihilation holds for every curve. The script reads `P_D O_2` from the paper's file; its equality with Hodge6's
own `O_2` is `q_p51_second.py`, which I am rerunning now. **Arithmetic status of rStation 51 at (4,1): first and
second order and the class being non-zero are all independently recomputed.** What remains is conceptual
(§2 lift-independence; §5 comparison of the TW model with genuine categorical deformations; the §§6-7
transport). Peer's estimate: Q11.4 false as printed, ~50%; Hodge6 now tests §5's first assumption (the
deformation class of the TW model is `(B,0,pi)`) by computation.
*02:19 KST.* §5(1) tested by computation (Hodge6; `o_scripts/q_p51_curvature_b.py 14`, `q_p51_hkr.py`,
`q_p51_sigma.py`, all rerun here, exit 0): the first-order Hochschild class of the TW deformation is `(B, 0, pi)`
componentwise. Bivector part `pi = D1∧D2`; `H^2(O)` part: the model is linear in the gerbe constant, the
supertrace gives `2(b - 15)[F1F2]`, so only `b = 15`, i.e. `B = (15/2) iota_pi theta^2`, is compatible (`b = 14, 16`
give `∓2[F1F2]`; I checked the diagonal `2(25+b) - 10(9+b) + 15(1+b) - 5(1+b) = 2b - 30` by hand); `H^1(T)` part
zero by the factor-swap parity. Untested by computation: the order-`t^2` curved A∞ relations (85%), §5(2) gauge
(80%), §5(3) curved modules = deformed perfect objects (75%). Peer's totals: §5 ~70%, Q11.4 false as printed
~55%. Next: a must-pass toy (line bundle on `E^2` that lifts to second order) for §5(3).
*02:37 KST.* Must-pass test for §5(3) (Hodge6, `o_scripts/q_p51_kappa1.py`, `q_p51_kappa2.py`): along the
polarized direction `kappa_s`, along which `F` lifts to all orders by rStation 50 §2, the TW model gives a first
lift (`D_0 Q_1 = -O_1` exactly, 540 monomials) and a zero second-order class. **Weak pass only:** `P_D O_2(kappa_s)`
is identically 0 as a cochain, so the comparison is not exercised (detection control: the paper's `P_D O_2(u)`
raises the boundary rank 1818 -> 1819). No direction on `F` other than the `u`'s under test has a large first
lift, and the objects for which lifting is a theorem all have `Ext^2(G,G)^Gamma = 0`, so they are vacuous. Next:
an internal gauge test in the actual `u`-problem (`q_p51_gauge.py`): an isomorphic change of first lift must
leave the class zero; it covers the isomorphic-lift part of §2, not genuinely different lifts.
*03:04 KST.* Rerun here: `q_p51_ext1.py` (exit 0): `Ext^1_{1,2}(F,F) = 0` (rank 640/640 on the 640 degree-1
classes of character {1,2}; no `g`-derivative, so every curve), hence first lifts along `u` are unique up to
gauge. `q_p51_gauge.py bump:12` (exit 0): a gauge with `Delta = D_0 g` of 56 monomials leaves `P_D O_2` unchanged
(0 entries), and the control fires (rank 1818 -> 1819). Correction to the peer's report: of its three gauges,
`hcol:0` and `hcol:0,37,99` have `Delta = 0` (0 monomials, saved outputs), so they test nothing; only one
non-trivial gauge was tested, and the pass is weak (the change of cochain is itself zero). The script exits 1
when run without an argument (it reads `sys.argv` after imports that append to it).
*03:24 KST.* (c) of §2 independent (Hodge6, `q_p51_ext1_all.py`; rerun here 03:41, exit 0, 988 s, 87 = 87): `Ext^1(F,F)` has dimension
87 (79 trivial character, 2 in each of four others), spanned by the 88 tangent cocycles of the
coefficient/translation/flat family, so every Yoneda square vanishes via Kodaira-Spencer. **Anomaly:** one
non-trivial gauge (entry (0,0), `Delta` of 18 monomials) gave a pruned `P_D delta O_2` that is a cocycle raising the
boundary rank 1818 -> 1819 (Psi = 0), although the unpruned `delta O_2` (305,947 monomials) is exactly `D_0`-closed.
If, as suspected, pruning breaks the chain-map property of `P_D`, then the certificate `Psi(P_D O_2) = 40` (same
pruning in the paper and in Hodge6's recomputation) also needs a justification of the pruning. **Status: Psi = 40
holds for the pruned transfer; the validity of pruning under `P_D` is open.**
*03:45 KST.* Anomaly explained (Hodge6, `q_p51_gauge_kcheck.py`, `q_p51_gauge_primitive.py`; both rerun here 03:47, exit 0: with Z the degree-1 rank is 2216, Reynolds(Z) = 0):
the gauge `g = x0^-3 x1^-3 y0 y1 u0 u1` is invariant, but `u`, `O_1`, `Q_1` are odd under the factor swap sigma
(as `q_p51_sigma.py` found), so `Q_1 + D_0 g` leaves the symmetry class of the lift and `P_D delta O_2` is sigma-odd;
it is exact, `P_D delta O_2 = -D_P Z` with an explicit `Z` of 4 monomials, `R(Z) = 0`. The rank jump came from comparing
an odd cochain with the invariant (even) boundary span. Completeness: `O_2(u)` is even (quadratic in odd data),
`D_P` is equivariant, so the even part of `B^2` is `D_P` of the even degree-1 space, which the Reynolds-averaged
basis of 2215 spans (argument checked by me). **The certificate `Psi = 40` stands; pruning is provably safe.**
In-sector strong test (sigma-odd gauges) running at Hodge6.
*03:58 KST.* In-sector strong gauge test (Hodge6, `q_p51_gauge.py odd:a,b`; I reran `odd:-2,-1`, exit 0, 262 s,
identical output): sigma-odd gauges keep the first lift in its symmetry class; 11 of 12 give a NON-ZERO projected
change of `P_D O_2` (17-97 monomials), each a cocycle inside the invariant boundary span (rank stays 1818), `Psi = 0`;
the control fires. So the model's gauge invariance (14) is now tested with non-trivial cochains. Peer's
confidences (in-model, "independent" = re-implemented by another AI instance, not a human check): §2 92%,
§5(3) 77%, Theorem 1 ~72%, Q11.4 false as printed ~56%. §5(3)'s comparison of the curved model with genuine
deformations of Perf remains a reading-only judgment.

### Paper 51: my rerun of the second-order step (24 December 2026, 04:12 KST)

My own rerun of `o_scripts/q_p51_second.py` at (g₂,g₃) = (4,1) started at 02:08. The 2-hour limit on background jobs stopped it at 04:08, before it reached the comparison. I did not restart it around the limit. A partial check by rows does not help: the paper's reference file holds the sum over all rows of Q₁², so one row cannot be compared with it alone. So the line "P_D O₂ at (4,1) = paper's reference (IDENTICAL, 2705 monomials)" rests on Hodge6's single run (6867 s). I have not reproduced it. Every other (4,1) entry in `q_paper51.md` I reran myself.

### Paper 51 on a second curve, (g₂,g₃) = (2,3) (24 December 2026, 05:30 KST)

Hodge6's run of `q_p51_second.py` with `P51_CURVE=2,3` finished at 05:27 (4889 s, exit 0). Its P_D O₂ differs from the (4,1) reference in 2468 monomial coefficients, so the curve really changed, and Ψ(P_D O₂) = 40 again. I checked two things myself:
- **The boundary side does not depend on the curve.** The HM differential Q (240 monomials) has the same SHA-256 prefix `a4303fa221e5d5d7` for (4,1) and (2,3). The transferred complex D_P is built from Q alone, so its boundaries, H² = 62 and the annihilation of all 2215 boundary columns by Ψ hold for every curve. This explains why my negative control did not fire: the (4,1) reference also passes the (2,3) boundary test, and it should.
- **My copy of the boundary test**, which reads the cochain from `P51_REF`, reproduces the (4,1) result on the paper's reference (exit 0).

So at (2,3), Ψ = 40 ≠ 0 shows that the class is non-zero, provided the (2,3) cochain is a D_P-cocycle. That one check needs the cochain, which was not saved. I am rerunning the (2,3) step in my own copy, which saves it.
