# The Leray reduction of conjecture B for an abelian pencil -- worked by hand

Written 23 December 2026 before the sub-agent reported, so that its answer can be checked against an
independent derivation rather than accepted. Everything here is my own reasoning unless a source is
named; nothing here is verified against a retrieved document.

## Setting

`f : X -> S` a smooth projective abelian scheme of relative dimension `g` over a smooth projective
curve `S` of genus `h`. So `dim X = g + 1 =: n`. Let `L` be the class of a relatively ample bundle
plus a pullback from `S`, giving a hard Lefschetz operator on `X`.

Deligne's degeneration theorem (Theoreme de Lefschetz et criteres de degenerescence, 1968) gives
`H^m(X,Q) = sum_{p+q=m} H^p(S, R^q f_* Q)`, and since `S` is a curve only `p = 0, 1, 2` occur:

    H^m(X) = H^0(S, R^m) (+) H^1(S, R^{m-1}) (+) H^2(S, R^{m-2}),

with `R^q = wedge^q V` for `V = R^1 f_* Q` the standard rank-`2g` local system.

## What B asks

`B(X)`: the operator `Lambda`, the inverse of hard Lefschetz, is induced by an algebraic cycle on
`X x X`. Equivalently (Kleiman) the two maps
`Lambda : H^m(X) -> H^{m-2}(X)` are algebraic for all `m`.

## Step 1: Lambda respects the three columns, up to a shift

`L = L_rel + f^* (point class)` where `L_rel` is relatively ample. [Patched 19:35 KST: this is not
literally true. An ample `cl_X(H)` also has an `H^1(C,R^1)` component, which shifts `p` by 1 and breaks
the column grading. Tankeev's fix, one line: use `h` = the fibre-degree-2 component of `cl_X(H)`,
algebraic by Lefschetz (1,1). Everything below then holds as written.] `L_rel` acts within a column,
raising `q` by 2 and fixing `p`; `f^*(pt)` raises `p` by 2 and fixes `q`, so on a curve it maps the
`p = 0` column to the `p = 2` column and kills `p = 1, 2`. The relative hard Lefschetz theorem --
a THEOREM of Deligne for a smooth projective morphism -- says `L_rel^k : R^{g-k} -> R^{g+k}` is an
isomorphism of local systems. So the relative inverse `Lambda_rel` exists as a map of local systems
and acts columnwise.

**So the decomposition is respected and `Lambda` splits into a relative part and a base part.** This
is the step that makes an abelian pencil different from a general variety, and it is why the problem
has any shape at all.

## Step 2: the relative part is algebraic, by Lieberman applied fibrewise

`Lambda_rel` is, fibre by fibre, the inverse Lefschetz operator of an abelian variety. Lieberman's
theorem gives an algebraic cycle inducing it on each fibre, and -- this is the point of Lieberman's
Theorem 3 as Andre quotes it in 6.2 -- the cycle is given by a UNIVERSAL formula in the Poincare
bundle and the polarization, independent of the cohomology theory and of the fibre. A universal
formula in the relative Poincare bundle is a RELATIVE algebraic cycle on `X x_S X`, hence an algebraic
cycle on `X x X` by pushing forward along the closed immersion `X x_S X -> X x X`.

**So `Lambda_rel` is algebraic on `X`.** I am fairly confident of this step and it is the half that
should work; the universality of Lieberman's formula is exactly what makes it relative.

## Step 3: the base part, and where I expect the gap

What remains is the part of `Lambda` that moves between columns, i.e. that inverts multiplication by
`f^*(pt) : H^0(S, R^q) -> H^2(S, R^q)`. By Poincare duality on the curve,
`H^2(S, R^q) = H^0(S, R^q)^dual (-1)` for `R^q` self-dual up to twist, which it is here. So this part
of `Lambda` is, essentially, **the identity map on the space of GLOBAL INVARIANT SECTIONS**
`H^0(S, R^q) = (wedge^q V)^{pi_1(S)}`, reinterpreted as a correspondence.

And a correspondence inducing the identity on `H^0(S, R^q)` is exactly an algebraic cycle on `X x X`
whose Kunneth component in `H^0(S,R^q) (x) H^0(S,R^q)^dual` is the identity -- which, taking the
diagonal of that piece, is the same as asking that ~~each invariant class in `H^0(S, R^q)` be
algebraic on the total space~~, or at least that **the projector onto that space be algebraic**.
[Corrected 19:35 KST: the struck clause is FALSE, and only the second survives. A projector can be
algebraic with nothing in its image algebraic -- take the constant family `S x A`, where the required
class is the Kuenneth projector of `A` spread over `S x S`. See the correction section at the end.]

That is precisely the global invariant cycle situation of line G, and `H^0(S, R^{2p})` is precisely
where our flat Weil class sits.

## Conclusion of the hand computation

> `B(X)` for an abelian pencil splits into a relative half, which is Lieberman's theorem made
> relative and should be fine, and a base half, which is the algebraicity of the projector onto the
> invariant classes `H^0(S, R^q)` -- and that is ~~the variational Hodge conjecture for this pencil~~
> a statement neither implying nor implied by it. [Corrected 19:35 KST; see the end of the file.]

So on my own reckoning **line L is the same problem relabelled**, and the relabelling buys nothing
beyond clarity. The apparent softness of "B is only about `Lambda`" evaporates because on a curve base
the inversion of `f^*(pt)` is forced through the invariant classes, which is where all the difficulty
has been all along.

Two caveats on my own derivation, which the sub-agent should be read against. **Both were later
resolved in my favour** -- see the two check sections at the end.
- I have not checked that `Lambda` splits cleanly rather than only up to the filtration; the Leray
  filtration is split by the decomposition theorem but the splitting is not canonical, and a
  non-canonical splitting might not be algebraic. If the splitting itself needs to be algebraic, that
  is an extra demand I have not accounted for, and it would make matters worse, not better.
- Step 2's claim that Lieberman's formula is universal enough to be relative is the one I would most
  like confirmed from the source (Lieberman 1968, Thms 1 and 3; Kleiman 1968 appendix). If it is not
  universal, step 2 fails too and the line is worse than I say.

**Revised odds that line L is genuinely softer than the Hodge conjecture: 15% down to 4%.** I will
keep it open only until the sub-agent reports, in case the literature knows something that this
reduction does not see -- in particular whether anyone has proved the algebraicity of the invariant
projector for abelian pencils in relative dimension <= 3, which is where our note says B is known,
since that case would show the mechanism and its limit.

---

## Checked against the literature, 23 December 2026. Substance right, two caveats resolved, one sharpening.

`l_lefschetz_pencils.md` settles both caveats in my favour and corrects one statement.

- **Caveat 1 resolved.** The Leray decomposition here IS canonical and algebraic: it is the eigenspace
  decomposition of multiplication-by-`n` (Tankeev 2008, Section 1.2, eq. (1.2), citing Kleiman
  Lemma 2A3). So the splitting costs nothing, as I hoped but could not justify.
- **Caveat 2 resolved.** Lieberman is indeed relative: powers of the Poincare class give algebraic
  isomorphisms `H^k(C, R^{2d-i}) -> H^k(C, R^i)` for every `k` (Tankeev 2003, (6.2); 2008, proof of
  Thm 1.1). Step 2 stands.
- **Also confirmed:** cup product with the fibre class `H^0(C,R^i) -> H^2(C,R^i)` is an algebraic
  isomorphism (Tankeev 2008, (1.15)), which is the upward half of my step 3. And relative hard
  Lefschetz plus `B` on the fibres does NOT formally give `B(X)` -- so the gap I identified is real.
- **Sharpening, and a correction to my step 3.** The missing object is not "each invariant class is
  algebraic". It is a SINGLE Hodge class: Tankeev 2003 Theorem 10.1 gives a unique Hodge class
  `alpha_i(X/C)` in `H^0(C, R^i) (x) H^0(C, R^i)`, and `B_i(X)` holds if `alpha_i` is algebraic. That
  is one flat Hodge class on products of two fibres, which is a much tighter statement than mine. My
  identification of WHERE the gap sits was right; my description of WHAT must be proved was too coarse.
- **And the gap is exactly the Weil classes.** Tankeev 2003 Theorem 11.6: for imaginary quadratic
  multiplication of type `A_{d-1}`, `Lambda^{d+1-i}` is algebraic for every `i != d`. The only open
  degree is the middle one -- where the Weil classes live.
- **Compactification.** Andre's Lemmas 6.3.1 and 6.3.3 do give a genuine smooth abelian scheme over a
  smooth projective curve (torsion-free arithmetic group; the Bertini section misses the Baily-Borel
  boundary). No bad fibres, so the clean analysis applies verbatim.

So the hand derivation was sound. Its conclusion -- that `B` for abelian pencils is the same problem
relabelled -- is not merely my suspicion: **Tankeev 2008 Theorem 2.1 states the equivalence in print.**


## Second check, by an independent sub-agent on a stronger model, 23 December 2026, 19:35 KST

It re-derived the index bookkeeping by hand and numerically before opening any source (exact rationals,
`d = 3`, `SL_3(Z)` on `W + W^*`), then compared with Tankeev. **Verdict: architecture right, crux located
in the right place, final identification wrong.** What it adds beyond the first check:

**Against me, and these are the substantive ones.**

1. **"Each invariant class is algebraic" is false, not merely coarse.** The counterexample is one line:
   for the constant family `S x A` the required `alpha_i` is the Kuenneth projector of `A` spread over
   `S x S` -- algebraic, with nothing in its image algebraic. Worse for my reading: `B(X)` needs
   `alpha_i` for **all `i >= 2`, including odd `i`**, and for odd `i` the space `H^0(C,R^i)` contains no
   Hodge classes at all. So the "or at least the projector" clause was the only correct version and the
   rest of step 3 should have been written from it.
2. **"That is the variational Hodge conjecture for this pencil" does not follow.** `alpha_i` is a flat
   invariant Hodge class on `X_s x X-dual_t`, a product of **two different fibres**, so it lives on an
   abelian variety of twice the relative dimension, not on the pencil. The sufficient input in print is
   the Hodge conjecture for abelian varieties of that dimension (Tankeev 2008, Thm 2.1 proof, via his
   Lemma 1.1), not `(V)` for `X -> C`. Neither implication between the two is available: `(V) => alpha_i`
   fails for odd `i` and otherwise needs Abdulali's base point, and `alpha_i => (V)` fails because
   projectors say nothing about images. (A second session reading the same proof reports the auxiliary
   variety as having four times the relative dimension, from `X x X-dual` over `C x C`; the two counts
   disagree and I have not reconciled them. Nothing below turns on which is right.)
3. **"Known only in relative dimension <= 3" is a mis-summary and should not be cited again.** `B(X)` is
   known in ANY relative dimension for smooth abelian schemes, under hypotheses on the generic fibre's
   Hodge group (type `C_d`; `End = Z` with `d` odd or `d` not in `Ex(1)`; `d` in {4,10}). The `<= 3` and
   `<= 4` results are the *degenerate-fibre* papers -- Neron models and Kuennemann compactifications --
   and are themselves conditional on the Hodge conjecture for products of abelian varieties at the bad
   fibres (checked against the mathnet abstracts im9135, im9581, im2744).

**For me.**

4. **Step 1's caveat is void and for a reason that also supplies step 1**: the Leray splitting is the
   multiplication-by-`n` eigenspace decomposition, canonical and algebraic (Tankeev 2008 Section 1.2
   eq. (1.2), citing Kleiman 1968 Lemma 2A3).
5. **Step 2 holds, though not for my reason.** Lieberman 1968 could not be retrieved, so my "universal
   formula" reading stays unverified. What is certified is stronger than what I claimed: the relative
   Poincare bundle on `X x_C X-dual`, pushed along `j`, gives `j_* v^i` inducing algebraic isomorphisms
   `H^k(C,R^{2d-i}) = H^k(C,R^i)` for **every** `k`, all three columns at once.
6. **The crux block is where I put it**, `H^2(C,R^{2d-i}) -> H^0(C,R^i)` and nothing else. Its block
   table: `A = h^{d+1-i}` on the `p=0` column is surjective with kernel the invariant primitives;
   `B = pi . h^{d-i}` and `C` are isomorphisms; the matrix is anti-triangular, so the inverse is forced
   through `B^{-1}`. Verified numerically. The invariant column really is in the range where `Lambda`
   must be inverted, and is not matched off harmlessly against `H^2(C,R^{2p-2})`.
7. **"Buys nothing but clarity" was slightly too harsh on the Abdulali form.** Abdulali 1994 (full text
   retrieved) needs only **Standard Conjecture A** -- equivalently hom = num -- for the total space, not
   `B`: his Section 1 is a pure dimension count, `dim AH^{2b}(A_P)^Gamma = dim AH^{(0,2b)}(A)`,
   constructing no correspondence, and one of the two inequalities is free from (1.15). So the genuinely
   necessary input is strictly weaker than `B`. It is still open, since Tankeev's only route to it goes
   through the Hodge conjecture for the generic fibre.

**And the deciding question, answered against the line.** Every proved case in Tankeev 2003 Section 11
runs the same two lines: compute `H^0(C,R^i)` from the algebraic monodromy group, find it is `0` (`i`
odd) or `Q . h^{i/2}` (`i` even), conclude `alpha_i` is a multiple of `h^{i/2} (x) h^{i/2}`, done. The
base half is never *achieved*; it is **voided**, because its target contains nothing but the
polarization. No case proves the invariant projector algebraic for a reason independent of classes
already algebraic on the fibres. So my pessimism is confirmed by the proofs, not merely by their
absence -- and the one open smooth case, Thm 11.6, is exactly the Weil case.

**Revised odds that line L is softer than the Hodge conjecture: 4% down to ~1%.**

## Third-party check of the Tankeev quotations, 23 December 2026, 19:36 KST

A second session read the English translations and confirms both theorems word for word, with three
hypotheses that the retelling dropped. For Thm 10.1: "principally polarized" and "`i >= 2`", which cost
nothing (Remark 2.7, Section 6.7), and -- for Cor. 10.2 -- "without non-trivial constant Abelian
subschemes", which is what makes `H^0(C,R^1) = 0` available. For Thm 2.1 of 2008: both directions, no
restriction on the class of abelian varieties; `B => Hodge` is Andre Thm 0.6.2 (also Tankeev 2003
Cor. 2.3), `Hodge => B` is Tankeev's own. `Ex(1)` continues 500, 512, 864, 1024.

**One gloss of mine to fix.** "The gap is exactly the Weil classes" holds for `d` EVEN, where the
invariant space is `Q h^{d/2} + W`. For `d` odd there are no Hodge classes in `H^d` of a fibre at all,
type `(d/2,d/2)` being impossible; `alpha_d` is then a class of type `(d,d)` on a product of two fibres,
essentially the identity of the invariant space. The compressed phrasing invites a pointwise picture
that is wrong.

**Attribution note, 23 December 2026, ~20:00 KST (from the second session, which read Abdulali Section 6).**
The reduction "(an anchor) + [hom = num, i.e. Conjecture A, for the total spaces] => HC for abelian
varieties" is not ours and not new: it is Abdulali 1994, Main Theorem 6.1(b), "If Conjecture 5.3 is true
for all Kuga fiber varieties of Hodge type, then the Hodge conjecture is true for all abelian varieties",
with Remark 5.4 in the compact case. His anchor is free and classical (Weil: a subfamily with Hodge group
`Sp(F_0, beta_0)` whose Hodge ring is generated in degree 2). The CM theorem only shortens his chain
(Lemma 6.2 alone then suffices). Point 7 above stands as a statement about what his propagation needs.
