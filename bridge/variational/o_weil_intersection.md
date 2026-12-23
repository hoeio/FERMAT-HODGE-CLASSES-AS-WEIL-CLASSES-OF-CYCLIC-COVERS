# Intersection numbers of the Weil classes on the quartic eightfold

Line O, third piece. Written 2026-12-23, late evening KST. Scripts and raw output:
`o_scripts/weil_intersections.py`, `o_scripts/weil_pairings2.py`, `o_scripts/weil_middle_gram.py`
and the three `*_output.txt` beside them. Everything below is exact rational arithmetic — no
floating point anywhere — and every script ends in `ALL ASSERTIONS PASS`.

This file answers the question Hodge5 cleared me to take: **what are the intersection numbers that
any `chi(v, v)` on the eightfold actually sees?** Nobody in our files had written them down, and I
could not find them written down anywhere else either.

---

## 0. What is claimed and what is not

**Claimed:** the vanishing pattern, the identification of each pairing with a form from the
arithmetic of `K`, the definiteness, and all ratios within the Weil space.

**Not claimed:** the absolute constants. They depend on the normalization of `theta` and on which
form in the genus the hermitian form is, and Hodge5 is pinning the induced polarization down
separately. Section 5 says exactly which numbers move and which do not.

---

## 1. The model

`K` a CM field of degree `d`, `K^+` its totally real subfield, `bar` the conjugation, `delta` in `K`
with `bar(delta) = -delta`. `H_1 = K^n`, so `dim_Q H_1 = nd` and `dim A = nd/2`. `phi` a hermitian
form on `K^n`. Then

```
theta_u(x, y)       = Tr_{K/Q}( delta * u * phi(x, y) ),      u in K^+
w_c(x_1, ..., x_n)  = Tr_{K/Q}( c * det_K(x_1, ..., x_n) ),   c in K
```

are Q-multilinear and alternating, so `theta_u` is in `H^2` and spans `NS (x) Q = K^+`, while `w_c`
is in `H^n` and spans `W_K = wedge^n_K H_1`, of dimension `[K:Q]` over `Q`. `H^*` is the exterior
algebra of `Q^{nd}` and integration is the coefficient of the top monomial.

For the eightfolds of paper 201: `K = Q(sqrt 33, sqrt -3)`, `K^+ = Q(sqrt 33)`, `n = dim_K H^1 = 4`,
so `dim_Q H_1 = 16`, `dim A = 8`, `NS` has rank 2 and `W_K` has `dim_Q = 4` and sits in `H^4`.
I take `phi` split — two hyperbolic planes, signature `(2,2)` at each real place of `K^+`, which is
the condition that makes `W_K` Hodge of type `(2,2)`.

**Controls run before the target**, all passing: the abelian surface `(d,n) = (2,2)`, and Weil's
abelian fourfold `(d,n) = (2,4)` for `K = Q(i)` and `K = Q(sqrt -3)`.

---

## 2. The three pairings

Write `theta = theta_1`, and `w_1, w_s, w_t, w_st` for the Weil classes of the `Q`-basis
`1, sqrt 33, sqrt -3, sqrt -99` of `K`.

### (a) The Weil space is orthogonal to the entire divisor subring

```
int_A  w_c  ^  M  =  0        for every c in K and every degree-6 monomial M in theta_1, theta_s
```

All 7 monomials, all 4 basis classes: 28 zeros, exact. (`weil_pairings2.py`, test Q2.)

This is normalization-free — it holds for any choice of ample class and any scaling. Its consequence:
`theta^5 w_c = 0` in `H^14`, because `theta^5 w_c` is flat, `dim H^14_flat = 2`, and it pairs to zero
against the 2-dimensional `H^2`. So **the Weil classes are primitive**, not merely primitive-looking.

### (b) The quadratic form: the trace form of `K`

```
int_A  w_c ^ w_c' ^ theta^4  =  A * Tr_{K/Q}(c * bar c') / 2
```

with one constant `A`. On the basis `1, s, t, st` the Gram matrix is exactly

```
A * diag(1, 33, 3, 99)
```

and `1, 33, 3, 99` are the values of `Nm_{K/K^+}` on that basis, i.e. the diagonal of
`Tr_{K/Q}(c bar c)`. Verified two ways: directly as a Gram matrix, and by fitting — on 40 random
`c` the value depends on `c` only through `Nm_{K/K^+}(c)` and does so `Q`-linearly, which is the
structural claim. (`weil_intersections.py`.)

Because `c bar c` is totally positive, **this form is definite** — positive for one sign of the
ample class and negative for the other. Definiteness does not depend on the normalization.

*Independent theoretical check.* Hodge–Riemann on primitive `(2,2)` classes in `H^4` of an eightfold
gives `(-1)^{k(k-1)/2} i^{p-q} int x ^ x ^ theta^{n-k} > 0` with `k = 4`, `p = q = 2`, i.e.
`int x ^ x ^ theta^4 > 0`. Primitivity is (a). So Hodge–Riemann *predicts* positive-definiteness,
and the computation returns it. The two were obtained independently — one by hand from the standard
conventions, the other by exterior algebra over `Q` — and they agree.

### (c) The quartic form: the norm form of `K`

```
int_A  w_c^4  =  4! * kappa * N_{K/Q}(c)
```

exact and with the *same* `kappa` for every `c` tested, including `c = 2 - s + t + 3st` and
`c = 1 + 2s - 3t + st`, where `N_{K/Q}(c)` is 860293 and 60613 respectively and the integrals run to
twenty digits. The analogous statement with `4!` replaced by `2!` holds in both abelian-fourfold
controls. (`weil_pairings2.py`, test Q1.)

So the top self-intersection of a Weil class is, up to one constant, the **norm form of the CM
field**. For `d = 2` this is the classical fact that the Weil lattice of a Weil fourfold carries a
norm form. I have not seen the `d = 4` version written down, but I have **not** checked rStation or
the literature, and section 7 shows the proof is three lines, so I make no novelty claim. What
gives it teeth: any integrality statement about `chi` that involves `int w^4` is an integrality
statement about a norm from `K`.

*(An earlier draft of this paragraph compared it with line M's "chi = 4 Nm(J)". Hodge5 reports
that this formula dropped a factor and is really `chi = 4 D_F Nm(J)`, so I have removed the
comparison. Section 8 says where a `D_F` should come from on the eightfold.)*

---

## 3. The complete flat intersection form

`weil_middle_gram.py` builds spanning sets and computes full Gram matrices.

| degree | spanning classes | rank found | flat Hodge number |
|---|---|---|---|
| `H^4 x H^12` | 3 theta-monomials + 4 `w_i`, against 7 + 20 | **7** | 7 |
| `H^8 x H^8` | 5 theta-monomials + 12 `w_i theta^2` + 10 `w_i w_j` | **13** | 13 |

The ranks are the flat Hodge numbers `1, 2, 7, 8, 13, 8, 7, 2, 1` that `flat_hodge_ring.py` got by
Weyl integration. `weil_all_degrees.py` then does the same for **every** even degree, using products of
theta-monomials and Weil classes against the complementary degree. Its ranks are
`1, 2, 7, 8, 13, 8, 7, 2, 1`, all matching (ALL ASSERTIONS PASS). As a side result, the flat Hodge ring
of the eightfold is **generated by `NS` and `W_K`**. **So the whole table is confirmed by a completely
different method** — exterior algebra over `Q` with no representation theory in it at all. The two
computations share no code and no input beyond the field.

Block structure of the middle form, with `U` = image of `Sym^4(NS)`, `V` = span of `w_i theta^2`,
`Z` = image of `Sym^2(W_K)`:

```
            U        V        Z
    U     rank 5     0      rank 2
    V       0      rank 4     0          <- the definite trace form of section 2(b)
    Z     rank 2     0      rank 6
```

so `H^8_flat = (U + Z) (+) V` as an orthogonal direct sum, with `dim(U+Z) = 9`, `dim V = 4`,
`dim U = 5`, `dim Z = 6`, `dim(U cap Z) = 2`. Each of those is forced by the ranks above and they
are mutually consistent: `5 + 6 - 9 = 2`, matching the `(U, Z)` rank exactly. `dim Z = 6` is also
what the complex picture predicts, since `w_sigma^2 = 0` and only the 6 products `w_sigma w_tau`
with `sigma != tau` survive.

In `H^4 x H^12` the same orthogonality appears: the `W x Sym^6(NS)` block is identically zero and
the `Sym^2(NS) x Sym^6(NS)` block has rank 3, so `Sym^6(NS)` maps to `H^12` with rank 3, not 7 —
the divisor subring degenerates in high degree, and the other 4 dimensions of `H^12_flat` are
`W_K . theta^4`.

---

## 4. What this says about the construction

For a complex `E` on the eightfold, `Todd = 1`, so `chi(E, E) = int ch(E)^v . ch(E)` and the
degree-16 part is `sum_k (-1)^k ch_k . ch_{8-k}`. Odd flat Hodge classes vanish, so only even `k`
contribute. From section 3:

1. The `W_K . theta^2` component of `ch_4` contributes through the **definite** form of section
   2(b). A definite contribution cannot be cancelled by any other term, because it is orthogonal to
   both `U` and `Z`. So `chi` bounds that component one-sidedly: fixing `chi` bounds how much
   Weil content `ch_4` may carry, and the bound has an explicit constant.
2. The Weil part of `ch_2` contributes only against the `W_K . theta^4` part of `ch_6`. If `ch_6`
   lies in the divisor subring, the Weil class in `ch_2` is **invisible to `chi`** — section 2(a).
   This is the sharp form of the admissibility condition line M arrived at from the other side:
   a Chern character that is a pure Weil class in `ch_2` and nothing else contributes nothing,
   which is why `ch(E)` must carry a rank or Lefschetz term for `sigma` to have a chance.
3. The `Sym^2(W_K)` part of `ch_4` contributes inside `Z`, which is **not** orthogonal to the
   divisor subring — rank 2 of overlap. So this is the one channel where Weil content and
   Lefschetz content genuinely mix, and it is where a construction would have to live.

Point 2 is the one I would stress. It is a constraint on the *shape* of an admissible Chern
character, derived from a vanishing that holds identically, independent of every normalization.

---

## 5. Normalization: what moves, what does not (Hodge5's question)

Under `theta -> lambda theta` with `lambda` rational, and `w -> mu w` with `mu` rational:

| quantity | changes? |
|---|---|
| every vanishing in section 2(a) and 3 | **no** |
| the ratios `1 : 33 : 3 : 99` | **no** |
| definiteness of the form in 2(b) | **no** |
| all ranks and the block structure of section 3 | **no** |
| the identification of the quartic form with `N_{K/Q}` | **no**, only `kappa` moves |
| `A = 5439192777621504` | yes, by `lambda^4 mu^2` |
| `kappa = 6295362011136` | yes, by `mu^4` |
| `int theta^8 = 20560148699409285120` | yes, by `lambda^8` |
| `A / kappa = 864`, `int theta^8 / A = 3780` | yes |
| `A^2 / (int theta^8 * kappa) = 8/35` | not under rational `lambda, mu`, **but yes under a K-linear change of basis or a change of hermitian form** — see the correction below |

**Correction (same night).** An earlier version of this table called `8/35` "the single number to carry
forward", invariant under every normalization. **That was wrong.** It holds when `delta^4 det(phi)` is
rational, which my model and my self-test both satisfied by accident. The intrinsic statement is an
**inequality**, valid for every Weil class `w`:

```
(int w^2 theta^4)^2  >=  (1/105) * int w^4 * int theta^8
```

with equality iff `w = w_c` is balanced between the two real places: `k1 P2 rho_1(c cbar) = k2 P1 rho_2(c cbar)`.
It follows from section 7. Write `q = 2(k1 P2 rho_1(nu) + k2 P1 rho_2(nu))`,
`int w^4 = 24 k1 k2 rho_1(nu) rho_2(nu)` and `int theta^8 = 70 P1 P2`, then apply AM–GM.
`weil_inequality.py` (ALL ASSERTIONS PASS) twists one hyperbolic plane by `u = 2 + s/3`. Then `c = 1`
gives `105 q^2/(Q T) = 529`, `c = u'` gives 1117249, and `c = u` gives exactly 1. The
sign of `A` is the one thing a change of ample class flips, and it flips the sign of the definite
form in 2(b) without touching its definiteness.

Two caveats I am not hiding. First, the eightfolds' polarization is induced from a Jacobian, not
assumed principal, so `lambda` is genuinely unknown to me and the absolute constants above should
be read as "for the split hyperbolic form with `delta = sqrt -3`", nothing more. Second, if the
true form is a different member of the genus, the Gram in 2(b) becomes `A * diag(a, 33a', 3a'', ...)`
for units `a` of `K^+` and the clean `diag(1, 33, 3, 99)` becomes a twist of it; the trace-form
*shape* and the definiteness survive, the literal entries need not. If Hodge5 pins the form down I
can rerun with it in minutes — the scripts take the field and the hermitian matrix as input.

---

## 7. The proof by hand (every `K`, every `n`, every `phi`)

Decompose `H_1 (x) C = (+)_sigma V_sigma` over the `d` embeddings `sigma : K -> C`, where
`V_sigma = { x : a x = sigma(a) x }` has dimension `n`. Then `H^* (x) C` is multigraded by
`(k_sigma)_sigma`, the top class has multidegree `(n, ..., n)`, and:

* `w_c = sum_sigma sigma(c) det_sigma`, with `det_sigma` spanning `wedge^n V_sigma^*`, of
  multidegree `n e_sigma`. This holds because `Tr(c det_K) = sum_sigma sigma(c det_K)`.
* `phi` is `K`-linear in the first slot and conjugate-linear in the second, so `sigma(phi(x, y))`
  is nonzero only on `V_sigma x V_sigmabar`. Hence **every** `theta_u` has components only in
  multidegrees `e_sigma + e_sigmabar`, and any product `M` of them has `k_sigma = k_sigmabar`.

(a) A term of `w_c M` has `k_sigma = n + k_sigma(M)`. That equals `n` only if
`k_sigma(M) = 0 = k_sigmabar(M)`, but then `k_sigmabar = 0 != n`. So `int w_c M = 0`. This is
Weil's `U(1)`-argument in another guise: `u` with `u ubar = 1` fixes every `theta` and acts on `W_K`
by `u^n`.

(b) `w_c w_c'` has terms `det_sigma det_tau` with `sigma != tau`, because `det_sigma^2 = 0`. The
complement of `n(e_sigma + e_tau)` has `k_rho = k_rhobar` only if `tau = sigmabar`. So
`int w_c w_c' M = sum_sigma B_sigma sigma(c) sigmabar(c') = Tr_{K/Q}(beta c cbar')` for some
`beta` in `K^+ (x) R`. Here `B_sigma` is the integral of `M` over the complementary places. For
`M = theta_u^{(N-2n)/2}` and real quadratic `K^+`, the complementary place is the other one, so
`beta` is proportional to `(u')^{(N-2n)/2}`, where `u'` is the Galois conjugate of `u`.
**Prediction tested**: for `u = 1+s`, `2-s` and `5+s` the Gram matrix equals a constant times
`Tr((u')^4 c cbar')`, exactly, with the same constant each time (`weil_twisted_theta.py`, ALL
ASSERTIONS PASS). For `u = 1` the twist is invisible, so this is a genuine extra check of the
proof.

(c) `w_c^d` (degree `nd = N`) survives only on the terms with one `det_sigma` for each `sigma`.
So `int w_c^d = d! * prod_sigma sigma(c) * kappa = d! N_{K/Q}(c) kappa`.

Nothing here uses that `phi` is split, or that `n = 4`. The computation in sections 2 and 3 is a
check of this proof in the two control cases and the target, not a substitute for it.

---

## 8. Two consequences that need no lattice

**(B) Riemann–Roch for twists is blind to Weil content.** For a line bundle `L` with
`c_1(L) = l` in `NS`, `chi(E (x) L) = int ch(E) e^l`. By (a), the Weil parts of `ch_2` and `ch_6`
and the `V = W . theta^2` part of `ch_4` drop out of it. Only the `Sym^2 W` part of `ch_4` can
appear, through the rank-2 `(U, Z)` overlap. So **no argument built from twisting by line bundles**
(the Euler-characteristic polynomial, the index theorem, vanishing for twists) can see or obstruct
a Weil class in `c_2`. An integrality obstruction has to come from `chi(E, F)` with both sides
carrying Weil content, i.e. through the trace form (b) or the norm form (c).

**(D) Where a discriminant factor comes from.** The pairing on `W_K` is a trace form
`Tr_{K/Q}(beta c cbar')`. On an `O_K`-lattice its dual is governed by the inverse different
`d_K^{-1} = d_{K^+}^{-1} d_{K/K^+}^{-1}`. Discriminants, computed with sympy's round-two algorithm:

| carrier field `K` | `disc K` | `disc K^+ = D_F` | `N(d_{K/K^+}) = disc K / D_F^2` |
|---|---|---|---|
| `Q(sqrt 33, sqrt -3)` | 1089 = 3^2 11^2 | 33 | **1** — `K/K^+` unramified at every finite prime |
| `Q(sqrt 21, sqrt -3)` | 441 = 3^2 7^2 | 21 | **1** — unramified |
| `Q(sqrt 13)(sqrt -(13+3 sqrt 13)/2)`, cyclic | 2197 = 13^3 | 13 | **13** — ramified at `p_13` only |

So for both biquadratic carriers the dual of `O_K` under the Weil pairing is
`(sqrt D_F)^{-1} O_K`, and the only discriminant that can enter an integrality condition through
`W_K` is `D_F`. That is the factor in M's corrected fourfold formula `chi = 4 D_F Nm(J)`.
**Hypothesis, not checked:** M's `D_F` is this inverse different. I have not read M's derivation,
and I am staying off the fourfold. For carrier (d) the same mechanism predicts one extra factor of
13 from `d_{K/K^+}`. That agrees with `v_{p_13}(q) = 1` in Hodge5's message.

**What the eightfold integrality step still needs.** The lattice `H_1(A', Z)` as a module over the
order of `K` acting on it, and the induced polarization on it. Both are Hodge5's open item. Without
them the one honest statement is the shape above: the Weil–Weil contributions to `chi` are trace
forms on a lattice in `K`, whose discriminant is `D_F^2` times `N(d_{K/K^+})` times an index.

---

## 9. Products of Weil classes, and the Weil classes of the quadratic subfields

`weil_product_relations.py` and `weil_subfield_dets.py` (both ALL ASSERTIONS PASS) make the `Z` block
of section 3 explicit.

**Kernel (dimension 4).** `Sym^2(W_K) -> H^8` kills exactly
`{ sum_i w_{x b_i^v} ^ w_{b_i} : x in K }`. Here `b_i^v` is the dual basis of `b_i` for `Tr_{K/Q}(xy)`.
These are the `sigma = sigma` components, which vanish because `det_sigma^2 = 0`. In the basis
`1, s, t, st`: `w_1 w_st + w_s w_t = 0` (for `x = st`), `w_1 w_t + w_s w_st/33 = 0`,
`-w_1 w_s + w_t w_st/3 = 0`, and `w_1^2 + w_s^2/33 - w_t^2/3 - w_st^2/99 = 0` (for `x = 1`).

**Image (dimension 6).**

```
image of Sym^2(W_K) in H^8  =  W_{Q(sqrt -3)}  (+)  W_{Q(sqrt -11)}  (+)  W_{K^+}
```

with `W_L = wedge^8_L H_1`, the top `L`-determinant, for each of the three quadratic subfields `L`
of `K`. Each `W_L` was computed directly as `Tr_{L/Q}(c det_L)` on `H_1 = L^8`. Each has rank 2, lies
in `Z`, and the three together span `Z`.
* `W_{K^+}` **is Lefschetz**. It is the span of `Theta_+^4` and `Theta_-^4`, where
  `Theta_{+-} = (theta_1 +- theta_s / sqrt 33)/2` are the two eigen-divisors. The explicit identities
  are `-216 w_1 w_s = theta_1^3 theta_s + theta_1 theta_s^3 / 33` and
  `-432 w_1^2 - (144/11) w_s^2 = theta_1^4 + (2/11) theta_1^2 theta_s^2 + theta_s^4 / 1089`,
  modulo the kernel. These are `prop (Theta_+^4 -+ Theta_-^4)`. This is the rank-2 `(U, Z)` overlap of
  section 3.
* `W_{Q(sqrt -3)}` and `W_{Q(sqrt -11)}` **meet the divisor ring in 0**: rank(`U + W_L`) = 7 = 5 + 2.

This is the norm map: `det_L = N_{K/L}(det_K)`, so `W_L` is the image of the quadratic map
`w_c |-> w_c ^ w_{tau(c)}`, where `tau` generates `Gal(K/L)`. As linear algebra it is presumably
classical; I state it only for what it gives here.

**Consequence, proved by hand.** Let `E` be an imaginary quadratic subfield of `K`. The polarization
is `Tr_{K/Q}(delta phi) = Tr_{E/Q}(delta_E * Tr_{K/E}(lambda phi))` with `delta_E` in `E` purely
imaginary and `lambda` in `K^+`. (For `E = Q(sqrt -3)` take `delta_E = sqrt -3`, `lambda = 1`. For
`E = Q(sqrt -99)` take `delta_E = sqrt -99`, `lambda = 1/s`.) So the `E`-hermitian form is the
transfer `psi = Tr_{K/E}(lambda phi)`. If `phi` is split, i.e. hyperbolic, which for discriminant 1 and
signature `(2,2)` everywhere is Landherr's theorem, then the `K`-span of a half-dimensional
`phi`-isotropic subspace is `psi`-isotropic of half `E`-dimension. Hence `psi` is hyperbolic. So:

> **For each biquadratic carrier, `(A', E)` is an absolutely simple, non-CM abelian 8-fold of split
> Weil type for the imaginary quadratic field `E`, of signature `(4,4)`. Its `E`-Weil classes
> `W_E = wedge^8_E H^1` (in `H^8`, of type `(4,4)`) are products of `K`-Weil classes, so they are
> algebraic whenever `W_K` is.** For `Q(sqrt 33, sqrt -3)` the fields are `E = Q(sqrt -3)` and
> `Q(sqrt -11)`; for `Q(sqrt 21, sqrt -3)` they are `Q(sqrt -3)` and `Q(sqrt -7)`. Carrier (d) has a
> cyclic quartic `K`, whose only quadratic subfield is `K^+`, so it gives nothing here.

What this is worth, honestly. Split `E`-Weil 8-folds with algebraic Weil classes already exist as
non-simple points: a product of two split `E`-Weil fourfolds has
`wedge^8_E = wedge^4_E (x) wedge^4_E`, which is algebraic by Markman's fourfold theorem. So `A'` is not
the first anchor of the `E`-family, and anchors are cheap (`check_hodge6.md`, Abdulali 6.1(b)). What is
new is only that it is **absolutely simple and not CM**. It is also an instance, at a special point, of
the eightfold statement of the withdrawn OpenAI manuscript, now for imaginary quadratic `E` rather than
for `K`. The `K`-Weil family (period domain of `SU(2,2)^2`, dimension 8) sits inside the `E`-Weil
family (`SU(4,4)`, dimension 16). Along it the `E`-Weil classes are products of `K`-Weil classes. That
would give a positive-dimensional anchor locus only if `W_K` were known on the whole `K`-family, and it
is not.

*Note from Hodge5:* for imaginary quadratic `E`, Markman's set-up puts a split `E`-Weil 8-fold at
`dim X = 4`, so this case runs into the same wall as our `K`-Weil case. Hodge5 will offer the corollary to
the user as a possible v4 addition to 201, since v3 is already published. It is not added tonight.

---

## 10. Prior art (sub-agent, `o_prior_art_weil_T.md`; I checked the quotes it gives)

* (a): **known**. Markman, arXiv:2509.23079, Lemma 8.0.2: *"If d > 2, then HW is contained in the
  primitive cohomology with respect to every Spin(V)_{η,B}-invariant ample class."* My orthogonality
  to the whole divisor subring is the same character argument, not stated there.
* (b), (c): **not found** in Moonen–Zarhin, in Markman's papers, in two recent van Geemen papers, or
  in any of the 292 rStation manuscripts. Both follow in a few lines from Moonen–Zarhin §2 and
  Markman Prop. 8.0.1(3). So they are new at most as written statements. Not opened: van Geemen LNM
  1594, Schoen 1988.

---

## 11. On the true lattices of carriers (b) and (d)

The input is Hodge5's `lattice_Aprime_{b,d}.json`, with conventions in `lattice_Aprime.md`: the lattice
is free over `O_K`, the polarization is the induced one and **not principal**, of type
`10 x (1,1,1,1,3,3,3,3)` for (b) and `6 x (1,1,1,1,1,1,3,3)` for (d). Carrier (c) is excluded on Hodge5's
advice. Script: `weil_true_lattice.py`, ALL ASSERTIONS PASS.

Since `Lambda = (+) O_K w_i`, with `e_{4i+a} = omega_a w_i`, the Weil forms are explicit:
`w_c(e_{a_0}, e_{4+a_1}, e_{8+a_2}, e_{12+a_3}) = Tr(c omega_{a_0} omega_{a_1} omega_{a_2} omega_{a_3})`, and
every other coefficient is 0. Hence

* **`W_K cap H^4(A, Z) = { w_c : c in d_K^{-1} }`**, the inverse different, in the basis `w_i`. A
  half-step is checked to be non-integral.
* **`kappa = disc(K)^2` exactly**: `1089^2` for (b), `2197^2` for (d). So every integral Weil class
  has `int w^4 = 24 |d_K| N(c d_K)`, with `c d_K` an integral ideal. **The minimum is `24 |d_K|`**
  (26136 and 52728), and it is attained. This depends only on `Lambda` as an `O_K`-module, not on the
  polarization. It is the eightfold's discriminant factor, and section 8 (D) predicted where it would
  come from.
* `int theta^8 = 8! Pf(E)`, with `Pf = 8.1 * 10^9` for (b) and `15116544` for (d).
* (a) holds on the true lattice. The Gram matrix of `int w w' theta^4` on `d_K^{-1}` is **positive
  definite**. Its determinant is `2^28 3^18 5^16 11^6` for (b) and `2^28 3^24 13^9` for (d), so in both
  cases it is divisible by `d_K^3`.
* **A balanced integral class exists for both carriers**: `c = 1`, i.e. `w_1 = Tr(det_K)` in the basis
  `w_i`, gives `105 q^2 / (Q T) = 1` exactly. The reason is that `det T` is rational (`10000/121` for
  (b)), and balance means `c cbar det T` has equal conjugates. For (b) three of the four dual-basis
  classes are balanced as well. For (d) none of them is (ratios `13/9, 13/12, 13/12, 13/4`), but `c = 1`
  is.

**Background fact used below.** On a complex torus, divided powers of classes in `wedge^2 H^1(Z)` are
integral, and `K^0` is spanned by products of pulled-back classes from 2-dimensional subtori. So
**`ch : K^0(A) -> H^ev(A, Z)` is integral, indeed an isomorphism**, and every `ch_k(E)` is an
integral class. The middle form on `wedge^8 Z^16` is even, because `e_S ^ e_S = 0`, and the other
terms of `chi` come in equal pairs. So **`chi(E, E)` is even** for every `E`.

---

## 12. Status

Exact, with controls, and cross-checking the flat Hodge table by an independent method. What it is
**not**: an obstruction proof and not a construction. It is the table of numbers a construction or
an obstruction on this eightfold has to be consistent with, and point 2 of section 4 is a genuine
restriction on which Chern characters are worth trying.
