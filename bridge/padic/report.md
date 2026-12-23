*Written by an AI sub-agent (Claude) on 2026-12-23. Not checked by any human mathematician. Nothing here is a verified result.*

# p-adic lifting claim: test report

## Verdict

**TRUE BUT VACUOUS** for the first sentence; **FALSE AS STATED** for the "Hence ... equivalent to algebraising ξ" sentence. The repaired version is a one-line remark, not a result.

1. **The existence of ξ is correct, and holds more generally than claimed.** The hypotheses of Bloch–Esnault–Kerz do line up with OpenAI's Corollary 6.4. In fact the restrictions "p > g + 6" and "p unramified" are unnecessary: Antieau–Mathew–Morrow–Nikolaus, Theorem D (arXiv:2003.12541) proves the same criterion for every p and every complete discretely valued base.
2. **It carries no information beyond Corollary 6.4.** The BEK/AMMN criterion is an *if and only if*. So "ξ₁ lifts to a pro-class" is logically equivalent to "the crystalline class of ξ₁ lies in the Hodge filtration", which here is just "γ₀ is the class of a cycle on A₀" (Cor. 6.4) plus "γ_dR ∈ F^r" (true of any Hodge class). The K-theoretic pro-class is a restatement of Cor. 6.4, not a step towards the Hodge conjecture.
3. **"HC for γ ⟺ ξ algebraises" is not provable for a fixed ξ.** If γ is algebraic, the K-class of a lifted cycle restricts on A₀ to something with the same *crystalline class* as ξ₁, but not necessarily to ξ₁ in K₀(A₀)_Q, and lifts of ξ₁ are not unique. BEK say this themselves (remark (iii), quoted below). The correct equivalence is with the Fontaine–Messing p-adic variational Hodge conjecture for the pair (abelian scheme, γ), in which the formal K-theory step plays no role.
4. **What survives:** "After (CM) and Cor. 6.4, the Hodge conjecture for abelian varieties over Q̄ follows from the Fontaine–Messing p-adic variational Hodge conjecture for abelian schemes at a single good prime, because hypothesis (1) of that conjecture is now a theorem." This is immediate from the two statements. I did not find it written down, but I would expect any expert to regard it as obvious.

My probabilities (pessimistic):

| | probability |
|---|---|
| Repaired statement (section 2) is correct | 85% |
| It is not already written in the literature in this explicit form | 55% |
| An expert would consider it worth a short note | 5% |
| An expert would accept it as one sentence of remark in a longer paper | 40% |

## 1. Hypothesis match

### What OpenAI's corollary gives

Source: `<local clone of openai/math>/preprints/Milnes-rationality-conjecture-for-abelian-varieties-October-7-2026/build/sections/05_reduction.tex`. The cited "Corollary 6.4" is `cor:algebraic-specialization` (section numbering starts with the introduction as Section 1). Verbatim:

> Fix the prime and place as in Theorem [main]. Let A/Q̄ be an abelian variety of dimension d with good reduction A₀/F at w, and let γ ∈ H^{2r}(A(C),Q(r)) be a rational Hodge class, where 0 ≤ r ≤ d. There is one rational algebraic cycle z_γ ∈ CH^r(A₀)_Q such that cl_ℓ(z_γ) = γ_{0,ℓ} (ℓ ≠ p), cl_cris(z_γ) ⊗ 1 = γ_{0,p}. The crystalline equality is in H^{2r}_cris(A₀/W(F))[1/p](r) ⊗_{K₀} C_w. This holds for every prime p, including p = 2.

and, immediately after the proof:

> This conclusion concerns only the special fiber at the fixed place. It neither asserts the Hodge conjecture for arbitrary abelian varieties in characteristic zero nor lifts z_γ to the original generic fiber. The representing cycle is not asserted to be unique modulo rational equivalence, and no comparison between different reduction places is made.

Here F is the residue field of Q̄ at w, an algebraic closure of F_p, and K₀ = Frac W(F). The convention for γ_{0,p} (`01_preliminaries.tex`): "γ_{0,p} denotes de Rham–crystalline specialization extended from K₀ to C_w".

So:
- The cycle is a genuine element of CH^r(A₀)_Q over **F̄_p** (hence over some finite field). It is not "only a class after extension".
- "After extension to the completed field" refers only to the coefficient field in which the *cohomological equality* is checked. It does not break anything: both sides lie in H_cris ⊗_{K₀} K for a finite extension K of K₀ over which γ_dR is defined, and ⊗_K C_w is injective, so the equality already holds over K. (Proved by me here; elementary.)
- Unramifiedness: BEK need the base to be W(k). k = F̄_p is allowed (perfect), so one needs A, its abelian-scheme model and γ_dR to be defined over a field unramified at w. For A over a number field F with good reduction at v, Galois acts on the absolute Hodge classes through a finite quotient that embeds in the ℓ-adic realisation, on which inertia at v acts trivially; so the field of definition of γ is unramified over F at v. (My argument, from memory of Deligne's theorem; not checked against a text.) Hence the claim's hypothesis "p unramified in F, good reduction" does suffice for BEK. With AMMN Theorem D the question disappears.

### The dimension bound

BEK, arXiv:1203.2776, Theorem 1.3 (`thm MainThm` in the arXiv source), verbatim:

> Let k be a perfect field of characteristic p>0, let X/W be smooth projective scheme over W with closed fibre X₁. Assume p>d+6, where d=dim(X₁). Then for ξ₁∈K₀(X₁)_Q the following are equivalent
> (a) we have Φ⁻¹∘ch(ξ₁) ∈ ⊕_r F^r H^{2r}_dR(X/S),
> (b) there is a ξ̂ ∈ (lim_n K₀(X_n))_Q, such that ξ̂|_{X₁} = ξ₁ ∈ K₀(X₁)_Q.

d is the dimension of the special fibre, i.e. the relative dimension. For an abelian scheme it is g, so the bound p > g + 6 is right.

### Which classes, which K₀

The criterion applies to an **arbitrary** element of the whole group K₀(X₁)_Q; the condition is on the total Chern character. No special shape is required. For our use: choose ξ₁ ∈ K₀(A₀)_Q with Chow-valued Chern character equal to z_γ (possible since ch: K₀_Q → CH_Q is an isomorphism); then its crystalline Chern character is cl_cris(z_γ), concentrated in degree 2r, and Φ⁻¹ of it is γ_dR ∈ F^r.

### Which direction

We need (a) ⇒ (b), which is the hard direction of BEK (it uses the motivic pro-complex and the Geisser–Hesselholt–Madsen results). That is fine, it is a theorem; but note the equivalence cuts both ways, see the verdict.

### Stronger replacement for BEK

AMMN, arXiv:2003.12541, Theorem D, verbatim:

> Let X be a proper smooth scheme over O_K. A class x ∈ K₀(X_k; Q) lifts to K₀^cts(X; Q) if and only if ch_crys(x) ∈ ⊕ H^{2i}_crys(X_k; Q_p) is carried by the de Rham-to-crystalline comparison isomorphism to a class in ⊕ Fil^{≥i} H^{2i}_dR(X_K/K).

with K "a complete discretely valued field of characteristic zero with ring of integers O_K, whose residue field k is perfect of characteristic p > 0", and the comment "In [BEK], this result is proved in the case where K=K₀ is absolutely unramified, X arises from a smooth projective scheme, and p > dim(X) + 6." (Their introduction has the typo "d < p + 6".)

**Conclusion of step 1: the hypotheses line up.** The claim is not killed here.

## 2. Repaired statement

**Statement A (existence of the pro-class).** Let A be an abelian variety over Q̄, γ a Hodge class of codimension r on A_C, p any prime and w a place of Q̄ over p at which A has good reduction. Let K ⊂ C_w be a complete discretely valued subfield with residue field k ⊂ F̄_p such that the abelian-scheme model X/O_K, the de Rham class γ_dR ∈ F^r H^{2r}_dR(X_K/K), and the cycle z_γ ∈ CH^r(X_k)_Q are all defined (a finite extension of Q_p suffices). Let ξ₁ ∈ K₀(X_k)_Q be the class with ch(ξ₁) = z_γ. Then ξ₁ lifts to K₀^cts(X; Q) = π₀(lim_n K(X/π^n))_Q, and hence to (lim_n K₀(X/π^n))_Q.

Ingredients:
- z_γ exists with cl_cris(z_γ) = γ_{0,p}: **proved in a source I read** (OpenAI rationality paper, Cor. 6.4, quoted above). It depends on the CM theorem, which the project has axiom-checked in Lean; Cor. 6.4 itself and the CM-transport Cor. 3.4 are **not** Lean-checked as far as I know, and I did not check their proofs.
- γ_dR is defined over a number field and lies in F^r: **assumed** (Deligne's theorem that Hodge classes on abelian varieties are absolute Hodge; from memory).
- γ_{0,p} is the image of γ_dR under the Berthelot–Ogus comparison: **assumed** from OpenAI's stated convention.
- ch_crys(ξ₁) = cl_cris(z_γ) (crystalline Chern classes factor through Chow groups): **assumed**, standard (Gros; Gillet–Messing), from memory.
- The lifting criterion: **proved in a source I read** (AMMN Theorem D; or BEK Theorem 1.3 when K = K₀ and p > g + 6).

**Statement B (what the Hodge conjecture is equivalent to).** With the same notation, the following are equivalent:
(i) γ is algebraic on A_C;
(ii) after possibly enlarging K, there is ξ ∈ K₀(X)_Q with ch_crys(ξ|_{X_k}) = γ_{0,p}.
In (ii), ξ|_{X_k} is homologically equivalent to ξ₁ but need not equal it, and the image of ξ in K₀^cts(X;Q) is *some* lift of ξ|_{X_k}, not necessarily the lift produced in Statement A.

Proof sketch (**by me here**, not checked by anyone). (ii) ⇒ (i): the commutative square of AMMN's introduction (ch on K₀(X;Q) to de Rham, ch_crys on K₀(X_k;Q), bottom arrow the comparison isomorphism) gives ch_dR(ξ_K) = γ_dR in degree 2r, so γ_dR is the de Rham class of a cycle on A_K; spread out over a finitely generated Q̄-algebra inside K and specialise to a Q̄-point to get a cycle on A with de Rham class γ_dR, hence Betti class γ. (i) ⇒ (ii): a cycle Z on A is defined over a finite extension, possibly ramified at w; enlarge K, take the K-class of the closure of Z in the regular scheme X; compatibility of cycle classes with specialisation gives the crystalline class γ_{0,p}.

"Algebraising ξ" therefore has to mean: finding an element of K₀(X)_Q whose image in K₀(X_k)_Q has crystalline Chern character γ_{0,p}. The formal pro-class is not needed to state or prove this, and one is not entitled to fix it in advance. BEK, remark (iii) after Theorem 1.3, verbatim:

> Note, we literally lift the K₀(X₁)_Q class to an element in (lim_n K₀(X_n))_Q, not only its Chern character in crystalline cohomology. One thus should expect that in order to algebraize ξ̂ and in order to obtain the required class over X in Conjecture [p-adic variational Hodge], one might have to move it to another pro-class with the same Chern character.

AMMN say the same: "Since the map K(X) → K^cts(X) is generally not an equivalence, the p-adic deformation problem does not imply Conjecture [Fontaine–Messing]"; and the question "says nothing about the image of the map K₀(X;Q) → K₀(X_k;Q); this (at least up to homological equivalence) is the subject of the far more difficult p-adic variational Hodge conjecture".

**Statement C (the honest remark).** AMMN state the Fontaine–Messing conjecture as: α ∈ H^even_dR(X_K/K) is in the image of ch from K₀(X;Q) iff (1) its crystalline image is in the image of ch_crys from K₀(X_k;Q) and (2) α ∈ ⊕ Fil^{≥i}. For α = γ_dR, (2) is automatic and (1) is Cor. 6.4. Hence: *the Fontaine–Messing conjecture for abelian schemes over p-adic integer rings, at one good prime per abelian variety, implies the Hodge conjecture for abelian varieties.* Before (CM) this implication needed hypothesis (1) as an extra assumption.

## 3. Prior art

- **Milne, arXiv:2612.32557** ("On the Hodge, Tate, and standard conjectures for abelian varieties"; I read the full TeX source). It discusses what (CM) gives: Tate over finite fields, the Hodge standard conjecture, Langlands–Rapoport, rationality of Frobenius classes. It says "The Hodge conjecture for CM abelian varieties is not known to imply the Hodge conjecture for all abelian varieties, but it is evidence for it" and "the category Mot(Q^al) is defined by almost-algebraic cycles". It contains **no** K-theory, no BEK, no Fontaine–Messing, no p-adic variational statement. So Milne does not state Statement C.
- **"Almost-algebraic".** Milne (arXiv:0709.3040, the aside following Theorem `t15` in the TeX source) refers to "almost-algebraic classes in characteristic zero in the sense of Serre 1974, 5.2 and Tate 1994, p. 76". I could not open either. From memory, this means a class whose specialisations are algebraic at almost all primes. If so, it is exactly the first half of the claim (Cor. 6.4 says Hodge classes on abelian varieties are almost-algebraic, in fact at all good primes) and it does **not** contain the K-theoretic half. But since the K-theoretic half is equivalent to the first half by AMMN's iff, nothing is added.
- **OpenAI's own text** already draws the boundary (quoted in section 1): it does not lift z_γ.
- **BEK and AMMN** both frame the Fontaine–Messing conjecture as "deformation + algebraisation" for arbitrary smooth projective X. Neither mentions abelian varieties or the Hodge conjecture for them. Neither could have stated C unconditionally, since they predate (CM).
- arXiv API searches ("p-adic variational Hodge conjecture", "Bloch-Esnault-Kerz", "variational Hodge" + "abelian varieties", "continuous K-theory" + "Hodge class") returned only: Hu 2507.12458, Gregory–Langer 2108.02845, Costa–Sertöz 2003.11037, Binda–Lundemo–Merici–Park 2601.14146, Yang 2109.10723, AMMN. None is about abelian varieties after (CM), judging by titles and the abstracts I saw.
- rStation search (four queries) returned nothing on topic by title. Weak evidence only.
- No other OpenAI preprint in the local clone mentions Bloch–Esnault–Kerz or the variational Hodge conjecture in this context (grep).

I found no source stating C. I rate non-existence at only 55% because the step is immediate, the area is moving weekly, and the search was shallow (see below).

## 4. Sanity check

- **Divisors (r = 1).** BEK's introduction: Berthelot–Ogus "prove the line bundle version of Fontaine–Messing's p-adic variational Hodge conjecture", using Pic(X) ≅ lim Pic(X_n) (Grothendieck existence). So for r = 1 the pro-class does algebraise and Statement B returns "γ is algebraic". Consistent with Lefschetz (1,1). It says nothing Lefschetz (1,1) does not: Cor. 6.4 in codimension one already uses algebraicity of divisor classes on the CM auxiliary variety, so this is circular as a proof.
- **A Weil class on a product of CM elliptic curves.** A is CM, γ is algebraic by (CM) (and classically, being a Lefschetz class). Statement B (i) holds, and ξ can be taken to be the K-class of the closure of the cycle. Consistent, no new content.
- **Non-vacuity.** Statement A is true for every abelian variety, including those where the Hodge conjecture is open, so it is not "true only where the conclusion is known". But where the conclusion is open, its content is exactly Cor. 6.4.
- No numerical or symbolic computation was run: nothing in the statement is computable at this level, and I wrote no scripts.

## 5. What I could not check

Taken from memory, not from a text opened in this session:
- Deligne's theorem (Hodge ⇒ absolute Hodge on abelian varieties), and that the de Rham component is rational over the field of definition of the class.
- My argument that the field of definition of γ is unramified at good primes.
- Compatibility of crystalline Chern classes with the cycle class map (Gros, Gillet–Messing), and of cycle classes with the Berthelot–Ogus comparison in the ramified case.
- That K₀(X_k)_Q ≅ CH*(X_k)_Q via ch (Grothendieck–Riemann–Roch; standard).
- That K₀^cts surjects onto lim K₀ (Milnor sequence; BEK assert the surjection in their introduction, which I did read).
- The meaning of "almost-algebraic" in Serre 1974 §5.2 / Tate 1994 p. 76.
- The spreading-out step in Statement B (ii) ⇒ (i).

Sources I failed to reach or did not read:
- Tate 1994 and Serre 1974 (not reached).
- Emerton, "A p-adic variational Hodge conjecture and modular forms with complex multiplication" (cited by BEK and AMMN; not opened). It may contain remarks on abelian varieties.
- Fontaine–Messing, Berthelot–Ogus, Morrow, Yamashita, Ito, Lazda–Pál, Bhatt: not opened. I checked only titles returned by arXiv searches.
- The published version of BEK (Invent. Math. 2014); I read the arXiv v-latest TeX source, sections 1 only, not the proof.
- AMMN: I read the statements of Theorem D, the theorem labelled `BEKthm`, and the surrounding paragraphs, not the proofs.
- The proofs of OpenAI's Cor. 3.4 (CM transport) and Cor. 6.4: statements and the short proof of 6.4 read; the transport proposition (which uses Kisin–Zhou-type lifting) not checked.
- Milne's earlier "hexagon:2611.00244" version: not looked for.

Two web searches returned nothing useful; the prior-art conclusion rests mainly on the arXiv API and on Milne's report.
