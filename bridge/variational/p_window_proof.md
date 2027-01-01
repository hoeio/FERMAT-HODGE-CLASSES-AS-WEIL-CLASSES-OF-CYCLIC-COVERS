# The chi window on B: a proof for every lattice (line P)

**Written 23 December 2026 (`date`: 2026년 12월 23일 수요일 22시 04분 04초 KST). Research sub-agent report.**

**Prior art (added 1 January 2027).** rStation 127 (13 November 2026) already proves untwisted chi bounds for every
lattice, and this note overlaps with it substantially. No priority is claimed.

**Main result (PROVED, option (a)).** Let `F` be a real quadratic field, `W = H_1(X,Q)` a 4-dimensional
`F`-vector space, `Lambda = H_1(X,Z)` ANY full Z-lattice in `W` (so: stable under any order of `F`, maximal
or not, any polarization type), `q` in `F` totally positive, `B = B_{sqrt(-q)Theta}`. Write
`chi(v) := chi(v,v) = int_X v^dual v` for the Euler (Mukai) form, the quantity that enters
`ext^2 = chi + 2 ext^1 - 2`. Then for every nonzero `v` in `B ∩ H^ev(X,Z)`:

| field, CM field `K = F(sqrt(-q))` | proved lower bound for `chi(v,v)`, all lattices | attained? |
|---|---|---|
| any real quadratic `F` except possibly `Q(sqrt 3)`, any `q` | `chi >= 8`, and `chi` is divisible by 4 | 8 is attained for `K = F(i)` (checked for `Q(sqrt 21)`, `q = 1`) |
| `Q(sqrt 21)`, `K = F(sqrt -3)` (every `q` in `3 F^{x2}`: both `q = 3` and `q' = eps`) | **`chi >= 20`** | yes (principal lattice, `q' = eps`) |
| `Q(sqrt 33)`, `K = F(sqrt -3)` | **`chi >= 24`** | yes (principal lattice, `q = 3` or `eps`) |
| `Q(sqrt 13)`, `K` cyclic, `q` in `((13+3 sqrt13)/2) F^{x2}` | **`chi >= 52`** | yes (principal lattice) |

So `min chi > 6` for each of the three carriers and every admissible lattice: **the window is closed, by a
proof and not by a scan**, and the scan minima 20, 24, 52 of `m_dim4_semiregularity.md` are the true global
minima. With `ext^1 >= 8` this gives `ext^2 >= 34, 38, 66`, above both 20 (Markman's criterion) and 28
(bare semiregularity on `X`). Non-maximal orders need no separate treatment: the proof never uses
`O_F`-stability, only that `Lambda` is a lattice.

Two things the reader should know at once.

1. **The task statement's formula "chi(v) = int v_4" is not the window quantity.** `int ch_4(E)` is `chi(E)`;
   the window is about `chi(E,E) = int ch(E)^dual ch(E)`. For `I_p box I_p'`: `chi(E) = 1`, `chi(E,E) = 4`
   (both asserted in `p_scripts/p_check_formula.py`). In the linear sense the question is trivially false
   (`int v_4 = 0` for every class with `v_0 = 0`), and it is not what the semiregularity count uses. All
   statements here are about `chi(v,v)`.
2. The whole argument rests, as before, on `ch(E) in H^ev(X,Z)` for a complex torus (Addendum 3 of
   `m_dim4_semiregularity.md`); I did not re-examine that. Twisted (Brauer / `G`-invariant) categories are
   not covered.

Scripts (exact arithmetic, assertions, exit 0): `p_scripts/p_core.py`, `p_check_formula.py`, `p_check_T.py`,
`p_check_cases.py`, `p_scan.py`; outputs next to them.

---

## 0. Setup and the formula for chi, from first principles

`F tensor R = R x R`, so `W_R = V_1 + V_2` (4-dimensional each) and `H^*(X,R) = wedge V_1^* tensor wedge V_2^*`.
`Psi : W x W -> F` is the `F`-bilinear symplectic form with `Theta = Psi` in `wedge^2_F H^1(X,Q)`; its two
real embeddings are `Theta_i` in `wedge^2 V_i^*`. Put `w_i = Theta_i^2/2` (so `Theta_i^3 = 0`,
`Theta_i w_i = 0`), `c_i = 1 - q_i w_i`, and `I := int_X w_1 w_2 > 0` (complex orientation;
`I = Pf` of the polarization `Tr Psi` when that is one). Then

    exp(+-i sqrt(q_1) Theta_1 +- i sqrt(q_2) Theta_2) = (c_1 +- i sqrt(q_1) Theta_1)(c_2 +- i sqrt(q_2) Theta_2),

so `B_C = <c_1c_2, Theta_1Theta_2, Theta_1 c_2, c_1 Theta_2>` and, taking Galois invariants,

    B_Q = { v = a c_1c_2 + b Theta_1Theta_2 + w_m :  a, b in Q, m in F },   w_m = m_1 Theta_1 c_2 + m_2 c_1 Theta_2.

`B` depends only on the pair `(Psi, q)` up to `(lambda Psi, q/lambda^2)`, `lambda in F^x` (the "mu" of
Addendum 1). The even part `a c_1c_2 + b Theta_1Theta_2` lives in degrees 0, 4, 8, the odd part `w_m` in
degrees 2, 6; a class of `B` is integral iff both parts are.

**Lemma 1 (chi on B).** `chi(v,v) = 4 I ( Nm(q) a^2 + b^2 + Tr_{F/Q}(conj(q) m^2) )`.

*Proof.* On a torus `td = 1`, so `chi(v,v) = int v^dual v` with `v^dual = sum (-1)^k v_k`. The dual fixes the
even part and negates the odd part, and mixed products have no degree-8 term, so
`chi = int (even)^2 - int (odd)^2`. Degree 8 of `(a c_1c_2 + b Theta_1Theta_2)^2` is
`a^2 (2 q_1q_2 + 2 q_1q_2) w_1w_2 + b^2 Theta_1^2Theta_2^2 = 4(Nm(q) a^2 + b^2) w_1w_2`; the cross term dies
because `Theta_i w_i = 0`. Degree 8 of `(m_1 Theta_1(1 - q_2 w_2) + m_2 Theta_2 (1 - q_1 w_1))^2` is
`-2 m_1^2 q_2 Theta_1^2 w_2 - 2 m_2^2 q_1 Theta_2^2 w_1 = -4 (m_1^2 q_2 + m_2^2 q_1) w_1 w_2`. QED

*Cross-checks (all asserted in `p_check_formula.py`, which builds the classes in `wedge^ev Lambda^*` from
`Psi` and never uses Lemma 1; Lemma 1 is asserted against that on every lattice in `p_scan.py`).*

| case | computed here | earlier value |
|---|---|---|
| split `F = Q x Q`, product of two principal surfaces, `q = 1` | `c_1c_2` integral, `chi = 4`, `chi(E) = 1` | `I_p box I_p'`, 4 |
| `Q(sqrt 13)` principal, `q = (13+3 sqrt13)/2` | min 52; even Gram diag(52, 676); odd det `52^2` | same |
| `Q(sqrt 21)` principal, `q' = eps` | min 20 (odd); even Gram [[1764,672],[672,260]]; `21 v0`: 1764 | same |
| `Q(sqrt 21)` principal, `q = 3` | min 24; `chi(v0) = 36` | same |
| `Q(sqrt 21)`, `Psi = x1^y1/sqrt21 + x2^y2`, `q = eps` | `v0` integral, `chi(v0) = 84 = 4 D_F` | rank-one minimum 84 |
| `Q(sqrt 33)` principal, `q' = eps` | min 24; even Gram [[4356,-33528],[-33528,258068]] | same |
| `Q(sqrt 33)`, `Psi = x1^y1/sqrt33 + x2^y2`, `q = eps` | `v0` integral, `chi(v0) = 132 = 4 D_F` | rank-one minimum 132 |

So my formula agrees with every number computed before, including the corrected factor `D_F`.

## 1. Three integrality lemmas

Throughout `int` is the integer-valued evaluation on `wedge^8 Lambda`.

**Lemma 2 (odd part).** Let `w_m` be integral, `m != 0`. Then `theta := I m^2 conj(q)` is a totally positive
algebraic integer of `F` (it lies in the multiplier ring of `Lambda`), and `chi(w_m) = 4 Tr(theta)`.
Moreover, normalising `m = 1` (replace `(Psi, q)` by `(m Psi, q/m^2)`): `A := Tr(Psi)` is an integral
2-form on `Lambda`, `I = |Pf(A)|`, `q = conj(theta)/I`, and `theta Lambda^* ⊂ A(Lambda)`.

*Proof.* `v_2 = Tr(m Psi) = m_1Theta_1 + m_2Theta_2` and `v_6 = -(m_1 q_2 Theta_1 w_2 + m_2 q_1 Theta_2 w_1)`
are integral. Define `S : Lambda -> Lambda` by `<S x, xi> = int v_6 ^ (i_x v_2) ^ xi` for `xi in Lambda^*`;
it is integral. For `x in V_1`, `xi in V_1^*`: only the `Theta_1 w_2` term contributes, and
`Theta_1 ^ i_x Theta_1 = i_x w_1`, `i_x w_1 ^ xi = +-xi(x) w_1`, so `S x = -+ I m_1^2 q_2 x`; likewise on `V_2`.
Hence `S = +-theta` acting through the `F`-structure of `W`, so `theta Lambda ⊂ Lambda`, `theta in O_F`. It is
totally positive because `q` is and `m^2` is (`F` is a field). `4 Tr(theta) = chi` is Lemma 1. In the
normalisation `m = 1`: `A^4/24 = w_1w_2`, so `|Pf A| = I`; and `S = beta∘A` with `beta : Lambda^* -> Lambda`
the integral map given by `v_6` under Poincare duality, so `beta = +-theta A^{-1}` is integral. QED

**Lemma 3 (the F-projector is never integral at a ramified prime).** Let `P` be the projector of
`wedge^2 W_R` onto `wedge^2 V_1 + wedge^2 V_2` along `V_1 tensor V_2` (it is defined over Q:
`P = (1 + tau)/2`, `tau = D_F^{-1} wedge^2(sqrt(D_F))`). Let `p` be a prime with `v_p(D_F)` odd (such a
prime exists for every real quadratic field: `D_F = d`, `4d` with `d` odd squarefree `> 1`, or `8d'`). Then
for no lattice `Lambda ⊂ W` does `P` preserve `wedge^2 Lambda tensor Z_(p)`.

*Proof.* If it did, `tau = 2P - 1` would preserve `wedge^2 Lambda_p`, and `tau^2 = 1`, so
`tau in GL(wedge^2 Lambda_p)`. Let `g = sqrt(D_F)` acting on `W_p`, with elementary divisors
`p^{e_1}, ..., p^{e_8}` relative to `Lambda_p`. Then `wedge^2 g = D_F tau` has elementary divisors
`p^{e_i+e_j}` (`i<j`), all equal to `p^{v_p(D_F)}`. From `e_1+e_2 = e_1+e_3 = e_2+e_3` we get
`2 e_1 = v_p(D_F)`, odd. Contradiction. QED

(In the split case `D = 1` there is no such prime, and `P` is integral on a product lattice: that is where
`I_p box I_p'` lives. `p_scan.py` asserts the non-integrality of `tau` at `p = 13, 7, 11` on every lattice
it visits.)

**Lemma 4 (even part).** Let `v = a c_1c_2 + b Theta_1Theta_2` be integral. Put `n_1 := I a^2 Nm(q)`,
`n_2 := I b^2`. Then

- (E1) `n_1, n_2` are non-negative integers and `chi(v) = 4 (n_1 + n_2)`;
- (E2) `n_1 n_2 = (I a b)^2 Nm(q)`; so if both are nonzero, `Nm(q) in n_1 n_2 Q^{x2}`;
- (E3) every prime `p` with `v_p(D_F)` odd divides `(n_1 - n_2)(n_1 - 9 n_2)`.

*Proof.* `N := v_4 = x_1 w_1 + x_2 w_2 + b Theta_1Theta_2` (`x_i = -a q_i`) is an integral 4-form. Define
`T : wedge^2 Lambda -> wedge^2 Lambda` by `<T u, eta> = int N ^ (i_u N) ^ eta` for `eta in wedge^2 Lambda^*`.
It is an integral endomorphism. It is `Sp(V_1) x Sp(V_2)`-equivariant, and a direct computation
(`p_check_T.py`, symbolic in `x_1, x_2, b`, all 28 x 28 entries) gives, with `Pi_i = Theta_i^{-1}`:

    T = n_1                on the primitive parts of wedge^2 V_1 and wedge^2 V_2   (5 + 5 dimensions),
    T = n_2                on V_1 tensor V_2                                       (16 dimensions),
    T = I [[x_1x_2 + 4b^2, 4b x_2], [4b x_1, x_1x_2 + 4b^2]]   on <Pi_1, Pi_2>,

the last block having trace `2(n_1 + 4 n_2)` and determinant `(n_1 - 4 n_2)^2`. (The script works in a real
symplectic basis with `int e^{1..8} = 1`; on `Lambda` one has `int w_1w_2 = I`, which is the factor `I`,
and `I x_1x_2 = n_1`, `I b^2 = n_2`.)
(E1): `a = v_0 in Z` and `a Nm(q) I = int v_8 in Z`, so `n_1 = v_0 v_8 in Z`; `n_2` is a rational eigenvalue
of an integral matrix, hence an integer; then Lemma 1. (E2) is the definition. (E3): let
`f(t) = (t - n_1)(t^2 - 2(n_1+4n_2) t + (n_1 - 4n_2)^2) in Z[t]`. By Cayley-Hamilton on the 2 x 2 block,
`f(T)` vanishes on `wedge^2 V_1 + wedge^2 V_2` and is `f(n_2)` on `V_1 tensor V_2`:
`f(T) = f(n_2)(1 - P)`, and `f(n_2) = -(n_1 - n_2)^2 (n_1 - 9 n_2)`. So `f(n_2)(1-P)` is integral on
`wedge^2 Lambda`; if `p` did not divide `f(n_2)`, `P` would be `p`-integral, against Lemma 3. QED

**Lemma 5 (the diagonal case n_1 = n_2).** Suppose `n_1 = n_2 = n > 0`. Then `Nm(q)` is a rational square,
`q = n_0 g^2` with `n_0 in Q_{>0}`, `g in F` (so `K = F(sqrt(-n_0))` is biquadratic), and:
if `n = 1` then `n_0` or `n_0 D_F` is a rational square (i.e. `K = F(i)`); if `n = 2` then `n_0` or
`n_0 D_F` lies in `{1, 2} Q^{x2}`.

*Proof.* By (E2) `Nm(q) = r^2`; then `Nm(q/r) = 1`, `q/r = g/conj(g)` (Hilbert 90), `q = (r/Nm g) g^2`.
Let `H = Tr(g Psi) = g_1Theta_1 + g_2Theta_2` and `H~ = g_1Theta_1 - g_2Theta_2 = H''/sqrt(D_F)` with
`H'' = Tr(g sqrt(D_F) Psi)`; `H, H''` are rational 2-forms. One computes
`alpha_H := 1 - n_0 H^2/2 + n_0^2 H^4/24 = c_1c_2 - n_0 Nm(g) Theta_1Theta_2` and
`alpha_{H~} = c_1c_2 + n_0 Nm(g) Theta_1Theta_2`. `n_1 = n_2` means `b = +-a n_0 Nm(g)`, so
`v = a alpha_G` with `G = H`, `c = n_0`, or `G = H''`, `c = n_0/D_F`; in both cases
`alpha_G = 1 - c G^2/2 + c^2 G^4/24` and `n = a^2 c^2 |Pf G|`. Choose a Z-basis of `Lambda` in which
`G = sum_{i=1..4} h_i e^i ^ e^{i'}`, `h_i in Q^x`. Integrality of `v_4` gives `M_ij := a c h_i h_j in Z` for
`i != j`, and `M_12 M_34 = M_13 M_24 = M_14 M_23 = +-n`. Then `a c h_1^2 = M_12 M_13 / M_23`. For `n = 1`
all `M_ij = +-1`, `a = +-1`, so `c in Q^{x2}`. For `n = 2`, `a in {+-1, +-2}` (as `a int v_8 = 2`), all
`|M_ij| in {1, 2}`, so `|a| c in {1,2} Q^{x2}`, hence `c in {1,2} Q^{x2}`
(`p_check_cases.py` enumerates the `M_ij`). QED

## 2. The theorems

**Theorem A (every real quadratic field with a prime `p != 3` of odd valuation in `D_F`, i.e. all except
`Q(sqrt 3)`; every `q`; every lattice).** `chi(v,v)` is divisible by 4 and `>= 8` for all nonzero `v` in
`B ∩ H^ev(X,Z)`.

*Proof.* `chi(v) = chi(even part) + chi(odd part)`, both non-negative and both parts integral. Odd part
nonzero: `chi = 4 Tr(theta) >= 8 sqrt(Nm theta) >= 8` (Lemma 2). Even part nonzero: `chi = 4(n_1+n_2)`, and
`n_1 + n_2 = 1` is impossible: for `(1,0)`, (E3) says `p | 1`; for `(0,1)`, (E3) says `p | 9`. QED

The split algebra `F = Q x Q` escapes both steps: `m` may be a zero divisor (so `theta` is not totally
positive) and there is no `p`. There `chi = 4` occurs (asserted in `p_check_formula.py`).

**Theorem B (the three carriers; every admissible `q`; every lattice).**

*`Q(sqrt 13)`, `Nm(q) in 13 Q^{x2}`.* Odd part: the prime `(sqrt 13)` divides `q` to an odd power, hence
divides `theta = I m^2 conj(q)` to an odd power (`I` rational); so `theta in sqrt13 O_F` and
`13 | Tr(theta)`, `Tr(theta) >= 13`, `chi >= 52`. Even part: if `n_1 n_2 != 0`, (E2) gives
`13 | n_1 n_2` and (E3) gives `13 | (n_1-n_2)(n_1-9n_2)`, so 13 divides both, `n_1 + n_2 >= 26`. If
`n_2 = 0`, (E3) gives `13 | n_1`; if `n_1 = 0`, `13 | n_2`. So `chi >= 52`.

*`Q(sqrt 21)`, `q in 3 F^{x2}` (`n_0 = 3`; `n_0 D_F ~ 7`).* Odd part: totally positive integers of trace
`< 5` are `1` and `2`. `theta = 1`: by Lemma 2 (normalised) `A` is unimodular, `I = 1`, `q = 1`, so the
original `q` is a square, false. `theta = 2`: `2 Lambda^* ⊂ A(Lambda)` forces `I = |Pf A| = 2^j`, so
`q = 2^{1-j}`, which is not in `3 F^{x2}` (it would need `2^{1-j}/3` or `2^{1-j}/7` to be a rational
square). So `Tr(theta) >= 5`, `chi >= 20`. Even part, `n_1 + n_2 <= 4`: `(k,0)` needs `21 | k`; `(0,k)`
needs `7 | k`; mixed pairs need `n_1 n_2` a perfect square (E2), leaving `(1,1)` and `(2,2)`, both excluded
by Lemma 5 since neither 3 nor 7 is in `{1,2} Q^{x2}`. So `chi >= 20`.

*`Q(sqrt 33)`, `q in 3 F^{x2}` (`n_0 D_F ~ 11`).* Odd part: trace `< 6` again leaves only `1, 2`, excluded
the same way; `chi >= 24`. Even part, `n_1 + n_2 <= 5`: `(k,0)` needs `33 | k`; `(0,k)` needs `11 | k`;
square products leave `(1,1), (2,2)` (Lemma 5) and `(1,4), (4,1)`, for which
`(n_1-n_2)(n_1-9n_2) = 105, -15`, not divisible by 11 (E3). So `chi >= 24`.

The finite enumerations are re-done by machine in `p_check_cases.py`. Equality holds in all three cases
on the principal lattice (table in section 0). QED

Remarks.

- The rank-one direction (`b = 0`) for an arbitrary lattice: (E3) gives `p | n_1` for every `p` of odd
  valuation, so `chi >= 4 prod p` (`= 4 D_F` for odd squarefree `D_F`). This is the earlier "4 D_F" bound,
  now without the hypothesis on the shape of the lattice, and it reproduces 52, 84, 132.
- For `Q(sqrt 21)` the pair `(n_1,n_2) = (1,4)` (`chi = 20`, even) is not excluded by my lemmas; the bound
  does not need it. I do not know whether it occurs; I did not see it in any computation.
- Why earlier odd minima fell below `4 D_F`: the odd part is governed by `Tr(theta)`, which sees only the
  square class of `q`, not the different. `theta = eps` has trace 5 (`Q(sqrt 21)`), `theta = 3` has trace 6.

## 3. Numerical tests of the proof on non-`O_F`-stable lattices (scan, not proof)

`p_scan.py D` takes the principal lattice and the `4 D_F` lattice for each carrier `q`, and visits all
index-2 superlattices and sublattices (255 + 255 each), 300 random index-3 ones each way, 300 random
index-`p` ones each way at the ramified prime `p = 13, 7, 11`, and 300 random three-step walks through
neighbours at mixed primes. Almost none of these is stable under `O_F`. On each lattice it computes the
saturated lattice `B ∩ H^ev(Lambda)` exactly and ASSERTS (E1), (E3), the integrality and total positivity of
`theta`, Lemma 1, Lemma 3, and `min chi >= 8`.

| field | lattices | assertion failures | global min of chi | smallest values seen |
|---|---|---|---|---|
| `Q(sqrt 13)` | 4022 | 0 | 52 | 52, 104, 156, 312, ... |
| `Q(sqrt 21)` | 8044 | 0 | 20 | 20, 24, 40, 48, 56, 60, 72, ... |
| `Q(sqrt 33)` | 8044 | 0 | 24 | 24, 48, 56, 72, 96, ... |

No neighbour went below the base lattice's proved minimum. Outputs: `p_scripts/p_scan_output_{13,21,33}.txt`.
The scan says nothing beyond what the theorem says; it is there to catch an error in the proof, and found
none. It does not test lattices far from the principal one.

## 4. What is proved, what is scanned, what is open

Proved (by hand, with every computational step machine-checked in exact arithmetic):
- Lemma 1 and the lower bounds of Theorems A and B for every full lattice `Lambda ⊂ W`, hence for every
  order of `F` and every polarization type. Polarization and complex structure play no role: `B` and
  `H^ev(X,Z)` depend only on `(Lambda, Psi, q)`.
- Attainment of 20, 24, 52 (explicit classes on the principal lattice; this was already computed).

Scanned only:
- nothing that the verdict depends on. The scan of section 3 is a test of the proof.

Inherited, not re-examined:
- `ch(E) in H^ev(X,Z)` on a complex torus (Addendum 3 of line M).
- That the window is `chi <= 6` (from `ext^2 = chi + 2 ext^1 - 2`, `ext^1 >= 8`, contraction rank `<= 20`).
- That `B` is the span of the four pure spinors `exp(+-sqrt(-q_1)Theta_1 +- sqrt(-q_2)Theta_2)`; I took this
  from line M's reading of Markman and did not reopen arXiv:2509.23079. My classes reproduce line M's Gram
  matrices exactly, so we mean the same `B`.

Not settled:
- `Q(sqrt 3)` in Theorem A (the `(0,1)` case needs a prime other than 3). Irrelevant to the carriers.
- Twisted abelian fourfolds / `G`-invariant categories (Perry): the Chern-character lattice there is a
  different lattice in `H^ev(X,Q)` and nothing here applies to it.
- Whether `chi = 20` occurs in the even part for `Q(sqrt 21)`.

Consequence for the programme: for the three carriers the proven semiregularity criterion cannot be met on
`X` by an object with `ch` in `B` and `ext^1 = 8`, on any abelian fourfold in the isogeny class with any
order of real multiplication. The sentence in `anchor_reduction.md` ("as a proof only for the rank-one
direction ... lattices stable only under non-maximal orders were not covered") can be replaced by a
reference to Theorem B. Only Question 11.4 could use these classes.
