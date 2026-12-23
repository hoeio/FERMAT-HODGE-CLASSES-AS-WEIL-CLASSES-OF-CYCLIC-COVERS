**VERDICT: LINE I IS VACUOUS, NOT FALSE. "xi is the image of a divisor class under an algebraic correspondence from a non-abelian Y" is trivially EQUIVALENT to "xi is algebraic", and its relative form is equivalent to (V) for xi (up to a generically finite base change). So the absolute divisor route is neither already-known-true nor already-known-false: it IS the Hodge conjecture for xi, restated. No known case of algebraicity of a Weil class uses a divisor on the auxiliary variety. The coordinator's sharpened implication (motivated + abelian auxiliaries => algebraic) is correct and is André's own §6.2 and §6.3 Remarque 2 (1996). Odds that line I yields anything: about 0, by logic rather than by estimate.**

*Written by an AI sub-agent (line I of `PLAN_I.md`), 23 December 2026. Checked by no human mathematician.*
Convention: **[opened]** = I read the passage this session; **[mine]** = my own reasoning; **[unverified]** = not retrieved.

---

## 1. The crux: why the divisor route has no content [mine, with one decisive citation]

**Absolute form.** Let Z be any irreducible codimension-p subvariety of X. Take Y = P^1, D = a point,
Gamma = P^1 x Z in Y x X. Then Gamma_*[D] = pr_X*(pr_Y^*[D] . [Gamma]) = pr_X*[pt x Z] = [Z].
(Scripted check in the Chow ring of P^1 x P^n, all n <= 5, p <= n:
`<session scratchpad>/i_scripts/chow_check.py`, passes.)
Conversely the image of a divisor class under an algebraic correspondence is algebraic. Hence

> xi is Gamma_*[D] for some (Y, D, Gamma) with Y non-abelian  <=>  xi is algebraic.

Even the divisor is superfluous: [Z] = f_*[1] for f a resolution of Z, the image of the fundamental class in H^0.

**This is exactly what Milne's footnote 12 says.** [opened: arXiv:2612.32557, 3.4 and footnote 12]
> "For any morphism f : A -> B of abelian varieties, f_* maps Lefschetz classes to Lefschetz classes.^12"
> "12 This should surprise the reader, because it is (very) false for maps f : X -> Y of algebraic varieties.
> For example, let Z be an algebraic cycle on Y that is not a Lefschetz class, and choose a subvariety X of Y in
> which Z has codimension 1."

So the footnote that PLAN_I reads as "the mechanism is available when Y is not abelian" is Milne's remark that
EVERY algebraic cycle is the push-forward of a divisor from a subvariety. The mechanism is available because it
is a tautology.

**Relative form.** Suppose (V) holds for xi on S, i.e. xi_s is algebraic for all s. By the standard Hilbert-scheme
countability argument (Bloch 1972, proof of (7.4), quoted in `known_cases.md` §1.1: "T = {s | z_s is algebraic} is a
countable union of closed subvarieties") some component of a product of relative Hilbert schemes, on which
[Z_1]-[Z_2] = m xi, dominates S. A multisection gives S' -> S generically finite and a cycle Z' on X_{S'} with
fibre class m xi; push forward to X to get a cycle Z on the total space with fibre class (m deg) xi on every
fibre (the class of a cycle on the total space is a global section, determined on a dense open). Then
Y = P^1 x S, D = {0} x S, Gamma = P^1 x Z is a relative divisor route. Conversely a relative divisor route gives
(V). Hence

> line I for xi over S  <=>  (V) for xi over S  <=>  a Q-cycle on the total space X restricting to xi.

**PLAN_I is wrong at one point:** "The route is strictly stronger than (V): (V) does not imply that such a Gamma
exists." It does. And Lefschetz (1,1) contributes nothing: all the content sits in the relative correspondence
Gamma, which is a relative cycle on Y x_S X and is exactly as hard to produce as a relative cycle on X.
"There are three mechanisms" stays true; the first row of the table does not have a free variational statement
in codimension > 1, because its variational statement is about D, and D was never the problem.

**A non-tautological version, and why it also fails [mine].** One can ask for Gamma "natural" (known a priori:
graphs, Gysin maps of hyperplane sections, Lefschetz operators). Two remarks.
- If Gamma is built from homomorphisms, divisors and Lambda on abelian varieties, the image is a Lefschetz class
  (Milne 3.4) and a Weil class is not one.
- Hyperplane sections do not see Weil classes: on a Weil 2n-fold with H^1 tensor C = W + Wbar (K-eigenspaces,
  dim W = 2n), xi lies in wedge^{2n} W + wedge^{2n} Wbar and the Weil polarization omega lies in W tensor Wbar, so
  xi . omega lies in wedge^{2n+1}W ^ Wbar + ... = 0. Weil classes are primitive in middle degree, so j^* xi = 0
  on every smooth ample divisor j: Theta -> A in the class omega (j_* j^* = L and j_* is injective on
  H^{2n}(Theta)). The Gysin image of H^2(Theta) in H^4 of a fourfold is L.H^2(A), which misses xi. By hand only.

---

## 2. The coordinator's sharpened question (3): motivated cycles and the auxiliary varieties

Source: André, Publ. Math. IHÉS 83 (1996) [opened: numdam text in scratchpad `B/andre96.txt`; OCR repaired].

**(a) Definition and the class V.** §0.3 and §2.1, Définition 1:
> "soit V une sous-catégorie pleine de la catégorie des K-schémas X projectifs lisses, stable par produits, sommes
> disjointes et composantes connexes. Les objets de V seront les pièces de base"
> "Un cycle motivé sur X à coefficients dans E est un élément de H(X) de la forme pr_*(alpha ∪ * beta), où alpha et
> beta sont des cycles algébriques à coefficients dans E sur X x Y, avec Y arbitraire dans V", * = *_L (or *_H)
> for a product polarization.
V is a parameter, not "all varieties". Théorème 0.6.2 is stated in §6.3 under the heading "Le cas où K = C et V
contient les pinceaux compacts de variétés abéliennes", with the explicit shape:
> "xi est somme de cycles de la forme p_*(alpha ∪ *_L beta), où alpha et beta sont des Q-cycles algébriques sur
> A x B x Y_1 x ... x Y_n, B désignant une variété abélienne, Y_i l'espace total d'un pinceau compact de variétés
> abéliennes" (pinceau compact = "un schéma abélien de base une courbe projective lisse sur C", footnote p. 31).

**(b) What the auxiliary varieties are.** Exactly two shapes, both total spaces of abelian schemes over smooth
projective curves, both curves being Bertini linear sections of Shimura varieties:
1. Lemme 6.3.1: a curve in the Mumford Hodge-type family for G = Res_{E/Q} G_Hdg(A)_E -> Sp(V, psi), E an
   auxiliary real quadratic field (only to push the Baily-Borel boundary to codimension >= 2), through a point
   isogenous to A x A and a CM point.
2. Lemme 6.3.3: a curve in the Weil family for G = Res_{E+/Q} SU(V, phi), E a CM field, phi with a totally
   isotropic subspace of dimension p = (1/2) dim_E V (i.e. SPLIT Weil type), p > 1, through the points B_j and a
   point isogenous to a power of an elliptic curve.
Step b) (Lemme 6.3.2, proved in [A92b], not opened) is a pull-back along homomorphisms and needs no auxiliary.
Where the non-abelian variety enters: only through Théorème 0.5 (deformation), proof §5.1 [opened]. There the
motive N = image of h(Xbar)(p) -> h(X_s)(p) is formed, Xbar the (compactified) total space; its realization is
the monodromy-invariant part (Deligne's fixed part theorem), and the abelian-category property that produces N
uses *_L on Xbar. So *_L of the total space is used once, to make the projector onto the monodromy invariants
motivated. André replaces Deligne's Principle B by 0.5 on the same families. (Deligne 1982 not opened.)

**(c) Is the implication correct, and is it written down?** Correct, and it is André's own text.
- §0.3: motivated cycles reduce to algebraic cycles "si pour tout objet de V l'involution *_L est donnée par une
  correspondance algébrique".
- §6.2, "Le cas Ob V = Ab": "les opérateurs ... *_L et *_H sont donnés par des correspondances algébriques
  indépendantes de la cohomologie [L68], Th. 1 et 3 (cf. aussi [Kl68], app.). Donc les cycles motivés modelés sur
  Ab sont algébriques."
- §6.3 Remarque 2: "Ce théorème ramène en particulier la conjecture de Hodge pour les variétés abéliennes à la
  question de savoir si l'involution de Lefschetz (ou de Hodge) sur les pinceaux compacts de variétés abéliennes
  est donnée par une correspondance algébrique."
So "can André's auxiliary varieties be made abelian?" is a correct reformulation of the Hodge conjecture for
abelian varieties in one direction (yes => HC), and it is 30 years old. It was already recorded in
`andre_route.md` (line B) with the same quotations. I found no error in the coordinator's argument. Two
refinements: (i) the weaker hypothesis A in place of B suffices (Abdulali 1994 / Milne arXiv:2010.08857 Thm 4,
per `andre_route.md`); (ii) by line B's Proposition P (that agent's own, unverified) B for the pencil is
equivalent to algebraicity of the fixed-part projector on products of two fibres, so the reformulation is
circular rather than a reduction.

**(d) Same question in different dress?** Partly, and not through a Picard modular surface.
- Neither shape in (b) is a Picard modular surface or a ball quotient: shape 2 is over SU(p,p)-type domains
  with p >= 2 (split form), shape 1 over a symplectic-type Mumford family. So the literal identification asked
  about does not hold.
- What is true [mine]: by §1, line I <=> (V) on the Weil family <=> a cycle on the total space of the Weil family;
  B for André's shape-2 pencil gives (V) on that pencil (Abdulali/Milne Prop. 1); Markman proves (V) on the Weil
  family directly by deforming a sheaf (row 2 of the PLAN_I table). These three are one question: produce a
  relative cycle over the split Weil family. The human CM proof (van Hoften-Sempliner, per `human_proof.md`,
  not re-opened) is different in kind: it produces f_*[S] for a Picard modular surface S -> B_1 x ... x B_4 at one
  CM point, with no family. It is an instance of the tautology of §1 with the class in H^0(S), not H^2(S).

---

## 3. Question (1): by what mechanism were the known cycles produced?

Correction to the brief: "discriminant 1 / discriminant 3" conflates the field with the discriminant. Schoen is
K = Q(sqrt(-3)), delta = 1; van Geemen is K = Q(i), delta = 1.

| Case | Auxiliary Y | Class on Y | Divisor on Y? | Relative? |
|---|---|---|---|---|
| Schoen 1988, K=Q(sqrt-3), fourfolds | C^4, C genus 7 with free Z/3 action | components of the preimage of a projective space P_0 in S^hX under the cyclic cover W_0 -> S^hX | no | yes |
| van Geemen 1996, K=Q(i), fourfolds | smooth quadric Q in P^5 | a plane P^2 in Q | no (h^2 = P + P') | yes |
| Schoen 1998 addendum; Koike 2004 (Q(i) sixfolds) | products of curves, Prym | as Schoen | no | yes |
| Schoen 2007 | none: surface S_1 + S_2 in J x J deformed | subvariety deforms | no | yes (deformation) |
| Markman 2018/2025 | sheaf on X x X^ (earlier: generalized Kummers) | ch of a semiregular sheaf | no | yes (semiregularity) |
| Floccari-Fu 2025; van Geemen-Rapagnetta 2026 | OG6 / K3^[3]-type sixfold | c_2 of the tangent bundle | no, stated explicitly | yes |

Details, all [opened]:
- **Schoen**, Compositio 65 (1988). Thm 2.0: "the subspace U in H^h(C^h, Q_l(h/2)) is generated by fundamental
  classes of algebraic cycles"; construction: "we intend to produce an h/2 dimensional projective space P_0 in S^hX
  for which P_0 x W_0 consists of m irreducible components. These components will in essence be the sought after
  algebraic cycles." Cor. 3.1 moves them to the Prym B via Xi: C^h -> Alb(C) and **Lieberman's algebraic inverse
  Lefschetz**. Thm 3.2 (K = Q(mu_3), fourfolds): "the idea is to dominate A by a fourfold self-product of a genus
  seven curve with a fixed point free, order three, automorphism ... They push forward to give the required
  cycles on A." The family of curves is shown to dominate the Weil moduli by a tangent-map computation, and the
  non-dominated points are reached by specialization of cycles (CH^2(A_eps') -> CH^2(A_w')). So it is a relative
  cycle over the Weil family, and proves (V) there, but through H^0-type fundamental classes on Y, not divisors.
  Its limit, in Schoen's words: by moduli count "the only pairs (h, m) for which the method of proof of (3.1) has
  a chance ... are (4,3), (4,4), (6,3), (6,4)". The auxiliary family stops dominating.
- **van Geemen**, Math. Z. 221 (1996): not retrieved; described in his arXiv:2108.02087 §6.3 [opened]: "There is
  a rational dominant map from such a fourfold A (in general with 16 base points) A -> Q, where Q in P^5 is a
  smooth four-dimensional quadric. The pull-back to A of a plane P^2 in Q is shown to be an exceptional cycle."
  The plane is exactly the class on Q not generated by divisors.
- **van Geemen-Rapagnetta**, arXiv:2607.18341, abstract: "The pull-back of the second Chern class of the tangent
  bundle of the sixfold is an algebraic class in codimension two that is not an intersection of divisor classes
  and the main result follows."
- **Kuga-Satake is not how van Geemen's case was proved.** van Geemen, arXiv:math/9903146 §9-10 [opened]: Thm 9.2
  (Lombardo): A Weil fourfold with delta = 1 <=> A^4 is the Kuga-Satake variety of a rank-6 K3-type structure
  with Q = -X1^2 - X2^2 + X3^2 + X4^2 + X5^2 + dX6^2. Paranjape, Compositio 68 (1988) [opened, intro] builds the
  Kuga-Satake correspondence directly for double planes branched in six lines (K = Q(i)), by "a construction of
  C. Schoen" (a quotient of C x C), not from the Weil class.

**So: no known case is an instance of the divisor route. In every case the class on Y is one that divisors on Y do
not generate, or is the fundamental class of a subvariety. And every case is already relative.** The template
that generalizes is not "divisor" but "family of auxiliary varieties dominating the Weil locus", and that is
what stops (Schoen's moduli count) or needs semiregularity (Markman).

**The one place H^2 genuinely appears [mine, by hand].** For delta = 1 fourfolds, T = (wedge^2_K H^1(A))^{inv} is a
rank-6 K3-type substructure of H^2(A) (Paranjape intro; Lombardo arXiv:math/0211224 abstract). T tensor C = wedge^2 W
with its SO(6) form wedge^2 W x wedge^2 W -> wedge^4 W, so cup product Sym^2 T -> H^4(A) sends the invariant tensor q
to a class whose wedge^4 W-component is trace(B^{-1}B) = 6, nonzero: a Weil class up to omega^2. If Y is a surface with
H^2_tr(Y) = T via an algebraic Z in Y x A (Kuga-Satake-Hodge, van Geemen 10.2), then q is the transcendental
part of [Delta_Y], algebraic, and xi = Delta_A^*(Z x Z)_*([Delta_Y] - sum D_i x D_j'). So the Weil class is the
image of the DIAGONAL of a K3-type surface, with divisors entering only as a correction. This is the honest
content behind "van Geemen through Kuga-Satake". It reaches only fourfolds with delta = 1, all now known, and in
the literature the implication is used the other way (Weil class => Kuga-Satake; the Varesco / Floccari
direction, [unverified], from memory).

---

## 4. Question (2): does anyone raise "is a Weil class the image of a divisor class"?

Not in anything opened: van Geemen math/9903146 (whole §9-11), 2108.02087, 2205.00483; van Geemen-Verra
math/0103111; Izadi math/0612854 (her induction is Gysin from a smooth ample divisor Y in X, for GHC; by the
primitivity remark in §1 it cannot reach a Weil class in middle degree); Paranjape; Koike math/0211304; Schoen 1988.
The question is not asked because of §1: it is the Hodge conjecture. **[unverified]**: van Geemen's LNM 1594
introduction, his Math. Z. 1996 paper, Schoen's 1998 addendum and 2007 paper, and Weil 1977 were not retrieved.

## 5. Question (3), obstruction: none exists, and none can

Any theorem ruling out the absolute divisor route for xi would disprove the Hodge conjecture for xi (§1); any
theorem establishing it would prove it. Hodge level/coniveau give nothing (both sides are Tate). "Motivated by
divisors" is not a notion with content either: André's alpha, beta are arbitrary algebraic cycles, each trivially
a divisor image; the non-algebraic ingredient is *_L on the pencils (§2). So the answer to "is the divisor route
already a theorem for a single abelian variety, with only the relative version open?" is **no**: the single
variety statement is HC for xi, known exactly where HC for xi is known.

## 6. Question (4), relativizing

No separate obstruction: absolute at every point <=> relative after generically finite base change (§1). All
known constructions are born relative (§3).

## 7. Question (5), sweep

- **rstation.ai** (hodge_conjecture, 292 papers listed; quoted full-text search via `/api/v1/search?q=`):
  "image of a divisor", "divisor class under", "Lefschetz involution", "compact pencil", "abelian pencil",
  "pieces de base", "Principle B", "Kuga fiber": 0 hits. "motivated cycles": 8, none on this question by title.
  "divisor source": 9 (e.g. no. 67, "A divisor source for the Hodge conjecture on powers of Gaussian Weil
  sixfolds"), where the abstract shows "divisor" means "Schoen's divisor contraction", a boundary divisor of the
  period domain, unrelated. Titles and truncated abstracts only; no manuscript opened.
- **hexagonmath.org** (metadata): "Weil class", "Weil type", "Lefschetz standard", "Kuga-Satake", "motivated",
  "variational Hodge": nothing on the question. Nearest: 2612.04457 (B(X) <=> a surjectivity on X x X) and
  2612.06065 (auxiliary abelian dimension for Hodge tensors); abstracts only.
- **arXiv**: van Geemen, Izadi, "Weil type" + "Kuga-Satake", "Weil classes" queries; papers listed above.
- Nothing found that states §1 for Weil classes; Milne's footnote 12 states it in general.

## 8. What to carry forward

1. Close line I. Correct the PLAN_I table: Lefschetz (1,1) gives (V) only for the divisor itself.
2. The only non-tautological question nearby is **which family of auxiliary varieties dominates the split Weil
   locus with a class known a priori**. Known answers: curves with automorphisms (stops at (4,3),(4,4),(6,3),(6,4)),
   hyperkähler varieties (fourfolds, delta = 1), secant sheaves (Markman). That is Markman's programme, line H.
3. Files: report only. Scratchpad: script above; downloads in
   `<session scratchpad>/i_dl`.
