# Check of `l_leray_byhand.md` — the Leray reduction of B for an abelian pencil

Verification run 23 December 2026 (file dates in this directory say 24 December; I use the system
date). I edited nothing. Sources marked **[R]** were retrieved and read in full text in this session;
**[U]** = could not retrieve, marked unverified; "mine" = my own reasoning or computation.

---

# VERDICT: **CORRECT WITH GAPS**

The architecture is right and the crux is located in the right place. Three findings, in order of
importance:

1. **Steps 1 and 2 are correct and are theorems** — both better supported than the derivation
   claims, and both already in print. In particular the worry in caveat 1 ("the splitting is not
   canonical, a non-canonical splitting might not be algebraic") resolves **in the derivation's
   favour**: for an abelian scheme the Leray splitting *is* canonical *and* algebraic, cut out by
   the eigenvalues of multiplication by `n`. [R: Tankeev 2008, §1.2, eq. (1.2), citing Kleiman 1968
   Lemma 2A3]

2. **Step 3 locates the crux correctly**, and I confirmed the index bookkeeping independently, by
   hand and then numerically, before reading the source. The crux block really is
   `H^2(C,R^{2d-i}) -> H^0(C,R^i)` and nothing else. This is **Tankeev 2003, Theorem 10.1**, in
   print since 2003 and sharper than the hand derivation. [R]

3. **The conclusion of step 3 is WRONG where it matters.** The missing object is *not* "each
   invariant class in `H^0(S,R^q)` algebraic", and it is *not* "the variational Hodge conjecture for
   that pencil". It is a **single Hodge class `α_i ∈ H^0(C,R^i) ⊗ H^0(C,R^i)` on `X × X̌`**, i.e. a
   flat invariant Hodge class on a product of *two* fibres — an instance of the Hodge conjecture in
   relative dimension `2d`, on a `(2d+2)`-fold, logically incomparable (as far as anything I can
   retrieve or prove) with VHC for the pencil `X -> C`. The derivation half-retracts this with "or
   at least that the projector onto that space be algebraic", and the projector version is the
   correct one; but the sentence that is then built on it — "and that is the variational Hodge
   conjecture for this pencil" — does not follow and is false as stated for a single pencil.

**Where we diverge, bluntly.** The headline "B for abelian pencils is the same problem relabelled
and buys nothing but clarity" is **true as a universally quantified statement and already in print**
— Tankeev 2008, Theorem 2.1: *"The Hodge conjecture for all complex Abelian varieties is equivalent
to the standard conjecture B(X) of Lefschetz type ... for all Abelian schemes π : X → C over smooth
projective curves."* [R]. But the derivation reaches it by an argument that does not prove it (the
step-3 identification is the wrong one), and for **one** pencil the claim is false as written: B(X)
for a single pencil is a Hodge statement about `X × X̌`, not VHC for `X -> C`. The two are bridged
only by Abdulali's base-point argument, which needs a fibre where the class is already algebraic.

**Odds.** The derivation's revised 4% should go lower, ~1%, and for a reason the derivation did not
have: see §4 below, which answers the one question it said would decide the line, and answers it
against the line.

---

## 1. The splitting (caveat 1) — resolved in your favour, with one patch needed

**Your worry is void.** [R: Tankeev 2008, §1.2]:

> "The Leray spectral sequence `E_2^{p,q} = H^p(S,R^q µ_* Q) ⇒ H^*(Y,Q)` degenerates at the `E_2`
> term and we have a canonical decomposition `H^i(Y,Q) = ⊕_q H^q(S,R^{i-q} µ_* Q)`. (1.2) We recall
> that `H^q(S,R^{i-q} µ_* Q)` is naturally identified with the `n^{i-q}`-eigenspace of the operator
> `Θ*_{nY} : H^i(Y,Q) → H^i(Y,Q)`, where `Θ_{nY} : Y → Y` is the endomorphism of the Abelian scheme
> induced by multiplication by `n` in the fibres, for any integer `n > 1` (see [11], Lemma 2A3)."

`[11]` is Kleiman, *Algebraic cycles and the Weil conjectures*, Dix exposés 1968 — so the appendix
you wanted for step 2 is in fact what supplies step 1. `Θ_n` is a morphism of abelian schemes, so
`Θ_n^*` is an algebraic correspondence and the eigenprojectors are rational polynomials in it:
**the projectors onto the three columns are algebraic.** Tankeev restates this inside the proof of
Thm 10.1: `H^0(C,R^i π_*Q)` is the `n^i`-eigenspace of `[Θ_n]^*` on `H^i(X,Q)`, and
`H^1(C,R^i π_*Q)` the `n^i`-eigenspace on `H^{i+1}(X,Q)` [R]. Within one total degree `i` the three
pieces carry distinct fibre degrees `i, i-1, i-2`, so `Θ_n` separates all three. B(X) therefore does
**not** impose an extra hidden demand here. (This is Deligne 1968's degeneration argument, as you
guessed, [U] — I did not retrieve Deligne 1968 itself; Tankeev cites [9],[10] for degeneration and
Kleiman for the eigenspace identification.)

**The patch you do need.** You write `L = L_rel + f^*(pt)` with `L_rel` relatively ample acting
inside a column. An ample class on `X` decomposes as

    cl_X(H) ∈ H^2(X,Q) = H^0(C,R^2π_*Q) ⊕ H^1(C,R^1π_*Q) ⊕ H^2(C,Q)

and the middle component is in general nonzero; cup product with it does **not** preserve the column
grading (it shifts `p` by 1). So `L` as written is not `L_rel + f^*(pt)`. The fix is one line and
Tankeev takes it [R, Tankeev 2008, (1.12) region]: let `h` be the image of `cl_X(H)` under the
surjection `H^2(X,Q) → H^0(C,R^2π_*Q)`; that map is a morphism of Hodge structures, so `h` is a
`(1,1)` class and hence **algebraic by Lefschetz' theorem**, and it induces a polarization on the
fibre. Work with `h`, not with `L`. (Equivalently, mine: take a *symmetric* relatively ample bundle,
for which `[n]^*L ≅ L^{n^2}`, forcing `cl(L)` into the `n^2`-eigenspace `H^0(C,R^2)`.) Your step 1
is then exactly right. Note the conclusion is about `h` and `cl(X_s)`, not about the hard Lefschetz
operator `L` of a chosen hyperplane class — harmless, since B is independent of the polarization
[R: Tankeev 2003, §1.2].

## 2. The relative half (caveat 2) — correct, but your reason is not the load-bearing one

**Conclusion right, justification wrong in emphasis.** I could **not** retrieve Lieberman 1968
(Amer. J. Math. 90) or Kleiman 1968 directly [U], so I cannot certify your reading of "Theorems 1
and 3 give a universal formula independent of the fibre and of the cohomology theory". What I *can*
certify is that the relative statement you want is a theorem, proved directly rather than by
transporting a fibrewise formula [R: Tankeev 2003, §1.2 and (6.2); Tankeev 2008, proof of Thm 2.1]:

> "We denote by `P` the Poincaré bundle on `X ×_C X̂ ≅ X ×_C X` and by `v` the image of
> `cl_{X×_C X}(P) ∈ H^2(X ×_C X, Q)` under the canonical edge morphism
> `H^2(X ×_C X,Q) → H^0(C,R^2 τ_* Q)` ... Then `j_* v^i = j_*(v^{∪i})` is a canonically defined
> algebraic class, and it determines an algebraic isomorphism
> `[j_* v^i]_* : H^2(C,R^{2d-i}π_*Q) ≃→ H^2(C,R^i π_*Q)`."

and, in the other direction, cup with `h^{∪ d-i}` — determined by the algebraic class
`∆_*(h^{∪ d-i})` — gives the algebraic isomorphism `H^k(C,R^i π_*Q) ≃→ H^k(C,R^{2d-i} π_*Q)` for
**every** `k` [R: Tankeev 2008, (1.13) region, citing Kleiman Prop. 1.3.5]. So:

- the relative Lefschetz operator and its inverse are algebraic **column by column, for all three
  columns at once**, which is exactly what you need and slightly more than you claimed;
- the mechanism is the **relative** Poincaré bundle on `X ×_C X̌` pushed forward along
  `j : X ×_C X → X × X`, which is your "relative algebraic cycle on `X ×_S X`, hence an algebraic
  cycle on `X × X`" — so your instinct about *where* the relative cycle comes from is right.

Your step 2 is therefore **correct**, and your caveat 2 can be dropped. Künnemann, *A Lefschetz
decomposition for Chow motives of abelian schemes*, Invent. Math. 113 (1993), and Deninger–Murre do
this at Chow level [U, not retrieved in this session] — not needed, Tankeev's cohomological version
suffices for B.

## 3. Step 3 — the crux: right place, wrong identification

### 3a. The bookkeeping, redone from scratch (mine), with degrees written out

Set `n = dim X = d+1`, and invert `L^{n-i} : H^i(X) → H^{2n-i}(X)` for `i ≤ n` (Kleiman's criterion;
Tankeev's `B_i(X)`). With `h` in the `q`-column and `π := f^*(pt)` in the `p`-column and `π^2 = 0`,

    L^{d+1-i} = h^{d+1-i} + (d+1-i)·c·h^{d-i}π .

Source pieces `(p,q) = (0,i), (1,i-1), (2,i-2)`; target pieces `(0,2d+2-i), (1,2d+1-i), (2,2d-i)`.
The blocks are:

| block | map | HL exponent check | status |
|---|---|---|---|
| **A** | `h^{d+1-i} : H^0(C,R^i) → H^0(C,R^{2d+2-i})` | `i + (d+1-i) = d+1 ≠ d` | **surjective, not injective**; `ker = H^0(C, P^i)`, the invariant primitives |
| **B** | `π ∘ h^{d-i} : H^0(C,R^i) → H^2(C,R^{2d-i})` | `i + (d-i) = d` ✓ | **isomorphism** (relative HL, then invariants ≅ coinvariants) |
| **C** | `h^{d+1-i} : H^1(C,R^{i-1}) → H^1(C,R^{2d+1-i})` | `(i-1) + (d+1-i) = d` ✓ | **isomorphism** |
| **D** | `h^{d+1-i} : H^2(C,R^{i-2}) → H^2(C,R^{2d-i})` | `(i-2)+(d+1-i) = d-1 ≠ d` | injective as a sheaf map, image complementary to `B(ker A)` |

So the matrix is **anti-triangular**, not diagonal, and the inverse has a block
`H^2(C,R^{2d-i}) → H^0(C,R^i)` obtained as `B^{-1}` followed by the projector onto `ker A`. That is
**exactly** the third arrow of Tankeev's diagram in the proof of Thm 10.1 [R]:

    H^0(C,R^{2d+2-i}) ⊕ H^1(C,R^{2d+1-i}) ⊕ H^2(C,R^{2d-i})
          ↓ φ_i              ↓ [j_*v^{i-1}]_*        ↓ [α_i]_*
    H^2(C,R^{i-2})     ⊕ H^1(C,R^{i-1})      ⊕ H^0(C,R^i)

My derivation and Tankeev's agree arrow for arrow. **So: yes, the invariant column `H^0(C,R^{2p})`
is genuinely in the range where `Λ` must be inverted** — it is the target of the one arrow that is
not known algebraic, in every degree `i ≥ 2`. It is *not* matched off harmlessly against
`H^2(C,R^{2p-2})`: that pairing is arrow `φ_i`, which is the *other* (easy) one, done by relative
Lefschetz followed by cup with the fibre class. Your "I may well have been too quick" was the right
instinct, but the bookkeeping survives it.

Two further confirmations:

- Cup with the fibre class is an **algebraic isomorphism** upward and only upward [R: Tankeev 2008,
  (1.15)]: *"for any integer `i ≥ 0` there is a canonical algebraic isomorphism
  `H^0(C,R^iπ_*Q) --∪cl_X(X_s)--> H^2(C,R^iπ_*Q)`."* So your Poincaré-duality claim that
  `H^0 ≅ H^2` here is right (it is invariants ≅ coinvariants, an isomorphism because the monodromy
  representation is semisimple), and the whole difficulty is the asymmetry: the map is algebraic,
  its inverse is not known to be.
- Numerical check (mine, `scratchpad/Lchk/bookkeep.py`, run this session, exact rational
  arithmetic). Model: `d = 3`, monodromy `SL_3(Z)` acting on `V = W ⊕ W^*` — the imaginary-quadratic
  / type `A_{d-1}` case, i.e. the one smooth case Tankeev leaves open. Computed
  `dim H^0(C,R^q) = 1,0,1,2,1,0,1` for `q = 0..6` (reproducing Tankeev's Thm 11.6 count
  `dim[H^d(X_s,Q)]^G = 2` for `d` odd, independently); verified `dim inv = dim coinv` for every `q`
  (so cup with the fibre class is an isomorphism); verified relative HL on invariants
  (`h^{d-i} : inv(∧^i) ≅ inv(∧^{2d-i})` bijective for all `i ≤ d`); verified block **A** is
  surjective with kernel the invariant primitives; verified the two dimension identities
  `dim H^2(C,R^{i-2}) = dim H^0(C,R^{2d+2-i})` and `dim H^0(C,R^i) = dim H^2(C,R^{2d-i})` that make
  `L^{d+1-i}` invertible, for `i = 0..4`. All pass.

### 3b. What is actually missing — and where your sentence breaks

[R: **Tankeev 2003, Theorem 10.1**], verbatim:

> "Let `π : X → C` be a principally polarized complex Abelian scheme of relative dimension `d` over
> a smooth projective curve `C`. Then for every integer `i ≥ 2` there is a unique Hodge cycle
> `α_i = α_i(X/C) ∈ [H^0(C,R^iπ_*Q) ⊗ H^0(C,R^iπ_*Q)] ∩ H^{i,i}(X × X,C)` characterized by the
> following condition: `α_i ∪ cl_{X×X}(X × X_s)` determines an isomorphism
> `H^2(C,R^{2d-i}π_*Q) ≃→ H^2(C,R^iπ_*Q)` which coincides with an algebraic isomorphism
> `[j_*v^i]_* : H^2(C,R^{2d-i}π_*Q) ≃→ H^2(C,R^iπ_*Q)`. If `α_i` is algebraic, then the algebraic
> class `[∆_* cl_X(X_s)] ∘ [j_* v^{i-2}] + j_* v^{i-1} + α_i` induces an algebraic isomorphism
> `H^{2d+2-i}(X,Q) ≃→ H^i(X,Q)`, and conjecture `B_i(X)` holds."

I also verified `B_0(X), B_1(X)` hold unconditionally [R: Tankeev 2003, §6.7, cited at Cor. 10.2].

Now the three things your write-up says about this object:

- **"the identity map on the space of global invariant sections, reinterpreted as a
  correspondence"** — **right**. `α_i` is precisely the identity element of `End(H^0(C,R^i))`,
  normalised so that `α_i ∪ cl(X × X_s)` reproduces the known algebraic isomorphism. My own Künneth
  degree count (mine, done before reading Tankeev) puts the required class in
  `gr^0 H^{2d-i}(X) ⊗ gr^0 H^i(X) = H^0(C,R^{2d-i}) ⊗ H^0(C,R^i)`, which is Tankeev's `H^0 ⊗ H^0`
  after the relative isomorphism `R^{2d-i} ≅ R^i`. Agreed.

- **"which, taking the diagonal of that piece, is the same as asking that each invariant class in
  `H^0(S,R^q)` be algebraic on the total space"** — **FALSE**, and the error is not cosmetic.
  A correspondence can induce the identity on a subspace none of whose elements is algebraic: the
  diagonal induces the identity on all of `H^*(X)`. Concretely, for a *constant* family `X = S × A`
  the required class is `[S × S] × π_q^A`, the `q`-th Künneth projector of `A` spread over `S × S`,
  which is algebraic (Shermenev / Deninger–Murre, [U]) regardless of whether `A` carries
  non-algebraic Hodge classes. Algebraicity of a projector does not imply algebraicity of its image.
  Your own "or at least that the projector onto that space be algebraic" is the correct version, and
  the rest of the document should have been written from that clause, not from the one before it.
  A sharpening that makes the gap unmistakable (mine): B(X) needs `α_i` for **all** `i ≥ 2`,
  including **odd** `i`, where `H^0(C,R^i)` contains no Hodge classes at all, so "each invariant
  class algebraic" has no content there and cannot be what is required. (In Tankeev's proved cases
  the odd invariants vanish, so the point is not visible there; it is visible for a family with a
  constant abelian subscheme.)

- **"and that is the variational Hodge conjecture for this pencil"** — **not established, and false
  as stated for one pencil.** `α_i` is a Hodge class on `X × X̌`, a variety of dimension `2d+2`; by
  Künneth it is a monodromy-invariant Hodge class on `X_s × X̌_t`, i.e. on a product of **two
  different fibres**, of dimension `2d`. [R: Tankeev 2008, Thm 2.1 proof]: *"It follows from the
  Künneth formula and (1.1) that `α_i ∈ H^0(C × C, R^{2i}(π × π̌)_*Q)^{Hg(...)}`. Since the Hodge
  conjecture holds for a generic geometric fibre of the Abelian scheme `π × π̌ : X × X̌ → C × C`, the
  algebraicity of `α_i` follows from Lemma 1.1."* So the sufficient input in print is the **Hodge
  conjecture for abelian `2d`-folds**, not VHC for `X -> C`. Neither implication between "`α_i`
  algebraic" and "VHC for this pencil" is available to me:
  VHC-for-this-pencil ⟹ `α_i` algebraic fails for odd `i` and, for even `i`, needs a fibre where the
  invariants are *already* algebraic (that is Abdulali's base-point step, not VHC);
  `α_i` algebraic ⟹ VHC fails because a projector carries no information about its image.
  What is true, and is Tankeev 2003 Cor. 10.2 and 2008 Thm 2.1, is an equivalence between the two
  **universally quantified over all pencils / all abelian varieties**. That is a materially weaker
  assertion than yours, and it is the only one the sources support.

## 4. The one piece of evidence — it decides against the line

You wrote that this question "probably decides the line". I retrieved the proofs. **Mechanism (ii),
decisively: the base half is never achieved; in every proved case it is voided.**

[R: Tankeev 2003, §11]. Every proved case runs the same two lines: compute `H^0(C,R^iπ_*Q)` from the
algebraic monodromy group, find it is as small as it can be, conclude `α_i` is algebraic for free.
Thm 11.2 (`Lie Hg` simple of type `C_d`), verbatim:

> "Consequently, `H^0(C,R^iπ_*Q) = 0` for `i` odd, `Q·h^{∪i/2}` for `i` even ... We see that
> `H^0(C,R^iπ_*Q) ⊗ H^0(C,R^iπ_*Q)` is trivial or else is generated by the algebraic class
> `h^{∪i/2} ⊗ h^{∪i/2}`. Hence `α_i(X/C) ∈ H^0(C,R^iπ_*Q) ⊗ H^0(C,R^iπ_*Q)` is algebraic, and
> Theorem 11.2 follows from Theorem 10.1."

Identical sentences close Cor. 11.5 and Thm 11.6. So the invariant column is spanned by powers of
the polarization, `α_i` is a multiple of `h^{i/2} ⊗ h^{i/2}`, and the hard arrow is algebraic
because there is nothing in its target but the obvious class. **No known case proves the invariant
projector algebraic for a reason that does not go through classes already known algebraic on
fibres.** Your pessimism is confirmed, by the proofs, not by the absence of proofs.

And the one smooth case that stays open is exactly ours. [R: Tankeev 2003, Thm 11.6]: for
`End(X_η̄) ⊗ Q` imaginary quadratic with `[Lie Hg]^{ss}` simple of type `A_{d-1}`, *"the isomorphism
`Λ^{d+1-i} : H^{2d+2-i}(X,Q) ≃→ H^i(X,Q)` is algebraic for any `i ≠ d`"*, with
`dim[H^d(X_s,Q)]^G = 2` (`d` odd), `3` (`d` even) computed in the proof — the extra invariants are
the Weil classes. B fails to be known in exactly one degree, for exactly one reason.

**Also: "known only in relative dimension ≤ 3" is a mis-summary of the literature, and you should
stop citing it.** Tankeev 2003 §11 proves B(X) for smooth abelian schemes over curves in **any**
relative dimension, under hypotheses on the generic fibre's Hodge group (type `C_d`; or
`End(X_s) = Z` with `d` odd, or `d ∉ Ex(1) = {4,10,16,32,64,108,126,256,...}`, or `d ∈ {4,10}`). The
"≤ 3 / ≤ 4" range belongs to his *later* papers, which handle families **with degenerate fibres**
via Néron models and Künnemann compactifications — and those are themselves **conditional on the
Hodge conjecture** for products of abelian varieties attached to the bad fibres. [R, abstracts,
mathnet.ru im9135 (2022): rel. dim. 4, `End = Z`, semistable, toric rank 1, *"provided that ... the
Hodge conjecture on algebraic cycles holds for the product `A_δ × A_{δ'}`"*; im9581: same shape with
Albanese varieties of special fibres; im2744 (2010): threefolds, covering all pencils of abelian
surfaces]. Mechanism (ii) in the smooth range, outright circularity in the degenerate range.

## 5. Is a weaker statement than B enough for André? — Yes, and this is the one point in your favour

This is the only place where "buys nothing but clarity" overstates the case, and it is worth
keeping. [R: **Abdulali 1994**, Canad. J. Math. 46, full text], from the introduction:

> "Grothendieck's Standard Conjecture A [Gk2, p. 196] states that for a smooth, projective variety
> `X` over `C`, the operator `Λ` of Hodge theory takes algebraic cycles to algebraic cycles.
> Equivalently, the space of algebraic cycles is invariant under the Hodge `*`-operator, or,
> numerical and homological equivalence are the same [L, Theorem 1, pp. 367-368]."

and his Main Theorem 6.1: *"(a) If the invariant cycles conjecture (Conjecture 1.1) is true for all
Kuga fiber varieties of Hodge type, then the Hodge conjecture is true for all abelian varieties."*
His §1 proof outline is a **dimension count only** — `dim AH^{2b}(A_P,C)^Γ = dim AH^{(0,2b)}(A,C)`,
independent of `P`, from which *"every `Γ`-invariant algebraic cycle on a fiber `A_P` is the pullback
by `f_P` of an algebraic cycle in `AH^{(0,*)}(A,C)`"* [R]. Nothing in it constructs `Λ` or `α_i`.

So the input André's route actually needs is **conjecture A (equivalently `hom = num`, `D(X)`) for
the total space**, not `B(X)`: a statement that *no algebraic class in `H^2(C,R^{2b})` escapes
`cl(X_s) ∪ H^0_{alg}(C,R^{2b})`*, which is a dimension equality about spaces of algebraic classes,
not a demand to exhibit a correspondence. That is formally weaker than B. Note that one of the two
inequalities is **free** — `(1.15)` gives `dim H^0_{alg} ≤ dim H^2_{alg}` unconditionally [R] — so
the whole content is one inequality in one direction. Honest caveat: Tankeev's only route to it
still goes through the Hodge conjecture for the generic fibre [R: Tankeev 2008, (1.16) + Lemma 1.1,
and Thm 1.1], so it is not known unconditionally either; and I did not retrieve Milne's
arXiv:2010.08857 to check the attribution of the six-line proof [U]. But *"B is the same problem
relabelled"* should be narrowed to: *the sufficient input is `A(X)` on the invariant column, which
is weaker than `B(X)` and still open; the known equivalence with HC is between the universally
quantified statements, and goes through `B` because that is how Tankeev's converse is proved.*

On your sub-question about arranging the auxiliary `Y`: no, I see no handle. André's pencils have
relative dimension `2·dim A` (Lemme 6.3.1) and the Weil families (6.3.3), so they are exactly in the
range that is open, and for exactly the reason Thm 11.6 isolates. B is stable under products and
holds for abelian varieties [R: Tankeev 2003, §1.2: *"The property `B(X)` ... is stable under
products, smooth hyperplane sections, and specialization. It holds for ... curves, surfaces, and
Abelian varieties"*], so `B(X × Y)` reduces to `B(Y)` for the pencil and the product structure buys
nothing. The real quadratic field and the Bertini section control the *boundary* (codimension ≥ 2,
so the pencil is smooth and proper over a smooth projective curve — which is what makes your clean
Leray analysis legitimate, confirmed at [R: André 1996, Lemme 6.3.1 and footnote, as quoted in
`PLAN_I.md`]), not the relative dimension.

---

## Summary of corrections to `l_leray_byhand.md`

| Place | Status |
|---|---|
| Setting, degeneration, three columns | correct [R] |
| Step 1, `Λ` respects the columns | correct; **patch**: use `h` = fibre-degree-2 component of `cl_X(H)` (algebraic by Lefschetz (1,1)), not an ample `L`, whose `H^1(C,R^1)` component breaks the grading |
| Caveat 1, splitting maybe non-algebraic | **void** — splitting is canonical and algebraic via `Θ_n` eigenspaces [R, Kleiman 1968 Lemma 2A3 via Tankeev 2008 §1.2] |
| Step 2, relative half algebraic | **correct** [R, Tankeev 2003 (6.2), 2008 Thm 2.1 proof]; your justification via "Lieberman's formula is universal" is unverified [U] and unnecessary — the relative Poincaré bundle on `X ×_C X̌` does it directly, for all three columns |
| Caveat 2 | **void** |
| Step 3, crux = inverting `∪ f^*(pt)` on the invariant column | **correct**, independently re-derived and numerically checked; = Tankeev 2003 Thm 10.1 [R] |
| "same as asking each invariant class be algebraic" | **WRONG**; a projector can be algebraic without its image being. Fails outright for odd `i` |
| "that is the variational Hodge conjecture for this pencil" | **not established**; `α_i` is a Hodge class on `X × X̌`, i.e. a flat invariant class on `X_s × X̌_t`, dimension `2d`. Sufficient input in print is HC for abelian `2d`-folds, not VHC for `X -> C` |
| Conclusion, "same problem relabelled" | **true but as a universally quantified statement, and already in print** [R, Tankeev 2008 Thm 2.1]; false as stated for a single pencil; and overstated, since `A(X)` (weaker than `B(X)`) suffices for André [R, Abdulali 1994] |
| "known in relative dimension ≤ 3" | **wrong as a summary** — known in all relative dimensions when the invariant column is spanned by `h^{i/2}`; the `≤ 3/4` results are the degenerate-fibre papers and are conditional on HC for products |
| Revised odds 4% | **lower, ~1%** — §4 settles the deciding question against the line |

## Provenance

**[R] retrieved and read in full text this session** (from
`<scratchpad>/L/`, files retrieved in the prior session and re-read by me end to end for the
statements quoted; I did not take any of them on the previous report's word):
S. G. Tankeev, *On the standard conjecture for complex Abelian schemes over smooth projective
curves*, Izv. Math. 67:3 (2003) 597–635 — abstract, §1.2, (6.2), (7.3)–(7.4), Lemma 8.1, §10
(Theorem 10.1 with proof, Corollary 10.2), §11 (11.2–11.8) — `L/t439_fullteng.txt`;
S. G. Tankeev, *On algebraic cycles on complex Abelian schemes over smooth projective curves*,
Izv. Math. 72:4 (2008) 817–844 — abstract, §1.2 (1.2)–(1.3), Lemma 1.1, (1.12)–(1.19), §2
(Theorem 2.1 with proof, Corollary 2.1) — `L/t753_fullteng.txt`;
S. Abdulali, *Algebraic cycles in families of abelian varieties*, Canad. J. Math. 46 (1994)
1121–1134 — introduction, Conjecture 1.1, §1 proof outline, Conjecture 5.3, Theorem 5.5, Main
Theorem 6.1 — `L/ab94.txt`;
mathnet.ru abstracts im2744, im9135, im9581 — `L/im*.html`.

**Mine**: the block table in §3a and the Künneth-degree computation placing the required class in
`gr^0 ⊗ gr^0`, both done before reading Tankeev; the symmetric-line-bundle patch in §1; the
constant-family counterexample and the odd-`i` argument in §3b; the numerical verification
`scratchpad/Lchk/bookkeep.py` (exact rational arithmetic, `d = 3`, `SL_3(Z)` monodromy on `W ⊕ W^*`;
invariant dimensions `1,0,1,2,1,0,1`, `dim inv = dim coinv` for all `q`, relative HL bijective on
invariants, block `A` surjective with kernel the invariant primitives, both invertibility identities
— all pass).

**[U] not retrieved, not reconstructed**: Lieberman, Amer. J. Math. 90 (1968), Theorems 1 and 3;
Kleiman, Dix exposés 1968 (Lemma 2A3, Lemma 2A12, Prop. 1.3.5, Thm 2.9 — used only through
Tankeev's citations of them); Deligne, Publ. IHÉS 35 (1968); Künnemann, Invent. Math. 113 (1993);
Deninger–Murre; Milne arXiv:2010.08857; Shermenev. Statements attributed to these are flagged in
place and none of them carries a load-bearing step of this verdict.
