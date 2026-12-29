# Referee report on `r_lastdim.md` (28 Dec 2026)

*Written by an AI sub-agent acting as a hostile referee, 29 Dec 2026. No human has checked it. Scope: the six
points in the brief. `r_lastdim.md` itself was not edited. One sympy check (Lemma 2 exponents, dim_Q Herm_2(F) = 8;
a short local script, not included); everything else is by hand, with the references named.*

## Summary

| # | Claim | Verdict |
|---|---|---|
| 1 | Prop. 1: Hodge-genericity of T, Goursat step, "largest proper subdomain has dim 3", mixed Hodge loci with constant CM factor | **Correct.** Three small presentation gaps, listed below |
| 2 | Lemma 2: normalized degree | **Correct for `[N]`.** **Fixable gap** for general Hecke isogenies: the Weil class scales by `det_F` |
| 3 | Lemma 3: dimension of image | **Inequality correct, proof wrong as written** (tangent-space claim false). **Attribution partly wrong.** **Z^+/Z^- gap**, which is easy to close. The criterion is an equality case |
| 4 | "T gives no leverage on the local question"; degenerate points | **Overstated, partly wrong.** T gives two real advantages over a CM anchor. The degenerate-points remark is speculative and should say so |
| 5 | Curve-generated cycles are Lefschetz; Weil classes are not U(h)-invariant | **Correct.** The conclusion "must use correspondences through CM varieties" goes too far |
| 6 | Cusp interpretation | **Correct** (semicontinuity, asymptotic hyperplane, no sub-tube). It is a consistency check, not new evidence |

---

## 1. Prop. 1

**Verdict: correct.**

*Goursat step.* Let `H` be the connected Q-group of a special subvariety, inside `G = Res_{F0/Q} G'` with
`G' = SU(V,h)` over `F0`. Then `H` lies in `Res_{F0/Q}(p_1 H_{F0})`, and the two projections of `H_{Qbar}` onto
`G'^{sigma_1}`, `G'^{sigma_2}` are swapped by any Galois element that swaps the two embeddings of `F0`. So they are
conjugate, and one of them is full exactly when the other is. This is right.

- **Both projections full.** `G'` is absolutely almost simple of type `A_3`, so Goursat leaves two cases: `H = G`,
  or `H` is the graph of an isogeny. A graph projects isomorphically to each factor, so its domain is the graph of a
  (anti)holomorphic map `D -> D` and has dimension 4.
- **Both projections proper.** The domain of `H` lies in the product of the orbits `H_i(R) . h_i`.

*"Largest proper Hermitian subdomain of `D_{2,2}` has dimension 3".* Correct. `D_{2,2} = SU(2,2)/S(U2 x U2)` is
`SO(4,2)/SO(4) x SO(2)`, the type IV_4 domain. Its maximal totally geodesic complex (holomorphically embedded)
subdomains are:

- `IV_3 = H_2`, from `Sp_4(R) = SO(3,2)`, dimension 3;
- `IV_2 = H x H`, dimension 2;
- the 2-ball `SU(2,1)`, dimension 2;
- discs.

So the maximum is 3. Cite Satake, *Algebraic structures of symmetric domains*, or Ihara's classification of
holomorphic totally geodesic subdomains. The proof needs two facts it does not state:

- (a) `H_i(R) . h_i` really is a holomorphically, totally geodesically embedded Hermitian subdomain. This holds
  because `h_i` factors through `H_{i,R}`, so `Lie H_i` is a sub-Hodge structure of `Lie G'` of type
  `{(-1,1),(0,0),(1,-1)}`.
- (b) A *proper* connected reductive `H_i` that contains `h_i(S)` has a *proper* orbit. If the orbit were all of
  `D`, the totally geodesic orbit would have full dimension, and since `SU(2,2)^ad` is simple, `H_i^nc` would be
  everything.

Add these two sentences. So the possible dimensions are 8, 4 and at most 6. 7 is impossible, and T (dimension 7,
irreducible) lies in no proper special subvariety. Weakly special subvarieties add nothing, because `G` is Q-simple.

*Mixed Hodge loci with a constant CM factor E.* The conclusion is correct, but the stated reason ("no central
torus that could correlate") needs to be replaced by the real one.

1. The VHS `H^1(A_s) + H^1(E)` on `S` is the pullback of a Shimura-type VHS along `S = S x {e} -> Sh(G x T_E)`,
   where `e` is a special point. So its Hodge loci are intersections of special subvarieties with a special
   subvariety. They are special in `S`: the torus factor has a point as its orbit, so the domain of
   `MT(A_s x E)` projects isomorphically to that of `MT(A_s)`.
2. The real reason there is no correlation: the generic `Hdg(A_s) = Res SU(h)` is **semisimple**. By Goursat,
   a connected subgroup of `Hdg(A) x Hdg(E)` that surjects onto both factors has a common quotient that is
   connected, abelian and a quotient of a semisimple group, so it is trivial. Hence `Hdg(A_s x E) = Hdg(A_s) x Hdg(E)`
   generically, and the Hodge classes on `A^k x E^l` are exactly `Hodge(A^k) (x) Hodge(E^l)`.
   - Note that correlations would not threaten Hodge-genericity of T anyway. A correlation present at the generic
     point of `S` is parallel-transported like everything else. Only *extra* correlations on a proper locus would
     matter, and those loci are special.

*Consequence paragraph.* Correct, and stronger than the note uses (see point 4). At very general `t in T`, *every*
Hodge class on `A_t`, including each `[Z_t^+]` and `[Z_t^-]` and every `ch_k` of any perfect complex, stays Hodge
on a neighbourhood in `S`. This is exactly the Buchweitz-Flenner hypothesis "all `ch_k(E)` stay Hodge"
(`anchor_reduction.md`, condition (a)). Say so.

*Dependency.* Everything rests on `dim T = 7`. `r_cusp_rank.md` proves this only for the Hurwitz component of the
start tuple. Prop. 1 should be stated for that component.

## 2. Lemma 2

**Verdict: arithmetic correct; fixable gap for general isogenies.**

- **`[N]^*`.** `[N]^*` acts on `H^4` by `N^4`. `[N]^*L == N^2 L` numerically, and this holds for any `L`, not only
  symmetric ones, because `L` and `[-1]^*L` are algebraically equivalent. Then
  `[N]^*Z . L^6 = N^{-12} [N]^*Z . [N]^*L^6 = N^{-12} N^{16} (Z . L^6) = N^4 (Z . L^6)`.
- **`[N]_*`.** `[N]_* [N]^* = N^{16}` gives `[N]_* = N^{12}` on `H^4`. The degree is
  `[N]_*Z . L^6 = Z . [N]^*L^6 = N^{12} Z . L^6`.
- Effective cycles stay effective under both operations, so the same scaling holds for `Z^+` and `Z^-` separately.
- Checked symbolically on a product-of-elliptic-curves model (`lem2.py`).

**Gap.** For an F-linear isogeny `phi`, `wedge^4_F phi^*` multiplies the Weil line by `det_F(phi^*)`, which lies
in `F^*`. The Weil classes form a 4-dimensional Q-space, an F-line, not a Q-line. So `phi^* (c w_{t'})` is in
general not a rational multiple of `w_t`, and "a factor depending only on `(deg phi, q)`" is not well defined.

**Fix**, either of:

- restrict to Hecke operators from `G(Q)`, possibly up to the centre and a similitude, where `det_F` is 1 or
  rational; or
- define `Sigma` with the class ranging over a bounded subset of the Weil lattice, and replace `c` by the lattice
  index or by `|N_{F/Q}(.)|^{1/4}`.

The Hecke conclusion is unaffected.

**Also in section 2** (not in the brief, but a referee would flag them):

- **"`c_h -> infinity`"** is a tautology, not a fact. If infinitely many `h(T)` had bounded `(c, D)`, then (V)
  would hold. Write it as a dichotomy.
- **Lemma B's "equivalently"** is wrong as stated. (V) could come from a component that does not pass through the
  T-family. Only the direction "component through T has image strictly larger than T" implies (V) holds. The
  inference from that larger image to all of `S` is fine: the image is irreducible, closed and contains a 7-fold.
- **"Other cover families ... finitely many at m = 4 with bounded degree each"** is not established.
  - `nonmonomial.md` classifies only primitive groups containing a reflection, with CM degree at most 8.
  - The relative-Prym families of type `S_N x mu_k` show that infinitely many group data can reach small `m`.
  - Bounded cycle degree per family is not proved anywhere.
  - Either prove it or delete the sentence. Nothing downstream needs it.

## 3. Lemma 3

**Verdict: the inequality is right, but the proof as written is wrong, the attribution needs correcting, and the
Z^+/Z^- issue must be addressed.**

**(a) The proof's tangent-space claim is false.** `T_{[Z]} H_S` has dimension `h^0(N_Z) + dim ker(ob)`, where
`ob : T_t S -> H^1(N_Z)` is the first-order obstruction map. This is `8 + h^0` only when `o(nu) = 0`, which is the
very thing in question. The correct argument is the relative Kuranishi presentation (Kollár, *Rational Curves on
Algebraic Varieties*, I.2.14-2.17):

    O^_{H_S,[Z]}  =  O^_{S,t}[[x_1, ..., x_{h^0}]] / (f_1, ..., f_k)

This holds as soon as the obstructions to lifting over **every** small extension of `O^_{S,t}`-algebras lie in
`K (x) I`, with `dim K = k`.

- Why `k` equations suffice: the universal obstruction for `P/m_P J -> P/J` lies in `K (x) J/m_P J`, and the
  induced map `(J/m_P J)^vee -> K` is injective.
- Since `O^_S` is regular of dimension 8, this gives `dim_{[Z]} H_S >= 8 + h^0 - k`.

The phrase "obstructions at points near [Z]" is unnecessary. The hypothesis is formal at `[Z]`.

**(b) The fibre-dimension step is correct**, and can be done without semicontinuity. For the component `H'`
through `[Z]`:

    dim H' <= dim im(H') + dim_{[Z]}(fibre) = dim im + f

Chevalley's upper semicontinuity, as invoked in the note, gives the same result.

**(c) Attribution.** The hypothesis needs a **relative** obstruction theory with values in `ker sigma`, valid for
**all** small extensions, not only curvilinear ones.

- **Bloch 1972** (Thm 7.1). Relative, lci subschemes, class staying in `F^p` over the base. The conclusion
  (`Z` lifts) is proved, but by Iacono-Manetti's own account the argument controls only *curvilinear*
  obstructions. That is enough for Bloch's lifting theorem, but it does not give the full statement that
  obstructions lie in `ker sigma`, which the `k`-equations count needs. So "this is the content of Bloch's
  theorem" is inaccurate.
- **Iacono-Manetti, arXiv:1112.0425.** All obstructions lie in `ker sigma`, but for **embedded deformations in a
  fixed `X`**. They also assume an extendable normal bundle. This gives the absolute statement on `Hilb(A_t)`,
  not the relative one over `S`. It must not be cited for `H_S/S`.
- **Buchweitz-Flenner, arXiv:math/9912245.** Relative: deformations of a module or perfect complex along a given
  deformation `X'/S'`, with the semiregularity map annihilating the obstruction when the Chern character stays
  horizontal in `F^p`. This is the right source. It is a statement about `O_Z` as a sheaf, or about a perfect
  complex, not about the Hilbert functor.
  - Passing to `H^1(N_Z)` needs a comparison. In the local-to-global sequence, `H^1(N_Z)` only maps to
    `Ext^2(O_Z, O_Z)` modulo `d_2 : H^1(N_Z) -> H^3(O_Z)`.
  - So either state Lemma 3 for the deformation functor of the perfect complex: tangent space `Ext^1(E,E)`,
    obstructions in `ker(sigma_BF) subset Ext^2(E,E)`, `f` the fibre dimension of that moduli. Lemma 3 holds
    verbatim with those replacements. Or cite a relative embedded result: Pridham 1208.3111, or the Lepri-Manetti
    / Bandiera-Lepri-Manetti relative L-infinity results, after checking that they cover a moving ambient.
- **Precise fix:** "(Hypothesis) all obstructions of the relative deformation functor of `E` over `(S,t)` lie in
  `K subset ker sigma_E`. This holds with `K = ker sigma_E` by Buchweitz-Flenner (relative), because every
  `ch_k(E)` stays Hodge on `S` (Prop. 1)."

**(d) Z^+ and Z^- separately versus the difference.** The note applies everything to `Z = Z^+` alone and then says
"(V) follows". Two things must be said.

1. **Deforming one effective piece suffices, if its Weil component is nonzero.** At very general `t in T`, the
   Hodge classes in `H^4` are the Lefschetz classes plus the Weil F-line. Write `[Z^+_t] = a_+ + lambda_+` with
   `a_+` in the Weil line and `lambda_+` Lefschetz, and similarly for `Z^-`. Then `a_+ - a_- = c w`, so at least
   one of `a_+, a_-` is nonzero.
   - If that piece deforms over a dominant component, its Weil component is algebraic on general `s`, since
     Lefschetz classes are algebraic everywhere.
   - O_F acts on the Weil line by `a -> a^4`, and `{a^4}` spans `F` over Q. So one nonzero algebraic Weil class
     gives all of them.
   - So Lemma 3 should be applied to **the piece with nonzero Weil component**.
2. **Deforming both pieces separately and taking the fibre product is not enough.** The component of
   `P^+ x_S P^-` through `(Z^+, Z^-)` need not dominate. If one wants the difference, apply Lemma 3 to the
   Hilbert scheme of pairs `H_S x_S H_S`. There `h^0 = h^0(N_+) + h^0(N_-)` and `K = K_+ (+) K_-`. That this is a
   legitimate obstruction space uses Prop. 1: *each* class stays Hodge.
   - If only the difference stayed Hodge, the obstruction constraint would be the weaker
     `sigma_+(ob_+) = sigma_-(ob_-)`, an obstruction space of dimension
     `dim ker(sigma_+ - sigma_-) >= dim ker sigma_+ + dim ker sigma_-`.
   - This is exactly the situation at a CM anchor; see point 4.

**(e) The criterion is an equality case. State this.** Absolute obstructions, where the base extension is
trivial, are a special case of relative ones. So `K` also contains all obstructions of `Hilb(A_t)` at `[Z]`, and
`f >= h^0 - k` holds automatically. The defect `d := k - (h^0 - f)` is therefore always `>= 0`. Lemma 3 reads
`dim im >= 8 - d`, and the criterion is `d = 0`: the fibre Hilbert scheme must be as obstructed as `K` allows.
`r_lastdim_prior_art.md` section 3 ("no slack") makes this point. `r_lastdim.md` should too, because it is the
honest form of the criterion.

**(f) Section 3, first bullet.** Correct. `ob` is linear and vanishes on `T_t T`, so it is determined by `o(nu)`.
`sigma(o(nu))` is the contraction of `KS(nu)` with `[Z]`, which is zero. This uses only that the class stays
Hodge, so the weaker form (the class `c w` is flat) suffices for the difference, but not for `Z^+` alone. The last
sentence, "`o(nu) = 0` holds if `sigma` is injective on `C o(nu)`", is a tautology given `sigma(o(nu)) = 0`.
Replace it with: "first-order: `o(nu) = 0` iff `o(nu)` is not in `ker sigma`, which is impossible, so the condition
is `o(nu) = 0` itself. Semiregularity enters only through `dim ker sigma`."

A further hidden assumption: "the cycle exists along T" needs the `Z_t` to form a *flat family of subschemes*
(or of complexes) near `t`. They are only given pointwise. Baire and countability of the relative Hilbert scheme
give such a family over a dense open subset of a finite cover of T, so choose `t` there.

## 4. "T gives no leverage on the local question"; degenerate points

**Verdict: overstated, and partly wrong.** At the level of the *final* criterion (`d = 0`), it is true that T
does not constrain `d`. Knowing the image has dimension at least 7 says nothing about the formal bound. But the
note's comparison "Lemma 3 at a point of T gives the same bound as at any other point (including the anchor
`s_0`)", and the headline "not easier than at an isolated anchor point", ignore two real advantages.

1. **Hodge-genericity of every effective piece.** At very general `t in T`, each `[Z_t^+]` and `[Z_t^-]`, and every
   `ch_k` of any complex, stays Hodge on `S` (Prop. 1).
   - At the anchor `s_0` (a Fermat/Shioda-derived, presumably CM point), the pieces `Z_0^+` and `Z_0^-` may carry
     exceptional Hodge components that cancel in the difference.
   - Then neither piece can deform over `S` at all.
   - Bloch and Buchweitz-Flenner apply to `Z_0^+` only if its whole class is generic, and to a complex `E` only
     if *every* `ch_k(E)` is generic. At a CM point that is an extra condition, and it can fail. At a very general
     point of T it is automatic.
   - So the hypothesis of Lemma 3 is free on T and not free at `s_0`. That is leverage.
2. **First order collapses to one class.** On T the first-order obstruction map has rank at most 1, with image
   `C o(nu)`. At an isolated anchor it is a linear map out of an 8-dimensional `T_{s0}S`. This is a real reduction
   of the first-order problem from eight conditions to one. It does nothing for the higher orders, which are the
   actual difficulty.

**Fix.** Replace section 0 item 4 and the paragraph "Why T does not help here" with: "T makes the *hypothesis* of
Lemma 3 automatic (Prop. 1) and reduces the first-order problem to one class. It gives no information on the
defect `d = k - (h^0 - f)`, which is what decides (V)." The conclusion of section 6 ("deficit is not a measure of
distance to (V)") survives in that weaker form.

**Degenerate points.** Speculative. Present it as a heuristic, not as "the one thing T offers".

- **Not specific to a hypersurface.** The maximally degenerate covers lie over a 0-dimensional cusp of the
  boundary, not in `S`. Any positive-dimensional cover family that reaches that cusp has the same feature.
- **"The cycle family has a combinatorial limit" is unjustified.** The rStation 40 cycles are correspondences
  through a *constant* Fermat Jacobian. Their limits lie in the degenerate fibre times `E`, and nothing makes them
  toric or combinatorial.
- **"Openness of injectivity of sigma in the family".** This is fine where `h^1(N_{Z_s})`, or `Ext^2`, is locally
  constant, because then `sigma` is a map of bundles. With jumping it needs an argument: a perfect-complex model
  of `sigma` and semicontinuity.
- **No such theorem is available.** A log version of Lemma 3 would need a log Buchweitz-Flenner theorem over a
  toroidal compactification, with `w` replaced by its image in the limiting mixed Hodge structure (Hodge-Tate here).
  None is known to the referee.

## 5. Curve-generated cycles

**Verdict: correct; the last inference goes too far.**

The Lefschetz group of the generic Weil-type `A` with `End^0 = F` is the centralizer of `F` in `Sp`, which is
`Res_{F0/Q} U(V,h)`. The operations in the list preserve `L`-invariants:

- curve classes on any abelian variety are Lefschetz (hard Lefschetz `H^2 ~ H^{2g-2}`);
- divisors are Lefschetz;
- homomorphisms `B -> B'` intertwine Lefschetz groups, because `L(B x B') = L(B) x L(B')` when they share no
  factor, and acts diagonally on powers;
- exterior and Pontryagin products (push-forward along addition), cup products and push-forward along projections
  all preserve invariants.

Milne, *Lefschetz classes on abelian varieties* (Duke 1999), identifies the `L`-invariants with the classes
generated by divisors. This holds even for curves on the cover Jacobian `J_t`, with `A_t` an isogeny factor, and
for correspondences with *any* abelian variety, CM ones included, as long as the cycles there are themselves built
from curves and divisors. Weil classes: `U(h)` acts on the line `wedge^4_F V` through `det : U(h) -> U^1_F`, which
is surjective. On the scalars this is `a -> a^4`, not identically 1. So Weil classes are not `L`-invariant.
Correct.

**Overreach.** "So the cycles on T must use correspondences through CM varieties." What is forced is that
*somewhere a non-Lefschetz algebraic cycle must enter*: Shioda's Fermat cycles, a cubic fourfold, or any variety
that is not an abelian variety. A correspondence through a CM abelian variety built only from curves and divisors
still yields Lefschetz classes, by the argument above. **Fix:** "must use an algebraic cycle that is not Lefschetz
on some auxiliary variety (as rStation 40 does, via Fermat cycles on Fermat Jacobians)."

## 6. Cusp interpretation (section 5)

**Verdict: correct.** Small precisions below.

- **Lower semicontinuity.** Correct. In tube coordinates at the 0-dimensional cusp,
  `z(s) = sum_e (log s_e / 2 pi i) N_e + psi(s)`, with `psi` holomorphic on the whole polydisc (Schmid's nilpotent
  orbit theorem). In the coordinates `u_e = log s_e` one has `dz/du_e = N_e/2 pi i + s_e d(psi)/ds_e`, which tends
  to `N_e/2 pi i`. So the differential has rank at least `dim_C span(N_e) = dim_Q span(N_e)` at all points near the
  cusp. Here `N_e` lies in `U(Q) = Herm_2(F)`, of Q-dimension 8, which matches dim S; the sympy check confirms
  the dimension. The set where the rank is at least 7 is open and nonempty, so the generic rank on the irreducible
  Hurwitz component is 7.
  - Two standard facts are used implicitly and should be cited: `psi(0)` lies in the big cell of the compact dual
    where tube coordinates are defined; and the boundary coordinates `s_e` of `M_{0,10}`-bar give normal crossings,
    with the ramification factors only rescaling the `N_e`.
- **Asymptotic hyperplane.** Correct, read correctly. `ell(N_e) = 0` for all `e` gives
  `ell(z(s)) = ell(psi(s)) -> ell(psi(0))`. So near the cusp T is the graph of an exponentially small function over
  the complex affine hyperplane `ell = ell(psi(0))`. It approaches only through the 7-dimensional simplicial cone
  spanned by the `N_e`.
- **"Meets the open positive cone (as it must)".** Correct, because `sum N_e` lies in `ker ell` and is positive
  definite. What this forces is only that `Y` is not semidefinite of the same sign at both places. The (1,1)
  signatures are extra information.
  - Sanity filter for the unconfirmed rank-1 `Y`: such a `Y` would have to be semidefinite with *opposite* signs at
    the two places. If the reproduced run violates this, it is a bug.
- **"Not the tangent of a sub-tube".** Correct.
  - A special subvariety of `Res`-type through this cusp has unipotent part `Res_{F0/Q}U'`, with `U'` an
    `F0`-subspace of `Herm_2(F)`, so its Q-codimension is even.
  - A diagonal subvariety has codimension 4.
  - `ker ell` has Q-codimension 1, and it is not `F0`-stable: `F0`-stability would force `tr(YX) = 0`, which is
    codimension 2.
  - But this is *implied by* Prop. 1, not independent evidence for it. "This agrees with Prop. 1" should read
    "consistent with Prop. 1, as it must be". The Landherr class of `Y` is a correct invariant whose meaning is not
    yet clear, and the note should not draw conclusions from it.

---

## Required changes, in order of importance

1. **Lemma 3 proof.** Replace the tangent-space sentence with the relative Kuranishi presentation (Kollár I.2.17)
   and the hypothesis "all small extensions". Restate Lemma 3 for perfect complexes with the Buchweitz-Flenner
   relative statement, or justify the Hilbert-functor version. Remove the attribution of the relative `ker sigma`
   statement to Bloch's theorem and to Iacono-Manetti: the first is curvilinear, the second absolute.
2. **Lemma 3 scope.** Say which effective piece is deformed: the one with nonzero Weil component suffices. For the
   difference, use the pair Hilbert scheme with `K_+ (+) K_-`. Add the remark that `d >= 0` always and that the
   criterion is `d = 0`.
3. **Section 0 item 4 and section 3 "Why T does not help".** Soften as in point 4. T makes the hypotheses free and
   reduces first order to one class; it does not touch `d`.
4. **Section 4.** "Must use CM correspondences" becomes "must use a non-Lefschetz algebraic cycle somewhere".
5. **Lemma 2.** Handle `det_F` for general isogenies. **Lemma B:** "equivalently" becomes "in particular".
   **Section 2:** delete or prove "finitely many other cover families with bounded degree".
6. **Prop. 1.** Add facts (a) and (b) of point 1, a citation for the IV_4 subdomains, and the
   semisimplicity/Goursat argument in place of "no central torus". Restrict to the checked Hurwitz component.
7. **Section 5.** Call the sub-tube remark a consistency check.

None of these changes the note's bottom line: closing the last dimension needs `d = 0` at some point for some
object. They do change its headline claim that a deficit-1 family is "the same problem as the anchor". It is the
same *decisive* problem, under strictly better hypotheses.
