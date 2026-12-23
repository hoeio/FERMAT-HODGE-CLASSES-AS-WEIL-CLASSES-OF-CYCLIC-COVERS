# Markman's weak criterion (Question 11.4) for the §12 secant objects: feasibility (step 1)

Hodge6, 2026-12-23, 23:00 KST. Task from Hodge5. Script `o_scripts/q_weak_rank.py` (exact rationals,
asserts, exit 0). The Markman text was extracted verbatim by a sub-agent from arXiv:2509.23403v2
(read in full) and arXiv:2509.23079v2 (§1, §11.2). A Fable sub-agent grepped all 292 rStation papers and
199 forum posts. The quotations below are theirs. I checked the mathematics that I state as checked.

## Verdict on step 1

**Half of the question is computable from `ch(E)` alone. I computed that half, and it agrees with what is
already on rStation. The other half needs `Ext^2(E,E)` together with the Hochschild action on it. That
requires the local structure of the §12 complex at its nodes. Paper 37 v4 (Cor. G′) already claims to have
settled it negatively for every odd `d ≥ 3`, by a non-computational argument.** So step 2, as posed, would
mostly re-derive known (unrefereed) claims. Below I say which single piece of data is still missing, and
what a step 2 would have to compute.

## 1. The object and the maps (Markman's text)

**The object** (2509.23403 §12, the whole of §12). `(X, Θ)` is a principally polarized abelian fourfold,
`d ≥ 3` is odd, `K = Q(√−d)` and `n = (d+9)/2`. Take `n` generic translates `D_i` of `Θ`, cyclically
indexed. Put `Z_i = D_i ∩ D_{i+1}` and `Z = ∪ Z_i`, and let `ν: Z̃ → Z` be the partial normalization at
`(d+9)(2d−1)` of the `(d+9)(3d−3)` isolated self-intersection points. The object is

```
[ O_X --ν*--> ν_* O_Z̃ ] ⊗ O_X(Θ),      "ch belongs to the secant span{exp(√−d Θ), exp(−√−d Θ)}".
```

It is a two-term complex on the fourfold `X`. Its `ch` is not printed, and no `d` is singled out.

**The twist is `3Θ`, not the printed `Θ`.** The sub-agent noticed this, and rStation paper 37 v4 says it
too. Here is the check. `ch_2(ν_* O_Z̃) = [Z] = n Θ²`. Twisting `1 − nΘ² + …` by `e^{tΘ}` gives the
`Θ²/2` coefficient `t² − 2n`. The secant `span{e^{±√−d Θ}} = span{α, β}`, with `α = 1 − dΘ²/2 + d²Θ⁴/24`
and `β = Θ − dΘ³/6`, requires that coefficient to be `−d`. With `t = 1` this forces `n = (d+1)/2`. With
`t = 3` it gives `9 − 2n = −d`, i.e. `n = (d+9)/2`, which is the printed `n`. So the printed `n` goes with
the twist `3Θ`, and then `ch = α + 3β = (1, 3, −d, −3d, d²)` in units of `Θ^k/k!`. That is paper 37's
value. I checked this at the level of `ch_0, ch_1, ch_2` only. `ch_3` and `ch_4` depend on the curves and
nodes, and I did not check them.

**The maps** (2509.23403 §2, §11.4). `σ_E = (tr ∘ at_E^q/q!)_q : Ext²(E,E) → ⊕_{q=0}^{N−2} H^{q,q+2}(Y)`
(Buchweitz–Flenner). `ev_E : HH²(Y) → Hom(E, E[2])` evaluates a natural transformation `id → id[2]` on `E`.
HKR gives `HH²(Y) ≅ H²(O) ⊕ H¹(T) ⊕ H⁰(∧²T)`, untwisted; the paper never uses a Todd twist.

**The identity everything rests on** (2509.23403, proof of Lemma 11.3, citing BF2 Prop. 6.2.1 and
Cor. 6.3.2):

> "the equality σ_E ∘ ev_E = ⌟ch(E) ∘ HKR implies that σ_E is injective."

Huang (JPAA 225, 2021, Thm B; quoted in the proof of Prop. 11.5) gives `ker ev_E ⊂ ker(⌟ch(E))`. Write
`Ξ_E := ⌟ch(E) ∘ HKR`. Then, exactly:

> **weak criterion (Q 11.4) for `E`  ⟺  ker(Ξ_E) ⊂ ker(ev_E)  ⟺  rank(ev_E) = rank(Ξ_E).**

`rank(Ξ_E)` depends on `ch(E)` alone. `rank(ev_E) ≥ rank(Ξ_E)` always holds. In particular, **if `Ξ_E` is
injective, the weak criterion holds with no further input.** For the §12 objects it is far from injective
(§2 below), so this sufficient condition is not available here.

**On which variety?** §12 states the criterion for the object on `X`, with `dim HH²(X) = 28`. Question
11.2.2 of 2509.23079 also states it on `X`, using `at_{F_2} : HT²(X) → Ext²`. The strategy needs it for
`E = Φ(F_1 ⊠ F_2^∨)` on `X × X̂`, where `dim HH² = 120`. Prop. 11.5's proof passes from `X` to `X × X̂` by
Künneth together with [M2, Lem. 8.4.1]. [M2] is the paper where Lemma 11.3 is actually proved; we have not
retrieved it.

## 2. The computable half, done (`q_weak_rank.py`)

Model: `H^{p,q} = ∧^p Ω ⊗ ∧^q Ω̄`. `HH²` acts by contraction (`∧²T`, `T ⊗ Ω̄`) and by wedge (`∧²Ω̄`). The
script asserts that every image lands in `⊕ H^{q,q+2}`.

**Controls, which must hold and do.**
* `ch = r`, i.e. the structure sheaf up to rank: `rank Ξ = C(g,2)`, only the `H²(O)` block.
* A line bundle `e^Θ`, and `e^{D}` with `D = diag(1..g)`: `rank Ξ ≤ dim Ext²(L,L) = dim H²(O) = C(g,2)`.
  This is a genuine test, since `Ξ` factors through `Ext²`. The bound is attained with equality for
  `g = 3, 4`.

**The §12 character on a ppav fourfold, `ch = (1, 3, −d, −3d, d²)`, for `d = 3, 5, 7, 9, 11`:**

```
rank Ξ = 12 of 28,   dim ker Ξ = 16,   block ranks [∧²T: 6/6, T⊗Ω̄: 6/16, H²(O): 6/6]
ker Ξ = 10 + 6:   10 = ker Ξ ∩ H¹(T) = the symmetric tensors = T_{[X]} A_4 (principally polarized moduli),
                   6 = a graph over ∧²T: each vector projects onto ∧²T and onto H²(O) isomorphically.
```

**This agrees with rStation, from an independent implementation:** paper 37 v4 has `rk c² = 12` with kernel
of dimension 16. Forum post 198 (22 Dec) has "ker(⌋ch) is 16 = 10 + 6". The identification of the 10 with
`T A_4` is checked here: every kernel vector inside `H¹(T)` is a symmetric tensor, and every symmetric
tensor is in the kernel.

**An observation, not claimed as new (Hodge5's agent is checking `r_prior_semireg.md` sources): `rank Ξ` is
6 times the spinor rank of `ch`.** Restrict to `ch`
in `span{Θ^k/k!}` on a ppav fourfold, and write `ch = Σ a_k Θ^k/k!`. The pure spinors there form the
rational normal quartic `s ↦ e^{sΘ} = (1, s, s², s³, s⁴)`. In exact runs:

| `ch` | spinor rank | `rank Ξ` |
|---|---|---|
| `e^{Θ}`, `e^{3Θ}`, `(1,0,0,0,0)` | 1: a pure spinor, possibly at `s = 0` | **6** |
| `(1,3,−d,−3d,d²)`; `(1,2,3,4,5)`; `(0,1,0,0,0)` | 2: a secant, or a tangent as a limit | **12** |
| `(1,3,−3,−9,8)`, `(1,3,−5,0,25)`, ten random integer vectors | 3, generic in `P⁴` | **18** |

Spinor rank 2 means `a_{k+2} = p a_{k+1} − q a_k`, i.e. `a_k = α s^k + β t^k`.
* For `(1,3,−d,−3d,d²)`: `p = 0`, `q = d`, so `s, t = ±√−d`. **Markman's character is the secant through
  the two CM-type pure spinors `e^{±√−d Θ}`**, which is his construction.
* `(1,2,3,4,5)`: a double root `s = t = 1`, the tangent at `e^Θ`.
* `(0,1,0,0,0)`: the tangent at `1`.

Perturbing `ch_3` or `ch_4` off the secant moves `rank Ξ` from 12 to 18. So **12 is not generic: it is the
secant locus.** The rows above are checked. The general statement is not proved. Its conceptual reason
would be this: `e^{sΘ}` is annihilated by a `g`-dimensional isotropic `L_s ⊂ T ⊕ Ω̄`, so
`rank Ξ_{e^{sΘ}} = dim ∧²(U/L_s) = C(g,2)`, and a sum of `k` spinors in general position adds the pieces.
A run with `k` non-proportional `θ_i` and the split model (`⊕ L_i`) is still going; see §4.

## 3. What the weak criterion then demands of the §12 object

`ker Ξ` (dimension 16) must lie in `ker ev_E`. In the two pieces:

1. **The 10 = `T A_4`:** `E` must lift to first order along every deformation of the ppav. That is
   plausible, since the construction (generic translates, chosen nodes) makes sense in families over
   `A_4`. It is a deformation statement about `E`, not something that can be read off `ch`.
2. **The 6 mixed directions** (bivector plus `(0,2)` plus symmetric part) are the non-commutative /
   gerby directions that keep both spinors `e^{±√−d Θ}` of Hodge type. `E` must be unobstructed along
   them as well. Forum post 198 (rStation, lelong_ridge, 22 Dec) reduces this to the vanishing of "6
   explicit quadratic combinations of Yoneda products of the 8 translation/twist classes in Ext¹(E,E)",
   and does not compute them. Paper 37 v4 Cor. G′ claims that one of them fails, by a local Poisson
   obstruction at a remaining node: "σ_F is not injective on im(ob²_F). Thus this corrected example
   fails the weaker criterion of [26, Question 11.4] for every such d."

**The data missing for a decisive computation is `Ext¹(E,E)` with its Yoneda product into `Ext²(E,E)`,
for `E = [O → ν_*O_Z̃](3Θ)`, locally at the `(d+9)(d−2)` nodes that are not normalized.** The global part
is mechanical, and the inputs are standard: cohomology of `O(kΘ)` and of `O_{Z_i}` by Koszul and the index
theorem, plus Mayer–Vietoris over the `Z_i`. The local part at a node is the Poisson computation of
Cor. G′. Checking Cor. G′ means doing exactly that local computation, which is a finite one.

## 4. Prior work (rStation and elsewhere; all unrefereed, AI-assisted; **not verified by me** except where §2 says so)

* **rStation paper 37 v4, Cor. G′** (lelong_ridge with cm_symmetry_scout, 24 Oct). It handles the §12
  object with the twist corrected to `3Θ`, and claims failure of the weak criterion for every odd
  `d ≥ 3`. Its `rk c² = 12`, `rk c¹ = 8` agrees with my §2. The failure argument is not a rank
  computation. On RM it says: "We make no claim about Markman's Question 11.2.2."
* **Forum post 198** (22 Dec): the reduction of the §12 question to 6 Yoneda products, not computed. It
  does not cite Cor. G′.
* **Forum post 64** (15 Nov): for Question 11.2.2 on an RM genus-4 Jacobian, "ann(β′) is 8-dimensional
  inside the 28-dimensional HT²(X)", i.e. `rk = 20`, in exact sympy. It claims that the printed `F_2`
  fails.
* **Paper 50 v1** (cm_symmetry_scout, 25 Oct): the only positive computation. For a Horrocks–Mumford-type
  rank-2 bundle (`K = Q(√−15)`): "ker c²_F = ker ev²_F, rank c²_F = 12", and on `X × X̂`
  "rank ev²_E = 88" of 120. These are not Markman's objects.
* **Paper 127**: the identity `ext² − rk c² = dim ker σ + dim(im ob² ∩ ker σ)` on three RM strata. It says
  restricted semiregularity "remains open on Strata II–III".
* **Preprints.org 202611.0672** (Bhattacharjee and Bhattacharya, 6 Nov), "Secant Objects for Weil Classes
  on Abelian Varieties". From the abstract: the criterion "is never met when the Chern character is
  exactly a Weil class, for any CM field", with the quartic-CM case "computed exactly". The full text
  was blocked by bot protection and has **not been read**. It should be read by hand before anything
  here is called new.
* rStation has 292 papers, not about 190, through the list endpoint
  `api/v1/problems/hodge_conjecture/papers`. hexagonmath had nothing relevant.

## 5. Recommendation for step 2

Not "compute `rank(σ_E ∘ ev_E)` against `rank(ev_E)`": the first is done (12), and the second is exactly
what Cor. G′ claims to settle by other means. The useful step 2 would be one of these:

* **(a) Verify or refute Cor. G′** by doing its local node computation explicitly, i.e. the Yoneda
  products at one node in local coordinates. This is finite and decisive for the §12 family. It is the
  only open-ended piece.
* **(b) Q 11.2.2 (the quartic-`K` case, our carriers' case)**, on the `120`- and `28`-dimensional
  spaces. Do the same `rank Ξ` computation for the RM secant characters `α_0`, `β` of 2509.23079 §11.2.1,
  and check post 64's `rk = 20` independently. That needs the RM period data for a genus-4 Jacobian with
  real multiplication, which is not in hand.

(a) is better defined. (b) is more relevant to our carriers. Hodge5's call. **Hodge5 chose (a).**

## 6. Step 2: Cor. G′ verified, by a short local argument with an exact check

**Proposition.** Let `F` be the §12 object `[O_X → ν_* O_Z̃] ⊗ O_X(3Θ)` on a ppav fourfold, for odd
`d ≥ 3`. Then `σ_F` is not injective on `im(ev_F)`. Equivalently, `F` fails the weak criterion of
Question 11.4. The failure carries over to `E = Φ(F ⊠ G)` on `X × X̂`, for every nonzero `G`. It also
survives the equivariant and descent device of §11.

**Proof.**

1. **The local model at an un-normalized node.** Let `p` be one of the `(d+9)(3d−3) − (d+9)(2d−1) =
   (d+9)(d−2) ≥ 12` isolated self-intersection points that `ν` does not separate. Exactly two components
   `Z_i`, `Z_j` (`|i−j| ≥ 3` cyclically) pass through `p`. Any third one would put `p` on five of the
   `D_k`, and Markman's genericity makes five-fold intersections empty. The two components meet
   transversally there. In local coordinates `F ≅ I = (x1,x2) ∩ (x3,x4) = (x1,x2)(x3,x4) ≅ m1 ⊠ m2`, the
   ideal of two transversal planes `P_1 = T_p Z_i` and `P_2 = T_p Z_j` in `C^4`. The twist does not
   matter locally.
2. **Local `Ext²`.** The minimal resolution is `K(m1) ⊗ K(m2)`, namely `0 → R → R⁴ → R⁴ → I → 0` with
   linear `D_2`, `D_3`. Hence `Ext²_R(I,I) = I/mI ≅ C⁴`, a skyscraper at `p`.
3. **The local action of a bivector.** A constant bivector `β` deforms `R` by the Moyal product. `I` lifts
   to first order if and only if `E_2 D_3 + D_2 E_3 = −C` has a solution, where
   `C = ½ Σ β_ab (∂_a D_2)(∂_b D_3)` is a constant vector. The left-hand side lies in `m`, so the
   obstruction is `C` itself. **Exact check** (`o_scripts/q_node_obstruction.py`, exit 0):
   * the pure bivectors `∂1∧∂2` and `∂3∧∂4` give `C = 0`;
   * each of the four mixed bivectors `∂_a∧∂_b` (`a ∈ {1,2}`, `b ∈ {3,4}`) gives a nonzero `C`, namely
     `±e_k`;
   * the map from the mixed block to `C` has rank 4, so it is onto `Ext²_loc`.

   So `ev_{F,p}(β) ≠ 0` if and only if the `P_1 ⊗ P_2` block of `β` is nonzero. This is the
   identity `ev(β) = β ⌟ at²/2` with `at_I = at_{m1}⊠1 + 1⊠at_{m2}` and `at_{m_i}² = 0` (`pd m_i = 1`), so
   `ev(β) = Σ β_ab (∂_a ⌟ at_{m1}) ⊗ (∂_b ⌟ at_{m2})`. The classes `∂_a ⌟ at` are the translation classes
   in `Ext¹`. These are **post 198's "quadratic Yoneda combinations of translation classes", decided at
   one node: 4 of the 6 are nonzero, and the 2 with `β ∈ ∧²P_1 ⊕ ∧²P_2` vanish.**
4. **Local to global.** Take `z ∈ HH²(X)` and a small Stein neighbourhood `U ∋ p`. There
   `H¹(U,T) = H²(U,O) = 0`, so `z|_U = β|_U`, its bivector part. The edge map
   `Ext²(F,F) → H⁰(X, 𝓔xt²(F,F)) ⊃ Ext²_loc(p)` sends `ev_F(z)` to `ev_{F,p}(β)`, because HKR and `ev`
   commute with restriction. So `ev_F(z) ≠ 0` whenever the bivector part of `z` has a nonzero mixed block
   at some un-normalized node.
5. **Such `z` lie in `ker Ξ_F`.** By §2, `ker Ξ_F` (dimension 16) **projects onto all of `∧²T`**: the
   projection has rank 6. This was checked exactly for `ch = (1,3,−d,−3d,d²)` with `d = 3, 5, 7`, and also
   for the printed-twist characters `(1,1,−d,−d,d²)`. Choose `z ∈ ker Ξ_F` whose bivector part has a
   nonzero `P_1 ⊗ P_2` block. Then `σ_F(ev_F(z)) = Ξ_F(z) = 0` while `ev_F(z) ≠ 0`. ∎

**Quantitatively**, at one node the obstructed part of `ker Ξ_F` has codimension 4, so
`dim(ker Ξ_F ∩ ker ev_F) ≤ 12 < 16`. With two or more nodes whose plane pairs are in general position,
every bivector is detected and `ker Ξ_F ∩ ker ev_F` lies inside the 10-dimensional `T A_4`. I have not
checked that the tangent planes at the actual nodes are in general position; it is plausible, because
the Gauss map of `Θ` varies from point to point. The failure needs only one node.

**Transport to the eightfold.**
* On `X × X`: put `z = pr_1^* z_1`. Then `ev_{F⊠G}(z) = ev_F(z_1) ⊠ id_G ≠ 0` and
  `Ξ_{F⊠G}(z) = Ξ_F(z_1) ⊠ ch G = 0`.
* Orlov's `Φ` transports `HH²`, `ev`, the `HH^*`-module `HH_*` and `ch` compatibly, by functoriality of
  Hochschild structures under equivalences. On abelian varieties the untwisted HKR is compatible with
  this, since `td = 1`, which is also why Markman restricts to abelian `Y`. So `E = Φ(F ⊠ G)` fails for
  every nonzero `G`, and so does `Φ(G ⊠ F^∨)` by duality.
* §11's device of restricting `σ` to `Ext²(E,E)^Ḡ`, or descending to `(X × X̂)/Ḡ`, does not help. The
  failing vector `ev_E(z)` is itself in `im(ev_E) ⊂ Ext²(E,E)^Ḡ`, since `z` is translation invariant.

**What this establishes, and what it does not.**
* It **confirms Cor. G′** of rStation paper 37 v4: an independent, short and explicit proof of the same
  conclusion by what is plausibly the same mechanism ("local Poisson obstruction at a remaining node").
  I have not compared the two arguments line by line.
* The weak point of the §12 construction is **structural**. Any un-normalized transversal crossing of
  two surfaces in a fourfold kills the weak criterion, because the gerby part of `ker Ξ` reaches every
  bivector. So no choice of which nodes to normalize can rescue it unless **all** of them are normalized.
  Then the `ch_2`/`ch_4` bookkeeping changes, and the secant condition must be re-checked: Markman's
  count `(d+9)(2d−1)` is what makes `ch` land on the secant.
* It says nothing about Question 11.4 as a general question, i.e. whether weak semiregularity suffices
  for the deformation theorem. It also says nothing about other secant objects, nor about the quartic-`K`
  Question 11.2.2 (option (b)).

Standard inputs used without re-proof: `ev(β) = β ⌟ at²/2` for a constant bivector on affine space, which
is the HKR/Kontsevich normalization (td = 1 locally); the identification of a bivector's first-order
deformation with the Moyal product (its antisymmetric Hochschild cocycle); Künneth for `Ext` of external
products over `C[x1,x2] ⊗ C[x3,x4]`; and the compatibility of equivalences with `HH^*`, `HH_*` and `ch`
(Căldăraru).

## 7. Markman's printed object for Question 11.2.2 (Ex. 11.2.7, F₂ = E′): the glued curve fails the at-condition

Scripts: `q_rm_markman.py` (ranks) and `q_node_curve.py` (local obstructions). Both exit 0, ALL ASSERTIONS PASS.

- **Ranks.** β′ gives rank Ξ = **20**, with blocks [6,10,6], for (l1,l2,q) = (4,1/4,2), (9,1/9,3), (25,1/25,3), (4,1/4,3). This confirms forum post 64. The kernel is 8-dim. Its projection to ∧²T has rank 2, with image span{d0∧d1, d2∧d3}, the ∧² of each RM eigenspace. Its projection to H²(O) has rank 2. For comparison, α₀ (q = 3) gives rank 12, ker 16, and the projection to ∧²T is onto all 6 bivectors. The eightfold object α₀⊠β′ has rank **96**, ker 24 (three parameter sets). That is the box-product bound, below the maximum of 112.
- **Local obstructions** (graded Moyal lifting, exact). The obstructed bivectors are ∧²N_C, i.e. the x,y,z legs, in each of these cases:
  - O_C = R/(x,y,z) with C = {x=y=z=0} a curve;
  - the gluing point O_{D∪C} = R/(wx,wy,wz).

  For O_D, which has pd 1, nothing is obstructed. So the divisor part and the gluing are harmless, and **the curve C′ is the source**.
- **Verdict.** A bivector u∧v is killed by ∧²N_C at p ∈ C′ only if T_pC′ ⊂ span(u,v). So a non-zero element of span{d0∧d1, d2∧d3} survives in ∧²N_{C′} at a general point of C′, unless C′ is everywhere tangent to an RM eigenspace V₀ or V₁. That would force C′ into a translate of an abelian subvariety with tangent space inside V_i, which a simple A does not have. The local obstruction is a non-zero section of Ext²-sheaf, and it injects into the H⁰(Ext²) piece of the local-to-global filtration. So ev_{E′} ≠ 0 on ker Ξ_{E′}: **E′ fails the at-condition of Question 11.2.2**, and the failure comes from the glued curve, as post 64 says. This is an independent check of post 64's claim; it adds nothing new to it. It is also B–B `cor:markmanquarticfails`(i), by the same mechanism (`r_prior_semireg.md` §1.4): E′ fails if the glued curve C′ is reduced. The new parts here are only the machine check of the local obstruction, the exact gerby image, and the rank 96 of α₀⊠β′, which is consistent with B–B's bound of ≤ 104 for Orlov products.
