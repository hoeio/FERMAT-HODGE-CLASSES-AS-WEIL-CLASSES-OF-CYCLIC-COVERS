**VERDICT: line L closes, cleanly and from the literature. The gap in B for an abelian pencil is exactly the invariant-class column: everything except an algebraic inverse of `H^0(S,R^i) -> H^2(S,R^i)` is a theorem, and that one missing piece is a Hodge class in `H^0(S,R^i) (x) H^0(S,R^i)`, i.e. a flat Hodge class on products of two fibres (Tankeev, Izv. Math. 67:3 (2003), Theorem 10.1). Moreover the equivalence is in print: "The Hodge conjecture for all complex Abelian varieties is equivalent to the standard conjecture B(X) of Lefschetz type for all Abelian schemes pi : X -> C over smooth projective curves" (Tankeev, Izv. Math. 72:4 (2008), Theorem 2.1). B for abelian pencils is the Hodge conjecture for abelian varieties relabelled, not a softer problem. Odds that L is softer than HC: ~0.**

# Line L: conjecture B for abelian pencils

23 December 2026. Sources marked [R] were retrieved and read in this session (files in
`<scratchpad>/L/`, scratchpad = `<session scratchpad>`).
[M] = from memory, unverified. "Mine" = my own reasoning.

Sources retrieved:
- [T03] S. G. Tankeev, "On the standard conjecture for complex Abelian schemes over smooth projective
  curves", Izv. Math. 67:3 (2003) 597-635. Full English text, mathnet.ru im439 (`L/t439_fullteng.txt`). [R]
- [T08] S. G. Tankeev, "On algebraic cycles on complex Abelian schemes over smooth projective curves",
  Izv. Math. 72:4 (2008) 817-844. Full English text, mathnet.ru im753 (`L/t753_fullteng.txt`). [R]
- [Ab94] S. Abdulali, "Algebraic cycles in families of abelian varieties", Canad. J. Math. 46 (1994)
  1121-1134, DOI 10.4153/CJM-1994-063-0. Full text from Cambridge (`L/ab94.txt`). [R]
  (The earlier note could not open it. The DOI ending -063-5 in circulation is wrong; -063-0 is right.)
- [An96] André, Publ. IHES 83, §6.3 (`andre/andre96.txt`). [R]
- [Ar] Arapura, arXiv:math/0501348 (`B/math_0501348.txt`). [R]
- [ACLS] Ancona-Cavicchi-Laterveer-Saccà, arXiv:2304.00978v2, Introduction (`L/acl.txt`). [R]
- Tankeev's later papers: abstracts only, mathnet.ru im2744, 7826, 8041, 8227, 9005, 9135, 9481, 9581. [R, abstracts]
- Milne, arXiv:2612.32557v1 (`i_dl/milne2612.txt`). [R]

## (3) The Leray reduction (the crux)

Setting: `pi : X -> C` abelian scheme of relative dimension `d` over a smooth projective curve.

**What is a theorem.**
1. Degeneration and a CANONICAL, ALGEBRAIC splitting. [T08, §1.2, eq. (1.2)]: "we have a canonical
   decomposition `H^i(Y,Q) = (+)_q H^q(S, R^{i-q} mu_* Q)` ... `H^q(S,R^{i-q})` is naturally identified
   with the `n^{i-q}`-eigenspace of `Theta_n^*`", `Theta_n` = multiplication by `n` (citing Kleiman 1968,
   Lemma 2A3). `Theta_n^*` is an algebraic correspondence, so the projectors onto fixed fibre degree are
   algebraic. This disposes of caveat 1 in `l_leray_byhand.md`: the splitting is canonical and algebraic.
2. The relative part is algebraic. [T08, proof of Thm 1.1; T03 §6, (6.2)]: with `P` the Poincaré bundle on
   `X x_C X^vee` and `j : X x_C X^vee -> X x X^vee`, the algebraic class `j_* c_1(P)^i` "determines an
   algebraic isomorphism `H^k(C, R^{2d-i} pi_* Q) -> H^k(C, R^i pi^vee_* Q)`" for every `k`; and cup with
   `h^{d-i}` (`h` the relative polarisation) gives the algebraic isomorphism
   `H^k(C,R^i) -> H^k(C,R^{2d-i})`. So Lieberman's argument is indeed relative, column by column. This
   disposes of caveat 2 in `l_leray_byhand.md`. (Künnemann, Invent. 113 (1993), does this at the level of
   Chow motives: [M], not opened.)
3. Base direction, upward. [T08, (1.15)]: cup with the fibre class is "a canonical algebraic isomorphism
   `H^0(C,R^i pi_* Q) -> H^2(C,R^i pi_* Q)`".

**What is missing, exactly.** By Kleiman's criterion (`B_i(X)` iff there is an algebraic isomorphism
`H^{2 dim X - i}(X) -> H^i(X)`; [T03, §1.2 item 3], citing Kleiman 1968 Thm 2.9) one must map the three
pieces of `H^{2d+2-i}(X)` isomorphically to the three pieces of `H^i(X)`:
- `H^1(C,R^{2d+1-i}) -> H^1(C,R^{i-1})`: relative, item 2. Done.
- `H^0(C,R^{2d+2-i}) -> H^2(C,R^{i-2})`: relative (item 2) then cup with the fibre class (item 3). Done.
- `H^2(C,R^{2d-i}) -> H^0(C,R^i)`: relative gives `H^2(C,R^{2d-i}) -> H^2(C,R^i)`, and then one needs an
  algebraic INVERSE of item 3. **This is the only open piece.**

[T03, Theorem 10.1] makes it precise: there is a unique Hodge class
`alpha_i(X/C) in [H^0(C,R^i) (x) H^0(C,R^i)] cap H^{i,i}(X x X)` such that
`alpha_i cup cl(X x X_s)` induces the algebraic isomorphism `[j_* v^i]_* : H^2(C,R^{2d-i}) -> H^2(C,R^i)`;
"If `alpha_i` is algebraic, then the algebraic class `[Delta_* cl(X_s)] o [j_* v^{i-2}] + j_* v^{i-1} + alpha_i`
induces an algebraic isomorphism `H^{2d+2-i}(X,Q) -> H^i(X,Q)` and conjecture `B_i(X)` holds." The three
summands are the three bullets above. `B_0, B_1` hold unconditionally [T03, §6.7].

So, plainly: **relative hard Lefschetz + Lieberman on fibres does NOT formally give B(X). The gap is the
column `H^0(S,R^i)`, the flat invariant classes, where our Weil class sits.** `alpha_i` is the
"identity of the invariant space `I^i = H^0(C,R^i)`", a flat section of `R^{2i}(pi x pi)_* Q` over
`C x C`, i.e. a monodromy-invariant Hodge class on `X_s x X_t`. This is Proposition P of
`andre_route.md`; it is Tankeev 2003, not new.

Is Lambda compatible with the decomposition? Mine, checked: with `L = eta + m*f^*[pt]`, `eta` raises
fibre degree by 2 and `f^*[pt]` raises base degree by 2, and they commute; `H^*(X)` is an
`sl_2 x sl_2`-module (fibre direction by relative hard Lefschetz, base direction with only 1- and
2-dimensional representations because the base is a curve), and the Hodge-theoretic
`cLambda_L = Lambda_eta + (1/m) Lambda_base`. Verified numerically that
`(eta + m h, Lambda_eta + Lambda_h/m, grading)` is an `sl_2`-triple on all `V_a (x) V_b`, `a <= 4`,
`b in {0,1}` (inline numpy check, this session). `Lambda_eta` is algebraic (item 2); so
`B(X)` iff `Lambda_base : H^2(C,R^i) -> H^0(C,R^i)` is algebraic. Same conclusion as Tankeev.

Independent corroboration of the mechanism in general: [ACLS, Introduction, item (2)]: "Inverting the
action of `L_B` on the cohomology of `B` is not enough for inverting `beta`. Indeed `f^* H(B)` coincides
only with the factor `H^*(B, pR^{-d_X} f_* C_X)` ... This is the most tragic point."

**Sharpest confirmation that the gap is the Weil class and nothing else.** [T03, Theorem 11.6]: if
`End(X_etabar) (x) Q` is imaginary quadratic and the semisimple part of `Lie Hg` is simple of type
`A_{d-1}`, "the isomorphism `Lambda^{d+1-i} : H^{2d+2-i}(X,Q) -> H^i(X,Q)` is algebraic for any `i != d`",
with `dim [H^d(X_s,Q)]^G = 2` (`d` odd), `3` (`d` even) computed in the proof. The single open degree
`i = d` is the middle degree, and the non-divisor invariants there are precisely the Weil classes
`wedge^d_K H^1`. For a pencil of Weil type, B(X) fails to be known in exactly one degree and for exactly
one reason: `alpha_d` restricted to `W (x) W`.

**One-sided vs two-sided, per pencil.** [T03, 10.1] proves `alpha_i` algebraic `=>` `B_i(X)`. The converse
for a fixed `X` (`B(X) => alpha_i` algebraic) is mine: under `B(X)` the class of `cLambda_L^{d+1-i}` is
algebraic, its `(Theta_n-eigen) (x) (Theta_n-eigen)` component in `H^0(C,R^i) (x) H^0(C,R^i)` is algebraic
because the eigenprojectors are, and by the `sl_2 x sl_2` computation that component is a nonzero multiple
of `Lambda_eta^{d-i} Lambda_base`, which differs from `alpha_i` by relative algebraic isomorphisms.
Sketch, not written out against signs; not needed for the verdict.

What B(X) buys for one pencil, in print: [Ab94, §1 outline, compact case] uses only the dimension
equality `dim AH^{(2d', 2m-2b)}(A) = dim AH^{(0,2b)}(A)` (standard conjecture A on the invariant column)
to get: "every Gamma-invariant algebraic cycle on a fiber `A_P` is the pullback of an algebraic cycle in
`AH^{(0,*)}(A)`", hence the space of algebraic invariant classes is independent of `P`. So B(X) plus one
fibre where the Weil class is algebraic gives it on all fibres; and conversely (trivially) Weil classes
algebraic on all fibres makes `alpha_d = sum w_k^vee (x) w_k` algebraic. For an André pencil (which has
the anchor fibre) B(X) is therefore EQUIVALENT to algebraicity of the Weil class on every fibre. Our
problem, relabelled.

**Compactification.** [An96, Lemme 6.3.1 and footnote 2]: "pinceau compact de variétés abéliennes" =
"un schéma abélien de base une courbe projective lisse sur C". The proof takes the Hodge-type family
over the Shimura variety for `G = Res_{E/Q} G_Hdg(A)_E` "et à un sous-groupe arithmétique sans torsion",
whose Baily-Borel boundary has codimension >= 2, and "une section linéaire lisse S ... de dimension 1 ...
ne rencontrant pas le bord"; `f` is the pull-back of the universal family to `S`. So it is a smooth,
proper abelian scheme over a smooth projective curve, no bad fibres; same in Lemme 6.3.3 ("puisque
p > 1, le bord ... est de codimension >= 2"). The clean Leray analysis applies verbatim. [R]

## (4) Converse and size of the gap

Written down, twice:
- [An96, §6.3, Remarque 2]: Thm 0.6.2 "ramène en particulier la conjecture de Hodge pour les variétés
  abéliennes à la question de savoir si l'involution de Lefschetz (ou de Hodge) sur les pinceaux compacts
  de variétés abéliennes est donnée par une correspondance algébrique. Ceci est à rapprocher de [Ab94]".
  So the implication in PLAN_I ("the consequence, stated plainly") is André's own remark.
- [T03, Corollary 2.3]: "If the Grothendieck standard conjecture B(X) holds for all Abelian schemes
  pi : X -> C over smooth projective curves C, then the Hodge conjecture holds for all Abelian varieties."
  [T03, Corollary 10.2]: same with "the Hodge cycles `alpha_i(X/C)` are algebraic for all `i >= 2` and all
  principally polarized complex Abelian schemes without non-trivial constant Abelian subschemes".
- [T08, Theorem 2.1]: the equivalence, quoted in the verdict. Proof of the converse: `alpha_i` is a Hodge
  class in `H^0(C x C, R^{2i}(pi x pi^vee)_* Q)`; HC for the generic geometric fibre of
  `X x X^vee -> C x C` (an abelian variety) plus [T08, Lemma 1.1] (invariant Hodge classes on the generic
  fibre spread to algebraic classes on the total space) gives `alpha_i` algebraic; then [T03, 10.1].
  [T08, Corollary 2.1]: HC for abelian varieties implies B, C, D for all such X.

So "B for abelian pencils" is neither weaker nor stronger than HC for abelian varieties. Equivalent.

## (1) Status of B for non-isotrivial abelian schemes over projective curves

The earlier note's "known only in relative dimension <= 3" is wrong as a summary. What is known:

Smooth abelian schemes over smooth projective curves, ANY relative dimension `d` [T03]:
- Thm 11.2: B(X) if `Lie Hg(X_etabar)` is simple of type `C_d`. Then `H^0(C,R^i) = 0` (`i` odd),
  `Q h^{i/2}` (`i` even), so `alpha_i` is a multiple of `h^{i/2} (x) h^{i/2}`.
- Cor 11.3: `End(X_s) = Z` for some geometric fibre and `d` odd. Cor 11.4: same with
  `d not in Ex(1) = {4,10,16,32,64,108,126,256,...}`. Cor 11.5: `End(X_s) = Z` and `d in {4,10}`.
- Thm 11.6 / Cor 11.7: imaginary quadratic endomorphisms, type `A_{d-1}`: all degrees except `i = d`.
- Thm 11.8: "some geometric fibre `X_s` is a simple Abelian variety of prime dimension `d`": then
  `Lambda^{d+1-i}` "is algebraic for any `i != d`"; the proof gives full B(X) in every sub-case except
  the imaginary quadratic one (totally real of degree 1 or `d`, and CM = potentially constant).
- [T08, Thm 1.1]: if HC holds for a generic (Weil) geometric fibre, then hom = num on X (conjecture D,
  via A); [T08, Cor 2.1] as above.
No hypothesis on level or principal polarisation is needed (B is isogeny- and base-change-stable,
[T03, Remark 2.7, Thm 1.6]); the hypothesis is always on the invariants of the generic fibre.

With degenerate fibres (Néron models, smooth compactifications), relative dimension <= 3 or 4, abstracts
only: im2744 (2010; threefolds, includes all smooth families of surfaces with kappa <= 0), im8041 (2014),
im8227 (2015), im9005 (2021: fourfolds fibred by abelian 3-folds, "if the endomorphism ring ... of the
generic geometric fibre is not an order of an imaginary quadratic field"), im9481 (2024: bad semistable
reduction somewhere), im9135 (2022: relative dimension 4, `End = Z`, toric rank 1, CONDITIONAL on HC for
`A_delta x A_delta'`), im9581 (later: `End = Z`, type `C_{d-1}`, semistable, conditional on Hodge classes
of products of Albanese varieties of special fibres). "<= 3" is the range of the degenerate-fibre papers,
not of the smooth case.

Pattern: every known case is one where the invariant column is spanned by products of divisor classes,
and the only excluded smooth case is the Weil one. No case is known in which B(X) is proved while the
fixed part contains a class not already known algebraic on fibres.

Not found: any result of Kleiman, Lieberman, or Künnemann on B for the TOTAL SPACE of a non-isotrivial
abelian scheme (Künnemann's results are relative/Chow-level and on regular models; [M], not opened).
Abdulali's contribution is [Ab94] (conditional, L2 version for non-compact Kuga varieties, Main Theorem
6.1 (a),(b)); his Conjecture 5.3 is a weak L2 form of standard conjecture A (statement OCR-garbled in my
copy; unverified wording). Milne arXiv:2612.32557: confirmed, concerns abelian varieties themselves
(rationality conjecture, Hodge standard conjecture); no occurrence of "abelian scheme", "pencil" or
"total space"; does not touch this.

## (2) Arapura

[Ar] arXiv:math/0501348 [R]. Exact content relevant here:
- Thm 4.1: for X, equivalent: `M_hom(X)` semisimple abelian; `M_hom(X) -> M_A(X)` equivalence; hom = num
  on all powers; Lefschetz standard conjecture for X.
- Lemma 4.2: if Y is motivated by X and all powers of X satisfy one of D, B, HC, GHC, so do Y and its powers.
- Cor 4.3: "The Lefschetz standard conjecture holds for any variety motivated by a curve or surface. In
  particular, it holds for a uniruled threefold, a unirational fourfold."
- Listed examples (Introduction): abelian varieties (Jacobian motivated by its curve), moduli of stable
  parabolic bundles on a curve, Hilbert schemes of points on a surface, moduli of stable bundles on an
  abelian or K3 surface.
Method: show `[Y]` is a direct summand, in André's category, of sums of twists of powers of a curve or
surface; B for powers of curves/surfaces is Lefschetz (1,1) + Kleiman. No fibration/Leray argument. No
mention of abelian schemes, pencils, Kuga varieties, Tankeev or Abdulali (grep of the full text).
Does it nearly cover abelian pencils? No: "X motivated by curves/surfaces" would need the invariant-column
projector to be cut out by cycles coming from curves and surfaces, which is `alpha_i` again. And if a
fibration method existed it would hit the wall named in [ACLS] item (2).

## (5) Literature sweep

- rstation.ai, hodge_conjecture, quoted full-text queries (raw output `L/rs_sweep.txt`, `L/rs_sweep2.txt`):
  "Lefschetz standard conjecture" 14 hits, "standard conjecture" 16, "standard conjectures" 16,
  "abelian scheme" 20, "abelian schemes" 5, "Kuga" 98, "relative hard Lefschetz" 3 (288, 243, 71),
  "conjecture B" 4 (292, 288, 226, 107), "Abdulali" 40, "Künnemann" 2, "Arapura" 9, "Tankeev" 5,
  "motivated cycles" 7, "pencil of abelian" 0, "abelian pencil" 0, "Lefschetz involution" 0.
  Grep of all 292 saved abstracts for B/Tankeev/Lefschetz involution near abelian scheme/pencil/André:
  one hit (292), unrelated (Barbieri-Viale balancing). Nothing on B for abelian pencils or on André's
  Remarque 2. Titles only were inspected for the rest; bodies not opened.
- hexagonmath.org: "Lefschetz standard conjecture" 2 (2612.04457v2 "equivalent to critical surjectivity
  on ... the Segre square"; 2612.00586v1), "motivated cycles" 1 (2612.01812v2), others 0. None on abelian
  schemes. Not opened.
- arXiv API: no hits for B + "abelian scheme(s)" or + Tankeev (Tankeev does not post there). B + fibration:
  2304.00978 [ACLS], 2407.05177 (Maulik-Shen-Yin, Hitchin systems), 2007.11872 (Voisin), 2608.13403,
  math/0703005. All about Lagrangian fibrations, where a second fibration swaps `eta` and `beta`; no
  analogue for a pencil over a curve.

## What to correct in our files (I edited nothing)

- `PLAN_I.md` / `PLAN_F.md` / `andre_route.md`: "B known only in relative dimension <= 3" -> known in all
  relative dimensions when the fixed part is generated by the polarisation [T03, 11.2-11.5, 11.8]; open
  exactly when the fixed part has an exceptional class, and then only in that degree [T03, 11.6].
- `andre_route.md` Proposition P ("my own; not found in a text") = [T03, Thm 10.1] (the "<=" half), and the
  "clean equivalence" it hoped might be publishable = [T08, Thm 2.1]. Not new. Its prediction of
  Tankeev's imaginary-quadratic exception is confirmed by [T03, 11.6], which states the reason itself.
- `l_leray_byhand.md`: conclusion right. One imprecision: the missing piece is not "each invariant class
  algebraic" but the single tensor `alpha_i in H^0 (x) H^0` (algebraic on products of two fibres); the two
  agree once one fibre has the classes algebraic, which André's pencils do.

## Residual (the only doors not shut by this)

None inside line L. The statement "B(X) for a Weil pencil" is "the Weil class `alpha_d|_{W (x) W}` on
`X_s x X_t` is algebraic", a Weil-type class in dimension `2d`; strictly no easier than the original.
The non-compact L2 variant [Ab94, Conj. 5.3] is the same column in L2 cohomology.

---

## Two glosses of the headline to fix, 23 December 2026, 19:36 KST

Checked by two further sessions against the same translations; the quotations stand word for word, and
these are refinements of my own summary, not of Tankeev.

1. **"The gap is exactly the Weil classes" holds for `d` even only.** There the invariant space is
   `Q h^{d/2} + W`. For `d` odd a fibre has no Hodge classes in `H^d` at all -- type `(d/2,d/2)` is
   impossible -- and `alpha_d` is a `(d,d)` class on a product of two fibres, essentially the identity
   of the invariant space. The compressed phrasing invites a pointwise picture that is wrong. Note the
   consequence: `B(X)` demands `alpha_i` for every `i >= 2` including odd `i`, i.e. in degrees where the
   Hodge conjecture for the fibres has nothing to say.
2. **The converse half cannot be run for a single pencil.** Tankeev's Lemma 1.1 needs the Hodge
   conjecture for a generic geometric fibre of `X x X-dual` over `C x C`, not for `X_s`. The headline's
   "B for abelian pencils is the Hodge conjecture for abelian varieties relabelled" is a statement about
   the two classes of problems, not about one pencil and its fibres.
3. Also dropped in the retelling of Thm 10.1: "principally polarized" and "`i >= 2`" (both free, by
   Remark 2.7 and Section 6.7), and, for Cor. 10.2, "without non-trivial constant Abelian subschemes",
   which is what makes `H^0(C,R^1) = 0` available.
