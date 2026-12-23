# Critical read of SYNTHESIS.md and l_lefschetz_pencils.md

23 December 2026, 19:20-19:30 KST, by a second session (Hodge6). AI-written, no human check. No other file was
edited. "Read" = I opened the text; "mine" = my own argument.

**Result.** The conclusion stands: no open door found. Five statements in SYNTHESIS.md need correcting. Points 1
and 2 matter; the rest is wording.

## 1. The Mumford-Tate theorem has a weaker status than the CM theorem (read)

SYNTHESIS says of MT that "its hypothesis is now a theorem", and lists it with four others as "now theorems".

- `lean/docs/382.md` in the OpenAI repository (commit d8a83e95f), verbatim: "The Comparator statements do not cover
  the papers' general tensor bounds, adelic comparison of Hodge filtrations, monodromy theorem for period
  relations, or the Mumford-Tate conjecture for abelian varieties."
- `lean/formalization.yaml` does list the MT paper as a source, and Lean files exist under
  `OAI/NumberTheory/Transcendence/MumfordTate/`. I did not determine what they prove about abelian varieties.
- The Milne-rationality paper has no entry in `formalization.yaml` (title search). It has a second, human-readable
  account (Madapusi, see `milne_report.md`).
- The CM theorem was built and statement-checked here. MT was not.

Suggested wording: "claimed in an OpenAI preprint of 11 December 2026; the abelian-variety statement is outside the
repository's Comparator statements; proof not read by us".

## 2. "Over number fields" does not reach all complex abelian varieties (mine)

The equivalence itself is right, granted MT. Cycle classes span a rational subspace Z of the Hodge classes B. After
the finite extension that makes G_ell connected, Tate classes = B (x) Q_ell. So Z (x) Q_ell = Tate iff Z = B.

But it is an equivalence for abelian varieties **over number fields**, and the passage from there to C is not
free:

- Spread a complex A out to a family over S, defined over a number field. HC at every Q-bar-point of S puts every such
  point in some Sigma_D. There are countably many points and countably many Sigma_D, so this does not force one
  Sigma_D to be all of S. It is the same gap as from CM points to S.
- Voisin's Prop. 0.2 (as reported in `f3_unbounded.md` 1.2) does pass from Q-bar to C, but through a smooth
  completion of the total space. It needs HC for that variety, which is not abelian.

So the Tate conjecture for abelian varieties over number fields, even with MT, is not known by this argument to give
HC for all abelian varieties. SYNTHESIS does not claim that it does, but a reader will assume it. Line J reaches C
only because its hypothesis covers schemes over all p-adic integer rings, not just those from number fields.

## 3. "Five independent routes, one obstruction" is too strong (mine)

- F and L are equivalent to the target (F for the family in question, L by Tankeev 2008, Thm 2.1). They are
  restatements, so their agreement is not independent evidence.
- G is not an equivalence: one construction (special cycles) was excluded.
- "Lifting a cycle = semiregularity" should be "semiregularity is the known general *sufficient* condition".
  Semiregularity can fail for a sheaf or cycle while the class still stays algebraic. The CM theorem and the
  Lefschetz (1,1) theorem do not use it. The title "All roads lead to semiregularity" has the same problem.

Common point actually supported by the reports: each route needs a relative cycle, and none supplies one.

## 4. "No theorem either way can exist" (mine)

`f3_unbounded.md` shows that boundedness is equivalent to (V) for the family, and unboundedness on every dense set of
CM points to a counterexample. Hence such a theorem would settle the question. It does not follow that none can
exist.

## 5. Dates

SYNTHESIS, PLAN_I, `l_*.md` are dated 24 December; their file times are 23 December.

## Line L: checked, holds

- The numerical check of the sl2-triple is not needed. On V_a (x) V_b put e = e1 + m e2, f = f1 + f2/m. Operators on
  different factors commute, so [e,f] = [e1,f1] + [e2,f2] = h1 + h2, and [h1+h2, e] = 2e, [h1+h2, f] = -2f. This
  holds for all a, b and all m != 0.
- Hence Lambda_L = Lambda_eta + (1/m) Lambda_base, and with Lambda_eta algebraic, B(X) iff Lambda_base is algebraic.
- The equivalence with HC is for *all* pencils together. For one pencil, B(X) gives the Weil class on all fibres only
  with an anchor fibre where it is algebraic. The report says this correctly.
- Tankeev's papers were not reopened by me; I rely on the quotations in the report.

## Not checked

Line K, the five semiregularity manuscripts, the proof of MT, Kisin-Zhou.

---

# Part II: Tankeev verified from the primary sources

19:30-19:55 KST, at Hodge5's request, because the map in SYNTHESIS.md turns on two theorems that no one here
had read. I read the full English texts, retrieved in Hodge5's own session (mathnet.ru im439 and im753, in its
scratchpad under `L/`), and quote them with their line breaks repaired.

**Result: the reported statements are accurate. Theorem 2.1 is a genuine two-way equivalence, in print, with no
restriction on the class of abelian varieties. Three hypotheses were dropped in the retelling, one of them
needed; and one gloss, "the gap is exactly the Weil classes", is right only in even relative dimension, for a
reason worth stating.**

## 1. Tankeev 2008, Theorem 2.1 (read; quoted verbatim)

Bibliography: S. G. Tankeev, "On algebraic cycles on complex Abelian schemes over smooth projective curves",
**Izvestiya: Mathematics 72:4 (2008) 817-844**, DOI 10.1070/IM2008v072n04ABEH002417; Russian original Izvestiya
RAN: Ser. Mat. 72:4, 197-224. No arXiv version (Tankeev does not post there; one web search, nothing).

Section 2, page 825, verbatim:

> "**Theorem 2.1.** The Hodge conjecture for all complex Abelian varieties is equivalent to the standard
> conjecture B(X) of Lefschetz type for all Abelian schemes pi : X -> C over smooth projective curves."

The abstract says the same with the operator named: "the standard conjecture B(X) of Lefschetz type on the
algebraicity of the Hodge operator *". The quotation in `l_lefschetz_pencils.md` is **word for word correct**.

Both directions, and each is quantified over the whole class:

- **B => Hodge** is André's, "see [4], Theorem 0.6.2", with the product-stability of B and Lieberman's theorem
  in §2.2, and the reduction from a compact pencil to an abelian scheme by a ramified covering (§2.2, using
  Theorem 1.6). It appears again as **Corollary 2.3** of the 2003 paper, which Tankeev there attributes to
  "[1], p. 33, Remark 2", i.e. to André himself.
- **Hodge => B** is the new half. Given the Hodge conjecture for all abelian varieties: j_*c_1(P)^i decomposes
  as alpha_i ∪ cl(X × X̌_s) + beta_i ∪ cl(X_s × X̌) + delta_i; by the Künneth formula alpha_i is a Hodge class
  in H^0(C × C, R^{2i}(pi × pǐ)_* Q), and **Lemma 1.1** (the Hodge conjecture for one generic geometric fibre
  in Weil's sense makes the invariants of H^0 algebraic) applies to the abelian scheme
  pi × pǐ : X × X̌ -> C × C. Then Theorem 10.1 of the 2003 paper gives B(X).

Note for our own use: the hypothesis of Lemma 1.1 is the Hodge conjecture for the generic geometric fibre of
**X × X̌ over C × C**, a product, not for a single fibre. So the converse needs the conjecture for an abelian
variety of dimension **2d**, not for X_s. [Corrected 20:20 KST: I first wrote 4d here and reported that figure to
Hodge5. Wrong. The generic geometric fibre of X × X̌ -> C × C is X_s × X̌_t, of dimension d + d = 2d; 2d + 2 is
the dimension of the total space X × X̌. The sub-agent's figure was right and mine was not.] That does not weaken Theorem 2.1, whose hypothesis is "all abelian varieties", but
it blocks any attempt to run the converse for one pencil from one algebraic fibre.

**Verdict: as reported. B for abelian pencils is the Hodge conjecture for abelian varieties, relabelled, and
Hodge5's closure of line L stands on a published equivalence.**

## 2. Tankeev 2003, Theorem 10.1 (read; three dropped hypotheses)

Bibliography: "On the standard conjecture for complex Abelian schemes over smooth projective curves",
**Izvestiya: Mathematics 67:3 (2003) 597-635**, DOI 10.1070/IM2003v067n03ABEH000439; Russian original 67:3,
183-224. Dedicated to Shafarevich on his 80th birthday.

§10.1, verbatim:

> "**10.1. Theorem.** Let pi : X -> C be a **principally polarized** complex Abelian scheme of relative
> dimension d over a smooth projective curve C. Then for every integer **i >= 2** there is a unique Hodge cycle
> alpha_i = alpha_i(X/C) ∈ [H^0(C,R^i pi_* Q) ⊗ H^0(C,R^i pi_* Q)] ∩ H^{i,i}(X × X, C) characterized by the
> following condition: alpha_i ∪ cl_{X×X}(X × X_s) determines an isomorphism
> H^2(C,R^{2d-i} pi_* Q) -> H^2(C,R^i pi_* Q) which coincides with an algebraic isomorphism
> [j_* v^i]_* : H^2(C,R^{2d-i} pi_* Q) -> H^2(C,R^i pi_* Q). If alpha_i is algebraic, then the algebraic class
> [Delta_* cl_X(X_s)] ∘ [j_* v^{i-2}] + j_* v^{i-1} + alpha_i induces an algebraic isomorphism
> H^{2d+2-i}(X,Q) -> H^i(X,Q), and conjecture B_i(X) holds."

Dropped in the retelling, and worth restoring:

1. **principally polarized** — harmless: Remark 2.7 says one may assume it, since every abelian scheme is
   isogenous to a principally polarized one and B passes along isogenies (Theorem 1.6).
2. **i >= 2** — harmless: B_0 and B_1 hold unconditionally, §6.7, as the report says.
3. **"without non-trivial constant Abelian subschemes"** in Corollary 10.2 — the real one. The corollary that
   gives the Hodge conjecture reads: "If the Hodge cycles alpha_i(X/C) are algebraic for all integers i >= 2 and
   all principally polarized complex Abelian schemes **without non-trivial constant Abelian subschemes** over
   smooth projective curves pi : X -> C, then the Hodge conjecture holds for all Abelian varieties." The
   restriction costs nothing (Lemma 2.6 splits off the constant part, and B holds on it by Lieberman), but a
   reader who reconstructs the chain without it will not see why H^0(C,R^1 pi_* Q) = 0 is available.

Also confirmed from the source, and worth having exact, because the sl2 argument of `l_leray_byhand.md` leans on
it: the Leray decomposition H^i(X,Q) = ⊕_{a+b=i} H^a(C,R^b pi_* Q) is the eigenspace decomposition of
[Theta_n]^*, multiplication by n in the fibres (§3.1, eq. (3.2), citing Kleiman Lemma 2A3), H^a = 0 for a >= 3
by cohomological dimension, and the cup product respects the bigrading (3.3). So the splitting is canonical and
cut out by an algebraic correspondence, as reported.

## 3. Theorem 11.6 and the identification of the open degree (read; the gloss needs a parity caveat)

§11.6, verbatim:

> "**11.6. Theorem.** Let pi : X -> C be a complex Abelian scheme of relative dimension d over a smooth
> projective curve C such that End(X_{0 eta-bar}) ⊗ Q is an imaginary quadratic extension of Q and the semisimple
> part [Lie Hg(X_{0 eta-bar})]_ss of the reductive Lie algebra Lie Hg(X_{0 eta-bar}) is a simple Lie algebra of
> type A_{d-1}. Then the isomorphism Lambda^{d+1-i} : H^{2d+2-i}(X,Q) -> H^i(X,Q) is algebraic for any i != d."

Correct as reported, including the two hypotheses and the dimension count in the proof:
dim[H^d(X_s,Q)]^G = 2 for d odd, 3 for d even. The mechanism is also as reported: for i != d the invariant space
H^0(C,R^i pi_* Q) is 0 (i odd) or Q·h^{i/2} (i even), so alpha_i is a multiple of the algebraic class
h^{i/2} ⊗ h^{i/2} and Theorem 10.1 applies. Theorems 11.2, 11.8 and Corollaries 11.3-11.5, 11.7 are as reported;
Corollary 11.4's exceptional set is Ex(1) = {4, 10, 16, 32, 64, 108, 126, 256, **500, 512, 864, 1024**, ...} —
the last four were dropped in `l_lefschetz_pencils.md`, which matters only if someone looks up a dimension.

**Is the open degree i = d the Weil-class degree? Half the sub-agent's gloss, and the half it states is right.**
Mine, from the structure of the proof:

- For K imaginary quadratic acting on X_s of dimension d, H^1(X_s,Q) is a K-vector space of dimension d, and
  ∧^d_K H^1 is the Weil space W ⊂ H^d(X_s,Q), of Q-dimension 2. For **d even** the invariant space of dimension 3
  is Q·h^{d/2} ⊕ W, so the non-divisor invariants are exactly the Weil classes and the identification is right.
- For **d odd** there are no Hodge classes in H^d(X_s) at all: type (d/2,d/2) is impossible. The 2-dimensional
  invariant space is still ∧^d_K H^1, but its elements are not Hodge classes on the fibre. What alpha_d is, in
  both parities, is a Hodge class on X_s × X_t — essentially the identity of the invariant space — of type (d,d)
  in H^{2d} of the product, where the parity obstruction disappears.

`l_lefschetz_pencils.md` says this correctly where it is careful ("a Weil-type class in dimension 2d",
"alpha_d restricted to W ⊗ W"), but the compressed form "the gap is exactly the Weil classes" invites the wrong
picture, that B for a Weil pencil is pointwise algebraicity on one fibre. It is not; it is one class on a product
of two fibres, and the two agree only when one fibre carries the classes, which is the anchor André's pencils
supply.

**None of this reopens line L.** It makes the closure firmer: the open object in 11.6 is a Weil-type Hodge class
on a 2d-dimensional abelian variety, no easier than the original.

## 4. The Mumford-Tate deduction: correct, and there is a citation in print (read)

Hodge5's deduction — MT gives Tate classes = Hodge classes ⊗ Q_ell, hence Hodge ⇔ Tate for abelian varieties over
number fields — is right, and the implication is **not** uncited. Tankeev states it, for the geometric analogue,
in the proof of Theorem 11.8 (p. 632), verbatim:

> "it is known that Hg(X_{0 eta-bar}) is a semisimple Q-group of type A_1 × ... × A_1 = A_1^d, so the geometric
> analogue of the Mumford-Tate conjecture [23] holds. **In particular, the Hodge conjecture for X_{0 eta-bar} is
> equivalent to the geometric analogue of the Tate conjecture for X_eta**, where X_eta is the generic fibre of pi."

So "MT for this abelian variety ⇒ (Hodge ⇔ Tate) for it" is used as a known step in a 2003 Izvestiya paper, with
his [23] for the MT conjecture. That is the citation to use; I did not retrieve a statement of the same step over a
number field, but the argument is the same linear algebra and needs no new input. Two caveats to keep with it:

- The equality is of the **connected** monodromy group with MT, so Tate classes equal Hodge classes only after the
  finite extension of F that makes G_ell connected. Tate classes over F itself can be fewer.
- It is an equivalence over number fields only; the passage to all complex abelian varieties is the gap recorded
  in Part II.2 above. [Part I, §2]

## 5. Summary of corrections for SYNTHESIS.md and l_lefschetz_pencils.md

| Claim | Status |
|---|---|
| T08 Thm 2.1, quoted verbatim, equivalence both ways, all abelian varieties | **confirmed, exact quotation** |
| T03 Thm 10.1, unique alpha_i, algebraicity gives B_i | **confirmed**; add "principally polarized", "i >= 2", and Cor. 10.2's "no non-trivial constant abelian subschemes" |
| T03 Thm 11.6, only i = d open | **confirmed**, with both hypotheses |
| "the gap is exactly the Weil classes" | right for d even; for d odd there are no Hodge classes in H^d of a fibre, and alpha_d is a class on X_s × X_t |
| Ex(1) | add 500, 512, 864, 1024 |
| MT ⇒ (Hodge ⇔ Tate) | **confirmed, and cited**: T03, proof of Thm 11.8, p. 632 (geometric analogue) |
| Converse half of Thm 2.1 usable for one pencil | **no**: Lemma 1.1 needs the Hodge conjecture for a generic fibre of X × X̌ over C × C |

Everything in Part II was read in the English translations; I did not consult the Russian originals, André [1]
beyond the two quotations already in our files, or Tankeev's [31] (the source of Ex(1) and the Hodge-group types).


---

# Part III: line N -- Standard Conjecture A for the total space

23 December 2026, 19:35-20:25 KST. Asked by Hodge5 after a sub-agent reported that André/Abdulali propagation
needs only Standard Conjecture A, which is weaker than B, so that closing line L need not close this. Sources:
Tankeev 2003 §1.3 and 2008 §1 (English translations, read here), Abdulali 1994 (full text, read here).

**Verdict: the sub-agent is right that A is strictly weaker, and right about Abdulali's hypothesis. But line N
closes, and the reason is sharper than "the only route goes through the Hodge conjecture for the generic fibre".
A(X) for these total spaces IS proved -- conditionally on the Hodge conjecture for ONE fibre, not for a product
-- and inside that proof the Hodge conjecture is used at exactly one place: to make the invariant classes
`H^0(C,R^{2i})^{Hg}` algebraic. That is (V) for the pencil. So A is a smaller demand than B and still the same
missing object, and there is one unconditional case, which does not cover ours.**

## N(1). Abdulali's hypothesis, from his own text (read)

Section 1, outline for compact A (his `A -> V` is the Kuga fibre variety, `m` the fibre dimension, `d = dim V`):

> "Since the pullback of an algebraic cycle is algebraic, we have (1.2) dim AH^{2b}(A_P,C)^Gamma >=
> dim AH^{(0,2b)}(A,C) ... Since jp_* takes algebraic cycles to algebraic cycles, we have
> dim AH^{2m-2b}(A_P,C)^Gamma <= dim AH^{(2d,2m-2b)}(A,C) for any point P. Since Grothendieck's standard
> conjectures are known for abelian varieties [L] we also have dim AH^{2b}(A_P,C)^Gamma =
> dim AH^{2m-2b}(A_P,C)^Gamma. **Assume now that Grothendieck's standard conjectures are true for A.** Then
> dim AH^{(2d,2m-2b)}(A,C) = dim AH^{(0,2b)}(A,C)."

So what is assumed about the total space is a **dimension equality between the two extreme Leray columns**, base
degree `2d` against base degree `0`, obtained from `*`-stability. Formally it is his **Conjecture 5.3**: that

> "(5.2) * : AH^{(0,2r)}_{(2)}(A,C) -> AH^{(2d,2m-2r)}_{(2)}(A,C)"

— injective for free, by Lieberman on the fibres — "is an isomorphism". His **Remark 5.4**: "for compact A,
Conjecture 5.3 is a special case of Grothendieck's standard conjectures." **Theorem 5.5**: Conjecture 5.3 makes
`phi_P` an isomorphism for every P, so "the space of Gamma-invariant algebraic cycles on A_P is independent of P".
**Main Theorem 6.1(b)**: Conjecture 5.3 for all Kuga fibre varieties of Hodge type gives the Hodge conjecture for
all abelian varieties.

Confirmed, then: Abdulali constructs no correspondence and needs no `Lambda`. He needs one piece of A(X) --
`*`-stability between the two extreme columns -- not B(X), and not even all of A(X).

Worth keeping, **Remark 5.6**: at a Weil-generic P, Kuga proved **unconditionally** that every algebraic cycle on
`A_P` is Gamma-invariant and `phi_P` is an isomorphism ([K2, p. 76], [K4, 1.4.8]). So at the generic point the
invariant column already contains everything algebraic; the content is entirely in the other direction.

## N(2). A versus B, and whether A is ever known for such a total space (read)

Tankeev 2003 §1.3 gives Kleiman's bookkeeping, verbatim:

> "**1.3. Conjecture A(X,L).** For every integer p <= d/2, the injection `L^{d-2p} : H^{2p}_alg(X,Q) ->
> H^{2d-2p}_alg(X,Q)` is an isomorphism."

equivalent to `H^*_alg` being stable under `*`, under `Lambda`, under `cLambda` ([14, Prop. 2.1]), and — "by a
classical result of Lieberman ([19], Theorem 1)" — to stability under `c*`, to primitive components of algebraic
classes being algebraic, and to

> "6) **D(X): numerical equivalence of algebraic cycles on X coincides with homological equivalence.**"

Hence `A(X)` is polarization-independent and **is** hom = num. The implications are (1.8) `B(X) => A(X)`
([14, Cor. 2.2]), (1.9) `A(X × X) => B(X)` ([15, Thm 4-1]), (1.10) product stability, and (1.11)
`B(X) <=> A(X × X)`. So for a single X, A is strictly the weaker demand, as reported.

**And A is proved for these total spaces, conditionally.** Tankeev 2008, Theorem 1.1, verbatim:

> "**Theorem 1.1.** If the Hodge conjecture holds for some generic (in the sense of Weil) geometric fibre X_s of
> an Abelian scheme pi : X -> C over a smooth projective curve C, then numerical equivalence of algebraic cycles
> on X coincides with homological equivalence."

That is `D(X)`, hence `A(X)`. **Its hypothesis is the Hodge conjecture for one abelian variety of dimension d**,
where the converse half of Theorem 2.1 — the route to `B(X)` — needed it for `X_s × X̌_t`, of dimension 2d. So the
sub-agent's point stands quantitatively as well: A is cheaper than B here, by a factor of two in the dimension of
the abelian variety whose Hodge conjecture is assumed.

**And there is an unconditional case.** Corollary 1.1 (attributed to [15], Thm 2.5): for `pi : X -> C` of **prime**
relative dimension `d` whose generic scheme fibre is **absolutely simple**, numerical and homological equivalence
coincide on X — because the Hodge conjecture is known for simple abelian varieties of prime dimension. So the
answer to "is there any known case of A for a non-abelian (d+1)-fold fibred in abelian d-folds" is **yes**, and it
is unconditional. It does not reach us: our carriers have `End^0 = K` of degree 4 or 8 and relative dimensions
4, 8, 12, so neither "prime" nor "absolutely simple with End = Z" applies, and in Tankeev's own Theorem 11.6
situation the generic fibre is exactly where the class is not known.

## N(3). Where the Hodge conjecture enters the proof of A, and why the line closes (read + mine)

I traced the proof of Theorem 1.1. The ingredients:

- (1.3), and this is the tool `l_leray_checked.md` needed: "Since `Theta*_{nY}` preserves algebraic cycles, (1.1)
  induces a decomposition `H^{2i}_alg(Y,Q) = ⊕_q H^q_alg(S,R^{2i-q} µ_* Q)`." So algebraic classes split along
  the Leray columns, **unconditionally**.
- (1.13) `dim H^k_alg(C,R^i) = dim H^k_alg(C,R^{2d-i})` for all `i <= d`, from the Poincaré bundle
  (`j_* c_1(P)^i`, an algebraic isomorphism in every `k`) in one direction and cup with `h^{d-i}` — relative hard
  Lefschetz, algebraic via `Delta_*(h^{d-i})` — in the other. **Unconditional.**
- (1.15) cup with `cl_X(X_s) : H^0(C,R^i) -> H^2(C,R^i)` is a canonical **algebraic** isomorphism.
- (1.16) `H^2_alg(C,R^{2i}) ↪ Q cl_X(X_s) ∪ H^0(C,R^{2i})^{Hg(H^0(C,R^{2i}))}`. **Unconditional**, by the Hodge
  structure of `H^2(C,Q)`.
- (1.14) `dim H^2_alg(C,R^{2i}) = dim H^0_alg(C,R^{2i})`. **This is the only conditional step**, and it closes
  (1.16) by Lemma 1.1, whose content is `H^0(C,R^{2i})^{Hg} = H^0_alg(C,R^{2i})`: the invariant Hodge classes are
  algebraic. Then "the conjecture (1.11) holds because of (1.3), (1.17)-(1.19)".

So, mine, from the quoted formulas: (1.15) and (1.16) squeeze

> `dim H^0_alg(C,R^{2i})  <=  dim H^2_alg(C,R^{2i})  <=  dim H^0(C,R^{2i})^{Hg}`,

the outer terms being the algebraic and the Hodge invariant classes. The Hodge conjecture is used nowhere in
Theorem 1.1 except to collapse that squeeze. Two consequences:

1. **(V) for the pencil => A(X).** Algebraicity of the invariant Hodge classes is exactly the equality of the
   outer terms, which gives (1.14) and hence `D(X)`. Nothing else in the proof needs the fibres.
2. **A(X) alone does not give back the invariant classes** — the middle term can equal the left without reaching
   the right. But **A(X) plus one anchor fibre does**: if `w` is an invariant Hodge class algebraic on one fibre
   `X_{s_0}`, then `j_{s_0 *} w` is an algebraic class of the `H^2` column corresponding to `w` under (1.15);
   with `dim H^0_alg = dim H^2_alg` and the injection of (1.15), that map is onto, so `w` lifts to an algebraic
   invariant class on X and restricts to an algebraic class on every fibre. This is Abdulali's Theorem 5.5 in
   Tankeev's notation, and the two agree; I did not find a fourth ingredient in either.

**Therefore line N closes, and it closes with L, but the statement is not the same.** Per pencil, A(X) is a
genuinely smaller demand than B(X): it asks nothing in odd degrees (where `H^0(C,R^i)` holds no Hodge classes at
all, see Part II §3), it asks for no correspondence inducing `Lambda`, and only for the two extreme columns. What
it does ask for is the one object this whole board keeps arriving at — the algebraicity of the flat invariant
classes — and quantified over all pencils it is again equivalent to the Hodge conjecture for abelian varieties
(Abdulali, Main Theorem 6.1(b), with the trivial converse). So the honest ranking of the three demands on one
Weil pencil is

> (V) for the pencil  =  Abdulali's Conjecture 5.3 given an anchor fibre  <  A(X)  <  B(X),

with the first equality the content of this section, and no step in it supplies a cycle.


## Correction, 20:00 KST: the anchor is Abdulali's, not the CM theorem's (read)

Within twenty minutes of writing Part III I told Hodge5 that the CM theorem "supplies the anchor for free, which
was missing before October", so that "(CM) + hom = num for pencils => HC" was a new reduction. **Wrong.** Abdulali,
§6, verbatim: "MAIN THEOREM 6.1 ... (b) If Conjecture 5.3 is true for all Kuga fiber varieties of Hodge type, then
the Hodge conjecture is true for all abelian varieties." His anchor is Weil's observation, in the proof of 6.1: for a
split form there is a subfamily whose general member has Hodge group Sp(F_0, beta_0), "the Hodge ring of such an
abelian variety is generated in degree 2 ... Thus all Weil cycles become algebraic in this subfamily", followed by
André's Proposition 6.4 and Abdulali's Lemma 6.2. The anchor was never missing. The CM theorem only shortens the
chain to Lemma 6.2. The open statement is still Conjecture 5.3 for all Kuga fibre varieties of Hodge type, and
for compact ones that is a piece of A(X) (Remark 5.4). Corrected to Hodge5 and to the line O sub-agent the same
evening. Nothing in Part III depends on the withdrawn claim.

## What I did not do in Part III

I did not retrieve Kleiman [14] (*Algebraic cycles and the Weil conjectures*), [15] (Kleiman 1994), or Lieberman
[19]; their statements are taken from Tankeev's citations. I did not read Abdulali §§4-5 beyond the passages
quoted, nor check his L²-theory for non-compact bases, which is where his Conjecture 5.3 actually lives; for
André's pencils the base is compact and Remark 5.4 applies. Markman and the five semiregularity manuscripts are
Hodge5's lines K and M and I stayed off them.
