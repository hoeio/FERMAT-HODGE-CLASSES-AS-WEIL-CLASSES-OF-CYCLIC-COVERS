# Line G: can the Weil class be reached by a special cycle on the Kuga fibre variety?

**VERDICT. Line G closes. No: the flat Weil class is not, and cannot be, the Kudla-Millson class of a special
cycle on the Kuga fibre variety. The reason is not the Bergeron-Millson-Moeglin degree range and not a
dimension count that narrowly misses. It is that the class sits in base degree 0, where theta lifts and special
cycles produce nothing but Lefschetz classes. My odds that a relative/theta construction of the total-space
cycle exists within reach of the present literature: under 0.5%. Not worth the night.**

Written by an AI sub-agent (Claude) on 23 December 2026; checked by no mathematician. "Retrieved" means I
extracted the text this session and quote it. "Mine" means my own reasoning, checked by nobody. Scripts and
downloads are in the session scratchpad only; no existing file was changed.

## 0. The answer in five lines

1. Leray: `H^n(X) = sum_k H^{n-k}(S, wedge^k V)` (it is `wedge^k`, not `Sym^k`: `R^k f_* Q = wedge^k R^1 f_* Q`
   for an abelian scheme). The flat Weil class is in `H^0(S, wedge^{2p} V)`, base degree 0. [mine, standard]
2. A cycle whose class has a non-zero base-degree-0 component must dominate S. A cycle lying over a proper
   closed subset of S restricts to zero on the general fibre. [mine, elementary]
3. Special cycles with coefficients have base degree equal to their real codimension in S, which is positive:
   Funke-Millson Theorem 1.1 puts the theta class in `H^{nq}(M, S_[lambda]V)` with `n >= 1`. [retrieved]
4. The special subvarieties of a Kuga variety that do dominate the base are torsion translates of abelian
   subschemes (Gao, Prop. 1.1, retrieved). Classes of abelian subvarieties are Lefschetz. [mine, elementary]
5. Weil classes are not Lefschetz on the general member. So no special cycle, in either sense, induces one.

`H^0(Gamma\D, W) = W^Gamma` carries no automorphic information at all; only the trivial representation
contributes. Theta lifts, Siegel-Weil and BMM all work in positive base degree. This is point (d) of the
refined brief, and the answer to it is yes: the Kudla-Millson classes reach, on the fibres, only classes
already known to be algebraic.

## (b') Bergeron-Millson-Moeglin: exact range, coefficients

Source: arXiv:1306.1515v2 (= Acta Math. 216 (2016) 1-125), text extracted. Setting (their 1.1): E a CM field
over totally real F, a Hermitian space of dimension m = p+q with signature (p,q) at ONE place and positive
definite at all others; S compact, congruence.

Verbatim (with ligatures repaired):

> **1.3. Theorem.** Let S be a connected compact Shimura variety associated to the unitary group U(p,1) and let
> n and c be non-negative integers s.t. 2n − c < p+1 or 2n + c > 3p − 1 or equivalently
> n ∈ [0,2p] \ ]p − (p−c)/2, p + (p−c)/2[. Then, we have: (1.3.1) N^c H^n(S,Q) = H^n(S,Q) ∩ (⊕_{a+b=n, a,b≥c}
> H^{a,b}(S,C)).

> **1.5. Corollary.** Let S be a connected compact Shimura variety associated to the unitary group U(p,1) and let
> n ∈ [0,p] \ ]p/3, 2p/3[. Then every Hodge class in H^{2n}(S,Q) is algebraic.

> **1.11. Theorem.** Let a and b be integers s.t. 3(a+b) + |a−b| < 2(p+q). First assume a ≠ b. Then the image of
> the natural cup-product map SC^{2 min(a,b)q}(S) × (SH^{|a−b|q,0}(S,C) ⊕ SH^{0,|a−b|q}(S,C)) → H^{(a+b)q}(S,C)
> spans a subspace which projects surjectively onto H^{a×q,b×q}(S,C) ⊕ H^{b×q,a×q}(S,C). If a = b this is no
> longer true but the image of the natural cup-product map SC^{2(a−1)q}(S) × SH^{q,q}(S,C) → H^{2aq}(S,C) spans
> a subspace which projects surjectively onto H^{a×q,a×q}(S,C).

Remark 3 after 1.3, verbatim: "special cycles associated to smaller unitary subgroups do not span, even in
codimension one. One has to use cycles obtained using the Lefschetz (1,1) Theorem which we don't know how to
realize explicitly." The abstract adds that the results are conditional on the stabilisation of the twisted
trace formula (status since 2014 not checked by me: unverified).

What this means for line G:

- **Trivial coefficients only.** The unitary paper states nothing for non-trivial local systems; I searched
  the full text and the one occurrence of "local coefficients" is about constants in the oscillator
  representation. So there is no "k" in BMM to compare with k = 8. The companion orthogonal paper
  (arXiv:1110.3049v3) does have a coefficient statement, its Theorem 1.7: for cocompact congruence lattices of
  simple type in SO(p,1), p ≥ 4, `H^1(Gamma, R^{p+1})` and `H^1(Gamma, H^2(R^{p+1}))` are spanned by totally
  geodesic hypersurfaces with coefficients. Real hyperbolic, degree 1, not a Shimura variety. Not our case.
- **For the Picard surface (p = 2, q = 1)** the condition 3(a+b)+|a−b| < 6 allows only (a,b) = (0,0), (1,0),
  (0,1): that is H^0 and H^1, trivial coefficients. This is exactly what the CM proof takes from BMM (H^1
  spanned by theta lifts). [arithmetic mine]
- **Your expectation is half right.** "Small degrees" is a real restriction and n = 2 gives only H^1. But the
  mismatch with k = 8 is not a near miss that a bigger ball would repair: the coefficient index is not a
  parameter of the theorem, and the base degree we need is 0, where the theorem says nothing because there is
  nothing to say.
- **A larger ball does not help, for a second reason.** The Kuga family over a U(p,1) ball quotient has fibres
  on which K acts with signature (p,1). Weil type needs balanced signature, so p = 1: Shimura curves, fibres
  with `dim_K H^1 = 2`, Weil classes in `wedge^2_K`, which are divisor classes. Our eightfolds (quartic K,
  `dim_K H^1 = 4`, signature (2,2) at both real places) vary over a Shimura variety for Res U(2,2), of dimension
  8, which is not a ball quotient and has two non-compact places, outside the BMM setting altogether. [mine]

## (a) Kudla-Millson with coefficients

- Funke-Millson, arXiv:math/0408050 (Amer. J. Math. 2006), orthogonal O(p,q). Theorem 1.1 (retrieved): "The
  cohomology class [θ_{nq,[λ]}] is a holomorphic Siegel modular form of weight m/2 with coefficients in
  H^{nq}(M, S_[λ]V)", its Fourier coefficients being Poincaré duals of special cycles with coefficients
  `C_{β,[λ]} ∈ H_{(p−t)q}(M, ∂M, S_[λ]V)`. Coefficient systems: the harmonic Schur functors `S_[λ]V` of the
  standard representation, with `i(λ) ≤ n ≤ p`. Base degree nq ≥ 1 always.
- Unitary analogue with coefficients: I did not find a paper stating it. Funke-Millson say "For the unitary case
  of U(p,q), see ..." in their introduction; I did not follow the reference. Unverified.
- Geometrically (mine): on a Kuga variety a special cycle with coefficients is a cycle in the fibres over a
  special subvariety of the base (Heegner cycles on Kuga-Sato varieties are the model). It lives over a proper
  subvariety, so point 2 above applies.
- Level-uniformity, which was question (2) of the original brief: yes, in the following exact sense. Kudla,
  arXiv:math/0308295: the Schwartz form is `φ_∞ ∈ [S(V(R)^r) ⊗ A^{(r,r)}(D)]^{G(R)}` (3.2); for any
  `φ ∈ S(V(A_f)^r)^K` the theta series (3.4) is a closed (r,r)-form on M_K; and the weighted cycles satisfy
  `pr^* Z(T,φ;K) = Z(T,φ;K')` for K' ⊂ K (2.12), "Thus it is reasonable to drop K from the notation". Theorem
  3.1 (Kudla-Millson) is the modularity of the generating series in `H^{2r}(M_K)`. So "relative" here means
  compatible along the tower of levels. It does not mean relative over a family of abelian varieties. Those are
  two different directions, and only the first is supplied.

## (1) Where the Kudla programme's cycles live

- Kudla-Rapoport II, arXiv:0912.3758, Definition 2.8 (retrieved): "The special cycle Z(T) attached to T is the
  stack of collections (A,ι,λ,E,ι_0,λ_0; x) where ... x = [x_1,...,x_m] ∈ Hom_{O_k}(E,A)^m is an m-tuple of
  homomorphisms such that h'(x,x) = T." Proposition 2.9: "The natural morphism Z(T) → M is finite and
  unramified." So the cycles are defined using the universal abelian scheme but live on the base, signature
  (n−r,r), in practice (n−1,1).
- BHKRY arXiv:1702.07812 and Li-Zhang arXiv:1908.01701 (abstracts retrieved): divisors, respectively arithmetic
  intersection numbers, on the Shimura variety and its integral model. Same location.
- On the universal abelian variety itself I found only: Oberdieck, arXiv:2608.16737 (Gromov-Witten classes on
  the universal abelian variety, cycle-valued quasimodular forms, proved "after tautological projection").
  Tautological classes restrict to polynomials in the polarization on fibres. [last sentence mine]
- **I did not find any construction of cycles on the universal abelian scheme over a unitary or orthogonal
  Shimura variety whose fibrewise classes are Weil classes or other non-Lefschetz Hodge classes, by any
  automorphic method.** Points 2-4 of section 0 are a reason there is none of special-cycle type.
- Gao, arXiv:1407.5578v3, Proposition 1.1 (retrieved): "An irreducible subvariety Y of 𝔄_g is weakly special
  iff (1) [π]Y is a totally geodesic subvariety of A_g; (2) Y is the translate of an abelian subscheme of
  [π]^{-1}([π]Y) (over [π]Y) by a torsion section and then by a section of C → [π]Y. Moreover, this holds for
  any connected Shimura variety of Kuga type".

## (3) Rigidity, restated correctly

The original objection (the B_i are CM, hence rigid) was aimed slightly off. What I find:

- The product B = B_1 × ... × B_4, with E acting through (id, id, c, c), is an abelian variety of Weil type for
  E with `dim_E H^1 = 4`, and the target line is its Weil class. Milne says so (hexagon:2611.00244v3 = 
  arXiv:2612.32557, footnote to 2.7: "the proof works with a CM abelian variety of Weil type, as in (c) of the
  proof of Proposition 5.1, Deligne 1982"). So B does move, in the Weil family, and the class stays Hodge. [the
  identification is mine, Milne's footnote supports it]
- What cannot move is the witness. The map S → B exists because B is an isogeny factor of Alb(S) (Milne 2.7;
  van Hoften-Sempliner Cor. 3.1.13, "there is a surjective homomorphism A_{∞,C} → B"), and the Albanese of the
  Picard tower is built from CM data attached to Hecke characters (their 3.1.9-3.1.11, after Liu). Hecke
  characters do not vary continuously.
- Lemma (mine, unverified by anyone). S is a compact ball quotient of dimension 2, hence rigid (Calabi-Vesentini,
  from memory). In a deformation (S_t, f_t, B_t), S_t ≅ S and f_t factors through the fixed Alb(S), so B_t is a
  quotient of a fixed abelian variety: countably many choices, so B_t is constant. The pair (S,f) is rigid.
- Corollary (mine). Semiregularity of the witness cannot help either: if f(S) were semiregular it would deform
  along the Hodge locus of [f_*S], but it does not deform, so that locus is a point.
- No other automorphic source exists off the CM locus (mine, partly from memory): a Shimura variety has H^1 ≠ 0
  only in rank one; Shimura curves give 1-cycles, which are Lefschetz; ball quotients have CM Albanese
  (Murty-Ramakrishnan, not retrieved). And a very general member of a non-isotrivial family is not defined over
  a number field, while Albaneses of Shimura varieties are.
- Using a correspondence to a fixed CM B instead of a map: Hodge-theoretically allowed, since the flat class is
  monodromy-invariant, but empty. The correspondence would itself be a total-space cycle with the wanted
  fibrewise class; nothing has been reduced. [mine]

So rigidity is decisive, but it is the rigidity of the Picard surface and of its Albanese, not of the B_i.

## (c) Abdulali, and Voisin's Prop. 0.2

- Abdulali 1994, as quoted in Milne arXiv:2010.08857 Prop. 1 (opened by the earlier sweep, see `prior_art.md`):
  the Lefschetz standard conjecture for the total space implies that a flat class algebraic on one fibre is
  algebraic on all. It is conditional; it produces no cycle. His arXiv:2003.13769 classifies Kuga fibre
  varieties. I opened no Abdulali paper this session and found no result of his giving a total-space cycle for
  a Weil class. Unverified beyond that.
- Voisin, arXiv:math/0605766, Proposition 0.2 and its proof (retrieved): "Deligne's global invariant cycle
  theorem says now that for any smooth completion X̄ of X, there exists a Hodge class β ∈ Hdg^{2k}(X̄) such that
  β|_X = α", and a polarization argument lets β be chosen absolute Hodge. This confirms your first bullet: the
  total-space class is free, and may be taken Hodge. It gives neither a technique nor an obstruction for
  algebraicity: algebraicity of β is the Hodge conjecture for the compactified Kuga variety.

## (4) Literature check

**The recorded statement "nobody has built a total-space cycle inducing a Weil class" is false as stated.**
Whole-family theorems exist, and by the criterion's own equivalence each is a total-space cycle:

- Markman, arXiv:2509.23403v2 (ICM 2026), Theorem 1.2 (retrieved): "The Weil classes for abelian fourfolds of
  Weil type and abelian sixfolds of split Weil type with complex multiplication by a quadratic imaginary number
  field K are algebraic." Earlier cases, same page: Schoen (Q(√−3)), Koike and van Geemen (Q(√−1)), Markman's
  earlier paper, Floccari-Fu. Section 2 gives the Baire step in so many words; section 4 states the strategy as
  algebraicity "on every polarized abelian variety of Weil type (A, η', h') in the connected component of
  moduli". Full statement in arXiv:2502.03415v2.
- AI-written whole-family claims already in `prior_art.md`: hexagon 2610.00246, 00371, 00386, 00387, 00477;
  rStation 53-56, 66-68, 173-179, 277.

What is true: **none of these is automorphic.** Every one comes from explicit geometry of a dominating family
(covers, Pryms) or from Markman's sheaf deformation. Searches run today:

- rStation, hodge_conjecture: all 292 abstracts downloaded and filtered; full-text search for Kudla, Millson,
  Funke, Bergeron, van Hoften, Sempliner, Kuga fibre variety, local coefficients, special cycles, doubling
  method. "van Hoften", "Sempliner", "Funke", "Bergeron": zero hits. "Kudla", "Millson": paper 26 (unrelated,
  Picard-Fuchs) and a comment on post 7 auditing OpenAI's proof. The full-text search is fuzzy for common
  words, so the multi-word queries are not informative. Nobody there attempts a relative or theta construction.
- Hexagon: 26 queries, 348 records filtered. Zero hits for "Kuga fibre variety", "Funke Millson",
  "Kudla-Millson", "special cycles with coefficients", "Picard modular". Nothing follows up van
  Hoften-Sempliner in families. Relevant human text: Milne's report, whose 2.3 says "The Hodge conjecture for
  CM abelian varieties is not known to imply the Hodge conjecture for all abelian varieties", and whose
  footnote says "In his 2026 ICM talk, Markman presented a general strategy for proving the algebraicity of the
  Weil classes on abelian varieties of split Weil type. This would imply OpenAI's result and be much stronger."
- arXiv: 27 queries. "Weil classes" with "special cycles", "theta", "universal abelian": nothing. One paper
  bears on (d): Mostaed, arXiv:2602.06865, claims a Hodge class on an SO(2,26) Shimura variety that "cannot be
  obtained from special cycles, theta lifts, endoscopic transfers, or boundary pushforwards". Abstract only;
  I did not assess it.

## (5) What is left

The object line G wants, a cycle on the total space of the Weil family, is the target of Markman's programme.
It is a human expert's active line, its open step is his Question 11.4, and rStation paper 51 claims a negative
answer to that question (abstract read; not assessed). I see nothing there for one night.

One side remark for `f1_cycle.md` (mine, from memory, unverified): the codimension-two class is not only
"whatever duality provides". Lieberman's inverse Lefschetz operator is an algebraic correspondence, so the class
is `Λ^{n−4}` of the projected surface class, an explicit cycle. This does not revive the degree route, since
the level, the m_i and the isogeny are still unbounded.

## Not done, or unverified

- The unitary analogue of Funke-Millson with coefficients: not located.
- Calabi-Vesentini, Murty-Ramakrishnan, Künnemann/Lieberman: cited from memory, not retrieved.
- Abdulali's Kuga-fibre papers: not opened this session.
- BMM's conditional status after 2014; the body of BMM beyond the introduction.
- The two lemmas in section (3) and points 2, 4 of section 0 are mine and unchecked.
