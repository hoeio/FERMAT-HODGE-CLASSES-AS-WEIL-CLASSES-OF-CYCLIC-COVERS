# Referee report 5 on `p51_paper.tex` (32 pages, 1883 lines)

Date: 31 December 2026. This is an automated review, not a check by a human expert.
Line numbers refer to `p51_paper.tex`. Theorem numbers are those of the compiled PDF.

## Order of reading

1. I read the whole paper and formed the findings below from it.
2. I recomputed what is listed under "What was checked".
3. I compared quotations with the local copies of [R51] v3, Markman's ICM text, Huang and Perry.
4. I then compared the paper sentence by sentence with `p51_comparison_note.tex`.

The earlier reports `p51_referee*.md` were not read before this file was written.

## Verdict

- FATAL: 0. MAJOR: 2. MINOR: 15. TYPO / notation: 3 (item 18 collects several small ones).
- I found no wrong step in a proof. Both MAJOR findings concern hypotheses and dependency claims, which is where the re-assembly was done.
- **Corollary 2.8 follows** from the theorems and the inputs it lists, and the argument is not circular. It works because the corollary assumes (M), which the theorems it cites should assume but do not (finding 1).

## MAJOR

### 1. Theorems 2.4, 2.5, 2.7 and Table 2 omit a hypothesis: the transform of Q must be a vector bundle (part of (M))

Lines 218-229, 235-239, 258-271, 347-350, 1029-1032, 1401-1405, 1647-1653.

- **What is wrong.** Theorem 2.4 assumes only (J1)-(J3), and Theorem 2.7 only (J1), (J2), (P), (TC). Both speak of "the twisted bundle B (the image of Q up to shift)".
- **Why.** For general F_1, F_2' satisfying (J1), (J2), the Orlov transform of F_1 ⊠ F_2' is a complex, not a shifted bundle. Then L = (det G)^{1/r}, r = rk G and the bundle B do not exist as described. That G is a vector bundle of positive rank is input (M) ([R51] §6.5, proved there by stability and relative Serre vanishing for large N).
- **Where the proofs use it.**
  - Prop. 7.2 divides by rk(B).
  - Prop. 7.1 and Theorem 2.5 use B locally free.
  - Section 9 says "It is of Hodge type, since G is a vector bundle" (line 1405).
  - Lemma 9.3 is for bundles.
- **Table 2.** The rows for Theorems 2.4, 2.5 and 2.7 do not mention (M). Only the row for Theorem 2.6 does.
- **A related omission.** Theorem 2.7 never says which F_1, F_2' it is about, although (TC) and (P) are statements about one specific ch(B). F_1 = F_g and F_2' = V^∨ ⊠ M are fixed only for Theorem 2.6 (line 242, "in the following theorem"). Likewise Theorem 2.4 silently uses the special π, B_0, (B_0', π') = -(B_0, π) of §7.3.
- **Effect.** Corollary 2.8 is safe, because it assumes (M) and fixes the bundles. But its proof (lines 1648-1653) never says where (M) enters, so a reader sees an unexplained hypothesis.
- **Fix.** Before Theorem 2.4 add a standing hypothesis, for example: "(J0) u, u' are as in §7.3 and Φ_0(Q)[k] = G is a vector bundle of rank r > 0 for some k". Add it to Theorems 2.4, 2.5, 2.7, to Prop. 7.2 and 9.2, and to Table 2. State in Theorem 2.7 that F_1 = F_g, F_2' = V^∨ ⊠ M. In the proof of the corollary, say that (M) supplies (J0).

### 2. The claim that Theorem 2.2 does not use Section 4 is false

Lines 345 (Table 2: "not Section 4") and 865 ("It does not use Section 4").

- **What is wrong.** The proof of Theorem 2.2 (line 847) cites Remark 5.6 and Lemma 6.1(b),(c), and these use Section 4:
  - Remark 5.6 uses Lemma 4.1, which includes GAGA.
  - Lemma 6.1(c) uses "the gauge step of Proposition 4.4" (which rests on Lemma 4.3) and Lemma 4.1.
  - Lemma 6.1(b) takes its connection from Lemma 4.5.
  - The definition of ev in §3.4 uses Lemma 4.2(c).
- **Why it matters.** Table 2 is offered as "precise bookkeeping" (line 163). An error in Lemma 4.1 or Prop. 4.4 would affect Theorem 2.2, and through (J1) also Theorems 2.3-2.5 and Corollary 2.8. The table says the opposite. GAGA is also missing from this row.
- **Origin.** The sentence is inherited from the note ("It does not use Sections 2-5"). The note's last section, however, lists "the comparison of Sections 2-5" among the inputs of clause (3). That acknowledgement was dropped in the re-assembly.
- **No circularity.** Section 4 does not use Sections 5 or 6.
- **Fix.** Replace by: "uses Lemmas 4.1-4.3, Prop. 4.4 and the formulas of Lemma 4.5 (through Remark 5.6 and Lemma 6.1), and GAGA; it does not use the part of Section 4 on geometric lifts (Lemmas 4.6, 4.8, 4.9 and Prop. 4.7)".

## MINOR

### 3. Table 2 is incomplete or inaccurate in most other rows
Lines 344-351.
- Theorem 2.3: "(J1), (J2)" only. The proof also uses Keller's theorem and Lemma 5.4 (through Lemma 6.1(a), Lemma 5.8 and "as in the proof of Theorem 2.2"), and Künneth for HH.
- Theorem 2.4: also Keller's theorem, Lemma 5.4, Orlov's equivalence, and Theorem 2.3.
- Theorem 2.6: also Illusie / Huybrechts-Thomas (Prop. 8.4), Leray-Hirsch (Lemma 8.11), Keller (Lemma 8.9), and for (c) the existence of the twisted bundle H on the central gerbe. The remark at lines 1383-1394 lists this last item, but the theorem and the table do not.
- Theorem 2.7: also Mukai, Orlov and Keller, through Prop. 7.2.
- Corollary 2.8: "all of the above" is wrong. Theorem 2.1 is not used in its proof.

**Fix.** Complete the rows, or state once that Section 5's machinery (Keller, Lemma 5.4) underlies every result except Theorem 2.1.

### 4. (V) is presented as needed only for clause (1), but it is built into (TC) and (J2)
Lines 281, 318, 320, 326, 1623-1637.
- (TC) is a computation with ch(V) = 2 - 30[pt]. In my recomputation, replacing -30 by -28 makes N_a + N_b no longer kill ch(B).
- The argument for ev_{F_2'}(u') = 0 in (J2) uses c_1(V) = 0, v(V) = (2,0,-30) and dim Ext²(V,V) = 1.
- The corollary is still formally correct, because (TC) and (J2) are assumed. But "If moreover ... (V) hold" suggests that clauses (2) and (3) do not depend on (V).

**Fix.** Say in Table 1 that (TC) and (J2) presuppose the numerical part of (V). Then only "V simple" is extra, and (J2) already contains the simplicity of F_2'.

### 5. Theorem 2.2 has a hypothesis that is not in its statement
Lines 195-199, 864.
- (I1) allows any base (A_2, ⋆_π, d + t²V, -tB_T). The proof needs the module E to live over the *same* curved base as the deformed L^m of formulas (10), (11). The text admits this only after the proof (line 864).
- **Fix.** Add "where the base in (I1) is that of (10), (11) of [R51]".
- Also, L is defined only for X = E^4 (line 96), while Section 2 takes X = E_1 × ... × E_4. Say that L is the product principal polarization.

### 6. (J1) is loosely stated
Lines 208-209.
- "The conclusion of Theorem 2.2 for u" refers to p[O_E] and to the module E of (I1), which do not exist for a general F_1.
- **Fix.** "For every categorical deformation μ of Perf(X) with first-order class u, p(Ob(F_1, μ)) is a single non-zero element, and p∘ev_{F_1} = 0." Add that ev_{F_1}(u) = 0 follows, since Ob is then non-empty. Theorem 2.7 uses exactly this.

### 7. "Consequently (I3) and (I4) hold for F_g exactly as for F" does not follow from the linearisation
Line 1617.
- (I4) does follow for every g.
- (I3) also needs Ext¹(F_g,F_g)_{1,2} = 0 and q∪q = 0 for all q in Ext¹(F_g,F_g). [R51] §6.3 gets these only near g = id, from constancy of the character dimensions and openness of the rank-87 Kodaira-Spencer condition.
- The clause about constant dimensions comes after (I3) in the sentence and is attached only to (I2).
- **Fix.** Reorder the sentence, and restrict (I3) to an open neighbourhood of id.

### 8. Wrong section cited for g in the corollary
Lines 276, 1610.
- "g as in [R51, §6.2]" gives only stability (the open set of §§6.1-6.2). The g for which (I1)-(I4) hold is chosen at the end of §6.3, in the intersection of two open sets.
- **Fix.** Cite §6.3. The conclusion is unaffected, since (I1)-(I4) are assumed.

### 9. L is defined circularly
Lines 1029-1032.
- Φ is defined as Orlov's equivalence *followed by* the twist by L^{-1}, where "L^r = det Φ(Q)". With that Φ, det Φ(Q) is trivial.
- **Fix.** L^r = det G with G = Φ_0(Q)[k], and Φ = (- ⊗ L^{-1}) ∘ Φ_0. The notation Φ_0 appears only at line 1362; introduce it here.

### 10. "Flat second-order lift" is never defined
Lines 228, 238, 279.
- It is the central notion of Theorem 2.4 and of the corollary. Definition 3.3 covers only lifts along ν on X.
- **Fix.** Define it as a χ-twisted coherent sheaf on G restricted to Y_(2), flat over C[t]/t³, with an isomorphism of its reduction with B. It is then locally free. Do the same for first-order lifts.

### 11. The semiregularity theorem is never stated, so the link to Question 11.4 cannot be checked from the paper
Lines 84-87, 284-287.
- Markman's Theorem 2.1 says: if E is semiregular and ch(E) stays of Hodge type over the base, then E extends over a neighbourhood of 0 (with κ(E) for twisted sheaves). The paper only quotes a question about "Theorem 2.1".
- With the theorem stated, the link is one line: an extension over a neighbourhood would restrict to a flat second-order lift, which clause (3) excludes.
- **Fix.** Quote the theorem and add that line. At present the conclusion is attributed only to [R51].

### 12. The abstract and introduction are slightly stronger than what is proved
Lines 50, 55-58, 142, 158-163.
- "Finally we prove the weak semiregularity and Hodge clauses" is unconditional, although clause (1) rests on (T2), a remark stated without proof. The next sentence does say "conditionally". Move the condition into the first sentence.
- "It was recomputed independently for this paper": the recomputation is at two curves and modulo 2^61 - 1, while uniformity in g_2, g_3 was reproduced only with the original code. The introduction says so; the abstract should too.
- Table 1 calls (I2) "exact computer computation" without saying that it is modulo a prime (only line 1720 does).

### 13. Huang's Theorem B is quoted without its Duflo factor
Line 1143.
- The theorem reads: α ⌟ exp(at) = 0 implies D(α) ⌟ v(F) = 0, with D contraction by Td^{1/2}. The inclusion ker ev_E ⊂ ker Ξ_E, as written, is the case Td = 1, but the sentence sits in an item about general Y.
- **Fix.** Add "on an abelian variety".

### 14. Undefined objects
- Line 1034: x_i, y_i, x_i^*, y_i^* are never defined. Their types matter: x_i and y_i^* are of type (1,0), y_i and x_i^* of type (0,1), and θ = Σ x_i ∧ y_i. Without this, "N_a in Hom(H^{1,0}, H^{0,1})" and input (P) cannot be read. In particular the basis is complex, not the integral one.
- Line 1032: λ is not specified. With θ = Σ x_i ∧ y_i one gets B_0 = -15 y_1 ∧ y_2, and this value is what gives the coefficient 15 in N_b.
- Lines 1421-1422: η and κ(G) are used; η is first described at line 1685.
- Lines 1582-1583: η_i and H_i are not defined. [R51] has η_i = -y_i/2x_i and H_i = x_i + u_i D_i η_i, and the needed relation is dH_i = D_iF_i.
- Lines 1640-1642: N is defined only in [R51] (22), as the power of L_S. Table 1 and line 1361 say only "a power".
- Line 260: ξ is used in Theorem 2.7 without a pointer to Prop. 7.2.
- Line 250: (W^cat) is used in Theorem 2.6 but defined at line 1282.

### 15. Table 1 is not complete, although line 290 says it "lists every input used"
- [CRVdB] is used in Lemma 8.3 to identify (W) with condition (1) of [R51]. It is not in the table.
- "No input has been checked by a human expert" (line 293) contradicts "published means a refereed publication" two lines earlier. **Fix.** "None of the computed or argued-here inputs ...".
- Keller's theorem is listed as published, but the item [Keller] is a preprint. The published source is [LVdB].

### 16. The relation between u = (B, 0, π) and u = c(B_0, 0, π) is not stated
Lines 102-103, 205, 415, 897.
- The introduction uses B = (15/2)ι_π(θ²) in the HKR convention of [R51]. The body uses c(B_0, 0, π), whose B-term enters with a minus sign (curvature -tB_0).
- **Fix.** Add one sentence saying that B_0 is the constant form in the class of B_T = -15F_1F_2, that c(B_0, 0, π) is the class called u in [R51], and that the sign is pinned down by ev_F(u) = 0.

### 17. Bibliography comments show unverified entries
Lines 1772-1879.
- Many entries carry source comments such as "from memory" or "not verified online". These ship with the .tex.
- **Fix.** Verify the entries, then remove the comments before posting.

## TYPO / notation

18. Overloaded letters. M is an object, a line bundle on S (line 243), an input group, and O_P(1)^r (line 1547). V is an input, a bundle, a vector field and an open set. π is a bivector, a projection and a structure map. G is a bundle and also a generic object in the description of Φ (line 1030). At minimum rename the line bundle M on S to L_S^N.
19. Line 453: 𝒯(E_0) is not defined; it should be 𝒯_1𝒯_2𝒯_3𝒯_4(E_0). "Reducing to E_0 modulo t" should read "reducing to 𝒯(E_0)".
20. Labels `tab:deps` and `def:curved` are never referenced. The dependency table should be cited in the text.

## Corollary 2.8, rederived

Assume (I1)-(I4) for F_g, (J2), (P), (TC), (M).

1. Theorem 2.2 for F_g gives: p(Ob(F_g, μ)) is one non-zero element for every μ with first-order class u. By Lemma 6.1(c), u = c(B_0, 0, π). With (I4) this is (J1). Since Ob is non-empty, ev_{F_1}(u) = 0.
2. (M) gives a bundle G of rank r > 0, hence L and B with c_1(B) = 0.
3. ev_{F_1}(u) = 0 and (J2) give ev_Q(v) = 0. Prop. 7.2 gives Φ_*v = ±c(0, ξ, 0), with ξ ≠ 0 in the span of N_a, N_b and killing ch(B). By (TC), ξ is a multiple of N_a + N_b, so it kills Λ. By (P), Λ is ample.
4. Prop. 9.2 gives the curve, the family, the gerbe and H, with Kodaira-Spencer class ξ. So (J3) holds. Theorem 2.7 gives clause (2) for B and E.
5. Theorem 2.4 (through Theorem 2.3) and Theorem 2.5 give clause (3) for B and E, for this same family.
6. With (S2), (T1), (T2), (V), Theorem 2.6(b),(c) gives clause (1).

No step uses a later one: (J3) is an output of step 4 and an input of step 5 only, and the proof of Theorem 2.7 does not use the non-vanishing part of (J1). The printed proof is correct but skips step 2.

The corollary's reading of "lift" matches the clauses of [R51]. For Theorem A it is a flat lift on Y_(2). For Theorem B it excludes all perfect complexes, which is stronger than needed.

## What was checked

### Recomputed (own scripts, exact arithmetic; ranks of the loci modulo 2^61 - 1)

Scripts are not included here.

- **Cohomological Orlov transform (TC)**, by direct fibre integration in the exterior algebra (`tc.py`, `j3.py`):
  - N_a + N_b kills ch(B); N_a, N_b and N_a - N_b do not (all four at N = 4, 5 and both signs of the Poincaré class; N_a and N_a + N_b for N = 1,...,12).
  - rank = ±(120N² - 1800).
  - The coefficient -24300000 - 108000N⁴ occurs, up to one factor of r, for every N = 1,...,12.
  - ρ(N_a + N_b)Λ = 0, and this fails for 15θ - θ̂.
- **Linear Hodge loci** (`loci.py`): dimension 23 for ch(B), 36 for Λ, 10 jointly. The value 7 with η was not recomputed.
- **Lemma 6.1(b)**, arity 0 and arity 1, in a free graded algebra for |g| = 0, 1, 2 (`orders.py`), and by hand including arity 2.
- **ch(F)** (`xi.py`): rank Ξ = 12 of 28, with 6 from κ and 6 from (B, π); Ξ¹ injective; the unique B-coefficient killing ch(F) with π = D_1 ∧ D_2 is -15, equal to (15/2)ι_πθ².
- **Sign (P)**, by hand on one elliptic factor: with θ = x ∧ y positive, x^* ∧ y^* is positive on the dual, for either sign of the identification.

### Verified by hand, line by line

- Section 4: Lemmas 4.2-4.6, 4.8, 4.9, Props. 4.4 and 4.7 (gauge formula, star-module change, curvature shift, gluing signs).
- Section 5: Lemmas 5.2-5.4, 5.8, 5.9, including both halves of the Goldman-Millson induction.
- Section 7: the Künneth argument in Theorem 2.3, the coordinate change in Prop. 7.2, the adjunction argument for Theorem 2.5.
- Section 8: Lemmas 8.1, 8.3, 8.6-8.11, Prop. 8.4.
- Section 9: Lemmas 9.1, 9.3, the tangent argument in Prop. 9.2, and part (b) of Theorem 2.7.
- §10: the Γ-character argument for (I4) and the trace argument for (J2).

### Quotations compared with local copies

- Markman: the semiregularity map, ev_E, and Question 11.4 agree. The meaning of (W) is the same throughout the paper.
- [R51]: Theorem 1, the three clauses of Theorems A and B, and the unnumbered further assertions agree.
- Perry, Remarks 2.3 and 2.5, and Huang, Theorem A, agree. Huang, Theorem B: see finding 13.

### Comparison with the note

- The proofs in Sections 4-9 carry over with only cross-references and citations changed. A scripted sentence comparison, which I read through, showed no lemma dropped and no formula altered.
- What changed is the bookkeeping: (M) and (TC) are new names, and (M) was added to Theorem 2.6 and the corollary but not to Theorems 2.4, 2.5, 2.7.
- All \ref and \cite keys resolve. All scripts named in Appendix A exist.

### Only read, not checked

- The large computations (C2)-(C10), (C12), (C15), including Ψ = 40. I compared several claims with the recorded output files (C4, C5 at both curves, C6, C8, C10, C15) and they agree, but I did not rerun them.
- The geometric inputs of [R51] §§6.1-6.5: stability, the companion bundle V, uniform vanishing.
- The cited theorems (Keller, Cattani-Deligne-Kaplan, Gabber-de Jong, SGA, GIT, Mukai, Orlov). (T1) and (T2) are taken from Perry as stated.
