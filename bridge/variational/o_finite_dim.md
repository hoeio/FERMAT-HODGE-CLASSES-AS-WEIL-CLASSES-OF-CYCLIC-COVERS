# Line O: can motivic finite-dimensionality give hom = num on a compact abelian pencil?

*Written by an AI sub-agent on 23 December 2026. Not checked by any mathematician.*

## Verdict

**No, on two independent counts.** (1) It is not a theorem that Kimura–O'Sullivan finite-dimensionality of
h(X) implies hom = num on X. What is proved (Kimura Prop. 7.5; André–Kahn 9.1.14; Jannsen Cor. 3.4) is only
that the ideal of numerically trivial self-correspondences of a finite-dimensional motive is **nilpotent**.
The only implication in print between the two statements runs the other way (hom = num plus Murre implies
Kimura). Wildeshaus says so explicitly, in the Kuga-family setting: "finite dimensionality alone does not
seem to formally imply the conjecture, we need to invoke Lieberman's result". Abelian varieties in
characteristic p are a standing counter-check: finite-dimensional motives, hom = num open. (2) For a
non-isotrivial abelian scheme over a curve, what is known is finite-dimensionality of the **relative**
motive over the base (Künnemann, O'Sullivan), not of the absolute motive of the total space. Every motive
known to be finite-dimensional is of abelian type, and by my own argument (section 2d, unverified) the total
spaces we care about are in general not of abelian type. The route is closed; I recommend not spending more
time on it.

Tags: **[opened]** = passage extracted and read this session; **[snippet]** = search summary only;
**[memory]** = not checked against a text; **[own]** = my reasoning. Quotations are transcribed from PDF
text extraction (accents and symbols restored by hand). The Deninger–Murre text is from the GDZ OCR, which
is badly garbled in formulas.

---

## 1. Finite-dimensionality does not give hom = num

### What is proved

**André, Séminaire Bourbaki exposé 929, "Motifs de dimension finie", Astérisque 299 (2005) 115–145.**
[opened] N is the maximal tensor ideal (for Chow motives, numerical equivalence: "Dans CHM(k), on a
N = I_num", p. 122) and M-bar is the image of M in T-bar = T/N.

> "Théorème 3.14 ([4]). — Si M est de dimension finie, N(M, M) est un idéal nilpotent, d'échelon borné en
> fonction de kim M. En outre, T-bar(M-bar, M-bar) est une F-algèbre semi-simple de dimension finie."
> (pp. 130–131; [4] is André–Kahn)

The assumption is finite-dimensionality of M alone. The conclusion concerns End(M) only, and is nilpotence,
not vanishing modulo homological equivalence.

**André–Kahn, Rend. Sem. Mat. Univ. Padova 108 (2002) 107–291.** [opened]

> "9.1.14. Proposition. Soit A ∈ 𝒜 un objet de dimension finie au sens de Kimura. Alors 𝒩(A, A) est un idéal
> nilpotent de 𝒜(A, A), d'échelon borné en termes de kim(A). En particulier, pour A ≠ 0, l'image de A n'est
> pas nulle dans 𝒜/𝒩." (p. 174; the proof says "L'argument est analogue à celui de [32, prop. 7.5]", [32]
> being Kimura)

> "9.2.2. Théorème. Toute catégorie de Kimura 𝒜 est de Wedderburn. Son radical ℛ est le plus grand idéal
> monoïdal distinct de 𝒜. Le quotient de 𝒜 par ℛ est une catégorie tannakienne semi-simple (après changement
> approprié de la contrainte de commutativité)." (p. 176)

**Jannsen, "On finite-dimensional motives and Murre's conjecture", Regensburg preprint 05/2006.** [opened]

> "Corollary 3.4. If M is a finite-dimensional motive, then the ideal J_M ⊆ End(M) of numerically trivial
> endomorphisms is nilpotent." (p. 8)

> "Theorem 0.2. Let X be a smooth projective variety over a field k, and let π_+^X be the projector onto the
> even degree part of the cohomology. Then the following properties are equivalent. (i) π_+^X is algebraic
> and J(X^N) is nilpotent for all N > 0. (ii) π_+^X is algebraic and J(X^N) is a nil ideal for all N > 0.
> (iii) X is finite-dimensional (i.e., h(X), the motive of X, is finite-dimensional)." (pp. 1–2; here J(X)
> is "the ideal of homologically trivial correspondences")

So finite-dimensionality is *equivalent* to the sign conjecture plus nilpotence on all powers. It gives the
even/odd Künneth projector for free. It says nothing about hom = num.

**Kimura's own Prop. 7.5** I did not open (Math. Ann. is paywalled). Second-hand from Vial,
arXiv:1112.1080, p. 1 [opened]: "a crucial result of Kimura [15, Proposition 7.5] states that
Ker(End(M) → End(M-bar)), where M-bar denotes the reduction modulo numerical equivalence of M, is a
nilpotent ideal of End(M)."

### Explicit statement that the implication is not available

**Wildeshaus, "Intermediate extension of Chow motives of Abelian type", arXiv:1211.5327v2**, introduction,
p. 8 [opened]. The context is exactly ours: Chow motives of Kuga families over Shimura varieties.

> "it turns out that radiciality of the realization is directly related to the conjecture 'numerical
> equivalence equals (Betti) homological equivalence'. This explains why Theorem 7.2 requires our most
> restrictive hypothesis: finite dimensionality alone does not seem to formally imply the conjecture, we need
> to invoke Lieberman's result on the validity of the conjecture for Abelian varieties (Theorem 7.12)."

### The implication in print goes the other way

André–Kahn 9.2.4 (p. 176) [opened]:

> "On voit ainsi que la conjecture de Murre (ou, ce qui est équivalent, la conjecture de Bloch-Beilinson)
> jointe aux conjectures standard implique la conjecture de Kimura."

André, exposé 929 [opened]: Prop. 2.11 (p. 125), Voevodsky's smash-nilpotence conjecture implies both hom =
num and Kimura–O'Sullivan. Théorème 3.33 (O'Sullivan, p. 137): "La conjecture de Voevodsky équivaut à celle
de Kimura-O'Sullivan jointe à la conjecture suivante : tout ⊗-foncteur CHM(k)_Q → sVec_K se factorise à
travers l'équivalence numérique." The second clause is a strong form of hom = num, listed as a *separate*
conjecture.

### Counter-check: abelian varieties

André, p. 137 [opened], right after 3.33:

> "… une version forte de la conjecture standard ∼hom = ∼num (qui est connue sur les variétés abéliennes en
> caractéristique 0, pour une cohomologie classique [31]) : le noyau de tout ⊗-foncteur CHM(k)^ab_Q →
> sVec_K est I_num, question ouverte."

Motives of abelian varieties are finite-dimensional in every characteristic, and André cites Lieberman
([31]), not finite-dimensionality, for hom = num in characteristic 0. In characteristic p it is open:
Ancona, arXiv:1806.03216, p. 4 [opened], proves for abelian fourfolds only that "numerical equivalence on X
coincides with ℓ-adic homological equivalence on X for infinitely many prime numbers ℓ", adding "The fact
that homological and numerical equivalence should always coincide is also one of the four standard
conjectures."

### What finite-dimensionality does give [own]

Apply 9.2.2 to homological motives: for finite-dimensional h(X), the numerically trivial classes in
End_hom(h(X)) form a nilpotent ideal equal to the radical. So hom = num on X × X in middle codimension is
equivalent to semisimplicity of End_hom(h(X)). That is Jannsen's 1992 criterion and holds with or without
finite-dimensionality. No codimension of X itself is reached: the nil-ideal argument needs an endomorphism
algebra and does not apply to Hom(1, h(X)(r)).

### The true statement that may have been half-remembered [own]

Over C, if h(X) is of **abelian type** (a summand of a twist of the motive of a product of curves), then
hom = num on X in all codimensions. Proof: write h(X) as a summand of h(A)(n) by i, r with r∘i = id. If Z
is numerically trivial on X then i(Z) is numerically trivial on A (move i across the pairing), hence
homologically trivial by Lieberman, hence Z = r(i(Z)) is homologically trivial. This uses Lieberman, not
Kimura. It is the same hypothesis under which finite-dimensionality is known, which is probably the source
of the conflation.

---

## 2. Finite-dimensionality of total spaces of abelian schemes over curves

**(a) Elliptic modular surfaces.** I found no theorem. Three extended web searches and five arXiv API
queries (Kimura + "modular surface", Kimura + Kuga, "finite-dimensional motive" + fibration, and similar)
returned nothing specific. Gordon–Murre, arXiv:alg-geom/9610007 [opened, abstract only], construct
Chow–Künneth projectors for elliptic modular surfaces and threefolds and verify Murre's conjectures; the
paper predates Kimura. Cases covered by general results: the rational ones and the K3 ones (Picard number
20, by Shioda [memory]), since "K3 surfaces with Picard number 19 or 20" are on the known list (Laterveer,
arXiv:1602.04947, Remark 2.2 [opened]). Kawabe's theorem on genus-one fibrations (arXiv:2201.06162) needs
p_g = 0 [snippet]. A search summary asserted that elliptic modular surfaces have p_g = 0; that is false in
general (p_g = dim S_3(Γ)).

**(b) Universal abelian schemes over Shimura curves.** Nothing found for the absolute motive.
Miller–Müller-Stach–Wortmann–Yang–Zuo, arXiv:math/0505017 [opened, pp. 1–3, 8], describe the
Gordon–Hanamura–Murre programme: absolute Chow–Künneth **projectors** for universal families, not
finite-dimensionality, and even that needs extra input: "to complete their argument they need the vanishing
theorem of Matsushima–Shimura … each relative projector Π_j on the generic stratum X_0 only contributes to
one cohomology group of 𝒜 … [so] relative projectors for the family f already induce absolute projectors",
and the method "fail[s] in some other interesting cases". Over a compact curve C a relative projector
contributes to H^0, H^1 and H^2 of C with coefficients in R^jπ_*Q, so it is not an absolute Künneth
projector. [own]

**(c) Fibrations.** Confirmed: no general theorem. Stability is under sum, tensor product and direct summand
(Jannsen preprint p. 7, items (a)–(c); Vial 1112.1080 p. 1: "finite-dimensionality is stable under tensor
product, direct sum and direct summand. As such, motives of abelian type are finite-dimensional." [both
opened]). State of the art:

> "It is worth pointing out that all examples of finite-dimensional motives known so far happen to be in the
> tensor subcategory generated by Chow motives of curves (i.e., they are 'motives of abelian type' in the
> sense of [31]). That is, the finite-dimensionality conjecture is still unknown for any motive not generated
> by curves" (Laterveer, arXiv:1602.04947, Remark 2.3, 2016) [opened]

> "Je ne connais en revanche aucun motif hors de CHM(k)^ab pour lequel on sache démontrer la conjecture de
> Kimura-O'Sullivan." (André, exposé 929, footnote 8, p. 124) [opened]

I found no later source overturning this, but did not search systematically past 2024. Fibration results
that exist require fibres with trivial Chow group of zero-cycles (Vial, arXiv:1111.3658, title only
[snippet]), which excludes abelian fibres. In Voevodsky's DM, extension-stability fails: Mazza,
arXiv:1010.3932, Theorem 5.18 (O'Sullivan) [opened] gives an open surface U = X − Z with M(U) not
Kimura-finite, in a triangle M(Z)(2)[3] → M(U) → M(X); taking X_0 a Kummer surface makes both outer terms
Kimura-finite [own inference]. That concerns open varieties, so it is evidence, not a counterexample for
smooth projective fibrations.

**(d) Domination by products of curves.** No positive criterion found for abelian schemes over curves.
Schoen, "Varieties dominated by product varieties", Internat. J. Math. 7 (1996) 541–571, refines Deligne's
Hodge-theoretic obstruction [snippet; not opened]. My own application of that obstruction, **not checked
against a source**: if X is dominated by a product of curves, or h(X) is of abelian type, every H^k(X) lies
in the Tannakian category generated by weight-one Hodge structures, so the adjoint Hodge types on
Lie MT(H^k(X)) are only (−1,1), (0,0), (1,−1). For a compact pencil, H^1(C, R^qπ_*Q) is a summand of
H^{q+1}(X). When C is a Shimura curve with universal fibres, the pieces H^1(C, Sym^k V) are cusp-form Hodge
structures of type (k+1,0) + (0,k+1). For k ≥ 1 and a non-CM eigenform the adjoint types include
(k+1, −k−1), so the piece is not of abelian type. If this is right, an elliptic modular surface carrying a
non-CM weight-3 newform is not dominated by a product of curves, and the total space of a universal abelian
surface over a quaternionic Shimura curve (Sym^2 V occurs in R^2) is not of abelian type. So the only known
mechanism for finite-dimensionality is unavailable exactly in the non-isotrivial cases. I made one error on
the way to this (I first argued by a half-twist that type (2,0)+(0,2) is always abelian; the half-twist
needs V^{0,2} to vanish on one CM-type half, which fails here), so treat the paragraph with care. The step
"non-CM implies non-abelian Mumford–Tate group" is [memory].

---

## 3. Deninger–Murre, Künnemann, O'Sullivan: relative only

**Citation correction.** J. reine angew. Math. 422 (1991) 201–219 is C. Deninger and J. Murre, **"Motivic
decomposition of abelian schemes and the Fourier transform"** [opened, GDZ scan PPN243919689_0422]. The
title in the brief ("A tannakian interpretation of Chow motives of abelian schemes") is not this paper; I
could not match it to any paper by these authors.

Setting (§1.1, p. 202) [opened]: "Let k be a field and fix a smooth quasiprojective connected scheme S over
k"; correspondences are elements of CH(X ×_S Y, Q); "In both categories a tensor product is induced by the
fibre product over S."

Statement (pp. 216–217) [opened; formulas reconstructed from garbled OCR, cross-checked against Moonen]:

> Theorem 3.1. There is a unique decomposition Δ = Σ_{i=0}^{2g} π_i in CH^g(A ×_S A, Q) such that
> (id_A × n)^* π_i = n^i π_i for all n in Z. We have π_i ∘ π_j = 0 for i ≠ j and π_i^2 = π_i. Moreover
> [ᵗΓ_n] ∘ π_i = n^i π_i = π_i ∘ [ᵗΓ_n] for integers n.
>
> Corollary 3.2. Let R^i(A/S) = (R(A/S), π_i) be the relative Chow motive in M(S) determined by π_i. Then
> R(A/S) = ⊕_{i=0}^{2g} R^i(A/S) and n^* acts on R^i(A/S) by multiplication with n^i.

Method, introduction p. 202 [opened, verbatim apart from OCR repairs]: "The crucial observation of the
present paper is this: CH(A ×_S A) ⊗ Q has a [decomposi]tion into the eigenspaces of the endomorphism
(id_A × n)^* where n is an integer. By a well known argument due to Lieberman it follows that for |n| > 1
the components of the diagonal with respect to this decomposition are pairwise orthogonal idempotents in the
ring of correspondences"; "the map id_A × n can be viewed as n-multiplication on the abelian scheme
A ×_S A → A", to which the Beauville–Mukai Fourier theory of §2 is applied. Remark 2 after 3.2: the ℓ-adic
realization of R^i(A/S) is R^iλ_*Q_ℓ[−i], giving a canonical splitting of Rλ_*Q_ℓ in the derived category.

Clean restatement, Moonen, arXiv:1110.4264, §2.1 [opened]: "By [8], Cor. 3.2 the relative motive R(X/S)
decomposes in Mot^0(S) as R(X/S) = ⊕_{i=0}^{2g} R^i(X/S), in such a way that [ᵗΓ_mult(m)] acts on R^i(X/S)
as multiplication by m^i."

**What Deninger–Murre does not contain.** I searched the OCR of all 19 pages for "absolute", "S = Spec",
"over k". The only remark on the absolute case is that for S = Spec k one recovers the usual Chow motives.
Nothing on the absolute motive of the total space over a positive-dimensional projective base.

**Künnemann.** Not opened (neither the Seattle volume nor Invent. Math. 113 is freely available). From
Moonen [opened]: "As Künnemann has shown in [14], the choice of a polarization of X gives a motivic
Lefschetz decomposition of R(X/S) in the category Mot(S) of relative Chow motives", and "Künnemann's
isomorphism ∧^i R^1(X/S) → R^i(X/S)" (p. 14). Poincaré duality h^{2g−i}(A/S)^∨ ≅ h^i(A/S)(g) is cited to
Künnemann 3.1.2 in math/0505017 p. 8 [opened].

**Relative finite-dimensionality is a theorem.** Wildeshaus 1211.5327 [opened]: p. 8, "a recent
generalization of [Kü, Thm. (3.3.1)] (see [O'S2, pp. 54–55, lower half of p. 61]) implies that
finite-dimensionality is satisfied whenever B is a torsor under an Abelian scheme over Y_φ"; p. 57 (proof of
Theorem 7.12), "[Kü, Thm. (3.3.1)], the smooth Chow motives p_{r,*}1_{B_r} are finite dimensional". [Kü] is
Künnemann's Seattle paper, [O'S2] is O'Sullivan, "Algebraic cycles on an abelian variety", J. reine angew.
Math. Finite-dimensional here means in the category of Chow motives **over the base**.

**Relative hom = num is also a theorem, and it is fibrewise.** Same proof, p. 57 [opened]: the radical of
relative Hom between two abelian schemes over X "coincides with the maximal tensor ideal … [AK, Thm. 9.2.2].
It thus consists of the classes of numerically trivial cycles on B_1 ×_X B_2 [AK, Ex. 7.1.2]. According to
[Li, Thm. 4], numerical and homological equivalence coincide on Abelian varieties over C. In other words,
[its realization] consists of morphisms which are zero on cohomology." The reduction is to the generic
fibre ("we may assume that X = Spec C"), and "numerically trivial" is with respect to the trace of the
relative category. It says a relative correspondence in the radical acts as zero on the local systems
R^iπ_*Q. It does not say a numerically trivial cycle on the total space is homologically trivial. [last two
sentences own]

**Assessment** [own]. For S = C a projective curve there is a functor from relative to absolute Chow motives
(push forward along X ×_C Y → X × Y; Corti–Hanamura, [memory]). It respects composition, so the π_i give
orthogonal idempotents in CH(X × X). It is **not a tensor functor** (fibre products go to fibre products,
not products), and finite-dimensionality is defined by tensor powers. So relative finite-dimensionality does
not descend to h(X), as the brief suspected: the summands are motives of local systems on C, not constant
motives tensored with h(C). What does descend is nilpotence: the radical of End_C(h(X/C)) is nilpotent and
maps to a nilpotent ideal of fibrewise-homologically-trivial classes in CH(X × X). That is a statement
about a subalgebra of correspondences, and by section 1 it would not give hom = num even if it were the
whole algebra.

---

## 4. Prior art (as re-scoped by the coordinator)

Question: has anyone tried to prove hom = num, or Abdulali's Conjecture 5.3, for Kuga fibre varieties by
Kimura–O'Sullivan finite-dimensionality, or explained why it cannot work?

- **Tried: nobody found.** One extended web search on Kuga fibre varieties + Kimura / finite-dimensional +
  Abdulali, plus the arXiv queries above. No hit mentions Abdulali's conjecture together with
  finite-dimensionality. The search was small.
- **Explained why not: yes, in one sentence, by Wildeshaus** (quoted in section 1), writing about Kuga
  families: finite-dimensionality "does not seem to formally imply" hom = num, and he falls back on
  Lieberman fibrewise. He does not discuss the total space or Abdulali.
- **Closest neighbour: André, exposé 929, Remarque 4.4 (p. 139)** [opened], the finite-field analogue of the
  reduction, placed beside finite-dimensionality:

  > "Dans [3], il est démontré que la conjecture standard de type Lefschetz pour les espaces X fibrés en
  > variétés abéliennes sur une courbe projective lisse sur F_q implique la conjecture de Tate pour les
  > variétés abéliennes sur F_q. Compte tenu de 4.2 et de 2.8, elle implique donc aussi la conjecture de
  > Beilinson pour les variétés abéliennes sur F_q."

  [3] is André, "Cycles de Tate et cycles motivés sur les variétés abéliennes en caractéristique p", J.
  Inst. Math. Jussieu (not opened). André *assumes* the Lefschetz standard conjecture for the pencils and
  uses finite-dimensionality of abelian motives downstream. He does not use finite-dimensionality to prove
  anything about the pencil, consistent with his footnote 8.

---

## Where I am uncertain

- Not opened: Kimura's Prop. 7.5, Künnemann's two papers, O'Sullivan's Crelle paper, Schoen 1996, André's
  Jussieu paper. What I say about them is second-hand, as tagged.
- Section 2(d) is my own argument and I made one error on the way to it. Check it before relying on "not of
  abelian type".
- "Nothing is known" in 2(a), 2(b) rests on a modest search. It agrees with the 2005 and 2016 survey
  statements in 2(c), but a 2017–2026 special case could exist that I missed.
- Downloads are in
  `<session scratchpad>/fd/dl/`
  (temporary).
