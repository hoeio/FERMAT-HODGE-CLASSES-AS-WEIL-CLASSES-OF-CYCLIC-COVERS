# What cycle does van Hoften–Sempliner produce, and what does its size depend on?

Read on 23 December 2026 from the LaTeX source of hexagonmath.org 2610.00259v2
(`https://hexagonmath.org/src/2610.00259`, a zip of `main.tex` and four section files), with printed
numbers taken from the PDF (`/pdf/2610.00259`, 25 pages). Numbers below are the printed ones. Theorems share
the subsubsection counter, and only three equations in §§1–2 carry printed numbers: (1.2.1), (2.1.1), (2.3.1).

**Short answer.** The paper is a pure existence proof. It names no level, no degree, no height and no bound of
any kind, and it never varies A. Question (e) is not addressed in the paper. Two points in the brief need
correcting: the class h_*[S] is not the cycle representing the Hodge class, and the map is called f, not h.

## (a) The cycle

The brief's description is wrong in one important respect.

- **The surface cycle has the complementary dimension.** Proof of Theorem 2.3.4: "there are morphisms
  f_i : S → B_i such that h_i · m_i = f_i^* for some nonzero integer m_i (this is explained in [Ope26, Lemma
  2.2]). Let f = (f_1, …, f_4) and for n = Dim B, we let Z = f_*[S] ∈ CH^{n−2}(B)." So Z is a 2-dimensional
  cycle on B = B_1 × … × B_4, of codimension n−2. Each B_i has CM by E, so n = 2[E:Q]. (The introduction,
  §1.2.2, writes "h : S → B and h_*[S]"; the proof writes f.)
- **Z is only a witness.** The projection formula gives ∫_B Z ∪ x = m_1h_1(α_1) ∪ … ∪ m_4h_4(α_4) ≠ 0 for
  x = α_1⊗α_2⊗α_3⊗α_4. With e = ⊗ e_i p_i (e_i an idempotent of E⊗_Q E ⊂ End^0(B_i)⊗E, p_i the
  Deninger–Murre Chow–Künneth projector onto H^1), e^t Z pairs non-trivially with x.
- **The codimension-2 cycle is obtained by duality, not constructed.** "because numerical and homological
  equivalence agree for cycles on CM abelian varieties, see [Lieberman], the pairing Alg^{n−2}(B,E) ×
  Alg^2(B,E) → E is perfect … Because e^t Alg^{n−2}(B,E) is nonzero and spanned by e^t Z, it follows that
  e Alg^2(B,E) is nonzero and one-dimensional … Thus x = ex is in the image of the E-linear cycle class map."
  The paper does not exhibit the codimension-2 cycle on B whose class is x.
- **Transfer to A.** Lemma 2.3.2: "There is t ∈ Hom^0(A,B) such that the pullback [of] ⊗_i U(i)_{E,λ_i} ⊂
  H^4(B,E) is given by H^4(A,E)_Δ". The class on A is t^* of the unexhibited class on B. It is E-linear, and
  it is one Δ-component at a time.
- **Back to Q, and to higher codimension.** §2.1.5: "Obviously the Hodge conjecture in codimension two for A
  follows from the Hodge conjecture for (A,Δ) for all Δ." Codimension p > 2 is Theorem 2.2.1, cited from
  Hazama, Theorem 8.3, with no cycle described.
- **S.** A Shimura surface Sh_K(H,Y)_C with H = Res_{F/Q} U(V), V Hermitian of dimension 3 over E, signature
  (2,1) at τ_0 and (3,0) at the other infinite places (§3.1.1, §4.0.1). "Assume without loss of generality
  that S is connected" (proof of 2.3.4), so in effect a connected component. Which component is not stated.

## (b) The level

It is "some level", stated existentially.

- Theorem 4.0.2: "There is a compact open subgroup K ⊂ H(A_f), morphisms h_i : H^1(B_i,Q) →
  H^1(Sh_K(H,Y)_C,Q) of rational Hodge structures for i = 1,…,4 and classes α_i ∈ H^1(B_i,E)_{λ_i} for
  i = 1,…,4 such that h_1(α_1) ∪ h_2(α_2) ∪ h_3(α_3) ∪ h_4(α_4) ≠ 0."
- "Sufficiently small" occurs once, in §3.1.2, and only for smoothness: "For K ⊂ H(A_f) a sufficiently small
  compact open subgroup, there is a smooth projective algebraic surface Sh_K(H,Y) over Spec E".
- K enters the proof in §4.2.8 as the group fixing the finite Schwartz functions: "it will turn out to suffice
  to find finite Schwartz functions φ_i ∈ S(X_i(A_{F,f}))^K". No K is written down.
- The φ_i come from Lemma 4.2.7 ("This functional is nonzero"). Its proof picks Φ_f with Φ_f(0,0) = 1,
  computes a constant term, and concludes by contradiction using density of N(F) in N(F_∞). The test function
  for which the integral is non-zero is not identified. Then: "δ_f^{−1}(Φ_f) = Σ φ_i⊗φ_j⊗φ_k⊗φ_l, so there
  must be some pure tensor for which the integral is nonvanishing as well, by linearity."
- All cohomology is computed in lim_K (§3.1.2, Prop. 3.1.7, Cor. 3.1.13 via A_∞ = lim A_K). §3.1.12 says
  Theorem 3.1.11 tells "which Hodge structure occur … and with which level", but no level is extracted.
- The paper does not state what K may depend on, and does not say whether the non-vanishing holds for all
  sufficiently small K. It also does not remark that the K of Theorem 4.0.2 must be small enough for §3.1.2.

## (c) The four B_i

- Recipe (§1.2.1 and §2.3.1): write Δ = (s_1, s_2, c∘s_3, c∘s_4) with s_i ∈ Φ. B_i "has CM by E (not by L!)"
  with CM type Φ_i := { g ∈ G = Hom(E,E) : g∘s_i ∈ Φ }. "Let B_1, …, B_4 be abelian varieties over C with CM
  by E and CM types Φ_1, …, Φ_4". The Deligne/André remark is one sentence in §1.2.1 with no further detail.
- So (E, Φ, Δ) fixes each B_i up to isogeny. Which member of the isogeny class is taken is not specified, and
  nothing downstream depends on it (only Hom^0 and rational Hodge structures are used).
- E is a choice: "We now choose a Galois CM field E ⊂ C containing L_i for all i" (§2.1.3). No minimality is
  imposed. §3.1.1 additionally requires F ≠ Q, and Lemma 4.2.7 uses it; the paper does not say what to do
  when the chosen E is imaginary quadratic.
- No auxiliary prime, conductor or isogeny degree appears in the recipe. Given E, the possible Φ_i are
  finitely many (subsets of G). The unbounded freedom is the choice of E and of the member of the isogeny class.

## (d) Every place a parameter enters with no stated bound

1. §2.1.3: the Galois CM field E ⊃ L_i (any).
2. §2.3.1: B_i within its isogeny class.
3. Lemma 2.3.2: t ∈ Hom^0(A,B), a quasi-homomorphism, built "After choosing an L_{j_i}-linear isomorphism
   H^1(A_{j_i},Q) ≃ L_{j_i} and an E-linear isomorphism H^1(B_i,Q) ≃ E" from a trace map. The denominator of
   t is not discussed.
4. Proof of 2.3.4: "for some nonzero integer m_i", four of them, citing [Ope26, Lemma 2.2]. No bound.
5. Theorem 4.0.2: K (see (b)).
6. §4.0.1: "Choose a Hermitian E vector space V of dimension three" with the given signatures (any such V).
7. Lemma 3.1.5 and §4.2: characters μ_1, μ_2, μ_3 of prescribed CM type, existing by Clozel–Harris–Taylor,
   Lemma 4.1.4; μ_4 defined by μ_1μ_2 = μ_3μ_4; ν_5 "fixed from now on". No conductor is stated.
8. Lemmas 3.1.5 and 4.2.1: e, e_1, e_2, e_3 chosen by weak approximation; d with d^c = −d.
9. Lemma 4.2.9: "use real approximation for U(W_1 ⊥ W_2) to find a rational isometry Ψ such that Ψ_∞ is very
   close to Ψ_{∞,spl}". How close, and with what denominators, is not stated.
10. Lemma 4.2.7 and §4.2.8: Φ_f and the pure tensor φ_1⊗…⊗φ_4 (existence only).
11. Lemma 4.2.10: "finitely many automorphic characters {χ_1, …, χ_n}", then "there are f_i ∈ χ_i^{−1}" with
    non-zero integral. n is not bounded.
12. End of §4.2: each theta class "arise[s] from a linear combination of classes in the image of
    H^1(B_i,E)_{λ_i}, applying the same trick … we obtain the statement of Theorem 4.0.2". The h_i are thus
    elements of Hom^0(A_{∞,C}, B_i) picked from a linear combination. Not made explicit.
13. Proof of 2.3.4: the final class comes from the perfect pairing, with E-coefficients (see (a)).
14. Theorem 2.2.1 (Hazama): codimension p > 2 is reduced to codimension 2 on "all CM abelian varieties".
    Which auxiliary varieties, and how the cycles transfer, is left to the citation.

Isogenies: everything is done in Hom^0 and with rational Hodge structures, so isogenies are passed to freely
and never counted. Covers: the level K is the only one. Multiples: the m_i.

## (e) Does anything stay bounded as A varies over CM points of a fixed PEL Shimura variety?

**The paper does not address this.** A is fixed at §2.1.3 and stays fixed. No family, no moduli space of A,
and no uniformity statement appears anywhere. The level of S and the degree of f are not bounded, not
estimated, and not discussed, for one A or for many.

What the text does fix, as a matter of what its objects are defined over (my reading of the definitions, not a
statement the authors make):

- The input is (L, Φ, Δ) and the choice of E. That is isogeny-class data. The construction does not see which
  member of an isogeny class A is, so it has nothing to say about Hecke depth or conductor within a class.
- V is a Hermitian space over E, and E ⊇ L. So S lives in the Shimura tower of Res_{F/Q} U(V), which is
  attached to E. A change of CM field that forces a change of E changes the group, not just the level.

Whether K, the m_i, the denominator of t, or the degree of f grow with the discriminant of the CM field, with
Hecke depth, or with the conductor: the paper does not state this.

## Quantitative content of any kind

None. In the four section files, "height", "bound", "conductor", "effective" do not occur. "discriminant"
occurs only in a bibliography title. "degree" occurs only as cohomological degree and as the degree of a
field. "level" occurs once (§3.1.12, quoted above). The only numerical constants are the unnamed m_i and the
measure constant C in §4.2.8.

## Summary

**Bounded / determined by the text**
- The shape: dim S = 2, four factors, V of dimension 3, signatures (2,1) and (3,0), W_i of dimension 1.
- dim B = 2[E:Q] once E is chosen.
- The CM types Φ_i, hence the B_i up to isogeny, once (E, Φ, Δ) are given.

**Not bounded (introduced existentially, no bound stated)**
- The level K.
- The integers m_i, hence the degree of f : S → B.
- t ∈ Hom^0(A,B) and its denominator.
- The field E; the space V; the characters μ_i, ν_5; the elements e, e_i, d; the isometry Ψ.
- The Schwartz functions φ_i, the characters χ_i, the vectors f_i.
- The codimension-2 cycle on B itself, which exists by Lieberman duality and is not written down.

**Undetermined from the written text**
- Any dependence of the above on A within a family (question (e) in full).
- Whether the non-vanishing holds at every sufficiently small level or only at some level.
- Which connected component of Sh_K is S.
- How E-linear classes for each Δ are assembled into a Q-cycle (called "obvious").
- The treatment of F = Q.
- Everything in codimension > 2, which rests on Hazama's theorem.

**Correction to `human_proof.md`.** Its summary is accurate as far as it goes, but it does not say that the
surface gives a cycle of complementary dimension and that the Hodge class itself is reached by duality.
