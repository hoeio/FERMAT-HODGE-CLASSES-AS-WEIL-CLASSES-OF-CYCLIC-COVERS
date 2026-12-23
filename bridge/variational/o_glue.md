# Question G: the glue group in flat H^4 and H^8 on the true eightfold lattices

Hodge6, 2026-12-23, about 21:40 KST, answering Hodge5's question G. Script:
`o_scripts/glue_H4.py` (exact arithmetic, asserts, exit 0); output in `o_scripts/glue_H4_output.txt`.
Controls: `o_scripts/glue_controls.py`. Input: Hodge5's `lattice_Aprime_b.json` and
`lattice_Aprime_d.json`, i.e. the true lattice and the induced, non-principal polarization.
Carrier (c) was excluded from the first pass, as advised in `lattice_Aprime.md`; it is treated in
addendum 1 below, and `H^8` in addendum 2.

## Answer

**For both (b) and (d) the glue group is trivial:**

```
H^4(A,Z) cap (Sym^2 NS (+) W_K)_Q  =  (H^4(A,Z) cap Sym^2 NS_Q)  (+)  { w_c : c in d_K^{-1} }
```

So no integral flat class in `H^4` has a fractional Weil part. The Weil part of every integral flat
class is `w_c` with `c` in the inverse different. There is no `(theta^2 + w)/2`-type vector.

**The `+ c_1^2/2` shift adds nothing.** On a complex torus `c_1^2/2` is integral for every `c_1` in
`H^2(A,Z)`. The reason: for `c_1 = sum x_p` with `x_p` decomposable, `c_1^2 = 2 sum_{p<q} x_p x_q`
(divided powers in an exterior algebra over `Z`). The script asserts this on a basis of `NS` and on
their sum. So for a perfect complex, `ch_2 = c_1^2/2 - c_2` runs over exactly the same lattice `L`. More
generally, `ch : K^0(A) -> H^ev(A,Z)` is integral on a torus.

Therefore, on (b) and (d):

1. **The minimum of `int w^4` survives**: it is `24 |d_K|`, i.e. 26136 for (b) and 52728 for (d),
   attained, over Weil parts of all integral flat `ch_2`, with or without the `c_1^2/2` shift.
2. **Any bound derived under the hypothesis "Weil part in `W_K cap H^4(A,Z)`" survives unchanged**,
   because for integral flat `ch_2` that hypothesis is now a theorem, not an assumption. I have not
   re-derived the `chi >= 4 D_F` bound itself or its minima 20/24/52. Those belong to line M and to the
   fourfold, which I am staying off. What I can say is that the glue loophole you asked about does not
   exist on these two eightfolds. **If your bound uses only that hypothesis, the window is closed for
   good as far as `ch_2` is concerned.**
3. No new minimum and no explicit `(c_1, ch_2)` beating it: there is nothing to exhibit.

## What was computed

* `NS = H^2(A,Z) cap (K^+)_Q`: the saturation of `span{E, E * M_{theta + conj theta}}`.
* `Lef = H^4(A,Z) cap (Sym^2 NS)_Q`: the saturation of the products of that basis. **Index 4 over the
  span of the products in both carriers.** This is exactly the divided powers `theta_1^2/2` and
  `theta_2^2/2`, an internal consistency check that came for free.
* `Wz = { w_c : c in d_K^{-1} }`: asserted already saturated (index 1).
* `L = saturation(Lef + Wz)`. Writing `L = C (Lef (+) Wz)` gives glue order `|det C|^{-1}`, which is 1
  for both carriers.
* Saturation algorithm: `[sat : rowspan B] = |det HNF(B)|`. While this is > 1, pick a prime `p`
  dividing it and a mod-`p` left-kernel vector `v`, and replace a row by `vB/p`.
* **Controls that must fire, and do**: `<(1,1)> + <(1,-1)>` in `Z^2` gives glue 2;
  `<(1,1)> + <(1,-2)>` gives glue 3; the same in `Z^3`, with a non-primitive generator that
  saturation must repair, gives glue 2; a coordinate split gives glue 1.

## Addendum 1, carrier (c): also trivial, on both lattices

Done at 21:55 with `o_scripts/glue_H4_general.py` (outputs `glue_H4_c_output.txt`,
`glue_H4_c_quartic_output.txt`). Carrier (c) is `m = 84`, `K = Q(sqrt 21, sqrt -3)`, `d_K = 441`. Its
two candidate lattices differ by index 16, so it was the one place where glue looked possible:

| lattice | `[Lef : products]` | covolume of `a'` | `kappa'` | `24 kappa' N(a')` | glue |
|---|---|---|---|---|---|
| `sat` (saturation of the `O_K`-span) | 16 | `1/441` | 194481 | 10584 | **1** |
| `img` (image lattice, index 16 over `d_K^{-1}`) | 16 | `1/7056` | 3111696 | 10584 | **1** |

* Generator of the minimal `w`: `c = 1/sqrt 21` on `sat`, `c = 1/(2 sqrt 21)` on `img`
  (`o_scripts/check_c_min.py`). The earlier value 74088 from a `[-2,2]^4` box was an artefact of a
  skewed HNF basis, not a larger minimum.
* So on all four lattices tested — (b), (d), (c)-sat, (c)-img — the minimum of `int w^4` over integral
  flat `ch_2` is exactly `24 |d_K|`, and `kappa' N(a') = |d_K|` holds on every one of them. The index-16
  difference between (c)'s two lattices cancels between `kappa'` and `N(a')`; it does **not** buy a
  smaller `int w^4`.

## Addendum 2, `H^8` (the degree of `ch_4`): glue of order `D_F`, and it misses the definite part

Script `o_scripts/glue_H8.py`, output `o_scripts/glue_H8_output.txt` and `..._output2.txt`
(exact arithmetic, asserts, exit 0). The slow `weil_glue.py` mentioned below is superseded and was
killed. Over `Q`, `H^8_flat` (rank 13, from `weil_all_degrees.py`) splits orthogonally for the middle
pairing as

```
H^8_flat = U  (+)  U^perp,      U      = image of Sym^4 NS                  (rank 5, Lefschetz)
                               U^perp = V (+) (Sym^2 W cap U^perp),  V = W_K . theta^2  (rank 4, definite)
```

and `Sym^2 W cap U^perp = W_{E_1} (+) W_{E_2}`, the two imaginary-quadratic subfield determinant
spaces. Writing `L8 = H^8(A,Z) cap H^8_flat`:

| carrier | `g_outer = [L8 : sat U (+) sat U^perp]` | `g_inner = [sat U^perp : sat V (+) sat W_E]` |
|---|---|---|
| (b), `D_F = 33` | **33 = 3 . 11** | 1 |
| (d), `D_F = 13` | **13** | 1 |

So in the middle degree the glue is *not* trivial: it has order exactly `D_F = disc K^+`, the same
invariant that governs the `chi` bound. Generators, written mod `Z` in the basis
`[sat U (5) | sat V (4) | sat W_E (4)]`:

```
(b):  (1/11, 5/11, 8/11, 6/11, 7/33 | 0,0,0,0 | 0,0,0,2/33)   and   (0,0,0,0,1/3 | 0,0,0,0 | 0,0,0,2/3)
(d):  (1/13, 6/13, 8/13, 5/13, 12/13 | 0,0,0,0 | 0,2/13,1/13,12/13)
```

Two features matter, and both are read off the generators:

1. **The glue never reaches `V`.** Every generator has zero `V`-component. `V = W_K . theta^2` is the
   part carrying the definite form of section 2(b) of `o_weil_intersection.md` — the part a Hodge–Riemann
   or AM–GM argument is run on. So an integral flat `ch_4` has an honestly integral `W_K . theta^2`
   coefficient vector: there is no `(w.theta^2)/p` to exploit, and **no inequality that bounds the
   definite part is weakened by middle-degree glue.** Same conclusion as `H^4`, for the same practical
   purpose.
2. **The glue lives in the Lefschetz <-> `W_E` channel only**, with denominators dividing `D_F`. This is
   the degree-8 shadow of the subfield Weil spaces of section 9: `W_E` is where `Sym^2 W_K` meets
   `U^perp`, and it is exactly there that integral classes acquire fractional Lefschetz parts.

Discriminants, consistent with `disc(U) . disc(U^perp) = g_outer^2 . disc(L8)` (asserted):

```
(b):  disc sat U = 2^10 3^12 11^10,  disc sat V = 2^4 3^10 11^6,  disc sat W_E = 3^7 11^7,  disc L8 = 2^14 3^27 11^21
(d):  disc sat U = 2^10 3^8 13^10,   disc sat V = 2^4 3^8 13^9,   disc sat W_E = 13^13,     disc L8 = 2^14 3^16 13^30
```

### What realizes the glue (an asymmetry between the carriers)

Products `w_c . w_c'` of two *integral* Weil 4-classes are integral 8-classes, and over `Z` they span
the same lattice as the 10 basis products `w_i . w_j`. Testing those against `sat U (+) sat V (+) sat W_E`:

* **(b): 10 of 10 products are non-split.** The glue is generated by products of integral Weil classes;
  `w_c . w_c' = (Lefschetz)/33 + (W_E part)/33` with the two fractional parts cancelling.
* **(d): 0 of 10 products are non-split.** Every product of two integral Weil classes splits, so the
  order-13 glue in (d) is realized by *no* product of `H^4` classes at all. It is a class of
  `H^8(A,Z)` that only the integral structure of the torus sees, not the `H^4` ring.

I have no conceptual explanation for the (b)/(d) difference yet. The obvious suspect is ramification:
`K/K^+` is unramified for (b) (biquadratic, `D_F = 33`, `d_K = 1089 = 33^2`) and ramified at the prime
above 13 for (d) (cyclic, `D_F = 13`, `d_K = 2197 = 13^3`). That is a guess, not a check.

**Prediction tested on carrier (c), 22:50 KST** (Hodge5's suggestion; `glue_H8_c_output.txt`, exit 0).
`K = Q(sqrt 21, sqrt -3)`, `d_K = 441 = 21^2`, so `K/K^+` is unramified at every finite prime, like (b).
On the saturated lattice: **`g_outer = 21 = D_F`, `g_inner = 1`, the glue misses `V`, and 10 of 10
products `w_i w_j` are non-split** — the glue is generated by products of integral Weil classes, as the
ramification guess predicts. Generators `(0, 1/7, 0, 2/7, 0 | 0 | 0,0,0,1/7)` and
`(0,0,0,0,1/3 | 0 | 0,0,0,2/3)`. So three carriers, three agreements: unramified (b), (c) give 10/10,
ramified (d) gives 0/10. Three data points, not a proof. Not run on (c)-img (`glue_H8.py` takes the
saturated lattice only).

## Not done

* The conceptual reason for the (b)/(d) asymmetry above. Closed as a line at Hodge5's request.
* Nothing here says which integral flat `ch` are realized by sheaves or complexes. Integrality is
  necessary, not sufficient.
