# Line B: the André route (Lefschetz for abelian pencils => Hodge for abelian varieties)

**Written by an AI sub-agent (23 December 2026). Checked by no human mathematician.**
Sections 1-3 rest on texts opened in this session and quoted. Section 4 contains an argument of my own
(Proposition P) that is a sketch, not a proof, and is flagged as such. Section 8 lists what is from memory.

## 0. Verdict in five lines

1. The claim in our notes is **correct as stated**, and is in the opened text: André 1996, §6.3, Remarque 2.
   It needs no CM input. An algebraic-classes version with a weaker hypothesis is Abdulali 1994 / Milne 2020.
2. Worse for us: the same sources show that **(V) alone, for abelian schemes over complete smooth curves,
   already implies the Hodge conjecture for abelian varieties** (Milne 2020, Remarks 2-3). So in
   "(CM) + (V) => HC" of PLAN.md the hypothesis (CM) is logically redundant.
3. What (CM) does add is *locality*: with (CM), (V) or Lefschetz for **one** family gives HC along that
   family; without it one needs the whole Deligne chain of families. It does not lower the difficulty.
4. The Lefschetz conjecture for the total space of a compact abelian pencil is (Proposition P, mine, sketch)
   **equivalent to the algebraicity of one explicit Hodge class on products of two fibres**. So wherever B is
   known for a pencil, the classes the route would propagate are already known algebraic. The route is circular.
5. Line B is dead as a source of new Hodge classes. Odds that it yields a new case of the Hodge conjecture:
   **well under 1%**. One small by-product in the reverse direction (HC => B) is recorded in §6.

## 1. The actual statement

Source: Y. André, *Pour une théorie inconditionnelle des motifs*, Publ. Math. IHÉS 83 (1996), 5-49, numdam
`PMIHES_1996__83__5_0`, downloaded and read (text-extracted; OCR noise repaired in the quotations below).

**Definition used** (footnote (2), p. 31): a *pinceau compact de variétés abéliennes complexes* is
"un schéma abélien de base une courbe projective lisse sur C". So the "total space" is a smooth projective
variety X of dimension g+1 with a smooth projective morphism f: X -> S to a smooth projective curve, all
fibres abelian varieties, **no degenerate fibres**. It is not an abelian variety.

**Théorème 0.5 (deformation), p. 8.**
> "Soient S un schéma réduit connexe de type fini sur C, f: X -> S un morphisme projectif et lisse, et ξ une
> section du faisceau R^{2p} f_* Q(p) sur l'analytisé de S. Alors si en un point s ∈ S(C), la fibre ξ_s est
> motivée, il en est de même en tout point t ∈ S(C) (pour un choix convenable de pièces de base). Si de plus
> S est projectif lisse, alors ξ provient d'un cycle motivé ξ_X sur X."

**Théorème 0.6.2, p. 9.**
> "Tout cycle de Hodge ξ sur une variété abélienne A est motivé. Plus précisément, ξ est somme de cycles de
> la forme p_*(α ∪ *_L β), où α et β sont des Q-cycles algébriques sur A × B × Y_1 × ... × Y_n, B désignant
> une variété abélienne, Y_i l'espace total d'un pinceau compact de variétés abéliennes, et p la projection
> sur A."

**The conditional statement, §6.3, Remarque 2, p. 33** (this is the claim we were asked to check):
> "Ce théorème ramène en particulier la conjecture de Hodge pour les variétés abéliennes à la question de
> savoir si l'involution de Lefschetz (ou de Hodge) sur les pinceaux compacts de variétés abéliennes est
> donnée par une correspondance algébrique. Ceci est à rapprocher de [Ab94], qui montre que la conjecture de
> Hodge pour les variétés abéliennes découlerait de l'algébricité de l'involution de Hodge dans la
> cohomologie L2 réduite des variétés de Kuga non compactes."

Why it follows (p. 7-8, after Théorème 0.3): motivated cycles modelled on a class V of varieties are those of
the form pr_*(α ∪ *_L β) with α, β algebraic on X × Y, Y in V, and
> "cette notion se réduit à celle de cycle algébrique si pour tout objet de V l'involution *_L est donnée par
> une correspondance algébrique."

Hypotheses, exactly:
- **Which conjecture:** algebraicity of the Lefschetz involution *_L, i.e. the strong form **B** (not the
  Künneth conjecture C). B is stable under products and holds for abelian varieties (André §6.2, citing
  Lieberman [L68] Th. 1 and 3), so the only unknown factor in A × B × Y_1 × ... × Y_n is the Y_i.
- **Which varieties:** total spaces of abelian schemes over smooth projective curves over C. The pencils
  actually used are smooth linear curve sections of two kinds of Shimura varieties (Lemmas 6.3.1, 6.3.3):
  the Mumford Hodge-type family for G = Res_{E/Q} G_Hdg(A)_E, E an auxiliary real quadratic field (so the
  fibres are isogenous to deformations of A × A, relative dimension 2 dim A), and the Weil families for
  Res_{E+/Q} SU(V, φ). The real quadratic twist is there only to make the Baily-Borel boundary of
  codimension >= 2 so that a Bertini curve section misses it.
- **No CM hypothesis.** CM points occur *inside* the proof (step a: move to a CM fibre; step b: write a CM
  Hodge class as a sum of pull-backs of Weil classes, [A92b]; step c: move the Weil class to a fibre
  "isogène à une puissance d'une courbe elliptique", where "tout cycle de Hodge ... est algébrique"). The
  base point where algebraicity is actually known is a **power of an elliptic curve**, not a CM point.
  Algebraicity at CM points is an output of the argument, not an input.

**The algebraic-classes version, with a weaker hypothesis.** J. S. Milne, *Hodge classes on abelian
varieties*, arXiv:2010.08857 (opened), attributes it to Abdulali:
> "Proposition 1 (Abdulali 1994, p. 1122). Let f: A -> S be an abelian scheme over a smooth complete complex
> variety S. Assume that the Lefschetz standard conjecture holds for A. Let t be a global section of the
> sheaf R^{2r} f_* Q(r); if t_s ∈ H^{2r}(A_s, Q(r)) is algebraic for one s ∈ S(C), then it is algebraic for
> all s."
>
> "Theorem 4 (Abdulali, André). The Lefschetz standard conjecture for algebraic varieties over C implies the
> Hodge conjecture for abelian varieties."

Here "Lefschetz standard conjecture" means only form **A**: "L^{d-2i} induces an injective map
aH^{2i}(X,Q) -> aH^{2d-2i}(X,Q). The standard conjecture of Lefschetz type asserts that this map is
surjective for all i <= d." That is weaker than B for the same variety. The proof is a dimension count on the
Leray pieces H^0(S, R^{2r}) and H^{2m}(S, R^{2d-2r}); it is six lines and I followed it.

So priority for the conditional statement is Abdulali (Canad. J. Math. 46 (1994) 1121-1134) and André
(1996); Milne's note says of itself "No new results, but the proofs are shorter."

## 2. The two directions

- **Unconditional** (André): Hodge classes on abelian varieties are *motivated* (hence absolute Hodge). This
  is a theorem. It says nothing about algebraicity.
- **Conditional** (André Remarque 2; Abdulali; Milne Thm 4): *if* B (or just A) holds for the total spaces of
  compact abelian pencils, *then* the Hodge conjecture holds for all abelian varieties. This is also really
  there, and it is the statement in our notes. The implication to the full Hodge conjecture for abelian
  varieties is genuine and needs nothing else.

Both are in the opened texts. Our note was accurate.

## 3. Consequence for PLAN.md: (CM) is redundant in "(CM) + (V) => HC"

Milne 2010.08857, §5 (opened):
> "Theorem 3. For abelian varieties, every Hodge class is accessible."
> "Remark 2. In particular, we see that the Hodge conjecture holds for abelian varieties if algebraic classes
> satisfy the variational Hodge conjecture (i.e., condition 5.1(c))."
> "Remark 3. For Theorem 3, it suffices to assume that 5.1(c) holds for families of abelian varieties over a
> complete smooth curve S."

"Accessible" = smallest class containing algebraic classes, stable under pull-back and under the one-point
propagation (c). Condition (c) restricted to the families of Remark 3 is (V) of PLAN.md restricted to compact
curves in Shimura varieties. Hence:

> **(V) for abelian schemes over complete smooth curves => Hodge conjecture for abelian varieties, with no
> CM theorem.** This is Deligne 1982 as repackaged by Milne; the base points are powers of elliptic curves
> (more precisely the split points of Weil families), not CM points.

What (CM) changes: without it, to reach a given A one needs (V) on the Hodge-type family through A × A *and*
on the Weil families. With it, one needs (V) only on the first. Since Weil families are themselves families
of Hodge type, the universally quantified statement does not get weaker. The honest value of (CM) is
**locality**: for a single Shimura variety S of Hodge type, (V) on S alone gives nothing without a base
point, and (CM) supplies a dense set of base points for every Hodge-type flat section at once. So
"(V) for S" + (CM) => HC for every fibre over S. That is a true and slightly sharper bookkeeping statement,
but it is bookkeeping.

## 4. What is known about B for such total spaces

**Lieberman does not apply to the total space.** X is not an abelian variety and H*(X) is not generated by
H^1: by Leray (degenerate, Milne's proof above) H^k(X) = ⊕_{a+j=k} H^a(S, R^j f_* Q), a = 0,1,2, and the
pieces H^1(S, R^j) are of "modular-form" type. Lieberman's argument does apply *relatively*: the relative
Künneth projectors and the relative Λ are algebraic on X ×_S X (Deninger-Murre, Künnemann; from memory).
That handles every Leray piece except one pairing; see Proposition P.

**General results opened or seen as abstracts:**
- Arapura, *Motivation for Hodge cycles*, arXiv:math/0501348 (opened). "Corollary 4.3. The Lefschetz standard
  conjecture holds for any variety motivated by a curve or surface. In particular, it holds for a uniruled
  threefold, a unirational fourfold." Also Theorem 4.1: B(X) <=> hom = num on all powers of X <=> M_hom(X)
  equivalent to André's M_A(X). Nothing in it on abelian pencils. (Note: the brief says "uniruled fourfolds";
  Arapura's text says uniruled *threefold*, unirational *fourfold*.)
- S. G. Tankeev, Izv. Math. 74:1 (2010) 167-187 (abstract read on mathnet.ru): "B(X) is true if at least one
  of the following conditions holds: 1) the generic fibre of some 1-parameter holomorphic family π: X -> C is
  birationally equivalent to either a ruled surface, an Enriques surface, or a K3-surface, 2) all the fibres
  of π are smooth surfaces of Kodaira dimension κ <= 0." Condition 2 covers **every compact pencil of abelian
  surfaces**.
- Tankeev, Izv. Math. 85:1 (2021) 145-175 (abstract): B holds "for a smooth complex projective 4-dimensional
  variety X fibred by Abelian varieties (possibly, with degeneracies) over a smooth projective curve if the
  endomorphism ring ... of the generic geometric fibre is not an order of an imaginary quadratic field."
  So **relative dimension 3 is known except in the imaginary-quadratic case.** Also Izv. 78:1 (2014), 79:1
  (2015), 88:2 (2024) (abstracts): variants with multiplicative or bad semistable reduction, relative
  dimension 3.
- Nothing found for relative dimension >= 4, which is where every pencil André needs for an open case lives
  (relative dimension 2 dim A, and A must have dimension >= 4 for HC to be open, or >= 5 after Markman).

**Proposition P (my own; sketch; not found in a text; treat as unverified).** Let f: X -> S be an abelian
scheme of relative dimension g over a smooth projective curve, I_j = H^0(S, R^j f_* Q) the fixed part. Let
τ_j be the flat section over S × S of R^{2g}(f × f)_* Q(g) which on X_s × X_t is the class of "parallel
transport on the fixed part", i.e. the identity of I_j viewed in I_{2g-j}(X_s) ⊗ I_j(X_t). It is a Hodge
class on every X_s × X_t (fixed part theorem). Then

> B(X) holds <=> τ_j is algebraic on X_s × X_t for all j <= g and (some, equivalently very general) s, t.

Sketch. By Kleiman's criterion (B(X) <=> for each k <= dim X there is an algebraic correspondence inducing an
isomorphism H^{2 dim X - k}(X) -> H^k(X); from memory), work Leray piece by piece; the pieces are separated
by the algebraic relative Künneth projectors. The piece H^{2-a}(S, R^{2g-j}) must be mapped isomorphically to
H^a(S, R^j). For a = 1 the relative Λ^{g-j} does it. For a = 2, relative Λ^{g-j} followed by cup product with
f^*[pt] does it. For a = 0 one needs relative Λ^{g-j} followed by an algebraic inverse of
"cup with f^*[pt]": I_j = H^0(S,R^j) -> H^2(S,R^j), and a correspondence on X × X inducing that inverse is
exactly a codimension-g class on X × X restricting to τ_j on the fibres X_s × X_t. "<=": spread a cycle
from a very general fibre of X × X -> S × S and take a trace. "=>": under B(X) the image of
h(X) -> h(X_s) is a direct summand cut out by an algebraic correspondence (André's proof of 0.5 read with
algebraic in place of motivated).

Two checks that this is not nonsense:
1. If every I_j is spanned by restrictions of algebraic classes on X, τ_j is a sum of products of algebraic
   classes and B(X) follows. For abelian surfaces I_2 is spanned by divisor classes: consistent with
   Tankeev 2010.
2. **It predicts Tankeev's exception.** For a non-isotrivial pencil of abelian threefolds with generic
   endomorphism ring an order in an imaginary quadratic field K, signature (2,1), the algebraic monodromy
   group is SU(2,1) and I_3 ⊇ Λ^3_K H^1, a rank-2 constant sub-structure of type (2,1)+(1,2), not algebraic.
   I verified numerically (`scratchpad/B/py/inv.py`, sl_3-invariants in Λ^j(C^3 ⊕ C^3*)) that
   dim I_j = 1,0,1,2,1,0,1 for j = 0..6. Then τ_3 is a **Weil class on the abelian sixfold X_s × X̄_t**
   (K acting through the conjugate on the second factor; signature (3,3)), which was open in 2021. That is
   exactly the case Tankeev 2021 excludes, and no other.

## 5. Why the route is circular

By Proposition P, B(X) is *equivalent* to a Hodge-conjecture statement on products of two fibres. Every known
case of B for a pencil comes from knowing the fixed part is algebraic on the fibres, and the flat sections of
type (p,p) everywhere are exactly elements of the fixed part. So:

- B(X) known because the fixed part is algebraic => the classes André's route propagates were already
  algebraic at every fibre. Vacuous.
- B(X) unknown => the missing input τ_j lives on X_s × X_t, of dimension 2g, with a Mumford-Tate group at
  least as large as that of the fibre: it is the same kind of class we wanted, in twice the dimension.

Weil pencils make this concrete. For a pencil of Weil-type abelian 2n-folds, I_{2n} = (divisor part) ⊕ W with
W the 2-dimensional space of Weil classes, and τ_W ∈ W_s ⊗ W_t is a combination of exterior products
w_s ⊗ w_t. So B(X) <= Weil classes algebraic on the general fibre, and then nothing remains to be propagated.
In the other direction B(X) + one base point => Weil classes algebraic on all fibres (Abdulali/Milne), but
proving B(X) first requires Weil classes on the 4n-fold X_s × X̄_t. One never gains.

The only logical gap in "circular" is this: τ_j algebraic is formally weaker than "I_j algebraic" (a
projector can be algebraic without its image being spanned by algebraic classes), and the base point bridges
the two. So the route is non-vacuous exactly when **the projector onto the fixed part is algebraic for a
reason that does not go through the classes in the fixed part**. I know of no mechanism that produces that
for a non-isotrivial abelian pencil of relative dimension >= 4, and I found none in the literature.

## 6. The concrete test

**Universal elliptic curve over a modular curve.** Not a compact pencil (cusps). André's Théorème 0.5 does
allow non-compact S, at the price of B for a smooth compactification of the total space; for the elliptic
modular surface that is B for a surface, classical. Yield: nothing, since the Hodge conjecture is known for
all powers of elliptic curves. For Kuga-Sato fibre powers likewise.

**Universal (fake-elliptic) abelian surface over a compact Shimura curve.** This is a genuine compact
pencil, a smooth projective threefold. B(X) holds by Tankeev 2010, condition 2 (also by Proposition P:
I_2 is 3-dimensional, spanned by divisor classes). Abdulali/Milne Proposition 1 then gives: a flat section
of R^{2r} f_* Q(r) algebraic at one point is algebraic at all. Yield: nothing, r = 1 is Lefschetz (1,1).
For the fibre powers X ×_S ... ×_S X the fixed part is generated by divisor classes (Hodge classes on powers
of an abelian surface are generated by divisors; from memory), so B holds by Proposition P and the yield is
again nothing.

**The first non-trivial case, in the reverse direction.** Compact pencils of abelian threefolds with
multiplication by an imaginary quadratic field, signature (2,1) (curves in compact Picard modular surfaces).
Tankeev 2021 leaves B open here. By Proposition P, B(X) is equivalent to the algebraicity of the Weil class
on the sixfolds X_s × X̄_t. Markman (arXiv:2502.03415, abstract opened) proves algebraicity of Weil classes
on abelian sixfolds of Weil type "of discriminant −1", for every imaginary quadratic K. *If* X_s × X̄_t falls
in Markman's class (discriminant to be checked; I did not) and Proposition P is right, then B holds for these
pencils, filling Tankeev's exception in the smooth compact case. This is HC => B, the uninteresting
direction: it gives a standard-conjecture corollary of Markman, **not** a new Hodge class. The André route
applied to these pencils then returns only the Weil classes on X_s × X̄_s that Markman already has.
Possibly new, certainly minor, and unverified.

## 7. Verdict

- The claim is right; it is due to Abdulali (1994) and André (1996); Milne (2020) gives a six-line proof with
  the weaker hypothesis A in place of B.
- It needs Lefschetz only. (CM) is irrelevant to it, and (CM) is equally redundant in "(CM) + (V) => HC".
  The project's CM theorem contributes locality (one family at a time), not strength.
- B for compact abelian pencils is known in relative dimension 2 and, apart from one case, 3; in those
  ranges the fibres have no open Hodge classes. In the range that matters it is open and, by Proposition P,
  equivalent to Hodge-type statements in twice the dimension.

Odds (mine): new case of the Hodge conjecture from this line, < 1% (I would say ~0.2%). A publishable
standard-conjecture remark in the direction HC => B (the Picard-pencil case of §6, or "B for compact abelian
pencils <=> HC for abelian varieties" as a clean equivalence), perhaps 15-25%, conditional on Proposition P
surviving a real proof and on its not already being in Abdulali 1994 or Tankeev, which I could not open.

What would have to be true for the line to produce anything:
1. A proof of B(X) (or just A(X)) for some compact abelian pencil of relative dimension >= 4 whose fixed part
   contains a class not known to be algebraic on the general fibre, **by a method that does not first prove
   that class algebraic** on fibres or on products of two fibres. Proposition P says this means proving a
   projector algebraic without its image. No candidate mechanism is known to me.
2. Or a pencil whose total space is motivated by curves and surfaces (Arapura's Corollary 4.3) for a
   structural reason. For Kuga-type total spaces over Shimura curves I see none.
3. Or the non-compact variant (André's [Ab94] remark: L2 cohomology of non-compact Kuga varieties), where
   automorphic methods might prove algebraicity of the Hodge involution. I did not investigate this; it is
   the only door I would not call shut, and it belongs to a different line.

Recommendation: close line B. Carry forward two facts to the other lines: (i) (V) over compact curves alone
implies HC for abelian varieties, so any claimed partial result on (V) must be weighed against that;
(ii) the value of (CM) is that it makes (V) a statement about one Shimura variety at a time.

## 8. Provenance

**Opened and read in this session (text extracted from the PDF or page):**
- André 1996 (numdam PDF): Théorèmes 0.3, 0.4, 0.5, 0.6.2; §5.1; §6.2-6.3 with the two Remarques.
  Quotations are transcribed from a noisy OCR layer; symbols were repaired by hand, wording was not changed.
- Milne, arXiv:2010.08857: §5 entire (Theorem 3, Remarks 2-5, Proposition 1 with proof, Theorem 4).
- Milne, arXiv:2011.06563: abstract and Theorems 1-3 only (finite-field analogue; not used above).
- Arapura, arXiv:math/0501348: introduction, Theorem 4.1, Lemma 4.2, Corollary 4.3.
- Tankeev: **abstracts only**, from mathnet.ru (im2744, im7826, im8041, im8227, im9005, im9481).
- Markman, arXiv:2502.03415: **abstract only**.

**From memory, not checked against a text:**
- Kleiman's criterion "B(X) <=> algebraic isomorphisms H^{2d-k} -> H^k exist" and stability of B under products.
- Deninger-Murre / Künnemann: relative Chow-Künneth projectors and relative Lefschetz for abelian schemes.
- Deligne's fixed part theorem beyond what André quotes; that the connected algebraic monodromy group is a
  normal subgroup of the derived Mumford-Tate group of the generic fibre.
- Hodge classes on all powers of an abelian surface, and of a simple abelian variety of prime dimension, are
  generated by divisors (Tankeev, Ribet, Murty, Hazama).
- Schoen's results on Weil classes (fourfolds for Q(i), Q(√−3); a sixfold case); Markman's fourfold results.
- The content of Abdulali 1994 beyond the one proposition quoted by Milne, and André's description of it.
- That "André (1992) [A92b]" contains Lemma 6.3.2 (taken on André's word).

**My own, unverified:** Proposition P and everything in §5-§6 that depends on it; the identification of
Tankeev's excluded case with a Weil class on X_s × X̄_t (representation-theoretic part checked numerically,
the rest by hand); the claim that X_s × X̄_t might lie in Markman's discriminant class (not checked at all).

**Could not reach / did not open:**
- Abdulali, *Algebraic cycles in families of abelian varieties*, Canad. J. Math. 46 (1994). Not attempted
  beyond Milne's quotation. This is the one text that should be read before anyone relies on §4-§6: it may
  already contain Proposition P or the equivalence.
- André, *Une introduction aux motifs* (SMF 2004): a book, not open access; not consulted.
- Full texts of Tankeev's papers (only abstracts), so the reason for his imaginary-quadratic exclusion is my
  inference, not his statement.
- Deligne 1982 (LNM 900) was not opened; its content is taken from Milne's and André's descriptions.
- rstation.ai was not searched for prior work on this route.


---

## Correction, 23 December 2026: Proposition P is in print, and so is the equivalence

The unverified "Proposition P" of this note is **Tankeev 2003, Theorem 10.1**: there is a unique Hodge
class `alpha_i(X/C)` in `H^0(C, R^i) (x) H^0(C, R^i)` whose algebraicity gives `B_i(X)`. The "clean
equivalence" this note hoped for is **Tankeev 2008, Theorem 2.1**, verbatim: "The Hodge conjecture for
all complex Abelian varieties is equivalent to the standard conjecture B(X) of Lefschetz type for all
Abelian schemes pi : X -> C over smooth projective curves." Neither is new, and neither is ours.

Also: this note's "known only in relative dimension <= 3" is WRONG for smooth abelian schemes over
projective curves. Tankeev 2003 proves `B(X)` in any relative dimension `d` under various hypotheses --
Thm 11.2 (Hodge group of the generic fibre simple of type `C_d`), Cor. 11.3-11.5 (`End = Z` and `d`
odd, or `d` not in `{4,10,16,32,...}`, or `d = 4` or `10`), Thm 11.8 (some fibre simple of prime
dimension, all degrees except the middle). The "<= 3" range belongs to his later papers on degenerate
fibres and Neron models. Every known case has its invariant column spanned by products of divisors,
which is why none of them reaches the Weil classes.
