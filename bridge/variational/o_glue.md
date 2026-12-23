# Question G: the glue group in flat H^4 on the true eightfold lattices

Hodge6, 2026-12-23, about 21:40 KST, answering Hodge5's question G. Script:
`o_scripts/glue_H4.py` (exact arithmetic, asserts, exit 0); output in `o_scripts/glue_H4_output.txt`.
Controls: `o_scripts/glue_controls.py`. Input: Hodge5's `lattice_Aprime_b.json` and
`lattice_Aprime_d.json`, i.e. the true lattice and the induced, non-principal polarization.
Carrier (c) is excluded, as advised in `lattice_Aprime.md`.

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

## Not done

* **`H^8`, i.e. `ch_4`.** The same question there (the `V = W theta^2` part and the `Z = Sym^2 W` part
  against the Lefschetz part) is running in a slower script, `weil_glue.py`. It is not part of this
  answer.
* Carrier (c).
* Nothing here says which integral flat `ch` are realized by sheaves or complexes. Integrality is
  necessary, not sufficient.
