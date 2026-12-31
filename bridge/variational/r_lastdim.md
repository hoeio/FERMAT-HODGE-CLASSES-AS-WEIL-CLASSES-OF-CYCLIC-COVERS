# Closing the last dimension: what exactly is missing

*28 December 2026. Written by the main session (AI), not checked by a human. Lemma numbers here are local.
Companion files: `r_lastdim_prior_art.md` (literature/rStation scan, sub-agent), `r_cusp_rank.md` +
`r_cusp_rank.py` (cusp computation, sub-agent).*

## 0. Question and short answer

Setting. `F` a quartic CM field, `S` the 8-dimensional Shimura variety of abelian eightfolds of Weil type
for `F` (rank `m = 4`, signature `(2,2),(2,2)`), `pi : A -> S` the universal family at fine level, `w` the
flat Weil class (`wedge^4_F H^1`, codimension 2). `T` a 7-dimensional irreducible subvariety of `S` (a
"deficit-1" cover family: `G_27` with ten reflections, or `H_4 x mu_3`, over `F = Q(sqrt5, sqrt-3)`;
`nonmonomial.md` section 3) carrying a family of cycles `Z_t` with `[Z_t] = c w_t` (rStation 40 supplies
these on every member of a finite-cover family).

Question. What extra input passes from `T` to `S`?

Short answer.
1. There is **no Hodge-theoretic obstruction** in the last direction (Prop. 1): `T` is Hodge-generic, so
   every Hodge class of every `Z_t^{+-}` and of every mixed correspondence with a fixed CM variety stays
   Hodge on all of `S`. The problem is pure deformation theory.
2. The **global** routes all reduce to the bounded-degree criterion already in the project
   (`anchor_reduction.md`, Bhattacharjee Thm 12.2/13.1): Hecke translates of `T` carry cycles of bounded
   *normalized* degree (Lemma 2) but unbounded degree, so they do not close it.
3. The **local** route reduces to one obstruction: the class `o(nu) in ker(sigma) subset H^1(N_Z)` of the
   transverse direction, plus its higher-order analogues; Lemma 3 gives a dimension criterion
   ("no new obstruction"). Neither is computable for the actual cycles (curves of genus 3241 and correspondences through
   Fermat Jacobians).
4. The hypersurface makes the *hypotheses* of the local criterion free (every piece of the cycle is
   Hodge-generic, Prop. 1) and shrinks the first-order question to one class `o(nu)`. It does **not** touch
   the decisive quantity, the obstruction defect `d = k - (h^0 - f) >= 0` of Lemma 3. So "deficit 1" is not
   "almost there": it is the same decisive problem as at the anchor, under strictly better hypotheses
   (referee's formulation, `r_lastdim_referee.md`).

**Prior art (sub-agent scan, all 339 rStation abstracts + manuscripts of 67, 75, 133, 318; details in
`r_lastdim_prior_art.md`).** Nothing passes from a codimension-one locus to the whole locus in the same
rank. 318 (27 Dec) stops at exactly this point in type III ("point-supplied hypersurface", dominance open).
67 Thm B transfers a hypersurface only downward in rank. No eightfold family of dimension >= 3 over the
quartic fields of the deficit-1 table is on the board (133 has 2-parameter ones). Obstructions-in-`ker sigma`:
Buchweitz-Flenner math/9912245, Iacono-Manetti 1112.0425, Manetti math/0507287, Pridham 1208.3111. The
bound of Lemma 3 is not displayed anywhere the scan looked; it is a formal consequence. The only
"virtual cycle => (V)" theorem (Bae-Kool-Park 2208.09474) is for Calabi-Yau fourfolds.

## 1. Hodge-genericity

**Prop. 1.** Let `T` be the image of the Hurwitz component checked in `r_cusp_rank.md` (period rank 7
there; other components not checked), so `dim T = 7`. Then `T` lies
in no proper special subvariety of `S`. Consequently, for very general `t in T` and every CM abelian
variety `E`, the Hodge classes on `A_t^k x E^l` are the parallel transports of Hodge classes at a very
general point of `S`.

*Proof.* `S` is a connected Shimura variety for `G = Res_{F0/Q} SU(h)` (up to centre), `F0 = Q(sqrt5)`,
domain `D_{2,2} x D_{2,2}`, each factor of dimension 4. A special subvariety of dimension 7 would need a
Q-subgroup `H` whose domain is `D_{2,2} x D'` with `dim D' = 3`. The projection of `H` to the first real
factor is then all of `SU(2,2)`. Every Q-subgroup of `Res_{F0/Q} SU(h)` with this property contains
`Res_{F0/Q}` of an `F0`-subgroup that is all of `SU(h)` at one place, hence everywhere (`SU(h)` is absolutely
simple), or it is a diagonal `Q`-form, of domain dimension 4. So no 7-dimensional special subvariety
exists. Hodge loci of the variation `H^*(A^k) (x) H^*(E^l)` (with `E` constant CM) are special
subvarieties. The generic Hodge group of `A_s` is `Res SU(h)`, which is semisimple, so Goursat gives
`Hdg(A_s x E) = Hdg(A_s) x Hdg(E)` at very general `s` (no correlation with the CM torus is possible).
So `T` lies in none of the proper ones. []

Two standard facts are used: the orbit of a reductive `H_i(R)` through a point of the domain is a
holomorphic, totally geodesic subdomain, and a proper `H_i` has a proper orbit. The proper Hermitian
subdomains of `D_{2,2}` (type `IV_4`) have dimension at most 3 (`IV_3`, the Siegel space of genus 2).

*The subgroup step, in detail (Goursat).* Let `H` be the connected Q-group of a special subvariety,
`H_1, H_2` its images in the two factors `G'_C, G'^tau_C` of `G_C`. Galois permutes the two factors, so
`H_1` and `H_2` are Galois conjugate; in particular `H_1 = G'_C` iff `H_2 = G'^tau_C`. If both are full,
Goursat and simplicity of `G'` leave `H = G` or `H` the graph of an isomorphism (a diagonal form, domain
of dimension 4). Otherwise both are proper, each domain has dimension `<= 3` (the largest proper
Hermitian subdomain of `D_{2,2} = SO(4,2)/K` has dimension 3), total `<= 6`. So the possible dimensions are
8, 4, or at most 6; never 7.

**Consequence.** Write `Z_t = Z_t^+ - Z_t^-`. Each `[Z_t^{+-}]` is a Hodge class at very general `t in T`,
hence its Hodge locus contains `S` near `t`. So Bloch's semiregularity theorem *would apply as stated* to
`Z_t^{+-}` (or to any perfect complex with that Chern character) if the semiregularity map were injective.
No "Hodge-locus condition" remains in the last direction.

## 2. Global routes: bounded degree and Hecke

Input (project, `anchor_reduction.md` items 1-2): `Sigma_{c,D}` = locus where `c w_s` is the class of
`Z^+ - Z^-` with `deg_L Z^{+-} <= D` is Zariski closed. Some `Sigma_{c,D}` Zariski dense iff (V).

**Lemma 2 (normalized degree).** For a Hecke operator from `G(Q)` (an `F`-linear isogeny
`phi : A_t -> A_{t'}` with `phi^* L' = q L` numerically, acting on the Weil line by a rational scalar;
a general `F`-linear isogeny scales it by `det_F phi in F^*`, and then `c` must be replaced by a norm),
the ratio `deg_L(Z^{+-}) / c` changes by a bounded factor, and is *invariant* under `[N]^*` and `[N]_*`: `[N]^*` multiplies the class by `N^4` and the
degree by `N^{16-12} = N^4`; `[N]_*` multiplies both by `N^{12}`.

*Proof.* Projection formula and `[N]^* L = N^2 L` for symmetric `L`: `[N]^*Z . L^6 = N^{-12} [N]^*Z .
([N]^*L)^6 = N^{-12} N^{16} Z.L^6`. Similarly for `[N]_*`. []

So Hecke translates `h(T)` of `T` (countably many distinct hypersurfaces, since `T` is not special) lie in
`Sigma_{c_h, D_h}` with `D_h / c_h` bounded; for infinitely many distinct `h(T)` the pairs `(c_h, D_h)`
cannot stay bounded (each `Sigma_{c,D}` is closed and contains only finitely many of them unless it is `S`). The Chow argument needs `(c, D)` bounded.
This is the Baire wall in its exact form: *one would have to divide a cycle by `c_h`.* I found no mechanism
that divides. (Limits of `Z_h / c_h` are positive currents of bounded mass; every real `(2,2)` class on a
torus is already a difference of such, so the limit carries no information.)

Other cover families through `S` with ten branch points are finitely many; I have not proved a bound for
all cover sources (other bases, more branch points with the same `m`), so this is a remark, not a lemma.

**Lemma B (one component).** (V) holds iff some irreducible component `P` of the relative Chow variety of
pairs `(Z^+, Z^-)` with class `c w` has image not contained in a proper closed subset; in particular (V) holds if the
component through the `T`-family has image strictly larger than `T`. (Trivial: the image is irreducible and
closed.) Two different hypersurface families (say `G_27` and `H_4 x mu_3`, if they land in the same `S`)
would close the gap only if their cycle families lie in *one* component; no mechanism links cycles coming
from different groups.

## 3. Local route: the transverse obstruction

Let `Z = Z_t^+` (say an l.c.i. subscheme; for singular cycles replace by a perfect complex and `N_Z` by
`Ext^1(E,E)` etc.). The relative Hilbert scheme `H_S` of `A/S` near `[Z]`:

- first order: the obstruction map `ob : T_t S -> H^1(N_Z)` vanishes on `T_t T` (the cycle exists along
  `T`), so it is determined by one class `o(nu)`, `nu` a normal vector. Its image under the semiregularity
  map `sigma : H^1(N_Z) -> H^3(Omega^1_{A_t})` is `nu ⌟ [Z] = 0` (Prop. 1).
- Hence first-order extendability in the last direction is exactly `o(nu) = 0`, which holds if `sigma` is
  injective on the line `C o(nu)`.

**Lemma 3 (no new obstruction).** Work with a perfect complex `E` on `A_t` (e.g. `O_Z` for the
effective piece `Z` of the cycle whose Weil component is nonzero; one piece suffices, since `O_F` acts on
the Weil line by `a^4` and these span `F`). Write `h^0 = dim Ext^1(E,E)` and let `H_S` be its relative
deformation space over `S`. Let `K` be the space spanned by the relative *curvilinear* obstructions, `k = dim K`.
Buchweitz-Flenner (math/9912245, Prop. 5.9 with 4.2, 4.4, 5.7, 5.8) give `K subset ker sigma` when
`ch(E)` stays horizontal over `S` (true by Prop. 1); they do *not* prove it for all small extensions
(their introduction says so). The bound below then comes from their Cor. 6.12 (Kawamata), not from a
Kuranishi presentation with `k` equations. For the difference `Z^+ - Z^-`
use pairs, with obstruction space `K_+ + K_-`. Let `f = dim_{[E]}` of the deformation space on fixed `A_t`. Let
`f = dim_{[Z]} Hilb(A_t)`. Then the image of `(H_S, [Z]) -> (S, t)` has dimension at least

    8 - k + (h^0(N_Z) - f).

In particular (V) follows if `k <= h^0(N_Z) - f`: the transverse direction creates no obstruction
beyond those that already cut down `Hilb(A_t)`. Since `K` also contains the absolute obstructions,
`f >= h^0 - k` always, so the defect `d := k - (h^0 - f)` is `>= 0` and the criterion is exactly `d = 0`.

*Proof.* Buchweitz-Flenner Cor. 6.12: `dim H_S >= dim S + h^0 - dim(curvilinear obstructions)
= 8 + h^0 - k`. (Valid for coherent `E`, e.g. `O_Z`; a genuine perfect complex is not covered there.) Fibre dimension is
upper semicontinuous on the source, so fibres near `[Z]` have dimension `<= f`, and the image has dimension
`>= dim H_S - f`. []

*Status (checked against arXiv math/9912245v1, 29 Dec 2026).* (Lemma 3 was first stated with "for all small
extensions"; that is **not** what Buchweitz-Flenner prove, and the statement above has been corrected to the
curvilinear form.) Their
introduction says so outright: a Deligne-cohomology interpretation "would show that all obstructions of F
vanish under σ and not merely the curvilinear ones as we show here". What they do prove, all for a coherent
sheaf (or subspace) on a family with compact Kähler fibres, never for a general perfect complex:
(i) Prop. 4.2 / Cor. 4.3: `σ_k(ob(ξ)) = <ξ, ch_{k+1}(F)>`, with `ob = <*, -At(F)>` (Prop. 4.4) and
`σ = Tr(* · exp(-At(F))) : Ext^2(F,F) -> prod_k H^{k+2}(Λ^k L)` (Def. 4.1), so the codimension-2 piece we
use is `σ_1 : Ext^2 -> H^3(Ω^1)`. (ii) Prop. 5.9 (with Lemmas 5.7, 5.8, 5.10): over an artinian base,
for an extension `S ⊂ S'` by `N` whose Jacobi map `d : N -> Ω^1_{S'} ⊗ O_S` "is injective" (5.6 (*)),
and `E_0` I-semiregular (`σ_I` injective), `E` extends to `X'` iff `ch_I(E)` lifts horizontally. The proof
shows, without injectivity of `σ`, that the obstruction lies in `ker σ_{I,N}` whenever `ch_I` lifts
horizontally; but only for extensions with injective Jacobi map. These include the curvilinear ones
(Thm. 9.2 (2),(3)), not all small extensions. (iii) Thm. 7.2 (`X -> Σ` proper smooth, `X_0` bimeromorphic
to Kähler, `F_0` coherent, `S` the relative semiuniversal base): `dim S >= dim Ext^1(F_0,F_0) - dim ker σ`.
There is **no `dim Σ` term**, and no Hodge-locus hypothesis. It uses only the Jacobi-injective extensions
(Prop. 6.13 (1), 9.4). So 7.2 does not give the `8 + ...` bound. Thm. 5.1 is the Bloch-type statement
(horizontal `ch_I` plus `σ_I` *injective* implies `E_0` deforms over the whole smooth base). Theorem 7.8
is the subspace analogue of 7.2 (with `τ`), and 7.3 is its absolute version. **What survives:** BF
Cor. 6.12 (Kawamata), `dim S >= dim Σ + dim Ex(a_0,C) - dim V` with `V` the span of the *curvilinear*
obstructions, applies to the relative problem with `Σ = (S,t)`. Relative curvilinear extensions have
injective absolute Jacobi map (proof of 9.2 (3)), and `ch(E)` is horizontal over `S` (Prop. 1). So by (i),
(ii), `V ⊂ ker σ`. Hence the displayed bound holds with `k := dim V`. The proof must go through 6.12
(integral closure, Prop. 9.3), not through a Kuranishi presentation with `k` equations, which would need
all small extensions. For `d >= 0`, absolute curvilinear obstructions pull back to relative curvilinear
ones, so `V_0 ⊂ V` and `f >= h^0 - dim V`. This assembly from 4.2, 4.4, 5.7, 5.8, 6.12 and 9.2 is mine;
BF do not state it. Remaining gaps: BF's deformation statements are for sheaves and subspaces (`O_Z` is
fine, a genuine perfect complex is not covered), and the pair `(Z^+, Z^-)` is an elementary
product-theory step not in BF. The criterion is not
new in spirit (it is the standard expected-dimension count with the improved obstruction space); I record it
because it is the form in which a computation could close the last dimension.

**What `T` does and does not do here.** At a very general point of `T` every piece `Z^{+-}` and every
`ch_k(E)` is Hodge-generic, so the hypotheses of Lemma 3 hold automatically; at a CM anchor they can fail
(pieces may carry exceptional Hodge components that cancel only in the difference). And first order is one
class `o(nu)` instead of an 8-dimensional obstruction map. But knowing that the image has dimension
`>= 7` gives no information about `d`. The same is true of the categorical version (`p51_comparison_note.tex`,
Ob(M, mu)): the second-order obstruction set must contain 0 for the *transverse* first-order class, and
nothing about `T` constrains that class.

**Speculative: degenerate points.** An isolated anchor gives one smooth point. `T`
reaches the boundary of `S` (maximally degenerate covers), where `A_t` becomes a toric (Mumford)
degeneration and the cycle family has a combinatorial limit. A *logarithmic* version of Lemma 3 at the cusp,
plus openness of injectivity of `sigma` in the family, would turn the local question into a combinatorial
one. I know of no logarithmic semiregularity theorem of the needed form. The referee notes that this is not
specific to hypersurfaces, that the "combinatorial limit" is unjustified, and that openness of injectivity
of `sigma` needs an argument when `h^1` jumps. A research programme, not a step.

## 3b. Feasibility of computing `d` at the anchor (30 December 2026)

**Prop. 3b (unobstructed objects gain nothing).** If `E` is unobstructed on its own fibre (`f = h^0`), then
`d = k`, so `d = 0` iff all relative curvilinear obstructions vanish, i.e. iff `E` itself deforms along every
arc of `S`. *Proof:* substitute `f = h^0` in `d = k - (h^0 - f)`. []

So the defect criterion is weaker than semiregularity only for objects that are already obstructed on the
fixed abelian variety (singular points of their own moduli): the transverse obstruction must be absorbed by
fibre obstructions.

**Applied to the computable objects on record.**
- *Paper 51's bundle `F` on `E^4`:* `Ext^1 = 87` is spanned by tangents of an honest smooth family
  (`q_paper51.md`, item (c), checked independently), so `f = h^0 = 87`, and its second-order obstruction
  along `u` is non-zero (a curvilinear obstruction). Hence `d >= 1` for it: it fails the criterion, as it
  must if paper 51 is right.
- *Markman's section-12 secant objects (fourfolds, `K = Q(sqrt -d)`):* they fail first-order lifting
  (rStation 37 Cor. G', confirmed in `q_weak_criterion.md`), so `k >= 1`; `d = 0` would need them to be
  obstructed on the fixed fourfold by at least as much. Their fibre obstructedness is not known. Not our
  fields and the fourfold case is known by Markman's other methods, so this would be a consistency test only.
- *Our anchor `s_0` (papers 201/206):* the only cycles with a Weil component come through branched covers of
  Fermat surfaces with unknown singularities (`q_explicit_Z.md`, `SYNTHESIS.md` last section);
  semi-homogeneous bundles and everything from curves and divisors are Lefschetz (`anchor_reduction.md`). No
  object with a Weil component has computable `(h^0, f, k)`.

**Verdict.** `d` is not computable at the anchor with anything on record. The study ends here, negatively,
with one structural gain (Prop. 3b): any future candidate should be an object that is *obstructed* on the
fixed eightfold; an unobstructed candidate is equivalent to the old semiregularity question.

## 4. What is excluded

- **Curve-generated cycles.** Cycles built from curves `C -> A_t^k`, divisors, homomorphisms, Pontryagin and
  intersection products have classes in the Lefschetz ring (invariants of `U(h)`); Weil classes are not
  `U(h)`-invariant (the centre `U_F` acts on `wedge^4_F` by `a^4`). Classical (Milne 1999). So a non-Lefschetz algebraic cycle must enter somewhere (in rStation 40,
  through Fermat Jacobians); a correspondence through a CM variety built only from curves and divisors
  would still give Lefschetz classes.
- **rStation 67 transfer.** It lowers the rank (`(m,m)` hypersurface -> `(m-1,m-1)` domain), so from
  `m = 4` it reaches only `m = 2`, the quartic Weil fourfolds.
- **Our own fields.** No deficit-1 family exists for `Q(sqrt33, sqrt-3)`, `Q(sqrt21, sqrt-3)` or the cyclic
  quartic field of conductor 13 (they are not character fields of any group in the table). Even a
  complete solution for `Q(sqrt5, sqrt-3)` would say nothing directly about them.

## 5. Cusp structure (from the computation)

Result (`r_cusp_rank.md`, exact arithmetic over `F`, sub-agent; sanity tests on hyperelliptic,
`(Z/2)^2`, `S_3`, `Z/6` families reproduce the known ranks):

- **Both `G_27` (ten reflections) and `H_4 x mu_3` have generic period rank 7**: at a maximally degenerate
  cusp the seven monodromy logarithms `N_e` span a 7-dimensional Q-subspace of `Herm_2(F)` (Q-dim 8),
  with `dim_F W = 2` and `sum N_e` positive definite. Rank is lower semicontinuous, so the image is a
  hypersurface on the Hurwitz component of the start tuple (other components not checked). The note's
  earlier "about 60%" is now settled: **yes**.
- For `G_27` the rank-7 cusps are rare (113 hits in about 2 million tree/tuple evaluations; plain random
  braid walks reach only 6). For `H_4 x mu_3` the start tuple already gives rank 7.
- **The missing direction.** Near each such cusp, `T` is asymptotic to a translate of the hyperplane
  `ker ell`, `ell(X) = Tr_{F0/Q} tr(Y X)`. In all 24 exact cases `Y` has signature `(1,1)` at both real
  places and `det Y = -1` in `F0^*/N(F^*)`: `Y` is a hyperbolic plane, the same `GL_2(F) x Q^*` class for
  every tree. So the asymptotic hyperplane meets the open positive cone (`sum N_e` lies in it), and is not the
  tangent of a sub-tube (sub-tubes have even Q-codimension; `ker ell` is not `F0`-stable). This is a
  consistency check implied by Prop. 1, not independent evidence. A verification rerun with small search
  budgets (209 s) reproduced 15 exact rank-7 certificates, one `Y` class, all sanity tests passing. One unconfirmed run had `Y` of rank 1; ignore it
  unless reproduced.

## 6. Odds (revised)

- Closing the last dimension for a deficit-1 family by any route in sections 2-3 with tools now in hand:
  **about 2%** (down from "under 5%"). The reason is section 3: deficit 1 gives no leverage on the local
  question.
- A useful negative/structural output (this note and the cusp computation): done or nearly done.
- Recommendation: stop treating "deficit" as a measure of distance to (V). The only measure that matters
  is the semiregularity defect `k - (h^0 - f)` at one point, for some object with the right Chern
  character. That is Markman's programme, and the project's p51 note is the right place to push it.
