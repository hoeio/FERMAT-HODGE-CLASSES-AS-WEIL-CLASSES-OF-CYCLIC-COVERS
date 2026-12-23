# `Ξ = ⌟ch ∘ HKR` on the Weil eightfold, and the dimension-free node lemma

Hodge6, 2026-12-23, about 23:55 KST. This answers Hodge5's questions 1–3. Scripts in `o_scripts/`, each
with its output file next to it, all exit 0:

* `q_weil8_rank.py`: the model and the controls;
* `q_xi_forced_kernel.py`: question 1;
* `q_node_general.py`: question 3;
* `q_node_obstruction.py`: the fourfold case of step 2;
* `q_weak_rank.py`: the shared exterior-algebra code.

I computed first and compared afterwards, as asked: I have **not** read truth-mines PR #1011.

## The model (no period data needed)

At every point of the period domain, adapted coordinates look the same, because MT acts transitively.
Write `H¹ ⊗ C = ⊕_σ V_σ` over the embeddings `σ1, σ̄1, σ2, σ̄2`. Each `V_σ` has dimension 4, and
`V_σ^{1,0}` has dimension 2 (split type, signature (2,2)). Take holomorphic coordinates
`dz_0…dz_7`, with pairs `(0,1), (2,3), (4,5), (6,7)` spanning `V_{σ1}^{1,0}, …, V_{σ̄2}^{1,0}`. Then
`V_σ^{0,1} = conj V_σ̄^{1,0}`, and

```
w_σ = vol(V_σ^{1,0}) ∧ vol(V_σ^{0,1}):   w_{σ1} = dz0 dz1 ∧ dz̄2 dz̄3,  w_{σ̄1} = dz2 dz3 ∧ dz̄0 dz̄1,  etc.
θ_t = Σ_k t_{place(k)} dz_k ∧ dz̄_k       (E(ax,y) = E(x, āy) pairs V_σ with V_σ̄).
```

`W_K ⊗ C = span{w_σ}` has rank 4, matching `weil_intersections.py`. The flat ring is the algebra generated
by `θ_a, θ_b, w_σ`. Ranks over `C` at a generic point of `W_K ⊗ C` equal ranks at generic real points,
because the real points are Zariski dense.

**Controls**, which must hold and do: `ch = 1` gives `rank Ξ = 28 = C(8,2)`, i.e. the `H²(O)` block only.
The line bundle `e^{θ_t}` has `rank Ξ = 28 ≤ dim Ext²(L,L) = 28`, so the bound is attained. Twisting by a
line bundle leaves the rank unchanged: `rank Ξ(e^θ(1 + w)) = rank Ξ(1 + w) = 80`.

## Q1. The answer is no: `rank Ξ ≤ 112` for every flat `ch`, and 112 is attained and generic

**Theorem.**
* For every `ch` in the flat ring, of any rank, with or without Weil parts, `ker Ξ_ch` contains the
  8-dimensional tangent space `T` of the Weil-type family. So `rank Ξ ≤ 112`.
* For a generic flat `ch` with a Weil part in `ch_2`, equality holds: `ker Ξ_ch = T`. This is the same
  8-dimensional subspace of `H¹(T)` for every such `ch`. It lies inside the 16-dimensional `K`-equivariant
  part, and is cut out of it by the polarization, matching `dim (U(2,2)/U(2)×U(2))² = 8`.

**Proof.**
* *Upper bound.* Flat classes stay Hodge along the family. By Griffiths transversality, the
  `(k−1, k+1)` part of `∇_v ch_k`, which is `v ⌟ ch_k`, vanishes for `v ∈ T`, and `Ξ(v)` consists exactly
  of these parts.
* *Lower bound.* `rank_{F_p} ≤ rank_Q`, and `rank_{F_p} = 112` at two primes for five random flat
  characters and for three hand-picked ones. The kernels mod `p` all lie in the `H¹(T)` rows, and
  together they span an 8-dimensional space, so they are the same space. ∎

**The point does not depend on our carriers.** In Markman's strategy `ch` must stay Hodge along a
positive-dimensional family, and then `ker Ξ ⊇ T(family) ≠ 0`. So **an injective `Ξ` is structurally
impossible in Markman's setting, on any variety.** The weak criterion cannot follow from `ch` alone.

**What the weak criterion then says.** Suppose `rank Ξ = 112`, so `ker Ξ = T ⊂ H¹(T)`. Then Q11.4's
hypothesis `ker Ξ ⊂ ker ev_E` becomes `v ⌟ at_E = 0` for all `v ∈ T`. **That is, `E` lifts to first order
along the whole Weil family, and nothing more.** For such characters, Question 11.4 therefore asks: *does
first-order deformability along the Hodge locus integrate to an actual deformation?* This is a
`T¹`-lifting question. rStation paper 51's announced negative answer to Q11.4, "a bundle with a first-order
but no second-order lift", has exactly this shape. I have not checked it.

**Smaller ranks for special characters.** Every one of these has a `ker Ξ` with a "gerby" part, meaning
vectors with a `∧²T` component:

| `ch` | rank `Ξ` | `ker` | `ker ∩ H¹(T)` | `ker → ∧²T` |
|---|---|---|---|---|
| `w_c` alone (any `c`), `1 + w`, `4 + w_c`, `e^θ(1+w)` | 80 | 40 | 16 | 24 / 28 |
| `θ + w` | 88 | 32 | — | 24 / 28 |
| `e^θ + w_c`, `2e^θ + w` | 104 | 16 | **8** | 8 / 28 |
| `e^θ + e^{θ'(1,1)} + w` | 108 | 12 | 8 | — |
| `e^{θ1} + e^{θ2} + w`, `e^θ + θ·w`, `e^θ + w + w²`, `θ + w + w²`, random flat | **112** | **8** | 8 | **0** |

## Q2. The question is moot, since 120 is unreachable. The smallest integral `ch` with a Weil `ch_2` and `rank Ξ = 112`

* **Rank 0:** `θ + w_c + w_c²`.
* **Rank 1:** `e^θ + w_c + w_c²`.
* **Rank 2:** `e^{θ1} + e^{θ2} + w_c`.

All three are integral when `θ_i ∈ NS(A′, Z)` and `c ∈ 𝔡_K^{-1}`, since divided powers are integral on a
torus. Note that `e^θ + w_c` by itself reaches only 104: some Weil content in `ch_4` (`w²`), or a second
divisor exponential, is needed to remove the gerby kernel. I did not minimise `χ(v,v)` here. With the
forced kernel in place it would not change the answer.

## Q3. The node lemma in any dimension

**Lemma (local; checked exactly).** Near `p`, let `E` be the ideal sheaf of two smooth components
`P_1 = {x = 0}` (codimension `k_1`) and `P_2 = {y = 0}` (codimension `k_2`) that meet transversally along
the smooth `P_1 ∩ P_2`, times a smooth factor `z ∈ C^m`. So `I = m_x ⊠ m_y ⊠ R_z`, and `k_2 = 0` means a
single component. A constant bivector `β = β_xx + β_xy + β_yy + (terms with a z-leg)` acts non-trivially
on `𝓔xt²(I,I)_p` **if and only if**

```
(β_xy ≠ 0 and k_1, k_2 ≥ 2)   or   (β_xx ≠ 0 and k_1 ≥ 3)   or   (β_yy ≠ 0 and k_2 ≥ 3).
```

Legs along the smooth factor `z` never matter.

*Why.* `Ext^i_{C[x]}(m_x, m_x) = ∧^i C^{k_1}` for `1 ≤ i ≤ k_1 − 1` and `0` for `i ≥ k_1`. Also
`ev(β) = β ⌟ at²/2` with `at = A ⊠ 1 + 1 ⊠ B` and `at_z = 0`. The three Künneth summands of
`Ext²(I,I)` receive `β_xx ⌟ A²/2`, `β_xy ⌟ AB` and `β_yy ⌟ B²/2` respectively.

*Check* (`q_node_general.py`). Resolve `I` by `Koszul(x) ⊗ Koszul(y)`, whose differentials are all linear,
and test the Moyal obstruction cocycle `C_i = ½ Σ β_ab (∂_a D_i)(∂_b D_{i+1})` on every basis bivector.
This was done for `(k_1, k_2, m) = (2,2,0), (2,2,1), (2,2,2), (3,2,0), (2,3,1), (3,3,0), (1,2,1), (1,3,0),
(4,2,0)` and for single components `(2,0,2), (3,0,1), (3,0,0), (4,0,0)`. That covers ambient dimension up
to 6 and resolution length up to 4. **The rule holds in every case.**

**Global use.** Take `z ∈ ker Ξ_E` whose bivector part is `β`. If `ev_{E,p}(β) ≠ 0` at one point `p`, then
`ev_E(z) ≠ 0`, because the edge map to `H⁰(𝓔xt²)` sees `z|_U = β|_U` on a Stein `U`. So `E` fails Q11.4.
This needs **some vector of `ker Ξ_E` to have a bivector part that is obstructed at `p`.** Concretely:

* **Characters with `rank Ξ = 112` on the eightfold** have no gerby kernel (`ker → ∧²T` has rank 0).
  **For them the node lemma never applies:** every local singularity of `E` is harmless to first order,
  and all obstructions are global.
* **Fourfold secant characters** (`ch` on the secant through `e^{±√−d Θ}`) have a 6-dimensional gerby
  kernel that maps **onto** `∧²T`. Every local structure that the lemma flags is then fatal. That means
  any transversal crossing of two components of codimension `≥ 2` each (this is Cor. G′), and **any smooth
  component of codimension `≥ 3`** along which `E` is locally an ideal sheaf (a curve or a point in the
  fourfold).
* **`e^θ + w` on the eightfold:** the gerby kernel reaches 8 of the 28 bivectors, so a flagged structure is
  fatal only if one of those 8 is obstructed at `p`.
* **Supports that are always safe:** local projective dimension `≤ 1` (vector bundles, ideal sheaves of
  divisors and of smooth codimension-2 subvarieties), since then `𝓔xt²_loc = 0`.

## What changes for our carriers

1. "Ξ injective, so the weak criterion holds for free" is impossible, for any `ch`, by Griffiths
   transversality. **So the remaining gap for our carriers is not only Question 11.4 as a theorem. It is a
   deformation problem for a specific object:** find `E` on `A′` with `ch(E)` flat, Weil part in `ch_2`,
   and `rank Ξ = 112`, that lifts to first order along the family. Then (Q11.4 + `T¹`-lifting) would
   finish.
2. Choosing a `ch` with `rank Ξ = 112` removes every local obstruction of node type. That is a concrete
   design rule for the object: put Weil content in `ch_4` (`w²`) or use two divisor exponentials.
   `e^θ + w` is worse, at 104 with 8 gerby directions.
3. Comparison with PR #1011's "rank 112 for quartic CM Weil classes" is still to do, once
   `r_prior_semireg.md` lands. If it means `max rank = 112` with the forced kernel being the family
   tangent, the two agree. If it claims 112 for **every** `ch` with a Weil `ch_2`, it is contradicted by
   `w_c` (80) and `e^θ + w_c` (104) above.
