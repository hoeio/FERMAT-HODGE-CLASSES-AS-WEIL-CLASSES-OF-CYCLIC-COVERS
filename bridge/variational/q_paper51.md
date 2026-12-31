# rStation paper 51 (v3, 25 Oct 2026): a negative answer to Markman's Question 11.4? An independent check

## Summary (25 Dec 2026, updated 28 Dec): the part to quote

**The claim.** Paper 51 (cm_symmetry_scout) says that weak image-semiregularity does not suffice to deform a sheaf along with its Hodge classes.
- *Theorem 1.* The bundle F = f*H ⊗ L⁻⁵ on E⁴ (H is the Horrocks–Mumford bundle) satisfies the weak condition and lifts to first order along u = (B,0,π). It has no second-order lift, whatever the first lift and the second ambient coefficient.
- *Theorem A.* The same happens for a twisted bundle on an algebraic family of polarized abelian eightfolds.
- *Theorem B.* The same happens for an ordinary bundle on a projective bundle over an abelian eightfold.

**What we found.** We found no error; §7.2 was only read. The main computations of the paper were redone with our own code and agree. The remaining doubt is conceptual and sits in one group of statements, listed below, which we have not proved.

| | estimate |
|---|---|
| Theorem 1 for geometric deformations | ≈ 88% |
| Theorem 1 as stated (all categorical deformations) | ≈ 87% (was 80%) |
| Theorems A and B, so a negative answer to Question 11.4 as printed | ≈ 80% (was 78%) |

These are subjective. All checks were made by AI instances of one project, so their errors may be correlated. No human mathematician has checked this file.

**The three conceptual points (28 Dec 2026).** §5(3), §6.6 and §7.2 were open until 25 December. A proof of each is now written out in
`p51_comparison_note.tex` (see the last section of this file). One AI instance wrote it and a second one refereed it; no human has checked it.

**Update 30 Dec 2026.** A second AI referee (`p51_referee2.md`) found no error that breaks a proof; all its
required changes are in the note, which now also proves the non-lifting clause of Theorem B (Prop. `prop:B`, via
`R pi_*(- (x) O(-1))` on the Brauer-Severi scheme). Its estimates after the fixes: Theorem main ~95%, abstract
part ~92%, Theorems product/family ~90%, Prop. B ~95% given Theorem family. The symmetry question (does the group behind p act on F_g for the
dense g of paper 51 §6.2?) was **settled positively on 31 Dec**: Γ⋊S_4 acts on the source E^4 and f = (Sym-product)∘q^4 is
invariant, so g∘f is invariant for every g and F_g is linearised (note, item 4).
**Update 31 Dec 2026.** The note (21 pp.) now has a section on the weak condition: clause (1) of Theorems A and B is
proved given Huang's Theorem A (published), Perry 2604.00511 Remarks 2.3/2.5 (preprint; 2.5 has no proof there; needed only for
Theorem A's transport through Orlov's equivalence) and paper 51's constructions §§6.4-7.5. (S1) is now derived from Huang
(`o_scripts/q_p51_s1_from_s2.py`); Theorem B(1) follows from A(1) by a Leray-Hirsch lemma without Perry. Third AI referee:
no wrong step; its fixes applied. Estimates: W1 ~95%, weak (a) ~92%, (b) ~88%, (c) ~92% given (b). Still not treated: the
Hodge clauses (2) and the existence of the first-order lifts in A and B. No human check.
**Update 31 Dec 2026 (later).** New section `sec:hodge`: the Hodge clauses (2) and the first-order lifts of A and B,
given (P) (sign of the dual polarization, checked in `q_p51_sec7.py`), the Orlov-transform computation, Cattani-Deligne-Kaplan,
fine moduli, SGA4 XVI, Gabber-de Jong, GAGA. Paper 51 §7.4's family does lie in the Hodge locus (spelled out, no gap found
in paper 51 after all). Fourth AI referee: no wrong mathematics; fixes applied. Section ~93%. The note (27 pp.) now treats
clauses (1)-(3) of Theorems A and B; not covered: the Q(sqrt-15) action and the rank formula of Theorem A's statement.
Overall 'Q11.4 false as printed' still ~78% (risk: categorical vs geometric deformations, Perry Rem. 2.5). No human check.

**31 Dec 2026 (last update).** Perry's Remarks 2.3 and 2.5 are no longer inputs. New lemma in `p51_paper.tex` (Section 8): for a vector
bundle on an abelian variety, (W) holds iff rk ev_E = dim C^2 ch(E), where C is spanned by the operators beta^ (beta in H^{0,1}) and
i_D (D in H^0(T)); both numbers are preserved by automorphisms, line-bundle twists, shifts and partial Fourier-Mukai transforms. So
clause (1) of Theorems A and B rests only on Huang's Theorem A (published) and paper 51's constructions. Exact check:
`o_scripts/q_p51_rank_transport.py` (70 for Q, G and B; controls fail as they should). The rank formula r = 120N^2 - 1800 is now also
proved, given those constructions. Separate AI reviews: `p51_referee5.md` (whole paper: 0 fatal, 2 major, both about stated hypotheses
and the dependency table, fixed) and `p51_referee6.md` (the new lemma: correct, minor points fixed). Bibliography checked against
online sources: `p51_bibcheck.md`. Estimate for 'Q11.4 false as printed': ~80%; the main remaining risk is the comparison of
categorical with geometric deformations. No human check.

**What is open.**
1. A human check of the note.
2. The inputs of the note that were reviewed only by AI: §6.3 for general g, stability (§6.2), the existence of the family (§7.4).
3. The Q(sqrt-15)-action asserted in Theorem A (outside its numbered clauses) is not proved in the paper draft.

**What is settled, in the model.**
- The second obstruction is non-zero at the curves (g₂,g₃) = (4,1) and (2,3), with Ψ = 40 at both.
- It is also non-zero for F_g at a random diagonal g, as §6.3 needs.
- The weak condition for F holds: evaluation on HH²(X) has rank 12 and kernel 16, computed on the cochains at three choices of g. The constant 15 comes out of that computation.
- The companion bundle V of §6.4 exists. An explicit one is given by five general sections of O(1,1), which is simpler than the argument in the paper.
- The Hodge conditions of §7.3–7.4 hold at finite distance along the curve, not only to first order.

**What it would mean.** If the paper is right, the weak condition alone cannot be used to transport objects, for example towards Weil classes. This says nothing against the algebraicity of Hodge classes and does not bear on the Hodge conjecture itself.

**How to read the table.** "Independent" means re-implemented by another AI instance of this project with its own code. It does not mean a human check. Percentages near 100 are *in-model*: they say that the computation in the Thom–Whitney model is right, and nothing about §5(3). Computations are modulo 2⁶¹−1 or over Q, at the curves named.

**How to read the rest of the file.** The sections after the table are in the order they were written. Estimates in them are those of their date; where they differ from this summary, the summary holds.

| claim | status | evidence | confidence |
|---|---|---|---|
| rank Ξ = 12/28, ker 16, u ∈ ker Ξ, B = (15/2)ι_πθ² | **independent** | `q_paper51_xi.py` | ≈100% |
| HM line complex: qp = 0, d² = 0, ranks (2,8,5), (rk,c₁,c₂) = (2,5,10), ch = e^{±sθ} | **independent** | `q_p51_hm.py`, `q_paper51_xi.py` | ≈100% |
| weak equality ker ev_F = Ann ch(F) (paper 50) | **independent** on the cochains (rank 12, kernel 16, at id, a random torus element and a random dense g), and the proof re-derived | `q_p51_sec66.py`, `q_paper51_xi.py` | ≈99% |
| curvature identity (10) mod t³ | **independent** | `q_p51_curvature.py`; b = 14 variant `q_p51_curvature_b.py` | ≈100% |
| first-order HKR class of the TW deformation = (B,0,π), components apart | **independent** | `q_p51_hkr.py` (str class 2(b−15)[F₁F₂]), `q_p51_sigma.py`, `q_p51_curvature_b.py` | ≈95% |
| first lift D₀Q₁ = −O₁ (13 coefficients, 80,001 monomials) | **independent** | `q_p51_firstlift.py` | ≈100% |
| second curvature P_D O₂ at (4,1) = paper's reference | **independent**, single run (6867 s; not re-run by a second instance — Hodge5's rerun hit the 2-h job limit) | `q_p51_second.py` (IDENTICAL, 2705 monomials) | ≈99% |
| transferred invariant complex 354/2215/2880/1000, D_P² = 0, rank 1818, H² = 62, Ψ ⟂ boundaries, [P_D O₂] ≠ 0 (Ψ = 40) | **independent** | `q_p51_boundary.py` (controls fire) | ≈100% at (4,1) |
| Ψ = 40 uniformly over Q[g₂,g₃] | **reproduced** (whole family) + **independent at a second point** (2,3): Ψ = 40, 2468 coefficients differ from (4,1); Q, hence D_P, the boundaries and Ψ ⟂ B², are curve-independent (Hodge5: same hash); (2,3) cochain checked: D_P-cocycle, rank 1818 → 1819, Ψ ⟂ all boundary columns | their `reproduce.py --full`; `q_p51_second_curve23_output.txt` | 97% |
| §2(a) isomorphic lifts give the same class | **independent, strong** | `q_p51_gauge.py odd:*` (12 σ-odd gauges, 11 with non-zero exact projected change, Ψ = 0; control fires); full-level exactness `q_p51_gauge_exact.py` | ≈97% |
| §2(b) Ext¹_{1,2}(F,F) = 0 | **independent** | `q_p51_ext1.py` (rank 640/640) | ≈100% |
| §2(c) Yoneda squares vanish (Ext¹ = 87, spanned by family tangents) | **independent** | `q_p51_ext1_all.py` (Ext¹ per character 79/2/2/2/2, rest 0; 88 transferred tangents D_P-closed, span 87 in every character) | ≈97% at (4,1) |
| order-t² curved A∞ relations of the TW category | reproduced (their category controls) + indirect (cocycle check of P_D O₂; exact full-level gauge identity δO₂ = −D₀Y) | `q_p51_boundary.py`, `q_p51_gauge_exact.py` | **97%** (24 Dec, night: modules, Leibniz rule, (10), (11) checked directly in all form degrees, `q_p51_modules.py`) |
| §5(2) gauge to (⋆_π, ∂̄+t²W, −tB₀); W Γ-invariant | gauge by tα **independent** in a local model; W by `q_p51_vgamma.py`; existence of α, Z in the common resolution: reading | `q_p51_sec5_compare.py` (A), `q_p51_vgamma.py` | 88% |
| **§5(3) curved modules = deformed perfect objects; comparison (14) — the main open risk** | **reading only** for the comparison with Perf (sources read, see end); identity (14) **independent** in a local model; in-model (14) tested **strongly** (σ-odd gauges) | `q_p51_sec5_compare.py` (B), `q_p51_gauge.py odd:*`; geometric case written out in `p51_comparison_note.tex` (draft) | **93%** for geometric deformations; 85% for abstract categorical ones |
| must-pass: F along polarized κ_s (known to lift) | **independent, weak pass** (cochain ≡ 0; κ_a control fires) | `q_p51_kappa1.py`, `q_p51_kappa2.py` | — |
| must-pass: κ_s + family tangent ε (13 directions), and Q₁ + (88 family tangents) | **independent, weak pass** (projected / in-sector change ≡ 0; detection control fires) | `q_p51_kappa_eps.py`, `q_p51_lift_change.py` | — |
| §6.1 unstable planes of H have codimension ≥ 4 in Gr(3,5) | **independent** | `q_p51_sec6_planes.py` | ≈98% |
| §6.6 weak equality for Q and G at the level of ranks (70 = 12 + 48 + 10) | **independent** | `q_p51_sec67_orlov.py`, `q_p51_sec66.py` | ≈98% |
| §6.3 persistence: first lift, Ext¹ = 87 by character, and non-zero second obstruction at a random g ≠ id | **independent**, in-model (hand review of the text + computation at a second g) | `q_p51_sec63.py` | 97% (in-model; §5 not included) |
| §6.4–6.5 companion V, vanishing (21), Orlov image G[1] | hand review, no gap; (21), Ext = (1,122,1) and an explicit V **independent** at sample points; uniform N₀ by argument only | `q_p51_sec64.py`, `q_p51_sec67_orlov.py` | 97% |
| §6.6 projection of the obstruction to Ext²(F₁,F₁)^Γ ⊗ C | hand review; Künneth bookkeeping has no gap; two inputs open (see the §6.6 section) | — | 90% |
| §6.2 stability | re-derived by hand; Ext⁰ = 1 and h⁰(V ⊗ L⁻¹) = 0 checked at sample points | `q_p51_sec64.py`, `q_p51_sec67_orlov.py` | 93% |
| §7.2–7.3 u ⊞ u* ↦ (b,ξ,0), b′ = 0, ξ⌟κ(G) = 0, NΛ = 0, ηN = Nη | **independent** (cohomological) | `q_p51_sec67_orlov.py` | ≈97% |
| §7.1 period lemma, §7.3 polarization Λ and split Weil type | hand review + **independent** numerical test on a lattice at finite t | `q_p51_sec7.py`, `q_p51_sec67_orlov.py` | 98% |
| §7.4 algebraic base (CDK) and gerbe extension, §7.5 Lemma 6 and Brauer–Severi | hand review against the cited sources; linear Hodge locus computed | `q_p51_sec7.py` | 96%, given §7.2 |
| §7.2 Morita transport of the lifting problem; twisted family has class (0,ξ,0) | reading only, **open** | — | 85% |

## First verdict (23–24 Dec 2026; superseded by the summary)

Answer to Hodge5, 23 Dec 2026. Script: `o_scripts/q_paper51_xi.py`, with output in `q_paper51_xi_output.txt` (exit 0).


- **(a) Consistent.** For ch(F) = e^{sθ} + e^{−sθ} with s² = −15 on E⁴:
  - rank Ξ = **12 / 28** and ker Ξ = 16; ker → ∧²T has rank 6, as for every secant class.
  - The paper's tangent u = (B, 0, π) with π = D₁∧D₂ lies in ker Ξ. It is the unique kernel vector with H¹(T) part 0 and bivector part π, and its gerby part is 15·dz̄₁∧dz̄₂. This matches the paper's (3), B = (15/2)ι_πθ², and B–B's (d/2·π⌟t², 0, π) with d = 15.
  - Paper 50 Thm 1 states rank c² = 12. Same number.
- **(b) The obstruction is a finite exact computation, and every input is supplied.** The supplement is public (MIT; `/api/v1/papers/hodge_conjecture_51/versions/3/supplement`, 50 files, 418 KB). It contains:
  - the HM line complex generator;
  - the Thom–Whitney (TW) cochain model on the Kummer charts;
  - the curved Moyal-plus-gerbe operations (10)–(12);
  - the 13-coefficient first lift;
  - the boundary space;
  - the symbolic second curvature over Q[g₂, g₃];
  - the 21-term certificate with pairing 40.

  Status (updated 24 Dec):
  - The **first order is verified independently** in my own re-implementation (§2(i)). The counts match the paper exactly, and D₀Q₁ = −O₁ holds exactly.
  - The **second order is reproduced** with their code after the user approved it in this session (§2(ii)): boundary rank 1818, all 2215 columns annihilated, pairing **40**.
  - **The second curvature is now also recomputed independently** at (g₂, g₃) = (4,1), modulo 2⁶¹−1, in my own code (`q_p51_second.py`, 6867 s, exit 0). My projected P_D O₂ agrees with the paper's published `reference_numeric_4_1.json` entry by entry (80 entries, 2705 monomials), and Ψ(P_D O₂) = 40. The pruning is my own re-derivation, and it is controlled against the unpruned projection on the small terms. **The pruning is provably safe (24 Dec, checked with Hodge5).** The facts used are verified in code: Q has x-exponents in {0,1}, no y, no du, u-powers ≥ 0, and k = p − 2y ∈ [−5,3]. h and P never change x-exponents. Each later step of the series is h (removes one du) then [Q,−] (adds no du, raises each n_j by at most 1, creates no y²). So at most q steps remain and n_j never decreases. Final representatives need 0 ≤ n ≤ k ≤ 3 (no du) or −5 ≤ k < n < 0 (du). So a monomial with n_j > 3 or n_j < −q−4 is dead. A monomial with u_j^a, a > 0, and no du_j is dead too: proj1 kills it, hom1 skips it, and nothing restores du_j. The rule drops n_j > 3, n_j < −q−5, and u-without-du, a subset of the dead monomials. Direct check: on the 305,947-monomial gauge input below, the pruned and the fully unpruned P_D agree exactly (`q_p51_gauge_unpruned.py`). So Ψ = 40 holds for the exact, unpruned transfer of my O₂, which is identical to the paper's.
  - **The boundary side is now also independent** (`q_p51_boundary.py`, 8 s, exit 0):
    - I built the Γ ⋊ (S₂×S₂)-invariant transferred complex in degrees 0–3 from my own harmonic representatives and contraction. Its dimensions are 354 / 2215 (2205 + 10 top-row) / 2880 / 1000, exactly the paper's.
    - D_P² = 0.
    - rank D_P¹ = **1818**, dim Z² = **1880**, so **dim H² = 62**.
    - Ψ kills all **2215** boundary columns.
    - P_D O₂ is a D_P-cocycle with Ψ = 40. So **[P_D O₂] ≠ 0 in H²**, at (4,1), entirely in my own code.
    - Controls fire as they must: raising any one of the 7 φ-weights by 1 makes Ψ non-zero on 5–18 boundary columns, and perturbing P_D O₂ by a basis element breaks the cocycle condition.
    - The single entries give φ₍₁₂,₁₎ = −4 = −g₂g₃ (the paper's earlier one-entry witness, which also kills all boundaries), φ₍₂₆,₁₎ = 141/4 and φ₍₁₈,₀₎ = −67/4.
    - D_P is independent of (g₂, g₃), because no derivative enters it. So boundary annihilation holds for every curve, and only the value 40 is (4,1)-specific.

  So the arithmetic of paper 51 now stands as follows. At (g₂,g₃) = (4,1), everything from the HM complex to the non-zero class [P_D O₂] ∈ H² is checked independently. Only the symbolic Q[g₂,g₃] uniformity (the value 40 at *every* curve) is reproduced and not independent. What remains open is conceptual (§2(iii)).
- **(c)** Paper 51 does not use paper 37. It depends on paper 50 for three things:
  1. the weak equality ker ev_F = Ann ch(F);
  2. the perfect Orlov transform;
  3. injectivity of the tangent map of translations and flat twists (§2, (7)–(8)).

  Item 1 is the substantial one. It needs ev_F = 0 on all 16 kernel directions: in B–B's form, v⌟At(F) = 0 for the 10 polarized directions, and At(F)² = −15θ²·id_F. I have not re-derived it.

## 1. Details of (a)

ch(F) is rational: (2, 0, −15θ², 0, (225/12)θ⁴), i.e. coefficients a_k = s^k + (−s)^k = (2, 0, −30, 0, 450) in the basis θ^k/k!.

Hand check, now also confirmed in exact arithmetic: the line complex with weights (−5, −3, −1, 1) and ranks (2, 10, 15, 5) gives Σ(−1)^i r_i e^{w_iθ} = 2e^{−5θ} − 10e^{−3θ} + 15e^{−θ} − 5e^{θ}. Its coefficients in the basis θ^k/k!, for k = 0, …, 4, are (2, 0, −30, 0, 450). So the line complex has the stated ch(F).

F is locally free, so the local (node or curve) test of `q_weak_criterion.md` §6–7 is silent. Nothing local contradicts the weak equality.

## 2. The three kinds of evidence, kept apart

### (i) Verified independently, in my own code (no supplement code run)

| item | script | result |
|---|---|---|
| rank Ξ = 12, ker 16, u = (B, 0, π) ∈ ker Ξ, gerby part 15·dz̄₁dz̄₂ | `q_paper51_xi.py` | exit 0 |
| ch of the line complex (−5,−3,−1,1; 2,10,15,5) = e^{sθ} + e^{−sθ} | `q_paper51_xi.py` | exit 0 |
| eq. (10): A² = L_{t(m²+15)F₁F₂} + R_{tB_T} mod t³, with generic η_i(z_i) | `q_p51_curvature.py` | exit 0; controls fail as they should |
| HM line complex built from the HM monad: q p = 0, d² = 0, pointwise ranks (2,8,5), (rk, c₁, c₂) = (2,5,10) | `q_p51_hm.py` | exit 0 |
| first-order equation D₀Q₁ = −O₁ at (g₂, g₃) = (4,1) | `q_p51_firstlift.py` | exit 0: **holds exactly**; control fails |
| second curvature: P_D O₂ at (4,1), mod 2⁶¹−1, from O₂ = d₂Q + d₁Q₁ + μ₁(Q,Q₁) + μ₁(Q₁,Q) + μ₂(Q,Q) + Q₁², with my own pruning (control: pruned = unpruned on the small terms) | `q_p51_second.py` | exit 0 (6867 s): **IDENTICAL** to the paper's reference (80 entries, 2705 monomials); Ψ = 40 |
| transferred invariant complex, degrees 0–3: dims 354/2215/2880/1000, D_P² = 0, rank D_P¹ = 1818, H² = 62; Ψ kills all 2215 boundaries; P_D O₂ is a cocycle with Ψ = 40; perturbation controls fire | `q_p51_boundary.py` | exit 0 (8 s) |

The curvature identity (10) holds as a structural identity of the covariant Moyal module. It does not depend on the Kummer η. Its 0-form test is the non-vacuous one, and the two controls (constant 14 in place of 15; V dropped) fail.

The HM complex is my own construction. I chose a different quotient basis of the 15-dimensional term (left kernel of p, with U = Rᵀ(RRᵀ)⁻¹). Any such choice is conjugate to the paper's by a constant matrix on the 15-block, which leaves the 2- and 5-blocks alone. So the paper's first-lift ansatz C (Hom from the 5-term to the 2-term) is unaffected.

**First order, in my own code** (`q_p51_firstlift.py`). I rebuilt the TW model from the text of §3 and read their `tw_elliptic.py` only for conventions:
- cochains, the derivations D_j with y-reduction at (g₂, g₃) = (4, 1), d, the covariant derivative, and the pair-averaged contraction. The identity dh + hd = 1 − P is checked on 60 random regular monomials.
- Q is built from my HM complex through the elementary symmetric functions e_k(x₁, …, x₄).
- O₁ = diag(m² + 15)F₁F₂ + d₁Q + μ₁(Q, Q), and D₀ = d + [Q, −].

Results:
- O₁ has 132 entries and 952 monomials, the same as the paper's report, and D₀O₁ = 0.
- With the paper's 13 coefficients, Q₁ = (1 + hδ)⁻¹(C − hO₁) has **859 entries and 80,001 monomials, the same as the paper**.
- **D₀Q₁ + O₁ = 0 exactly**, and every endpoint-regularity condition holds.
- Control: changing one coefficient from 2 to 1 breaks the equation.

So, in this model, F lifts to first order along u = (B, 0, π). That is the gerby-direction case of paper 50's weak equality, for π = D₁∧D₂.

### (ii) Reproduced by running their code (user-approved in this session, 24 Dec)

Safety read of all 27 code files:
- imports are only the standard library, flint, sympy and the supplement's own modules;
- files are written only under the supplement's own `results/`;
- `subprocess` runs only its own scripts (Singular is used only by `--surface`, which was not run);
- the pickles are intermediates it generates itself;
- there is no network access.

Run: Python 3.12 in a scratch venv (python-flint 0.9.0, sympy 1.14.0), `-E -s`, from a separate working directory, under `timeout`, one process, with a few hundred MB of memory. Command: `reproduce.py --full --cohomology`, **exit 0 in 218 s**. The log is copied to `o_scripts/p51_supplement_run_full.log`. It reports:
- the first lift reconstructed and verified (859 entries, 80,001 monomials);
- the boundary space with rank **1818** and cocycle space 1880, so the target has dimension 62;
- the second curvature over Q[g₂, g₃] recomputed, with the Q₁² stage generating 123,373,850 raw parameter monomials, and all six coefficient cocycles closed;
- **all 2215 boundary columns annihilated by the 21-term witness, with constant pairing 40**;
- Ext¹(F, F) by flip character: 79 + 4·2, with the {1,2} character absent;
- the Kodaira–Spencer rank of 79.

This is reproduction with their code. It is not an independent check of the second order.

### (iii) Conceptual, untested; assessed by reading only, with confidence

1. **Paper 50's weak equality** ker ev_F = Ann ch(F) on all 16 directions. *Revised 24 Dec, after reading paper 50 v1 §§2–4 (rStation `hodge_conjecture_50`): confidence 92%, up from 65%.* The 65% came from not having read paper 50. Its proof is short and elementary, and I re-derived each step:
   - **The 10 polarized directions (κ⌟θ = 0).** On any small polarized family, R^i p_*L² = 0 for i > 0, so the five sections of L² lift. Base-point-freeness is an open condition, so f lifts to a relative morphism to the fixed P⁴, and F = f*H ⊗ L⁻⁵ deforms. Hence κ⌟At(F) = 0. This is geometric and unconditional.
   - **The 6 bivector directions.** det F ≅ O and F has rank 2, so the traceless (1,1) curvature satisfies A∧A = ½ tr(A∧A)·I (sl₂ Cayley–Hamilton; the entries are even forms and commute). So At(F)² = ch₂(F)·id = −15θ²·id. With Huang's HKR formula ev = B·I + κ⌟At + ½π⌟At², the choice B = (15/2)π⌟θ² cancels.
   - **Ann ch(F) is 16-dimensional and splits as 10 + 6** (paper 50, Lemma 4). This matches my rank Ξ = 12/28, ker 16 in (i).
   - The remaining 8% covers sign and normalization conventions in Huang's Theorems A and B, which I have not re-read.

   My own first lift along π = D₁∧D₂ in (i) is now best seen as an independent check that the TW model reproduces this first-order statement. It is not needed for item 1. (F is S₄-symmetric, so π = D₁∧D₂ is representative of the 6 bivector directions.)
2. **§2, independence from the choice of first lift.** The argument is a flip-character one. It uses Ext¹(F,F) = C⁷⁹ ⊕ ⊕(C²)_{i}, with no {1,2} character, together with q∪q = 0 from 79 + 8 unobstructed directions. The logic is sound if (7) is right, and (7) rests on projective Ext computations with a non-trivial d₅ that I have not redone. *Confidence: 75%.* *Revised 24 Dec: 85%.* Ext¹_{1,2}(F,F) = 0 is now verified independently (`q_p51_ext1.py`, D_P rank 640/640). *Revised again 24 Dec (late): 92%.* Isomorphic lifts are now tested strongly (σ-odd gauges). Ext¹ = 87 by character, with the 88 family tangents spanning it, is independent (`q_p51_ext1_all.py`), so the Yoneda squares vanish. Remaining: only the reading of (7)'s projective d₅ argument, now confirmed numerically at (4,1). See the gauge/§2 paragraph below.
3. **§5, the algebraic TW curved model versus actual categorical deformations** (Lowen; Lowen–Van den Bergh). The model uses a non-constant gerbe representative B_T and the vector correction V, and declares the hull of odd line powers to be an enhancement of Perf(X) while explicitly not using R Γ(O)-modules. The comparison is a common cubical TW resolution with Dolbeault forms. It is plausible but it is the least checkable step. *Confidence: 60% → 65% after reading §5 in full → 70% after the first-order HKR class check below (24 Dec).*

   The argument has three steps:
   - In the common Dolbeault-TW resolution, gauge by tα with dα = B_T − B₀. Then gauge away V′ − W by exp(±t²Z). The base becomes (⋆_π, ∂̄ + t²W, −tB₀).
   - W is Γ-invariant, so it lies in the four diagonal KS directions, which evaluate to 0 on F. The invariant obstruction is therefore that of the linear Moyal/constant-gerbe path.
   - Obstructions of quasi-isomorphic first-order objects agree by (14), D₀r = O_G g₀ − g₀O_E.

   Each step is standard in shape. My curvature check (10) mod t³ is the one piece of it verified by computation. The rest (local holomorphic Moyal frames, idempotent lifting, the Lowen–Van den Bergh comparison) is read, not checked.
4. **§§6–7, the passage to Theorems A and B.** *Read in full on 24 Dec; confidence 75% then; superseded by the last section.* I found no gap. Step by step:
   - §6.1–6.2: generic g ∈ PGL₅ makes every plane restriction stable. The proof uses the unstable-plane locus (codim 4 in Gr(3,5), by a Gröbner basis I did not rerun), the splitting (17)/(19) and the invariant NS = Zθ_A.
   - §6.3: the obstruction persists on an open set containing g = id. It is a regular section of the invariant Ext² bundle, with pairing 40 at the identity.
   - §6.4–6.5: a companion V off the 4-dimensional translation/flat image in the 120-dimensional fixed-determinant moduli. Uniform index-one vanishing makes Φ(F₁ ⊠ F₂^∨) = G[1] a vector bundle.
   - §6.6: Künneth bookkeeping. The Γ-invariant projection of the obstruction of Q to Ext²(F₁,F₁) ⊗ Ext⁰ is the source obstruction. Mixed and second-factor terms land in other Künneth summands. The Γ-invariant HH²(X) consists of the 4 diagonal KS directions, which evaluate to 0, so the second ambient coefficient cannot cancel it.
   - §7.1–7.4: the weight-one period lemma, then b′ = 0 from c₁(ℬ) = 0. NΛ = 0 for Λ = 15θ + θ̂, which I checked from (32). The Hodge locus is a linear graph-chart slice, algebraic by Cattani–Deligne–Kaplan. The μ_r-gerbe extends after a finite étale cover.
   - §7.5: Gabber gives an Azumaya bundle, and a relative Brauer–Severi variety follows. Lemma 6 (a fully faithful F with right adjoint R preserves weak image-semiregularity) is a clean whiskering argument, and R(E₂) would give a twisted second-order lift.

   The two places where I would look hardest are (a) the §6.6 claim that, for an *arbitrary* second-order categorical deformation of X × X with first class (26), the obstruction of Q projects to the factor obstruction; and (b) the Morita transport of the deformation problem in §7.2. Both are routine in shape. Neither is checked by any computation here.

   **Consequence for our project.** If paper 51 holds, weak image-semiregularity (Q11.4) does *not* suffice to transport an object, even for vector bundles whose ch stays Hodge along an algebraic family. A route to Weil classes that stops at rank ev = rank Ξ (e.g. our O_Z with rank 112) would then need either full semiregularity or a separate argument that the specific higher obstructions vanish.

Overall (revised 24 Dec, after the independent arithmetic and the reading of paper 50 and §§5–7):
- that Theorem 1 holds, i.e. the categorical second-order obstruction along u = (B,0,π) is real: about **70%** (raised after the first-order class check);
- that Theorems A and B hold, i.e. Q11.4 is negative as printed, for twisted bundles in a polarized abelian family and for an untwisted bundle on a projective bundle over an abelian eightfold: about **55%**.

The arithmetic is no longer the risk. The risk is concentrated in §5, then §2 and §6.6.

**Q11.4 as printed, if §5 holds.**
- *Scope of the question.* Markman's Question 11.4 asks whether injectivity of semiregularity on the image of ev suffices for the *ordinary* conclusion of the semiregularity theorem: the object deforms along every deformation of the variety on which ch stays Hodge. He poses it for possibly twisted coherent sheaves.
- *If §5 holds,* Theorem 1 holds. This also needs §2's lift-independence, which rests on Ext¹_{1,2}(F,F) = 0 and is checked by their code only. Theorem 1 then passes through §§6–7, which I read without finding a gap, to Theorems A and B, and the answer to Q11.4 *as printed* is **no**:
  - Theorem A gives a twisted vector bundle on a polarized abelian eightfold family over a smooth affine curve, with a fixed polarization of type (1⁴,15⁴) and the split Q(√−15) Weil structure kept. It is weakly image-semiregular, its normalized ch is flat and Hodge, and it lifts to first order but has no second-order lift for any first lift.
  - Theorem B gives the same for an ordinary vector bundle, on a projective bundle over an abelian eightfold.
- *What it does not touch.* It does not touch the weaker statement that the Hodge classes ch(E_t) stay algebraic, nor the Hodge conjecture.

**What §5 would have to fail for the counterexample to collapse.** The collapse requires that F have a second-order lift in *some* genuine second-order deformation of Perf(X) (Lowen–Van den Bergh, Morita-invariant) with first-order class u. Since the computed obstruction is independent of the first lift and of the second-order ambient coefficient, that can happen only if the TW curved model computes the wrong obstruction. Concretely, one of three things must fail:
1. the curved TW category (⋆_π-covariant Moyal, gerbe B_T, vector correction V), reduced mod t³, is not a second-order deformation of a dg enhancement of Perf(X) with first-order class exactly (B,0,π). For example, its HH² class has an extra component, or its B differs from (15/2)ι_πθ²;
2. the gauge to (⋆_π, ∂̄ + t²W, −tB₀) changes the Γ-invariant obstruction. This would mean W is not cohomologous to a Γ-invariant vector field, or the exp(±t²Z) gauge is not an equivalence of the curved module categories;
3. comparison (14) fails between the HM line resolution and F with its Chern connection in the common Dolbeault–TW resolution. This would mean a first-order quasi-isomorphism cannot be lifted, or that curved modules over the deformed TW algebra are not the deformed perfect objects (the Keller–Lowen curvature issue for the central curvature −tB₀).

**On (1): the first-order Hochschild class of the TW deformation is exactly (B, 0, π)** (24 Dec). The three HKR components, kept apart:
- **H⁰(∧²T).** The two-input part μ₁ = ½(∇₁a∇₂b − ∇₂a∇₁b) has antisymmetric symbol D₁∧D₂ = π. On L^m it contributes the m² term of the object curvature (m² + b)F₁F₂, which fixes the normalization ½π⌟(mθ)² ↔ m²F₁F₂.
- **H²(O).** The zero-input part is the gerbe tB_T = −b·tF₁F₂.
  - `q_p51_curvature_b.py 14` (exit 0) checks that the TW model is linear in b. With b = 14 in both B_T and V, A² = L_{t(m²+14)F₁F₂} + R_{tB_T} mod t³ on 0-, 1- and 2-form sections, and the constant 13 fails. So the constant in the line curvature *is* the gerbe constant, and B = (b/2)ι_πθ².
  - `q_p51_hkr.py` (exit 0) checks that the supertrace, a chain map to the TW complex of O, gives [P str O₁(b)] = 2(b − 15)[F₁F₂] ∈ H²(O). Both P str d₁(Q) and P str μ₁(Q,Q) are 0, and the diagonal part is Σ(−1)^i r_i(m_i² + b) = 2b − 30.
  - So a first lift of F can exist only for b = 15, i.e. B = (15/2)ι_πθ², which is paper 50's Lemma 4 with d = 15. **Control that must fire:** b = 14 and b = 16 give [P str O₁] = ∓2[F₁F₂] ≠ 0, so the wrong B does give a different class, and F does not even lift to first order.
- **H¹(T).** `q_p51_sigma.py` (exit 0) checks that under the swap σ of factors 1 ↔ 2 (Koszul sign on du), every first-order piece is σ-odd: the line curvature, d₁(Q), μ₁(Q,Q) and O₁ (952 monomials). Q is σ-even. Control: (F₁D₂ + F₂D₁)Q is σ-even.
  - σ acts on X and fixes every L^m, so the HKR class is σ-odd like u. A polarized part c(D₁dz̄₂ + D₂dz̄₁) is σ-even and therefore absent.
  - An antisymmetric part κ_a has κ_a⌟θ ≠ 0. It would put a term linear in m into the line curvature, which is even in m (m² + b). So κ_a = 0 as well.

So failure mode (1)'s first-order half is excluded by computation.

**Must-pass test on a direction along which F is known to lift (24 Dec): passes, but only weakly.** A line-bundle toy on E² cannot fail, for three reasons:
- for rank 1, Ext²(L,L) = H²(O) is all in the image of ev, so the ambient coefficient absorbs any obstruction;
- H²(O)^Γ = 0;
- a single line has zero t² curvature by (10).

The same holds for Koszul resolutions of lines, semi-homogeneous bundles and surface products. So I tested F itself along the polarized direction κ_s = D₁dz̄₂ + D₂dz̄₁. It has character {1,2}, like u, and the same 62-dim invariant H². F lifts along it to all orders by paper 50 §2.
- TW realization (own derivation): δ_t = d + tK + t²K₂ with K = F₀∇₁ + F₁∇₀ and K₂ = F₀H₁∇₀ + H₀F₁∇₁. Here [d,K] = 0, and K² = −[d,K₂] because dH_j = D_jF_j. K₂ has the same shape as the paper's V.
- `q_p51_kappa1.py` (exact, exit 0):
  - the identities hold on 40 random monomials, and K² ≠ 0 without K₂;
  - O₁ = KQ is closed;
  - the first lift is lift(−hO₁), with no top-row part, 540 monomials, and D₀Q₁ = −O₁ exactly;
  - **negative control fires:** for κ_a = D₁dz̄₂ − D₂dz̄₁, with object curvature c_w = −2wF₀F₁ (its sign fixed by closedness), the full first-lift solve is inconsistent (12,900 equations, 100 unknowns). So F does not lift at first order, as Ann ch(F) predicts.
- `q_p51_kappa2.py` (mod P, exit 0): P_D O₂(κ_s) is **identically 0** (every Q₁² row is pruned to 0), so Ψ = 0. The detection control holds: the paper's P_D O₂(u) raises the boundary rank 1818 → 1819.
- **Verdict:** the must-pass test passes, but weakly. The zero class comes from a zero cochain, so this direction never exercises the curved-module comparison. On F, no direction in Ann ch(F) is known to lift apart from the 10 polarized κ's, which all behave like κ_s, and the 6 bivector directions are what is under test. So no strong known-to-lift test exists on F.

**Gauge (isomorphic-lift) test in the actual u-problem (24 Dec, `o_scripts/q_p51_gauge.py` and four diagnostics): strong pass, after one false alarm that turned out to be my own sector error.** A degree-0 cochain g gives the first-order object Q₁ + D₀g, isomorphic to Q₁ via 1 + tg, with u's full 80,001-monomial Q₁. By (14) the change δO₂ = d₁Δ + μ₁(Q,Δ) + μ₁(Δ,Q) + Q₁Δ + ΔQ₁ + Δ² (Δ = D₀g) must have zero class.
- *Earlier runs (corrected).* Of the first three "gauges", only bump:12 (g = E₁₂,₁₂·x₀⁻¹y₀x₁⁻¹y₁·u₀(1−u₀)u₁(1−u₁)) was non-trivial, and it gave P_D δO₂ ≡ 0. The two hcol gauges had Δ = 0 and test nothing (Hodge5 caught this). So, before the scan below, the test was weaker than first written.
- *False alarm.* A scan over 48 gauges g = y₀y₁x₀ⁿx₁ⁿ(x₂x₃)^ε·bumps found entry (0,0), n = −3 with P_D δO₂ a non-zero cocycle (20 monomials) outside the invariant boundary span (rank 1818 → 1819), with Ψ = 0. Diagnosis:
  - (i) δO₂ is exactly D₀-exact at full level: δO₂ = −D₀(d₁g + Q₁g − gQ₁ + μ₁(Q,g) + Δg). Fractions, unpruned, 316,981 equations, residual 0 (`q_p51_gauge_exact.py`). This is what gauge theory predicts at order t².
  - (ii) Pruned and fully unpruned P_D δO₂ agree (`q_p51_gauge_unpruned.py`).
  - (iii) The chain-map identity P_D δO₂ = −D_P(Z), Z = P_D Y, holds exactly, with Z a 4-monomial cochain on entry (0,30) (`q_p51_gauge_primitive.py`). So the projected change is exact.
  - (iv) The cause (`q_p51_gauge_kcheck.py`): under σ = swap of factors 0,1 (Koszul sign on du), Q is invariant but O₁, Q₁ and u are σ-**odd** (as `q_p51_sigma.py` found). Those scan gauges were σ-even, so Q₁ + D₀g left the symmetry class of the first lift. Then δO₂ is σ-odd, and Z has Reynolds average 0. Comparing a σ-odd exact cochain with the *invariant* boundary span is what raised the rank. The class is zero.
- *Proper in-sector test.* σ-odd gauges g = y₀y₁u₀u₁(x₀^a x₁^b − x₀^b x₁^a)·(endpoint bumps), (a,b) ∈ {(−3,−2), (−3,−1), (−2,−1)}, on entries (0,0), (1,1), (12,12), (27,27), i.e. 12 gauges (`q_p51_gauge_odd_output.txt`, all exit 0).
  - All 12 are non-trivial. **11 give a non-zero projected change (17–97 monomials)** that is a D_P-cocycle in the invariant boundary span (rank stays 1818), with Ψ = 0.
  - The control (Δ + a non-closed class) fires each time (rank 1818 → 1819).
- **Verdict: strong pass of (14) inside the model.** Isomorphic first lifts give the same class, with non-zero exact changes. This exercises d₁, μ₁, the projection series and the comparison with a non-trivial Q₁. Together with (i), this is also direct evidence for the order-t² curved relations along these directions.

**Order-t² trace test (24 Dec afternoon): withdrawn as evidence; it is vacuous.** I computed [P str O₂] = 0 in H²(O) and first recorded it as a new necessary condition passed. It is forced by symmetry (`o_scripts/q_p51_str2_vacuity.py`): Q is flip-invariant and Q₁ has character {1,2}, so O₂ is flip-invariant, while H²(O) has only the six characters {i,j}; its flip-invariant part is 0. Any model with the same characters passes, right or wrong. The exact cochain-level cancellation (`q_p51_str2_pre.py`: 32 diagonal entries, each term separately) only checks sign conventions; str(Q₁) = 0 already. The scripts are kept with this note. No confidence figure rests on it.

**Two further order-t² tests (24 Dec, late).**
- *Genuinely different lifts* (`o_scripts/q_p51_lift_change.py`, exit 0, 328 s). Q₁ → Q₁ + X for all 88 D₀-closed family tangents X: 4 translations, 4 flat twists, 80 coefficient variations. Many projected changes are non-zero (up to 300 monomials), but all of them lie outside the Γ×K-invariant sector. The invariant part is 0 in all 88 cases, so Ψ = 0 and there is no change of the invariant class. This is what §2's character argument predicts: the linear term has character {1,2}, and the X² terms vanish in-sector. *Weak in-sector:* the invariant change is a zero cochain. The internal control (X + a non-closed class) does not fire there, because its linear term also leaves the sector.
- *Second must-pass: κ_s combined with a family tangent ε* (`o_scripts/q_p51_kappa_eps.py`, exit 0; asked by Hodge5). The 2-parameter family (polarized deformation of X) × (family of objects) exists, so the combined first lift Q₁(κ_s) + X_ε must have zero class. I tested 13 directions (4 translations, 4 flat twists, 5 coefficient variations), each Γ-character separately with the full, non-K-reduced small complex of that character, so σ-parity is irrelevant. The inputs KX + Q₁X + XQ₁ + X² are non-trivial (up to 1956 kept monomials), but **P_D of each is identically 0**. The detection control fires (reference P_D O₂(u) raises the character-0000 rank 3648 → 3649). *Weak pass*, like κ_s alone.
- So, on F, every known-to-lift direction I could build at order t² gives a projected cochain ≡ 0. The only strong in-model test of (14) is the σ-odd gauge test above.

**What this covers in §2's lift-independence.** §2 needs three things:
- **(a) Isomorphic lifts.** Lifts that differ by a D₀-exact change give the same class. This is what the gauge test checks, now strongly (11 σ-odd gauges with non-zero exact changes), and it is also (14) inside the model.
- **(b) Genuinely different lifts.** These differ by a closed, non-exact ε, i.e. a class in H¹ of the small model. Its linear effect on the Γ-invariant obstruction pairs ε with u, so it needs ε of character {1,2}. That **needs Ext¹_{1,2}(F,F) = 0**, which is paper (7). **Now independent:** `q_p51_ext1.py` (exit 0, 63 s). The degree-1 small-model classes of character {1,2} are exactly 640 top-row classes; the generic enumeration finds no others. D_P has rank **640/640** on them, so Ext¹_{1,2}(F,F) = 0. The K-invariant 100-dim first-lift ansatz has rank 100/100, as in the paper's 354×100. D_P has no derivative, so this holds for every (g₂,g₃).
- **(c) The quadratic term ε ∪ ε.** It lies in the invariant sector for every character, so it must vanish separately. The paper gets this from the Kodaira–Spencer map of the smooth coefficient/translation/flat family being onto Ext¹ (rank 87 = dim Ext¹), so that every ε is unobstructed. **Now independent** (`o_scripts/q_p51_ext1_all.py`, exit 0, 1084 s, ALL ASSERTIONS PASS):
  - Ext¹ of the small model by Γ-character: y=0000 (trivial): 79; y=0001, 0010, 0100, 1000: 2 each; the other 11 characters: 0. The total is **87**, and the {1,2} part (y=0011) is 0.
  - 88 genuine family tangents: 80 coefficient variations e_a → e_a + t·x^ε, 4 translations cov_jQ + c·diag(w_iF_j) (c fixed by closedness), and 4 flat twists F_j·id. Transferred by P_D, all are D_P-closed, and they **span Ext¹ in every character (87 = 87)**.
  - So every first-order class ε is tangent to an honest family of objects. It is unobstructed, and every Yoneda square vanishes.
  - Caveats: this is at (g₂,g₃) = (4,1) only; the per-character Ext¹ computations use the same mod-P rank as the boundary script.

So in §2, (a), (b) and (c) are all checked independently at (4,1), (a) as a strong in-model test.

**What remains untested.** Only (2) and (3) are untested by any computation of mine, plus the order-t² part of (1): that the mod-t³ curved TW category satisfies the curved A∞ relations, so that it is a genuine second-order deformation of a dg enhancement of Perf(X). For the order-t² relations, my curvature identity (10) mod t³ (Bianchi-type module consistency, with V) and the supplement's category controls (associativity, Leibniz, Bianchi; reproduced, not mine) are the evidence.

One computation of mine does bear on the order-t² relations. P_D is a chain map, so D_P(P_D O₂) = P_D(D₀O₂). D_P² : 2880 → 1000 has full rank 1000, so "P_D O₂ is a D_P-cocycle" is 1000 independent linear conditions. My own O₂ (identical to the reference) satisfies them in `q_p51_boundary.py`, and the perturbed control fails them. This is a consequence of the order-2 Bianchi identity D₀O₂ = 0, which holds only if the curved A∞ relations hold at order t². It does not prove those relations, since P_D has a kernel.

My confidence from reading:
- order-t² relations of (1): **88%**;
- (2), the gauge to (⋆_π, ∂̄ + t²W, −tB₀) leaving the Γ-invariant obstruction unchanged: **85%**, up from 80% (now 88%, see the last section). `q_p51_vgamma.py` (exit 0) checks that both terms of V = 15F₁H₂D₁ + 15H₁F₂D₂ are Γ-invariant; the control F₁H₂D₂ has character {1,2}. The bracket {α, −} is also Γ-invariant, because α (averaged to character {1,2}) and π both have character {1,2}. So V′ and its harmonic W are Γ-invariant. H¹(T)^Γ = span{dz̄ᵢ∂ᵢ} is the diagonal KS subspace, which evaluates to 0 on F, so W enters the second obstruction as ev_F(W) = 0. The exp(±t²Z) gauge is an automorphism mod t³ and is standard;
- (3), comparison (14) and curved modules = deformed perfect objects, including the central-curvature (Keller–Lowen) issue: **75%** → **77%** after the strong in-model gauge test (24 Dec, late); now **80%**, see the last section. The comparison with genuine deformations of Perf(X) is still reading only.

Hence §5 overall about **72%**, up from 65%.

## Literature comparison for §5(3) (24 Dec 2026, afternoon)

Question: do the published theorems cover paper 51's comparison argument (14)? **No, none of them covers it as stated.** The argument has to stand on its own proof. I found no gap in that proof.

**What the sources say** (reading only; the sections named were read, not the whole papers).

| source | what it proves | covers §5? |
|---|---|---|
| Lowen 0707.2602, Prop. 3.13 | curved structure on twisted objects, curvature c + dδ + m(δ,δ) | matches the shape of (12) |
| same, Thm 3.19 | Tw(a) versus semifree modules, with a B∞-section, for an **uncurved** a | supports the framework; it does not lift objects |
| same, §4 (Thm 4.8, Cor. 4.9) | characteristic morphism = obstruction, **first order only** | not second order |
| Lowen–Van den Bergh math/0405227, Thm 4.1.3 | Keller's result: a derived equivalence induces a B∞-isomorphism of Hochschild complexes | cited correctly; identifies base classes only |
| Lowen math/0407019, Thm 3.8, Cor. 3.7, 3.11 (**not cited by paper 51**) | obstruction theory for complexes along a functor F with (Ker F)² = 0, and lifting of homotopy equivalences | the closest statement, and it applies at every small step, but it assumes d² = 0 below; here the square is the curvature −tB₀ and the differential is a connection, so its hypotheses fail literally |
| Block math/0509284, §4.2, Thm 4.2.1 (proof deferred to [BD]) | cohesive modules over (A^{0,•}, ∂̄, B) = twisted coherent sheaves | right class of objects, but commutative: no Moyal product |
| Baranovsky–Huey 2607.12910, Thm 1, Prop. 13 | order k → ℓ ≤ 2k+1 (so 1 → 2) obstruction class in H², necessary and sufficient, and lifting of morphisms | same mechanism, but for a **symplectic** form; here π = D₁∧D₂ has rank 2 on a fourfold and there is a gerbe term |
| Lowen–Van den Bergh 1505.03698; Lehmann–Lowen 2402.08660; Lehmann 2406.04945; Keller–Lowen–Nicolás 0905.3845 (abstracts, introductions and theorem lists only) | derived categories of curved deformations are delicate and can vanish | caution. (14) uses Hom complexes between modules of the **same** curvature, which are honest complexes, so it does not use such a derived category |

**Why the direct argument works** (my derivation). For modules E, G over a base with the same central curvature c, D²g = curv(G)g − g·curv(E), and c cancels because g is linear. With curvatures c + t²O_E and c + t²O_G and Dg = t²r, this is (14). So the curvature −tB₀, which breaks the hypotheses of Lowen's 2004 theorem, drops out of every step of the proof that is used. The first lift can be adjusted because the obstruction to lifting g₀ lies in Ext¹(E₀,G₀), which is the torsor of first lifts.

**Computed** (`o_scripts/q_p51_sec5_compare.py`, output saved, exit 0; local polynomial models):
- (A) Gauging by tα gives differential d + t²(V + {α,−}) and curvature −tB′ mod t³, and the new differential squares to the commutator with it. The control (old differential with new curvature) fails.
- (B) Identity (14) holds on 3 random pairs of modules that are first-order flat and not flat at order t², over the same gerbe potential, with a non-zero right side. A module with a different potential is not first-order flat.
- These are formal identities. They do **not** test the global part.

**What is still reading only:** that the common cubical TW–Dolbeault resolution exists with cohomology isomorphisms on every Hom bundle compatible with composition, and that every perfect second-order lift of F gives a smooth curved module over (13). Both look standard to me.

**Confidence:** §5(3) 77% → **80%**, §5(2) 85% → **88%**. Theorem 1 stays at ≈ 72%, and Theorems A/B stayed at ≈ 56% at this point; the change is smaller than the uncertainty of those estimates.

## Sections 6 and 7: what is now computed (24 Dec 2026, evening)

No gap found. Two new scripts, both exit 0 with outputs saved.

**`q_p51_sec6_planes.py` (§6.1), from my own HM complex.**
- The transgression matrix T = D₂(v₀)D₁(v₁)D₀(v₂) is alternating. Its 2×2 minors with the Plücker quadrics cut out a locus of affine dimension ≤ 3: after 3 random linear cuts the Hilbert function mod 32003 reaches 0. Dimension mod p bounds dimension over Q from above, so codimension ≥ 4 in Gr(3,5) follows without their Gröbner basis. The degree is 25, as they state.
- The criterion "rank T ≤ 1 ⇔ H⁰(H(−3)|P) ≠ 0" was tested against a direct computation of H⁰ that does not use the transgression: all 1210 planes over F₃, and 7086 planes over F₇ (all 120 unstable ones and a 5% sample of the rest). No mismatch.

**`q_p51_sec67_orlov.py` (§§6.4–7.3), exact over Q.**
- The Orlov transform was built from its fibre formula, not from [1, Prop. 9.1] or [9, Lemma 8.5.1]. Solving for the transported operator gives (b, ξ, 0) with ξ ≠ 0 for u ⊞ (−u), and a non-zero Poisson part for u ⊞ (+u). So the sign convention in (26) matters, and it is right. N equals (32) up to the overall sign.
- For N = 4, 5, 7: rank G = 120N² − 1800; (b,ξ,0) kills ch(G); ξ kills κ(G) but not ch(G); b′ = 0.
- NΛ = 0 for Λ = 15θ + θ̂ (14 and −15 fail); η² = −15 and ηN = Nη.
- HH² acts on ch(Q), ch(G), κ(G) with rank 70, 70, 70. On the Ext side, the image of HH² for Q has dimension at most 12 + 8·6 + 10 = 70, so equality of ranks proves the weak condition for Q. This uses dim = 12 for F₁, i.e. paper 50.
- The classes ξ′ ∈ H¹(T_Y) that keep κ(G) of Hodge type form a 23-dimensional space.
- Hilbert functions of (17) and (19), and v² = 120, moduli dimension 122, fixed determinant 120.

**Re-derived by hand, not computed:** §6.2 (stability from (17)–(19) and the invariant NS); simplicity of F₁ (each restriction to A × {s} is simple); (21)–(24); and the §6.6 projection. For the last: in the product deformation the first-order terms of the two factors anticommute, so there is no cross term. A change of first lift a⊗1 + 1⊗b changes the Ext²(F₁,F₁)^Γ ⊗ C part only by the change on F₁, which §2 makes zero. The second ambient coefficient enters that part only through HH²(X)^Γ, which evaluates to 0.

**Still reading only:** transport of the second-order lifting problem along the Morita equivalence (§7.2), which rests on the same foundations as §5(3); Cattani–Deligne–Kaplan, the gerbe extension, Gabber and Brauer–Severi (§§7.4–7.5).

**Confidence:** Theorems A/B given Theorem 1: about 78% → **85%**, so Q11.4 negative as printed ≈ 56% → **61%**. Theorem 1 is unchanged at ≈ 72% and is now the limiting factor.

## The comparison step written out as a proof (24 Dec 2026, night)

`p51_comparison_note.tex` / `.pdf` (6 pages). It proves: given four inputs about F, no second-order lift of F exists in any geometric second-order deformation (O_ν, B_t) of E⁴ with first-order class u = (B₀,0,π), for every second-order coefficient ν = (B₂,W,π₂). The inputs are: the first-order flat model exists; its projected obstruction is non-zero; that projection does not depend on the first lift; HH²(X) evaluates to 0 in the projection.

- **Same strategy as paper 51 §5, simpler in three places.** A sheaf-level Thom–Whitney–Dolbeault resolution (module maps lift because the sheaves are fine, so no idempotent lifting); any W is absorbed in the ambient coefficient, so its Γ-invariance is not needed; only the direction "geometric lift ⇒ curved module" is used.
- **Review.** A separate AI instance refereed the note line by line: no error, two small gaps (existence of the algebraic lift of a; pure character of the chosen first lift) and wording points. All are fixed in the current text. This is not a human review.
- **New computation, `q_p51_modules.py`** (exit 0, output saved): in a local model with generic η, associativity of the covariant Moyal actions, the Leibniz rule, the Hom differentials (11), the curvature (10), and the curvature shift under a change of ν. Controls fire. Because Hom elements act as module maps, this settles the order-t² relations that were at 88%.

**Not proved in the 6-page version (for the draft that addresses this, see the next section).** Theorem 1 of paper 51 is stated for *any categorical* deformation with class u. The note covers the geometric ones. Missing: (i) every abstract second-order deformation of Perf(X) with class u is one of the (O_ν, B_t); (ii) for Theorem A, the same for X × X, and invariance of the second-order lifting problem under derived equivalence. Paper 51 cites Lowen and Lowen–Van den Bergh here; the sources as read do not state (ii) at second order for objects.

**Estimates (subjective; the checks are all by AI and so are correlated):** Theorem 1, geometric version ≈ **88%**; Theorem 1 as stated ≈ **80%** (was 72%); Theorems A/B, Q11.4 negative as printed ≈ **68%** (was 61%).

## Status of the categorical part: DRAFT, NOT FINISHED (24 Dec 2026; superseded by the last section, 28 Dec)

**Files.** `p51_comparison_note.tex` is ahead of the PDF. It now has two extra sections, "Abstract deformations and derived equivalence" and "The product and the ordinary family". `p51_comparison_note.pdf` is still the 6-page version without them. The description of the note in the previous section refers to that 6-page version.

**What the draft sections claim, under their stated inputs.**
1. Theorem 1 of paper 51 for every categorical second-order deformation with first-order class u, argued directly and without first showing that such a deformation is geometric.
2. Invariance of the second-order lifting problem under derived equivalence.
3. The non-lifting assertion (3) of Theorem A, from 1 and 2 applied to X × X and to the eightfold family. Assertions (1) and (2) of Theorem A are not treated.

**Review.** A second AI referee read the new sections by hand: no error that breaks the proof, four fixable gaps, and minor points. **None of these has been fixed in the `.tex`.** This is not a human review. The gaps:
- the citation of Goldman–Millson does not cover the unbounded dg Lie algebras used here (Yekutieli, arXiv 1103.1035, Theorem 0.3 does; statement checked in the paper);
- independence of the obstruction set from the choice of gauge is used but not shown;
- the identification of first-order classes with their HKR triples, for the model and for the twisted family, is used but not listed among the inputs;
- the statement that the product deformation is a deformation of Perf(X × X) with the expected class is asserted, not argued.

**Estimates unchanged** until the gaps are closed: Theorem 1 as stated ≈ 80%, Theorems A/B ≈ 68%. The note should not be shown to an expert as a finished proof.

## Section 6.3 (persistence of the obstruction): review (24 Dec 2026, night)

**Result.** No gap found in the text, and its conclusion is confirmed by a computation in the model at a second, random g. This is still conditional on §5: it says nothing new about the comparison of the model with genuine deformations.

**Step by step (by hand).**
1. *Ext¹ = 87 nearby.* The family of coefficient maps, translations and flat twists is smooth and contains g∘f. Its Kodaira–Spencer rank can only go up near id and dim Ext¹ can only go down, so both stay 87. Fine.
2. *Same linearization.* g∘f is Γ⋊S₄-invariant because f is. Fine.
3. *Character dimensions.* Each Ext¹_χ is upper semicontinuous and the sum is constant, so each is constant. Serre duality shifts characters by {1,2,3,4}, and the equivariant Euler characteristic then fixes Ext²_χ. In the finite model this is immediate: the graded pieces do not depend on g, only the differential does.
4. *Regular first lift.* The class of the first obstruction is a section of a vector bundle that vanishes in every fibre, hence is zero over the reduced base. The lift in character {1,2} is unique, because Ext¹_{1,2} = 0.
5. *Independence of the first lift.* a_χ² = 0 for every χ since the family gives every tangent, and the linear term reaches the invariant part only through a_{1,2} = 0. Fine.
6. *Second ambient coefficients.* HH²(X)^Γ is spanned by the four D_i⊗η_i, along which F_g deforms with the curves. Fine.
7. *Non-vanishing and irreducibility of PGL₅.* Fine, given the open set of §§6.1–6.2.

**One thing the text uses without saying so.** The comparison of §5 is applied to F_g, not only to F. Only the coefficients of the five sections change, so I expect the argument to carry over unchanged, but any doubt about §5 carries over too.

**Computation** (`o_scripts/q_p51_sec63.py`, `q_p51_sec63_tangents.py`; mod 2⁶¹−1, curve (4,1), fixed random seed; all exit 0). F_g is obtained by replacing the section e_a by Σ g_ab e_b in the HM differential.

| check | g = id | random diagonal g | random dense g |
|---|---|---|---|
| first lift: 100 unknowns, rank 100, consistent; D₀Q₁ = −O₁ in the full model | the paper's 13 coefficients | pass | pass (1,341,216 monomials) |
| Ext¹ in characters 0, {j}, {1,2} = 79, 2 each, 0, spanned by the family tangents | known | pass | pass |
| Ext¹ in the other ten characters = 0 | known | pass | not run |
| invariant boundary rank 1818 | known | pass | not run |
| P_D O₂ is a cocycle and raises the boundary rank 1818 → 1819 | known (Ψ = 40) | **pass: the class is non-zero** | not run (too heavy) |

Control: curvature constant 14 in place of 15 makes the first-lift system unsolvable, at all three g.

**What this adds.** The non-vanishing at a random g is not deduced from the value 40 at id, so within the model it confirms the conclusion of §6.3 separately from the openness argument. A zero there would have contradicted §6.3. The functional Ψ of the paper is a certificate for g = id only; at the other g the rank test is used instead.

**Limits.** One prime, one curve, one g for the full obstruction, and that g is diagonal. An independent re-implementation by an AI instance, not a human check.

**Estimates.** §6.3 in-model 97%. Theorem 1 and Theorems A/B are unchanged (≈ 88% geometric, ≈ 80% as stated, ≈ 68%): the main risk is in §5 and in the transport of §§6.6–7, not here.

## Sections 6.4–6.5 (companion V and the Orlov image): review (25 Dec 2026)

**Result.** No gap found. The input from §6.2 is that every (F₁)_s is slope-stable; everything below assumes it.

**§6.4 by hand.**
1. v = (2,0,−30), v² = 120, moduli dimension 122, fixed determinant 120. Smoothness follows from Ext²₀ = 0. Fine.
2. The source of (20) is proper of dimension 2 + 2 + 0 = 4 and the stable moduli space is separated, so the image is closed of dimension at most 4. Fine.
3. A non-zero map between slope-stable bundles of the same rank and slope is injective, and its determinant is a non-zero section of a degree-zero line bundle. So it is an isomorphism. Comparing determinants gives P² = O, which puts V in the image of (20). Fine, in both directions.
4. Serre duality then gives H⁰ = H² = 0, and χ = −120 gives h¹ = 120, for every s, a and P. Fine.

**§6.5 by hand.**
1. By (21) the direct image over S is a rank-120 bundle W in degree one, over the compact parameter space A × Pic⁰(A). Relative Serre vanishing with L_S gives one N₀ for all parameters. Translating L_S^N by a_S only adds a flat line, which is already a parameter. So (23) holds uniformly.
2. χ(F₁,F₂) = 1800 − 120N², recomputed: −60N² − 60N² + 900 + 900.
3. The fibre cohomology of the Orlov transform of F₁ ⊠ F₂^∨ is dual to (23), so it sits in degree 4 − 1 = 3. After the shift [4] it sits in degree −1, which is G[1] with G a bundle by base change. Fine.

**Computation** (`o_scripts/q_p51_sec64.py`, exit 0, 108 s; mod 2⁶¹−1, random dense g, own Čech model on P¹ × P¹ with all higher transfers; trivial translation and flat twist).

| object | h⁰(V ⊗ L⁻¹) | Ext⁰, Ext¹, Ext² |
|---|---|---|
| (F_g)_s: general s, repeated root, root at infinity | 0 | 1, 122, 1 (each) |
| explicit V: five random sections of O(1,1) | 0 | 1, 122, 1 |
| control: a coordinate plane, unstable by (16) | 1 | 5, 130, 5 |

- H⁰, H¹, H² of Hom between (F_g)_s and the explicit V are 0, 120, 0 in both directions, for all three s.
- The self-tests (contraction identity, d² = 0 before and after transfer) pass.

**A simpler route to V than the paper's.** V = ψ*H ⊗ L_A⁻⁵, with ψ given by five general sections of O(1,1), is a companion.
- The family of such V is irreducible and contains the stable (F_g)_s, so its general member is stable. Its determinant is trivial.
- Its Kodaira–Spencer rank at a random point is 19, which is more than 4, so its general member is outside the image of (20).
- So the existence of V does not need the dimension of Mukai's moduli space. The separated moduli space is still used for the closed image.

**Limits.** The computation covers sample points s and only a = 0, P = O. The statement for all (s,a,P) rests on the stability argument. The uniform N₀ is an existence statement: no value of N₀ is given in the paper and none was computed. An AI review and re-implementation, not a human check.

**Estimates.** §6.4–6.5: 97%, given §6.2. The global estimates are unchanged (Theorem 1 ≈ 88% geometric, ≈ 80% as stated; Theorems A/B ≈ 68%).

## Section 6.6 (weak condition and obstruction on the product): review (25 Dec 2026)

**Result.** The first half (weak condition for Q and G) is now confirmed on both sides by computation. In the second half (projection of the obstruction) I found no error in the Künneth bookkeeping, but it uses two general facts that the paper does not argue and that I have not settled.

**First half: the weak condition.**
1. For a product, the image of evaluation in degree two is the sum (25), because evaluation is multiplicative. The three pieces land in different Künneth summands of Hochschild homology, so nothing cancels. Fine.
2. Degree one on V: 2η and ι_D(−15θ_A²) are independent, so the action of HH¹(A) on ch(V) is injective. Degree two on V: Ext²(V,V) is one-dimensional and the trace is an isomorphism. Fine. (Ext² = 1 was computed for an explicit V.)
3. Count: I₂(Q) = 12 + 8·6 + 10 = 70, equal to the rank of HH² on ch(Q) (`q_p51_sec67_orlov.py`).

The number 12 is the evaluation side for F₁. It had been taken from paper 50. It is now computed (`o_scripts/q_p51_sec66.py`, exit 0; mod 2⁶¹−1, curve (4,1)). HH*(X) is the exterior algebra on HH¹, so evaluation on HH² is given by the products of the four flat-twist classes e_j and the four translation classes A_j.

| in Ext²(F_g,F_g) | g = id | random diagonal g | random dense g |
|---|---|---|---|
| rank of the products in each character {i,j} | 2 | 2 | 2 (pair {1,2}; the others by S₄-symmetry) |
| A_iA_j = λ e_ie_j | λ = −15 only | λ = −15 only | λ = −15 only |
| A_ie_j = e_iA_j (polarized directions) | yes | yes | yes |
| A_je_j = 0 (the invariant part of HH²) | yes | yes | yes |
| rank of ev on HH²(X), of 28 | **12** | **12** | **12** |

- λ was searched over the integers from −40 to 40. Its absolute value is the 15 of (3). I did not compare the sign convention with the paper's; the first-lift system already fixes that (14 in place of 15 has no solution).
- The row A_je_j = 0 is the statement that no invariant second ambient coefficient can cancel the obstruction. §§2, 6.3 and 6.6 all use it.

**Second half: the obstruction.** By hand, taking the setting as the paper does:
1. F₁ and F₂ are simple, so Ext¹(Q,Q) = Ext¹(F₁,F₁) ⊗ C ⊕ C ⊗ Ext¹(F₂^∨,F₂^∨). Fine.
2. A change of lift on F₁ does not move the projection (§6.3). A change on F₂^∨, and every mixed term, has positive Ext degree on the second factor and projects to zero. Fine.
3. A second ambient coefficient in HH²(X × X) contributes only through HH²(X)^Γ ⊗ HH⁰, which evaluates to zero (last line of the table). Fine.

**What the second half uses without argument.** These are two of the four gaps already listed for the draft note, and they are still open here:
- that the product of the two factor deformations is a deformation of Perf(X × X) with first-order class (26);
- that the set of obstructions does not depend on the choice of gauge.
Both are expected to be true. Neither is proved in the paper or in this file, and neither is tested by a computation here.

**Limits.** One prime and one curve. An AI review and re-implementation, not a human check.

**Estimates.** Weak condition for Q and G: ≈98%. Projection of the obstruction: ≈90%, held down by the two points above. The global estimates are unchanged (Theorem 1 ≈ 88% geometric, ≈ 80% as stated; Theorems A/B ≈ 68%).

## Sections 7.1 and 7.3–7.5: review (25 Dec 2026)

**Result.** No gap found, given §7.2. Section 7.2 itself (transport of the lifting problem, and the claim that the twisted family has first-order class (0,ξ,0)) was not part of this review and stays open. §§7.4 and 7.5 use it.

**§7.1, Lemma 3.** e^{tρ(N)} fixes each γ_p and carries the Hodge filtration at 0 to the one at t, so γ_p stays in F^p. It is rational, so it is also in the conjugate filtration. Correct to all orders. It needs weight one, as the paper says.

**§7.3, Lemma 4.** The matrix N of (32) agrees, up to the overall sign of the tangent, with the one I had obtained directly from the Orlov transform. So Markman's Proposition 9.1 is not needed as an input for this step. I also checked the positivity of θ̂ in the type convention of the paper, which only holds with the stated order x_i* ∧ y_i*.

**§7.4, Lemma 5.** The derivation of N shifts types by (−1,1), so staying in F⁰ is equivalent to Nα = 0. The local Hodge locus is therefore linear in the chart, hence smooth. Cattani–Deligne–Kaplan, Theorem 1.1, was opened: "S^(K) is an algebraic variety, finite over S". It applies after clearing denominators. The gerbe extends because the monodromy on R²π_*μ_r is finite and an affine curve has no cohomology above degree one. Fine.

**§7.5.** Lemma 6 is correct: evaluation on F(B) factors through the restriction of ν, and F_* is injective because R_*F_* = 1. The two remarks of Perry (2.3 functoriality, 2.5 comparison with Buchweitz–Flenner) say what is used. De Jong's text of Gabber's theorem (Theorem 1.1, Lemma 2.14) was opened and gives the twisted bundle, since the total space is quasi-projective. Applying R to a second-order lift of E gives one of the twisted bundle, for every first lift. Fine.

**Computation** (`o_scripts/q_p51_sec7.py`, exit 0; explicit lattice, τ = 0.31 + 1.17i on each curve, N = 5).

| check | result | control |
|---|---|---|
| Λ = 15θ + θ̂ integral, type (1,1,1,1,15,15,15,15), positive | pass | 15θ − θ̂ is indefinite |
| η rational, η² = −15, multiplicities (4,4), Λ(ηv,ηw) = 15Λ(v,w) | pass | — |
| split type: a rational η-stable Λ-isotropic subspace of dimension 8 | found explicitly | — |
| κ_p(G), Λ, η stay Hodge at t = 0.05 and t = 0.2 + 0.2i | defect below 10⁻¹³ | c₁(G) fails (0.20, 1.45); κ₂ along a random direction fails (1.85, 24) |
| Λ stays positive along the curve | smallest eigenvalue 0.722 → 0.711 → 0.446 | — |
| Hodge locus of Lemma 5 in the 64-dimensional chart | κ: 23; Λ: 36; Λ and η: 16; all three: **7** | — |

- The failure of c₁(G) is expected: it is why the paper has to pass to the twisted bundle.
- The last line says that the curve C can be moved in a 7-dimensional family with the same Hodge conditions. The paper does not state this number.
- The first version of this script had a transpose error in the positivity check. It showed Λ losing positivity at t = 0.05. The form E(Jv,w) was not symmetric there, which exposed the error; symmetry is now asserted.

**Limits.** Floating point, one lattice, one N. An AI review, not a human check.

**Estimates.** §7.1 and §7.3: 98%. §§7.4–7.5: 96%, given §7.2. The global estimates are unchanged (Theorem 1 ≈ 88% geometric, ≈ 80% as stated; Theorems A/B ≈ 68%).

**What is left of paper 51.** Every section has now been reviewed at least once. The remaining risk is concentrated in one circle of statements: the comparison of §5(3) for abstract deformations, the product deformation and gauge independence in §6.6, and the transport in §7.2. These are the statements of the unfinished draft note.

## The four gaps of the note: repaired (28 Dec 2026)

`p51_comparison_note.tex` and `.pdf` (13 pages) are the new version; the old text is in the git history.

| gap (24 Dec) | repair |
|---|---|
| Goldman–Millson cited outside its range (unbounded gradings) | A filtered version is proved in the note, with no boundedness assumption. For g ⊗ m it is Yekutieli, arXiv 1103.1035, Thm 0.3. |
| independence of the obstruction set from the gauge | The set is now defined over a whole gauge class, through the dg Lie algebra L_M = tK_M + t²C. A lemma shows that it is exactly the set of obstructions for the changes ta of the first lift. |
| product deformation has the expected class | No tensor product of categories is needed. The curved Dolbeault category on X × X for the block-diagonal data is itself a deformation of Perf(X × X), and external products of objects are objects of it. |
| first-order classes used through HKR triples | The classes are written as cup products of classes in HH¹ (translations and flat line bundles). The equivalence acts on these by Mukai's relations. No θθ term survives, and b′ = 0 and the direction ξ follow from ev = 0 by a trace argument. Markman's Lemma 8.5.1 and the HKR sign conventions are not used. |

**Check** (`o_scripts/q_p51_gaps.py`, 3 s, exit 0; output saved): the arity 0, 1, 2 formulas in a free graded algebra (a wrong sign fails); the exterior-algebra bookkeeping for
all signs (u + u in place of u − u fails); the line of ξ for every N in (22), by a polynomial identity of degree ≤ 4 in N (N_a − N_b fails).
Part 2 uses Mukai's relations as its rule, so it is not evidence for them. Part 3 uses the cohomological transform of `q_p51_sec67_orlov.py`.

**Referee** (a separate AI instance, asked only to find errors): no fatal error. One real gap: the direction ξ had been checked only for N = 4, 5. It is closed by the polynomial identity, re-implemented
here. Smaller points (v ≠ 0 without HKR, signs inside one cup product, what (J1) needs, an overclaim about Theorem 1) are fixed in the text. The referee did not see the text after these fixes.

**Limits.** AI proof and AI review of the same project. Mukai's relations over C[ε], Lowen–Van den Bergh and Gabber are cited, not reproved. The estimates in the summary are subjective.
