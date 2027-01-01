# Rank 0 twisted classes in Markman's secant plane (1 Jan 2027)

Setting as in `s_twisted_window.md` and `p_window_proof.md`:
- F = Q(√D) is real quadratic, B = B_{√−qΘ}, and I = ∫w₁w₂.
- A rank-0 class is v = bΘ₁Θ₂ + w_m with m ≠ 0. It is *twisted-integral* if e^{−γ}v ∈ H^ev(X,Z) for some γ ∈ H²(X,Q).
- Rescale (Ψ, q) ↦ (mΨ, q/m²); this does not change B. Afterwards m = 1, and A := Θ_m = Θ₁ + Θ₂ is the degree-2 part of v. It is integral, because the degree-2 part of e^{−γ}v equals A.
- Put θ := I m² q̄, so that χ(v,v) = 4(I b² + Tr θ) (Lemma 1).
- N denotes the exponent of the discriminant group Λ*/AΛ, i.e. the largest elementary divisor of A. Then A is unimodular iff N = 1 iff I = 1.

Scripts are in `t_scripts/`. Every identity used below is asserted there.

## 0. Correction to `s_twisted_window.md`

The search in `s_twisted_window.md` used only the values of q from `p_scan.py`: 3 and ε for D = 21, 33, and (13+3√13)/2 for D = 13. It did **not** range over the whole square class of q. Other values of q behave differently:

> **Example.** Take the principal lattice O_F⁴ (so A = Θ₁ is unimodular), m = 1, b = 0 and q = 3/4. Then v = A − A³/8 ∈ B, and with γ = A/2
>
>   e^{−A/2} v = (0, A, −A²/2, 0, [pt]) ∈ H^ev(X, Z),   χ(v,v) = 6.
>
> This holds for every F tested: D = 5, 13, 21, 33 (`t_quarter.py`).

For D = 21 we have q = 3/4 ∈ 3F^{×2}, so K = F(√−3). This is exactly the case treated in `p_window_proof.md`, where the *untwisted* bound is χ ≥ 20.

So the plain "twisted χ ≤ 6 window" is **not empty**. Two remarks on this class:
- γ = Θ/2 is algebraic. The Brauer class is therefore trivial: this is an untwisted sheaf class e^{−Θ/2}v, taken with the algebraic rational B-field Θ/2. Perry's Thms 1.1 and 1.2 allow exactly such fields (exp(B₀)ch(E₀) with B₀ algebraic).
- The class does **not** open Markman's numerical window. The weak criterion needs χ + 14 ≤ r(v) (`m_dim4_semiregularity.md`, (a)). Here v ∈ Q[Θ], and r(v) = 12 for v = Θ − cΘ³, for every c (`t_rank_qtheta.py`). So χ + 14 = 20 > 12.

The correct target for rank 0 is therefore: every twisted-integral rank-0 v ∈ B with χ ≤ 6 satisfies r(v) < χ + 14. For comparison, r = 20 for a generic rank-0 class of B with q₁ ≠ q₂ (`t_rank_B.py`).

## 1. Lemma R1 (lattice-free): the B-field is a multiple of A up to bounded denominators

Let v be a twisted-integral rank-0 class with B-field γ. Then

  γ ∈ Q·A + (1/2N)·H²(X, Z).

*Proof.* Let Λ_A be contraction with the bivector A^{−1}. Then NΛ_A maps H⁴(Z) into H²(Z). Two identities hold:
- the sl₂ relation on H², Λ_A(γ∧A) = 2γ + ⟨A^{−1}, γ⟩A;
- Λ_A(Θ₁Θ₂) = 2A. This holds because A^{−1} = Θ₁^{−1} ⊕ Θ₂^{−1} has no mixed V₁–V₂ part, and Λ_{Θ_i}Θ_i = 2.

Both identities are asserted in `t_lefschetz.py`. Now w₄ = bΘ₁Θ₂ − γA is integral, so

  NΛ_A w₄ = N(2b − c)A − 2Nγ ∈ H²(Z),   where c = ⟨A^{−1}, γ⟩.

Hence γ ∈ ((2b−c)/2)A + (1/2N)H²(Z). ∎

## 2. Proposition R2 (lattice-free): twisting matters only at primes dividing 2N

If v is twisted-integral, then v is p-integral for every prime p ∤ 2N. Consequently θ ∈ End(Λ) ∩ F ⊗ Z_(p) ⊂ O_F ⊗ Z_(p) for those p; in particular θ ∈ O_F[1/2N].

*Proof.*
1. By R1, γ = sA + δ with s ∈ Q and δ ∈ (1/2N)H²(Z).
2. On a torus, λ^k/k! is integral for integral λ. So e^{δ} has denominators only at primes dividing 2N, and u := e^{−sA}v = e^{δ}w is p-integral.
3. Its degree-4 part is u₄ = bΘ₁Θ₂ − sA² = −2s(w₁+w₂) + (b−2s)Θ₁Θ₂. This is the 4-form N of Lemma 4 in `p_window_proof.md`, with x₁ = x₂ = −2s and b′ = b − 2s.
4. The operator T of that lemma is then a p-integral matrix with eigenvalues 4Is² and I(b−2s)². These are rational and p-integral.
5. p ∤ I, since every prime dividing I divides N. Hence s, b ∈ Z_(p), so e^{sA} is p-integral and v = e^{sA}u is p-integral.
6. The Lemma-2 operator S_{v₆} = θ (multiplication in F, `t_unimod.py` U2) is then p-integral. ∎

Check: `t_check_lemmas.py` verifies R1, R2 and the statement θ ∈ O_F[1/2N] on every solution coset the exact solver `t_rank0_allq.py` finds. It covers the D = 5 lattice families and small m, restricted to cases with at most 600 γ-cosets: 76 cases, 276 solution cosets, 179 of them twisted. See `t_check_lemmas_5.txt`. The same runs for D = 13, 21, 33 did not finish within 25 minutes and were stopped. `t_rank0_scan.py` (all q at once, over the scan families) is likewise too slow beyond unimodular A; its partial output was discarded. On the cases it finished, every coset with χ ≤ 6 was the θ = 3/4, b = 0, I = 1 class. Outputs of all other scripts: `t_outputs.txt`.

## 3. Theorem U: unimodular A and b = 0 are settled

Let A = Θ_m be unimodular (I = 1) and b = 0. Then v is twisted-integral only if either
- γ ≡ 0 and θ ∈ 𝒪 := End(Λ) ∩ F (untwisted, Lemma 2), or
- γ ≡ A/2 mod H²(Z) and θ − 3/4 ∈ 𝒪. By machine check (U3) this is also sufficient, together with Tr q ∈ 1/2 + Z.

Consequently χ(v,v) ≥ 6, with equality only for θ = 3/4. In that case v = Θ_m − Θ_m³/8 ∈ Q[Θ_m] and r(v) = 12, so Markman's window χ + 14 ≤ r(v) fails.

*Proof.*
1. **(U1) The possible B-fields.** In a symplectic Z-basis (e_i, f_i) of A, the condition γA ∈ H⁴(Z) forces:
   - every off-diagonal coefficient of γ to be integral, because its monomial times e_k f_k, with k a free index, occurs only once;
   - γ_ii + γ_jj ∈ Z for all i ≠ j, so all γ_ii are congruent to one c with 2c ∈ Z.

   Hence the solutions are H²(Z) + Z·A/2.
2. **(U2) The case γ = A/2.** We get w₄ = −A²/2 and w₆ = v₆ + A³/8. The Lemma-2 operator gives S_{w₆} = θ − 3/4: here S_{A³/8} = −3/4 because i_x(A⁴) = 4A³ i_xA and ∫A⁴ = 24. Integrality of w₆ therefore gives θ − 3/4 ∈ 𝒪.
3. **(U3) Sufficiency.** The converse is checked by machine. On every unimodular case of the lattice families, over 20 values of q each (59 positive cases), e^{−A/2}v is integral exactly when θ − 3/4 ∈ 𝒪 and Tr q ∈ 1/2 + Z (`t_unimod.py`).
4. **The bound on χ.** Write θ = 3/4 + x + yω, with ω = (1+√D)/2 or √D. Then Tr θ ∈ 3/2 + Z and |θ₁ − θ₂| = |y|√D or 2|y|√D. Total positivity needs |θ₁ − θ₂| < Tr θ.
   - For Tr θ ≤ 3/2 this forces y = 0, so θ = 3/4 + x with 2x ∈ {0, −1}. Hence θ = 3/4.
   - In the untwisted case Tr θ ≥ 2√(Nm θ) ≥ 2.

   So χ = 4 Tr θ ≥ 6, with equality only at θ = 3/4. ∎

## 4. Theorem B: b ≠ 0 for unimodular A

Let p be a prime with v_p(D_F) odd and p ∉ {2, 3}. Such a p exists for every real quadratic F except Q(√2), Q(√3), Q(√6) (D_F = 8, 12, 24).

**(B1) Lattice-free.** If v is twisted-integral and p ∤ 2N, then v_p(b) ≥ 1, so v_p(I b²) ≥ 2.

*Proof.* By R2, s, b ∈ Z_(p) and u = e^{−sA}v is p-integral, so v itself is p-integral, and so is its degree-4 part bΘ₁Θ₂. This is Lemma 4's 4-form with x₁ = x₂ = 0, so n₁ = 0 and n₂ = I b². The proof of (E3) is local at p: T is p-integral, and if p ∤ f(n₂) then P would be p-integral, which Lemma 3 forbids on every lattice. Here f(n₂) = 9n₂³. Since p ≠ 3 and p ∤ I (every prime dividing I divides N), p | b². ∎

**(B2) Unimodular A.** If N = 1, then 2b ∈ Z.

*Proof.* w₄ = bΘ₁Θ₂ − γA is integral, and Λ_A maps H⁴(Z) to H²(Z) (`t_lefschetz.py`). By the two identities of R1,

  A∧Λ_A w₄ = (2b − c)A² − 2γA,   so   2w₄ − A∧Λ_A w₄ = 2bΘ₁Θ₂ − 2eA²,   e := b − c/2.

The B-field has cancelled. With Θᵢ² = 2wᵢ this integral 4-form is −4e(w₁ + w₂) + (2b − 4e)Θ₁Θ₂, of Lemma 4's shape. Its operator T is integral with rational eigenvalues n₁ = 16e² and n₂ = (2b − 4e)² (I = 1), which are therefore integers. So 4e ∈ Z and 2b − 4e ∈ Z, hence 2b ∈ Z. ∎

**Theorem B.** Let A be unimodular and F ≠ Q(√2), Q(√3), Q(√6). If v is twisted-integral with b ≠ 0, then χ(v,v) > 4b² ≥ p² ≥ 25.

*Proof.* N = 1, so B1 applies to every p. With B2, b ∈ (p/2)Z \ {0}. Since θ is totally positive, Tr θ > 0 and χ = 4(b² + Tr θ) > p². ∎

**Corollary.** For unimodular Θ_m and F ≠ Q(√2), Q(√3), Q(√6), the only twisted-integral rank-0 class with χ ≤ 6 is the one of Theorem U: b = 0, θ = 3/4, v ∈ Q[Θ_m], r(v) = 12. So rank 0 with unimodular Θ_m never opens Markman's window.

Check (`t_bneq0.py`, lattice families of `p_scan.py`, five m per lattice, both polarisation types). It computes b₀ (the generator of the admissible b, in the normalisation m = 1) exactly, and asserts:
- B1 on every case and every usable p;
- B2 and 2b₀/p ∈ Z on every unimodular case;
- on every 7th case, an explicit γ for b = b₀, the integrality of 2N w₄ − N A∧Λ_A w₄, and its shape 2N b₀Θ₁Θ₂ − 2N e A².

Result (`t_scripts/t_bneq0_out.txt`): everything passes, on 370 + 130 + 130 + 130 + 40 + 40 + 40 cases (D = 2, 5, 3, 6, 13, 21, 33). The unimodular cases give

| D | 2 | 3 | 5 | 6 | 13 | 21 | 33 |
|---|---|---|---|---|---|---|---|
| b₀ | 4 | 6 | 5/2 | 12 | 13/2 | 21/2 | 33/2 |

So on these lattices b₀ = D_F/2 every time. Theorem B proves only the factor p/2. The pattern would give χ > D_F², also for Q(√2), Q(√3), Q(√6); it is not proved.

## 5. What remains open for rank 0

- **Non-unimodular A at primes p | 2N.** R2 and B1 settle all primes p ∤ 2N. At p | 2N the γ-cosets multiply: 32,768 cosets already for Pf = 8. For b, the same argument only gives I N²(2b−4e)² ∈ Z, which allows b of size 1/N. The data show this really happens: I b₀² can be small (for example 25/484 for D = 5 with N = 275, and 16/289 for D = 2 with N = 34), so a bound on χ there must use θ as well. Only the restricted check of §2 has been done.
- **Q(√2), Q(√3), Q(√6)** for b ≠ 0: no usable prime. B2 still gives 2b ∈ Z for unimodular A, so χ ≥ 1 + 4 Tr θ, but this does not exclude χ ≤ 6. (The data give b₀ = D_F/2 there too; see the table in §4.)
- **The semiregularity side** (Perry Thm 6.1) is untouched.

An earlier version of this section quoted, from `t_b0.py`, "I·b₀² ≥ D/8". That script did not rescale b to m = 1, so the statement was wrong; it is withdrawn. After rescaling, D = 5 already gives I·b₀² = 25/484, which is not a multiple of 5/8.

So rank 0 is **not** proved for all lattices. What is proved:
- it is reduced to the primes dividing 2N (R1, R2, B1);
- it is settled completely for unimodular Θ_m (Theorems U and B), except b ≠ 0 over Q(√2), Q(√3), Q(√6). The only small class there is the Q[Θ] class with χ = 6, which cannot satisfy the weak criterion.
