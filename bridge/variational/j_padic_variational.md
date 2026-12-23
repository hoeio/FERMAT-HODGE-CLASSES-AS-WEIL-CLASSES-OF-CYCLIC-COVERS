**VERDICT: DEAD** as a route to the Hodge conjecture. The surviving remark is *correct* (and I can strengthen it from Q̄ to C), but the conjecture it invokes is the same algebraization wall as the complex variational Hodge conjecture, plus an extra p-adic rationality statement that the Hodge conjecture does not need. It has no algebraization mechanism the complex route lacks.

*Written by an AI sub-agent (Claude) on 2026-12-23/24. Not checked by any human mathematician. Nothing here is a verified result. "[opened]" means I read the passage in this session; "[mine]" means my own reasoning; "[memory]" means not retrieved.*

# Line J: the p-adic variational Hodge conjecture of Fontaine–Messing

## 0. Summary

| Question | Answer |
|---|---|
| (1) Statement | Given in §1 from three opened sources. Coefficients must be Q; it is false with Q_p (Lazda–Pál). |
| (2) Is the remark true? | Yes for abelian varieties over Q̄, using only Deligne's absolute Hodge theorem, OpenAI Cor. 6.4, and one good prime. With one more argument [mine] it gives all complex abelian varieties, bypassing complex (V). |
| (3) Known cases | Codimension 1 (Berthelot–Ogus 1983). Graphs of homomorphisms of abelian schemes (BO Thm 3.15) and of automorphisms under infinitesimal Torelli (Lyu–Pan). Codimension g−1 on abelian schemes by a Lefschetz argument [mine]. Nothing else. All post-2020 prismatic/syntomic work treats the deformation half only. |
| (4) Crux | Same wall. Grothendieck existence algebraizes formal *objects*; BEK/AMMN produce a class in continuous K-theory, which is not an object. It is also not p-adic-specific: the same theorem holds over k[[t]] and fails to help there for the same reason. |
| (5) Sweep | Nobody on rStation, hexagonmath or arXiv has combined (CM) with a p-adic variational statement. |

New content of this report, all [mine]: the extension to C (§2.3); the decomposition FM(abelian) ⇔ HC(abelian) + (P) (§2.4); the codimension g−1 case (§3.2); the supersingular-base-point reformulation (§4.4). None of it moves the wall.

## 1. The statement

### 1.1 Three versions I opened

**Bloch–Esnault–Kerz**, arXiv:1203.2776, Conjecture 1.2 [opened, TeX source]. k perfect of characteristic p, W = W(k), K = Frac W, X/W smooth projective, X_1 the special fibre, Φ: H^i_dR(X/W) ≅ H^i_cris(X_1/W) Berthelot's comparison, ch: K_0(X_1) → ⊕ H^{2r}_cris(X_1/W)_K.

> For ξ_1 ∈ K_0(X_1)_Q such that Φ^{-1}∘ch(ξ_1) ∈ ⊕_r F^r H^{2r}_dR(X_K/K), there is a ξ ∈ K_0(X)_Q such that ch(ξ|_{X_1}) = ch(ξ_1) ∈ ⊕_r H^{2r}_cris(X_1/W)_K.

They add: "In fact the conjecture can be stated more generally over any p-adic complete discrete valuation ring with perfect residue field. Note that there is no analog of the absolute Hodge conjecture available over p-adic fields, which would comprise the p-adic variational Hodge conjecture. So its origin is more mysterious than the variational Hodge conjecture in characteristic zero." They attribute it thus: "A p-adic analog ... is suggested by Fontaine-Messing, it is usually called the p-adic variational Hodge conjecture", citing Fontaine–Messing, *p-adic periods and p-adic étale cohomology*, Contemp. Math. 87 (1987), 179–207, with no page.

**Antieau–Mathew–Morrow–Nikolaus**, arXiv:2003.12541, Conjecture 1.x labelled `FMconj` [opened]. K complete discretely valued of characteristic 0, perfect residue field k of characteristic p, X proper smooth over O_K.

> Let α ∈ H^even_dR(X_K/K). Then α belongs to the image of the Chern character from K_0(X; Q) if and only if (1) the image of α under the de Rham-to-crystalline isomorphism in H^even_crys(X_k) ⊗_{W(k)} K belongs to the image of the crystalline Chern character from K_0(X_k; Q) and (2) the class α belongs to ⊕_i Fil^{≥i} H^{2i}_dR(X_K/K).

This is the cleanest form: ramified base allowed, proper rather than projective, statement about a de Rham class on the generic fibre.

**Emerton**, *A p-adic variational Hodge conjecture and modular forms with complex multiplication* (preprint, math.uchicago.edu/~emerton/pdffiles/cm.pdf), Conjecture (2.2) [opened]. X smooth proper over W, cycles with Q coefficients:

> Suppose that Z_0 is a codimension n cycle on the special fibre X_0 of the smooth proper W-scheme X, such that under the isomorphism (2.1) the class c_0 lies in the nth filtered piece of H^{2n}_dR(X,K). Then there is a cycle Z on X which specializes to Z_0.

Emerton's Proposition (2.7) gives the equivalent motivic form: a morphism Z_0: M_0 → M'_0 between special fibres of homological motives with good reduction whose crystalline realization respects the Hodge filtrations lifts to a morphism M → M'.

### 1.2 Points of precision

- **Attribution.** Emerton does not cite Fontaine–Messing; he presents (2.2) as his own ("The author first observed the relation ... some time in 1997", and Mazur independently). BEK and AMMN attribute it to Fontaine–Messing. I could not retrieve Fontaine–Messing 1987, so **whether and where the conjecture is stated there is unverified**.
- **Cycle versus class.** Emerton's wording ("specializes to Z_0") is about the cycle; BEK and AMMN only ask for equality of crystalline Chern characters. BEK remark (iii) and their characteristic-zero counterexample (§4.1) show the class-level form is the right one. In Emerton's applications only the homological-motive form (2.7) is used, which is class-level.
- **Coefficients.** K_0 and CH are tensored with Q; cohomology is K-linear; the hypothesis is on a Q-rational class. The Q is essential: Lazda–Pál, arXiv:1701.05017, abstract [opened]: "we give a counter example to show that the variational Tate conjecture for divisors cannot hold with Q_p-coefficients"; Morrow's acknowledgments record "an error in the first version of the paper, involving line bundles with Q_p-coefficients ... brought to my attention by F. Charles" [opened]. So no purely p-adic-linear method can prove it.
- **Hypotheses.** Good reduction (smooth proper model) is required. Semistable variants exist only for the deformation half (§3.3).
- **Not implied by the Hodge conjecture.** BEK's sentence quoted above. This matters in §2.4.

## 2. The surviving remark

### 2.1 Over Q̄: correct

Let A/Q̄ be an abelian variety, γ ∈ H^{2r}(A(C),Q(r)) a Hodge class.

1. Choose a number field F over which A is defined and a prime v of good reduction. Almost all primes qualify; only **one** is needed. Good reduction everywhere is not needed, so that worry does not bite.
2. Deligne (Hodge ⇒ absolute Hodge on abelian varieties) [memory]: γ has a de Rham component γ_dR ∈ F^r H^{2r}_dR(A/F') for a finite extension F'. Let K be the completion of F' at a place over v, X/O_K the abelian scheme.
3. Hypothesis (2) of the AMMN form holds for α = γ_dR.
4. Hypothesis (1): OpenAI, *Milne's rationality conjecture for abelian varieties* (Oct 7 2026), `cor:algebraic-specialization` [opened in the earlier report; I re-read the introduction, which fixes "a prime p, and a p-adic place w of Q̄" arbitrarily and states the theorem "for every residue characteristic"]. There is z_γ ∈ CH^r(A_0)_Q with cl_cris(z_γ) = γ_{0,p}, the de Rham–crystalline specialization of γ_dR.
5. The conjecture gives ξ ∈ K_0(X;Q) with ch_dR(ξ_K) = γ_dR, so a cycle Z on A_K with de Rham class γ_dR.
6. Z is defined over a finitely generated F'-subalgebra R ⊂ K; its class in H_dR(A_{F'}) ⊗ R is γ_dR ⊗ 1 because R → K is injective; specialize at a closed point of Spec R to get a cycle over a finite extension of F' with de Rham class γ_dR, hence Betti class γ [mine; standard spreading out].

**Not needed:** Honda–Tate, the Tate conjecture over finite fields, any second prime. **Needed:** Deligne's theorem, Cor. 6.4 (which rests on (CM) and Kisin–Zhou), and the conjecture for abelian schemes over possibly ramified O_K (or my unramifiedness argument from the earlier report).

### 2.2 The gap between Q̄ and C is real

"HC for abelian varieties over Q̄ ⇒ HC for abelian varieties over C" is **not formal** [mine]. The algebraic locus in a family T/Q̄ is a countable union of closed Q̄-subvarieties; T(Q̄) is countable, so it can be covered by proper closed subsets and Baire gives nothing. The usual reduction to Q̄ applies the Hodge conjecture to a compactified total space, which is not an abelian variety. Milne, arXiv:2612.32557, paragraph labelled `h15` in the TeX source [opened]: "The Hodge conjecture for CM abelian varieties is not known to imply the Hodge conjecture for all abelian varieties." So §2.1 alone leaves (V) standing.

### 2.3 Over C: the p-adic conjecture reaches it directly [mine]

Claim: the conjecture for all abelian schemes over rings of integers of finite extensions of Q_p (generic fibre not assumed algebraic over Q) implies the Hodge conjecture for all complex abelian varieties.

Sketch. Let A/C, γ Hodge. Descend A to a finitely generated field F ⊂ C; by Deligne γ_dR is defined over a finite extension F'. Spread out to an abelian scheme over S, smooth affine over Z[1/N] with function field F', and γ_dR to a section of F^r of the de Rham bundle.
- (a) γ_dR is horizontal and is everywhere the de Rham component of a Hodge class. At every embedding F' → C the conjugate is a Hodge class (absolute Hodge), so the algebraic section agrees with one of countably many flat rational sections at each point outside a meagre set; by Baire it is flat.
- (b) Pick p ∤ N and a closed point s_0 of S ⊗ F_p. The completed local ring is W(k_0)[[t_1..t_d]]. Because O_{S,s_0} is countable and the zero set of a nonzero convergent power series is nowhere dense, Baire gives a W(k_0)-point x of the residue disc at which O_{S,s_0} → W(k_0) is injective. So F' embeds in K = Frac W(k_0) and A_{F'} ⊗ K has good reduction A_{s_0}.
- (c) Pick an algebraic point y in the same residue disc. A_y is over Q̄, γ_y is Hodge by (a), and Cor. 6.4 gives cl_cris(z) = specialization of γ_dR(y) on A_{s_0}.
- (d) On a residue disc the Berthelot–Ogus comparison is Gauss–Manin parallel transport [memory: BO 1983 §2; Katz], so the horizontal section γ_dR has the same crystalline specialization at x and y. Hypothesis (1) holds at x; (2) holds.
- (e) The conjecture gives a cycle on A_x ⊗ K with class γ_dR; spread out over F' and specialize as in §2.1 step 6, then base change along F' ⊂ C.

Confidence 75%. Steps (a), (d) rest on unretrieved standard facts. This means the p-adic conjecture is strictly stronger than "(CM)+(V)" in reach, which is a warning, not an encouragement: see §2.4.

### 2.4 What the conjecture actually is, for abelian schemes [mine]

For an abelian scheme X/O_K write R^r(A_0) ⊂ H^{2r}_cris(A_0)_K for the Q-span of algebraic classes. By Milne's theorem (arXiv:2612.32557, theorem labelled `h20`, attributed there to Milne 1999 [opened]: "The full Tate conjecture holds for all abelian varieties over finite fields"), R^r ⊗ Q_p is the full space of crystalline Tate classes, so hypothesis (1) is now checkable by linear algebra plus a Q-structure. Then:

> FM for X ⇔ [HC for A_K under any K̄ → C] + (P): every α ∈ R^r(A_0) ∩ Fil^r H^{2r}_dR(A_K) is a Hodge class.

(⇒: a cycle on A_K has a Hodge class. ⇐: HC gives a cycle over a finite extension of K; average over Galois.) When A is defined over a number field F, Fontaine's theory identifies T ∩ Fil^r with the invariants of the decomposition group G_{F_v} in H^{2r}_ét(A_F̄, Q_p(r)) [memory: V^{G_K} = D_cris(V)^{φ=1} ∩ Fil^0], and the Mumford–Tate conjecture (OpenAI preprint "The Mumford–Tate conjecture for abelian varieties", Dec 11 2026 [abstract opened, proof not read]) identifies Hodge ⊗ Q_p with the G_F-invariants. So (P) becomes:

> (P_F): a *rational* Tate class on A_0 fixed by the decomposition group at v is fixed by all of G_F.

(P) is the "p-adic absolute Hodge" statement BEK say is unavailable. It is open in codimension ≥ 2 as far as I can find, it is false with Q_p in place of Q, and the Hodge conjecture does not need it. Restricting FM to the classes we care about (specializations of Hodge classes) removes (P) but leaves a statement **literally equivalent to HC for that class** (Statement B of bridge/padic/report.md). So the remark, though true, is an implication from something stronger to something weaker with the hard part untouched.

## 3. What is known

### 3.1 Codimension 1

Berthelot–Ogus, *F-isocrystals and de Rham cohomology I*, Invent. Math. 72 (1983), Theorem 3.8. I did not open BO; the statement as quoted by Morrow, arXiv:1408.6783, introduction [opened] (note: the task's "1408.0413" is a different paper; Morrow's is 1408.6783):

> Let X be a smooth, proper scheme over a complete discrete valuation ring V of mixed characteristic with perfect residue field k, and let L ∈ Pic(X ×_V k)[1/p]. Then L lifts to Pic(X)[1/p] if and only if its first crystalline Chern class c_1(L) ∈ H^2_crys(X ×_V k) belongs to F^1 H^2_dR(X/V)[1/p].

Mechanism, from BEK's introduction [opened]: obstruction sequence lim Pic(X_n) → Pic(X_1) → H^2(X, pO_X) via the p-adic logarithm, Deligne's idea relating the obstruction to the Hodge level, and "Grothendieck's formal existence theorem gives an algebraization isomorphism Pic(X) ≅ lim Pic(X_n)". Emerton Remark (2.3)(a) [opened] concurs. Morrow's own paper is the **equal characteristic p** analogue (base k[[t_1..t_m]]): proved for divisors (Thm 0.2), and only the infinitesimal K_0 statement in higher codimension (Thm 0.4).

### 3.2 Codimension ≥ 2

- **Graphs of homomorphisms of abelian schemes.** Emerton Remark (2.3)(b) [opened]: "Conjecture (2.2) is also known in the special case when X is the product of abelian varieties A and B, and Z_0 is the graph of a morphism between the special fibres A_0 and B_0 [BO, thm. 3.15] ... a crystalline incarnation of the Serre–Tate deformation theory". Codimension dim B, but this is divisor-level information in disguise.
- **Graphs of automorphisms.** Lyu–Pan, arXiv:1610.03836, abstract [opened]: in mixed characteristic, under an infinitesimal Torelli assumption, an automorphism of the special fibre lifts if its crystalline action preserves the Hodge filtration, "which generalizes a result of Berthelot and Ogus".
- **Codimension g−1 on abelian schemes** [mine]. Let ω be a liftable ample class and Λ the inverse Lefschetz operator; Λ is algebraic on A_K (Lieberman; standard conjecture B for abelian varieties [memory]) and specializes. If α ∈ R^{g-1} ∩ Fil^{g-1} then Λ^{g-2}α ∈ R^1 ∩ Fil^1 is algebraic by BO 3.8 and α = ω^{g-2}·Λ^{g-2}α. So FM holds for abelian schemes of relative dimension ≤ 3, and the first open case is codimension 2 on abelian fourfolds, exactly as for HC.
- **Trivial cases.** Top degree; polynomials in liftable divisor classes.
- **Zero-cycles with finite coefficients** (Kerz–Esnault–Wittenberg, Lüders) [memory, not retrieved]: algebraization results exist but are rationally vacuous.

I found **no** non-trivial case in codimension ≥ 2 for a class not reducible to divisors or morphisms.

### 3.3 Since 2020: reformulation and extension of the deformation half only

| Paper | What it proves (abstracts opened) | Algebraization? |
|---|---|---|
| AMMN 2003.12541, Thm D | BEK's lifting criterion to K_0^cts for all p, ramified O_K, proper smooth | No. "Since the map K(X) → K^cts(X) is generally not an equivalence, the p-adic deformation problem does not imply [FM]"; FM is "far more difficult" |
| Gregory–Langer 2108.02845 | "the deformational part of a p-adic variational Hodge conjecture for varieties with semistable reduction" | No |
| Binda–Lundemo–Merici–Park 2601.14146 | semistable Beilinson fibre square; K-theoretic proof of Yamashita's semistable (1,1) | Codimension 1 only |
| Hu 2507.12458 | K-theory over truncated Witt vectors W_n, "criterion for K-theoretic infinitesimal deformations" | No |
| Bouis–Kundu 2506.09910 | Beilinson–Lichtenbaum for non-A¹-invariant motivic cohomology vs Bhatt–Lurie syntomic cohomology | Reformulates the target group |
| Costa–Sertöz 2003.11037 | uses the obstruction map computationally, "rely on ... Bloch–Esnault–Kerz to interpret our bounds" | Uses necessity only |
| Beilinson 1312.3299 | continuous Goodwillie isomorphism | No |

Bhatt–Morrow–Scholze and Bhatt–Lurie themselves: I did not open them; I found no claim anywhere that they prove a case of FM, and AMMN (which uses them) says explicitly that it does not. **Status: the deformation half is completely solved; the algebraization half has not moved since 1983.**

## 4. The crux: is this a different wall?

No. Four reasons, in decreasing order of certainty.

### 4.1 The decomposition is identical, and so is the counterexample

BEK split both problems the same way: K_0(X) ← lim K_0(X_n) ← K_0(X_1), "algebraization" then "deformation", and say "Unlike for Pic, there is no general approach to the algebraization problem known" [opened]. Their characteristic-zero paper, arXiv:1310.1773 [opened], does the deformation half over k[[t]] for abelian schemes (using the Chow–Künneth decomposition) and then: "By considering a trivial deformation of an abelian surface we show in Appendix B that the map K_0(X) → lim K_0(X_n) cannot be surjective in general." What survives is their Question 1.5:

> Let X/S be an abelian scheme and ℓ>1 an integer. Is the map K_0(X)^{Ψ^{ℓ²}−[ℓ]^*} → lim_n K_0(X_n)^{Ψ^{ℓ²}−[ℓ]^*} surjective after tensoring with Q?

with "A positive answer ... would imply the Hodge conjecture for abelian varieties." The p-adic analogue of Question 1.5 (same eigenspace, O_K in place of k[[t]]) together with AMMN Theorem D would give FM for abelian schemes [mine]. It is the same question with a different base ring. The one genuine p-adic simplification is on the *deformation* side: BEK remark that when Ω¹_k = 0 the lifting is of ξ_1 itself and needs no Chow–Künneth hypothesis; a perfect residue field has Ω¹_k = 0. That half was never the obstacle.

### 4.2 Grothendieck existence does not help, and is not p-adic

Formal GAGA says Coh(X) ≃ lim Coh(X_n) (and likewise for perfect complexes [memory]) for X proper over a complete noetherian local ring. Hence K(X) = K(lim Perf(X_n)). But K^cts(X) = lim K(Perf(X_n)), and K-theory does not commute with the limit. An element of lim K_0(X_n) is a compatible system of *classes*; each class is represented by a bundle E_n, but E_{n+1}|_{X_n} need only equal E_n in K_0, not as a bundle. So there is no formal object to which the existence theorem applies. For Pic the two coincide, which is the whole of codimension 1. Your suspicion is exactly right: the lift is pro-, not coherent.

And the theorem holds verbatim over k[[t]] with char k = 0: BEK's characteristic-zero introduction invokes it for Pic(X) ≅ lim Pic(X_n) [opened]. The complex formal route has the same tool and stalls at the same place.

### 4.3 To lift objects one needs semiregularity, as in the complex case

To get a formal perfect complex one must kill the obstruction in Ext²(E,E ⊗ p^n O/p^{n+1}) at every stage. Its image under the semiregularity (trace) map is the obstruction to ch(E) staying in Fil, which vanishes by hypothesis; the obstruction itself vanishes only if the semiregularity map is injective on it. That is Bloch/Buchweitz–Flenner transplanted. I searched arXiv for semiregularity with p-adic, mixed-characteristic or crystalline in the abstract: **zero hits**. So the p-adic semiregularity theorem is not even written down, and where it would apply it has the same hypothesis that PLAN_I.md records as open for [K:Q] > 2.

### 4.4 What the p-adic side does offer, and why it is not enough [mine]

- **Better base points.** For suitable p the reduction of a Hodge-type Shimura variety should contain supersingular points [memory: non-emptiness of the basic locus, Kisin–Madapusi–Shin and others; basic = supersingular when Frobenius at p acts as complex conjugation on the centre; **not retrieved**]. At a supersingular A_0 ~ E^g every Tate class is a polynomial in divisor classes, and by the rationality theorem the specialization of γ is a Q-polynomial in divisors. So with §2.3 the Hodge conjecture for abelian varieties would follow from: *FM for lifts of supersingular E^g and Lefschetz classes P(D_1,…,D_m) ∈ Fil^r*. The base cycle is explicit, unlike the cycle (CM) provides. But the D_i do not individually lift along the locus in question, and deforming a product of non-liftable divisors is the complex Weil-class problem at a CM point E^g again (Schoen, Markman). Explicit base point, same wall.
- **Density of quasi-canonical lifts.** In Serre–Tate coordinates at an ordinary point the Hodge locus is a formal subtorus [memory: Noot, Moonen] whose torsion points are CM lifts, all isogenous to the canonical lift; γ is algebraic at each by (CM). The cycles are pushforwards under isogenies of unbounded p-power degree. This is the unbounded-degree problem of f3_unbounded.md in p-adic coordinates.
- **Rigid GAGA, perfectoid covers, p-adic uniformization.** All lifts of A_0 share one perfectoid cover lim_[p] A with a varying lattice T_pA [memory, not retrieved]; this is the analogue of C^g/Λ and helps exactly as little.
- **Finite coefficients.** Proper base change makes mod-n statements easy and rationally empty.

I see no mechanism. Probability that the p-adic route contains an algebraization tool absent from the complex route: under 3%.

## 5. Literature sweep

**rStation** (hodge_conjecture, quoted-phrase full-text search, 23–23 Dec 2026). Zero hits: "p-adic variational", "Fontaine-Messing", "Fontaine--Messing", "Bloch-Esnault-Kerz", "crystalline cohomology", "continuous K-theory", "Grothendieck existence", "formal scheme", "syntomic", "prismatic", "Berthelot", "Emerton", "Serre-Tate", "de Rham-Witt". "p-adic": 4 hits (papers 40, 47, 49, 53), none about cycles lifting, by title. "variational Hodge": 21 hits, all complex (Calabi–Yau and K3 families, Bloch semiregularity; e.g. 220, 221, 231, 280). "Morrow": 1 hit (169), unrelated by title. I read titles only.

**hexagonmath.org** (works?q=). Zero hits: "p-adic variational Hodge", "variational Hodge", "Fontaine-Messing", "continuous K-theory". Relevant neighbours, abstracts opened: 2610.00226 (Madapusi, cleaned-up rationality paper: "The key new input are lifting results of Kisin–Zhou"); 2611.00244v3 (Milne's report); 2610.00315 (Bhattacharjee–Bhattacharya, "Dense Algebraic Loci of Hodge Classes": the algebraic locus "is either the whole family or a meagre set", a complex statement); 2612.05894 (Langlands–Rapoport assuming (CM)); 2612.01812 and 2612.01938 (claims that all Hodge classes are absolute Hodge, built on OpenAI's Dec 11 preprints; not assessed, not used). None mentions a p-adic variational statement.

**arXiv** (API). all:"p-adic variational Hodge" returns only Hu 2507.12458, Gregory–Langer 2108.02845, Costa–Sertöz 2003.11037. Date-restricted searches from 1 Oct 2026 for Hodge conjecture + abelian varieties, Hodge classes + reduction, variational Hodge: Broe–Jiang 2611.30237 (Tate conjecture for abelian fourfolds, reduced "to Markman's results on the Hodge conjecture"; no variational step), Kahn–Otsubo 2611.13723, Barbieri-Viale 2612.31454; none relevant. Milne arXiv:2612.32557 [TeX opened]: defines a `Variational Hodge Conjecture` theorem environment in the preamble and never uses it; no Fontaine–Messing, no BEK.

**OpenAI preprint clone** (local, last commit 14 Dec 2026): no preprint on Hodge or abelian varieties mentions Fontaine–Messing, Berthelot–Ogus, Esnault or variational Hodge (grep). The 11 Dec batch (Mumford–Tate for abelian varieties; adelic comparison; p-adic Schanuel) does not address algebraization.

**Answer:** I found nobody who has combined (CM) with a p-adic variational statement since October 2026. Given §2.4 and §4 I think the reason is that it is a one-line implication from an untouched conjecture.

## 6. What I could not check

- Fontaine–Messing 1987: not retrieved; the attribution is BEK's and AMMN's.
- Berthelot–Ogus 1983 Theorems 3.8 and 3.15: quoted via Morrow and Emerton, not opened; the parallel-transport description of the comparison (§2.3 d) is from memory.
- Deligne's absolute Hodge theorem and the horizontality argument (§2.3 a): memory plus my own Baire argument.
- Bhatt–Morrow–Scholze, Bhatt–Lurie, Lyu–Pan (body), Gregory–Langer (body), Lazda–Pál (body): abstracts only.
- Non-emptiness and supersingularity of basic loci; Noot/Moonen linearity; independence of the perfectoid cover from the lift; zero-cycle algebraization results: memory only.
- OpenAI's Mumford–Tate preprint: abstract only; §2.4's reformulation (P_F) depends on it, the equivalence FM ⇔ HC + (P) does not.
- No computation was possible. The only script check is the arithmetic identity n + 4·C(n,2) = C(2n,2) (rank of NS(E_0^n) for supersingular E_0 equals dim H^2), used implicitly in §4.4 for "every Tate class in H^2 is a divisor class"; the higher-degree Lefschetz statement there is from memory.
- The Lefschetz reduction in §3.2 uses algebraicity of Λ for abelian varieties and its compatibility with specialization; standard, not re-derived.

Scratch files: <session scratchpad>/jpadic/ (downloaded sources in dl/, search scripts rs.py and ax.py).
