# Referee report 6: the rank argument for the weak condition

Object: Section "The weak condition" of a draft of `p51_paper.tex`, new parts only: subsection "Equivalences
between abelian varieties" (lem:rank, lem:Wtransport, remark), lem:W6 (shortened), proof of thm:weak(b), rem:rk.
The file was being edited during the review. The snapshot I worked from is `snapshot.tex` (not included here) (sha1 53d361a0...);
the new subsection through to the end of the section was unchanged in the live file when I last compared.

## Verdict

**The new argument is correct. No FATAL and no MAJOR finding.** Given (S2), (V), (M), it proves thm:weak(b) without the two
dropped inputs on the categorical trace, and (c) uses nothing that was dropped. There are seven MINOR findings, all of wording,
citation or bookkeeping. M1 and M2 are the ones worth fixing before release.

## Findings

**M1 (MINOR). Contraction convention is not stated where im Xi_E = C^2 ch(E) is asserted.**
Location: definition of Xi^j_E ("contraction in the T-factor and wedge product in the (0,q)-factor") and the sentence before
lem:rank.
Reason: the equality needs beta⊗D to act as ±beta∧iota_D with a sign that does not depend on the degree of the form, i.e. iota_D
an odd derivation of the total exterior algebra. That is what the proof of lem:S1 uses, so the paper is consistent. But "contraction
in the T-factor", applied literally to dzbar_J⊗dz_I, differs by (-1)^{|J|} on the kappa-term, and this does change the rank: for a
line bundle with c_1 of type (1,2,1) on a threefold it gives 6 instead of the correct 3 = dim H^{0,2} (recomputed).
Fix: add "where iota_D is the odd derivation of the exterior algebra H^*(Z,C), as in the proof of Lemma S1".
Related, older text: lem:S1 writes at = sum A_i dz_i and A_i = iota_i at. With iota_i odd and A_i odd, iota_i(A_i dz_i) = -A_i.
Write at = sum dz_i A_i. The identities used are not affected.

**M2 (MINOR). The citation for ev_{Psi E}(Psi_* nu) = ±Psi(ev_E nu) does not literally state it.**
Location: first sentence of the proof of lem:Wtransport (and the same use in lem:Wtwist).
Reason: rem:ident is written for bimodules that induce the identity functor. Its computation does work for any equivalence: on
the glued category of prop:inv, for closed e in X^0(M,N) representing Psi M ≅ N, the arity-one cocycle condition gives
[phi_0(N)] e = e [phi_0(M)], i.e. ev_N(Psi_* nu) = e Psi(ev_M nu) e^{-1}. With prop:inv(a) (Psi_* an isomorphism on HH^2) this
gives equality of the ranks. So the claim follows, by the proof of the remark and not by its statement.
Fix: "by the computation in Remark ident, which holds for any closed e in X^0(M,N) representing an isomorphism Psi M ≅ N".

**M3 (MINOR). "Lemma Wtransport was also checked by computer" says too much.**
Location: remark after lem:Wtransport; item (C16).
Reason: the script tests only the cohomological half (Psi^H C = C Psi^H, and dim C^2 ch). It does not test rk ev_{Psi E} = rk ev_E.
Also, it uses P and not P^{-1}, so its transform is Phi_0^H only up to (-1)^* on Xhat (harmless, (-1)^* preserves C); and
"random classes" are five sparse classes of at most six monomials each.
Fix: "The cohomological half of Lemma Wtransport was also checked ... up to the automorphism -1 of Xhat".

**M4 (MINOR). The source of "single odd degree" is not (M) as tabulated.**
Location: rem:rk.
Reason: the table and (J0) say only that G is a vector bundle up to some shift. The degree (three) is in section 6.5 of the source:
the fibres are dual to groups concentrated in degree 1. The parity is in any case automatic: one non-zero degree gives
r = |1800-120N^2|, and 1800-120N^2 < 0 for N >= 4.
Fix: "By [R51, section 6.5] the cohomology is in degree three", or use the sign argument and say N >= 4.

**M5 (MINOR). Grothendieck-Riemann-Roch is a new ingredient and is not in the list of cited results.**
Location: tab:inputs row "cited"; tab:deps row thm:weak.
Fix: add it to both.

**M6 (MINOR). Two lists of the bundles to which (S2) is applied differ.**
Location: the (S2) item lists O_S, box products and twists; the closing remark lists F_g, V^vee, V', Q', Q, G. The second omits O_S
and V^vee⊠O_S.
Fix: make the closing remark refer to the first list.

**M7 (MINOR). Normalising constant.**
Location: proof of lem:Wtransport, partial transform.
Reason: c is given "up to the normalising constant", but the two displayed identities and their consequences omit it. With the dual
basis and topological normalisation the constant is 1; otherwise a non-zero scalar appears. Only spans are used.
Fix: say "(topological normalisation, so the constant is 1)", or "up to a non-zero constant" in the displays.

## Answers to the questions

1. **im Xi_E = C^2 ch(E): correct** with the convention of M1. C_Z is a totally anticommuting space, cc = 0, so the products
   cc' are the image of wedge^2(H^1(O)+H^0(T)) = HH^2. Components of different q lie in different H^{q,q+2}, so the span in H^* has
   the same dimension as the image in the direct sum. **Normalisation:** S = gamma^p on H^{p,*} takes ch^{Atiyah} to ch^{top},
   commutes with beta∧ and scales iota_D by gamma^{-1}, so S C S^{-1} = C. Correct. A universal sign on the kappa- or pi-term
   changes neither rank.
2. **Partial Fourier-Mukai step: every identity is correct**, with the signs as printed. For c = eps·sum x_i∧xhat_i:
   iota_{dhat_i} e^c = -eps x_i e^c, iota_{d_i} e^c = +eps xhat_i e^c, hence Psi(x_i∧a) = -eps iota_{dhat_i} Psi(a) and
   Psi(iota_{d_i} a) = -eps xhat_i∧Psi(a), in every degree, because e^c is even and the fibre has even real dimension. The types are
   as claimed. "By dimension" is valid: Psi^H is invertible, conjugation by it is injective, and both spaces have dimension
   2 dim(A×B).
3. **Follows**, see M2.
4. **(S2) is applied only to vector bundles.** lem:rank, lem:S1 and lem:W0 are used for Q and G; both are vector bundles, G by (M).
   For general perfect complexes lem:Wtransport asserts only the equality of the two numbers, which does not need (S2). For the twisted
   bundle B, (S2) is not used at all.
5. **Phi_0 is the composite stated**: T(z+a)⊗T'(z) is the pull-back along (a,z) -> (z+a,z), and R Gamma(X, -⊗P^{-1}) is the
   partial transform followed by (-1)^* on Xhat. This matches the source, whose extra shift [4] is harmless. **lem:Wtwist gives (W)
   for B** from (W) for G using only at_{E⊗N} = at_E + n·id, unipotence of e^n, and invariance of the image of ev; no dropped input.
   **Part (c)** uses eq:res, lem:Wproj, and (W) for B on HH^2 of the twisted category, which is the form lem:Wtwist gives. The
   categorical (W) for B, asserted in the earlier version, is no longer needed.
6. **rem:rk is correct.** c_1=0, c_2=15 theta^2 give ch(F_1) = 2 - 15 theta^2 + (225/12) theta^4, and 225/12 = 75/4.
   ch(F_2') = (2-15 theta_A^2) e^{-N theta_S}. The Euler number is 900 - 60N^2 + (900 - 60N^2) = 1800 - 120N^2. Parity: see M4.
7. **No leftover reference** to the dropped inputs: no dangling label or citation in the snapshot, and the categorical trace occurs
   only in the remark that explains why it is not needed. Perry's Remarks 2.3 and 2.5 are described correctly there. The table rows for
   thm:weak and cor:AB match the proofs, apart from M5.

## The project script (q_p51_rank_transport.py)

Rerun: 1.3 s, all assertions pass; 70 for Q, G, B at N = 4, 5, 7; rank G = -120, -1200, -4080 before the shift.
It does test what item (C16) says: the operator identity (with a control that fails on the wrong Hodge type) and the value 70. The
linear test is sound: the 16 stacked target operators are checked to be independent, and membership is tested with one common
combination for all five classes. Limits: see M3. It tests one side only (Xi, not ev), as (C16) itself says.

## What I recomputed, and what I only read

Recomputed, with new code (`check6.py` (not included here), exact arithmetic, 0.1 s, forms as sorted tuples, fibre integral from
the definition):
- the four operator identities with the paper's signs on *every* monomial, for (dim A, dim B) = (0,1), (1,1), (0,2), (1,2), (2,1) and
  both signs of c; a control with exchanged Hodge types fails;
- lem:rank and lem:Wtransport on sums of two line bundles in dimensions 2, 3, 4, with rk ev computed directly from the scalars by
  which HH^2 acts on each summand, on the source and on the transform. The pairs (rk ev, dim C^2 ch) agree on both sides,
  including two cases where (W) *fails* ((2,1) on both sides);
- independence of the normalisation, on one example;
- ranks 8, 12 (F_1) and 6, 10 (F_2'), hence 12 + 8·6 + 10 = 70, and the Euler number at N = 4, 5, 9;
- the convention dependence in M1 (`conv.py` (not included here)).

By hand: items 1, 2, 5, 6 above, and the derivation in M2.

Only read: sections 6.3-6.6 and part of 7.2 of the source manuscript; Theorems A and B of the Huang preprint (arXiv v3; Theorem A is
stated for vector bundles, as the paper says); Perry's Remarks 2.3 and 2.5. Not re-examined: prop:W1, lem:W2, lem:W3, the
constructions (M), and Keller's theorem behind prop:inv(a). The new argument relies on all of them.
