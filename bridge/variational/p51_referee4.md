# Referee report 4: Section `sec:hodge` of p51_comparison_note.tex (31 Dec 2026)

Scope: Section "The Hodge clauses and the first-order lifts" (Lemma graph, Prop. hodgefamily, Lemma firstorder,
Theorem hodge, input (P)), the new sentences in the status box and abstract, and last-section item 5. Compared against
paper 51, Sections 7.1-7.5 (Lemmas 3, 4, 5, eqs. (29)-(39)). The rest of the note was not re-refereed.

Checks run: `o_scripts/q_p51_gaps.py` (all five parts PASS, Part 5 has 84 tests). I also read
`q_p51_sec7.py` and its output. Part (a) there: Lambda = 15 theta + theta^ is positive and 15 theta - theta^ is
indefinite. Part (d) there: the linear Hodge loci in the 64-dimensional chart have dimensions kappa 23, Lambda 36,
all three 7.

Overall verdict: **no step is wrong.** Some proofs are heavier than needed. There is one misattributed "gap" in paper 51.
Several dependencies are missing from the status box, the abstract and item 5. There is one real notational error.
Confidence that Section `sec:hodge` proves what it states, given its listed inputs **plus** the Orlov-transform
computation: about 93%. I largely agree with the note's own estimates.

---

## 1. Opening paragraph (rational ch(B), Atiyah components)

**Correct.** `at_B = at_G - at_L id` with `at_L = (1/r) tr at_G` central gives
`tr exp(at_B) = tr exp(at_G) e^{-tr at_G / r}`. The rescaling by gamma^k is a ring automorphism, so the Atiyah
components are gamma^k ch_k(B), and Prop. class transfers to the rational components. Rational Chern classes c_k are
polynomials in the ch_k, so they are also flat and Hodge. One sentence saying so would cover "every rational Chern
component" literally.

## 2. "What first-order horizontality gives"

**Correct as a remark.** The step "fails for general zeta" is asserted, not shown. It is true, because the polarized
deformations needed are those with rho(zeta)Lambda = 0. In `q_p51_sec7.py` (d) the kappa-locus has dimension 23 and the
Lambda-locus (the Siegel tangent) has dimension 36. So there is a zeta with rho(zeta)Lambda = 0 and rho(zeta)ch(B) != 0.
A curve in M with that 2-jet, together with the gerbe extension of Prop. hodgefamily, satisfies (J3) but not
clause (2).

**Fix (minor):** cite these dimensions, or say "need not hold" instead of "fails".

## 3. Lemma graph

**Correct.**
- `wedge(1+N') = exp rho(N')` holds because N'^2 = 0.
- F^p_{N'} = wedge(1+N') F^p holds because 1+N' is an automorphism of H taking F to F_{N'}.
- The term rho^k(alpha) has type (p-k, p+k), and these lie in independent summands outside F^p. So alpha is in F^p_{N'}
  iff rho(alpha) = 0.
- Reality of alpha then gives the conjugate condition, and F^p ∩ conj(F^p) = H^{p,p} for small N'.
- The identification with contraction holds up to sign.

The script test is a valid model check. F'^p is spanned by wedges with at least p factors from F' and the rest from
Fbar, which is legitimate since H = F' ⊕ Fbar.

Nit: Part 5 prints "N^2 = 0" but does not assert it. It is trivial, but either assert it or drop it from the message.

The Siegel chart is indeed the graph chart restricted to rho(N')Lambda = 0. Lambda is (1,1) iff F' is
Lambda-isotropic, and positivity is an open condition.

## 4. "xi is a non-zero multiple of N_a+N_b" and input (P)

**Correct, given the Orlov-transform model.** This step needs three things:
- Prop. class (xi lies in the span of N_a, N_b and kills ch(B));
- Part 3 (only the line x = y kills ch(B)), whose ch(B) comes from `q_p51_sec67_orlov.py`;
- Part 5 (rho(N_a+N_b)Lambda = 0, while N_a alone fails).

So the polarization-preservation of xi, and with it the existence of any algebraic family, rests on the
Orlov-transform computation. The paragraph "What this rests on" says this, but the status box, abstract and item 5 do
not (see Required change 1).

(P) is load-bearing. If the ample class were 15 theta - theta^, then N_a+N_b would preserve no ample class of this
form. In the project's model (P) is in fact verified: `q_p51_sec7.py` (a) checks positivity in the same basis in which
N and ch(B) are computed. The answer does not depend on the lattice or on the sign of the identification
H^1(X^) = H^1(X)^*, because the two signs cancel in wedge^2.

**Fix (minor):** state (P) as "in the basis used by q_p51_sec67_orlov.py (= basis of (32))". Say that it then has the
same status as Part 3 (a computation in the model, checked numerically), and make explicit that the note's N_a, N_b are
the script's.

## 5. Prop. hodgefamily

### 5a. Fine moduli
**Correct in substance.** Level n >= 3 makes Gamma(n) torsion-free, so M^an = Gamma(n)\H_8 is smooth and the period map
is a local biholomorphism onto the Siegel chart. Fixing the type picks out components.

**Check the citation:** in Mumford's GIT, fine moduli with level structure may be Theorem 7.9 or a nearby statement
(7.10), depending on the edition.

### 5b. CDK application
**Correct with a small omission.** CDK needs a *polarized* variation. On a non-primitive R^{2k} the form
∫ a b Lambda^{8-2k} is not a polarization. Use the Lefschetz-adjusted form: signs (-1)^j on L^j P. It is flat because
Lambda is flat over M, and rational. Alternatively, apply CDK to each ch_k separately and take the fibre product, which
is still finite over M.

**Fix:** one sentence naming Q.

### 5c. Germ of S^(K) and the normalisation argument
**Correct, but roundabout. The claimed gap in paper 51 is not a gap.**

A shorter argument exists. Near (s_0, alpha), the integral points of the bundle form the graph of the holomorphic flat
section alpha~ over a simply connected neighbourhood U. So the reduced germ of S^(K) is sigma(L), where
sigma = alpha~|_U is a closed embedding. Hence S^(K) is already **smooth** at (s_0, alpha), and only one component Z
passes through it. Normalisation, local irreducibility of topological manifolds and Zariski's main theorem are not
needed.

Every step of the note's own chain is valid:
- finite and bijective implies homeomorphic;
- a topological-manifold germ is irreducible (removing a set of real codimension >= 2 keeps it connected);
- a one-sheeted finite map onto a normal germ is biholomorphic.

Paper 51 says "At the point representing the prescribed tuple *its* [the CDK space's] analytic germ is the smooth local
locus ... Choose an étale coordinate chart in its smooth locus." That is exactly the statement proved here. Paper 51
never works with the image of Z in M. The note's remark that the image in M may have several branches is true, but it
is not what paper 51 does.

**Fixes:**
- Replace "fill one gap" / "one local step ... is repaired" (in the status box and the section intro) with "we spell
  out".
- Optionally replace the normalisation argument with the direct one above.
- Lower the stated "main risk" accordingly.

### 5d. Cutting to a curve
**Correct.** Take hyperplanes (in a projective embedding) through z~ whose tangent hyperplanes are general among those
containing v. Then d-1 elements with independent differentials in m/m^2 cut a regular one-dimensional local ring. Other
components are irrelevant.

**Fix (minor):** say "the irreducible component through z~" before taking C_1.

### 5e. Flatness and type of the transported classes; tangent
**Correct.** A continuous lattice-valued section of a local system is locally constant. C_1 is connected, so the section
is the transport of alpha. Type (0,0) holds everywhere by the definition of S^(K). The Kodaira-Spencer class is the
image of the tangent vector, nonzero, and can be rescaled to xi.

### 5f. Polarization, eta, Lambda
**Correct.** Lambda is preserved automatically, because the family is pulled back from polarized moduli. That is why
CDK is applied only to ch(B), consistently with the Siegel chart.

eta is not needed for clauses (1)-(3). However, retention of the Q(sqrt(-15)) action is part of Theorem A's printed
statement: it is the unnumbered sentence after the clauses. See Required change 4.

If eta is wanted, Lemma graph extends verbatim to tensors in End(H^1): the derivation still has type (-1,1). The
intersection is nonempty and contains N (sec7 (d): dimension 7).

### 5g. Gerbe extension
**Correct.** R^2 mu_r has finite monodromy, so take the connected cover trivialising it.

**Fix (minor):** say "connected component through 0".

The rest of the gerbe argument also holds:
- C^an has the homotopy type of a graph, so E_2^{p,q} = 0 for p >= 2. Hence E_inf^{0,2} = E_2^{0,2} and the edge map is
  onto.
- Artin comparison (SGA 4 XVI 4.1) holds for finite type schemes without properness.
- H^2(mu_r) classifies banded mu_r-gerbes (Giraud).
- The restriction to the fibre over 0 is compatible with the edge map.
- Étale base change preserves the flat Hodge sections and the Kodaira-Spencer class.

### 5h. Gabber-de Jong
**Correct.** Y is projective over affine C, hence quasi-projective.

**Fix (minor):** de Jong's statement is Br = Br' for G_m-gerbes. Add one line: chi-twisted sheaves on the mu_r-gerbe G
are the same as 1-twisted sheaves on the G_m-gerbe chi_* G, whose class is torsion, hence Azumaya.

### 5i. (J3)
**Correct.** (J3) also requires a family "as in Prop. family" (smooth projective, gerbe, H) with central gerbe G_Y. All
of these are supplied.

## 6. Lemma firstorder

**Correct.**
- Leibniz: D(fs) = ((dbar + tW)f)s + f Ds.
- Square: with W constant, dbar w_j = -w_j dbar, so [dbar, w_j nabla_j] = -w_j A_j and
  D^2 = t(-w_j A_j + [dbar, alpha]) = 0.
- The reduction kernel is t·T, since D(ts) = t dbar s.
- Frames lift: rho = -(w nabla + alpha)e is dbar-closed, so rho = dbar f locally.
- Hence T_(1) ≅ O_(1)^n by the five lemma, so it is locally free and flat.
- ev_T(0,W,0) = [-w_j A_j] is consistent with Lemma dolb(b), arity 0.

GAGA through the Azumaya algebra End(H)|Y_(1): this is fine. Coherent A-modules on a proper scheme correspond to
analytic ones, and the module structure is preserved because GAGA is a tensor equivalence. Local freeness and flatness
are preserved.

**Fix (minor):** state that the equivalence between the algebraic gerbe on Y_(1) and the constant-cocycle gerbe can be
chosen to restrict to the given one on Y. Two choices differ by a class in H^1(Y_(1), mu_r) = H^1(Y, mu_r), and that
class extends uniquely to the thickening. Then the reduction of T_(1) is the given T, as a twisted sheaf on G_Y.

## 7. Theorem hodge

### (a)
**Correct.**
- Prop. class gives b' = 0 and sum w_j A_j exact for the constant representative of xi.
- The Kodaira-Spencer class is ±xi, and the sign is irrelevant because c and ev are linear.
- The gerbe on Y_(1) is the constant-cocycle gerbe.
- Lemma firstorder then applies, and the lift is algebraic by GAGA.

**Error (notational, must fix):** the theorem statement defines pi: P -> Y and then writes R^{2k}pi_* Q in (a). For that
pi this is a sheaf on Y, not on C. Prop. hodgefamily also uses an undefined pi for Y -> C (R^{2k}pi_* Q, R^2 pi_* mu_r).
In addition, pi is the bivector elsewhere in the note. Rename the abelian scheme to u or p: Y -> C throughout.

### (b)
**Correct.**
- M = O_P(1)^r has character chi^{-r} = 1, so it is a line bundle on P.
- at_E = pi^* at_B + (1/r) at_M · id, matching Lemma Wproj.
- Since id is central, ch(E) = pi^* ch(B) e^{c_1(M)/r} in Hodge cohomology, and hence in H^*(P_0, Q), by injectivity of
  rational into complex cohomology into the Hodge decomposition.
- pi^* is a morphism of VHS, c_1(M) is a global algebraic class, and a product of flat Hodge sections is flat and Hodge.

Sign check against paper 51, (39): paper 51's L is the tautological O_P(-1), so E = p^*B ⊗ O_P(1) agrees. But paper
51's M is L^r = O(-r) = M_note^{-1}, so e^{-ell_paper} = e^{c_1(M_note)/r}. The formulas agree.

**Fix (minor):** "which is (39) of paper 51, whose M is our M^{-1}".

Leray-Hirsch converse: correct. Multiply by e^{-h}. Then pi^* is injective with image a sub-Hodge structure, being a
direct summand by Leray-Hirsch or split by pi_*(· h^{n-1}). The converse is not needed for the theorem.

Lift of E: correct. pi^* B_(1) is locally free over O_{P_(1)}, which is flat over C[t]/t^2 because P -> C is smooth.
Characters cancel, so it descends to P_(1), and its reduction is E. Lemma W6 is indeed not needed.

## 8. Status box, abstract, item 5: claims versus proofs

The box, abstract and item 5 do not claim more than is proved, except on the points below.

1. **Missing dependency.** All three places omit the Orlov-transform computation (`q_p51_sec67_orlov.py`, Part 3). It is
   the only reason xi preserves Lambda, so it is needed for the very existence of the polarized algebraic family, not
   only for (J3). Mumford's fine moduli, SGA 4 comparison and GAGA are also omitted from the box and abstract.
2. **Overclaim about paper 51.** The status box says "one local step of paper 51's Lemma 5 is repaired", and the section
   intro says it fills a gap. Paper 51's step is correct as written (see 5c).
3. **Imprecise hypothesis.** The abstract says "given the non-lifting hypotheses". The Hodge clauses use only
   ev_Q(v) = 0, that is ev_{F_1}(u) = 0 (from (I1) for F_g) and (J2), plus the transform. They do not use the
   non-vanishing in (J1).
4. **Item 5 (3).** (J3) is now discharged by Prop. hodgefamily. So the non-lifting clause for *this* family also
   depends on (P) and the cited theorems. Item 5 (3) should say so: an algebraic family must be polarized, so (P), or
   some xi-invariant ample class, is unavoidable.
5. **Item 5, "Not treated".** It calls the Q(sqrt(-15)) action "not needed for Theorems A and B", but it appears in
   Theorem A's printed statement. Say "not among clauses (1)-(3)". The phrase "Theorems A and B as printed" (78%) should
   then mention that this sentence, and the rank formula r = 120N^2 - 1800, are not covered by the note.

---

## Verdict table

| Item | Verdict |
|---|---|
| Opening (rational ch, Atiyah components) | correct |
| Horizontality remark ((J3) does not imply (2)) | correct; "fails for general zeta" unsupported (supply sec7 (d) dims) |
| Lemma graph | correct |
| xi ∝ N_a+N_b, rho(xi)Lambda = 0 | correct given Orlov model (dependency under-advertised) |
| (P) | correct as isolated input; actually checked in the same model (q_p51_sec7 (a)) |
| Prop. hodgefamily: fine moduli | correct (verify GIT theorem number) |
| CDK application | fixable gap (name the polarization Q) |
| Germ / normalisation / smooth at z~ | correct but roundabout; "gap in paper 51" claim wrong |
| Cutting to a curve | correct |
| Flatness, type, Kodaira-Spencer | correct |
| Polarization / eta / Lambda | correct (Lambda automatic; eta optional, mislabelled in item 5) |
| Gerbe extension (cover + Leray + SGA 4 XVI) | correct (say "connected") |
| Gabber-de Jong | correct (one line on mu_r vs G_m) |
| Lemma firstorder (D^2 = 0, local frames, flatness) | correct |
| Lemma firstorder GAGA | correct (one line on the choice of gerbe identification) |
| Theorem hodge (a) | correct; notation R^{2k}pi_* wrong (pi = P -> Y) |
| Theorem hodge (b): ch(E) formula, Hodge, Leray-Hirsch, lift | correct (note M ↔ M^{-1} vs paper (39)) |
| Status box / abstract / item 5 | fixable: missing dependency, overclaim about paper 51, item 5 (3) and eta wording |

## Prioritised required changes

1. **Dependencies.** Add the Orlov-transform computation (`q_p51_sec67_orlov.py`, Part 3) and Mumford's fine moduli to
   the status box, the abstract and item 5 (2). Say explicitly that the polarization-preservation of xi rests on it. In
   item 5 (3), add that (J3) now comes from Prop. hodgefamily and so depends on (P) and the cited theorems.
2. **Retract the "repair" of paper 51's Lemma 5** (status box and section intro). Paper 51 places the smooth germ on the
   CDK space itself, which is what the note proves. Optionally replace the normalisation argument with the direct one:
   the germ of S^(K) is the image of the holomorphic flat section over L, hence smooth. Adjust the risk statement.
3. **Notation.** Rename the abelian scheme map (u or p: Y -> C). In Theorem hodge(a), R^{2k}pi_* Q with pi: P -> Y is
   wrong as written.
4. **Item 5 wording.** The Q(sqrt(-15)) retention and the rank formula belong to Theorem A's printed statement. Say
   "not among clauses (1)-(3)" instead of "not needed for Theorems A and B".
5. **Abstract.** Replace "given the non-lifting hypotheses" with the precise inputs: ev_{F_1}(u) = 0 (from (I1)), (J2),
   (P), the transform computation, and CDK.
6. **Minor.**
   - Name the polarization Q of the variation V (Lefschetz-adjusted).
   - Say "connected" for the étale cover, and "irreducible component" for the curve.
   - Add one line on mu_r- versus G_m-gerbes for Gabber-de Jong.
   - Add one line on choosing the gerbe identification on Y_(1) to restrict to the given one.
   - "(39) of paper 51, whose M is our M^{-1}".
   - Support "fails for general zeta" with the dimensions 23 < 36.
   - Restate (P) in the script's basis and note that it is checked there.
   - Assert or remove "N^2 = 0" in Part 5.
   - Check the GIT theorem number.

## Confidence

| Item | Confidence |
|---|---|
| Lemma graph | ~99% |
| Prop. hodgefamily, given (P), the transform model and the cited theorems | ~94% (local step lower-risk than the note says) |
| Lemma firstorder and Theorem hodge(a) lift, given Prop. class | ~95% |
| Theorem hodge(b), given (a) | ~96% |

This is an AI review of an AI write-up, so errors may be correlated.
