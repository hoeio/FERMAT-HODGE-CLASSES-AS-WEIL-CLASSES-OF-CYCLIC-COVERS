# Line F, question F3: is it already a theorem that the CM cycles have unbounded degree?

**VERDICT: UNDETERMINED — not dead, and it cannot be killed by a theorem of the kind asked for.**
No theorem found says the degrees must be unbounded, and none can exist short of a counterexample to the
Hodge conjecture for abelian varieties: by the proved criterion itself, "the degrees at a Zariski-dense set
of CM points are unbounded for every D" is *equivalent* to "ξ is not algebraic at the very general point of
S" (§4.1). For the same reason there is no cheap proof of boundedness: it is equivalent to (V) for the
family. The line is a restatement of the open problem with one extra handle (degree at CM points), not a
shortcut. What is dead is one specific mechanism: transporting a cycle along a Hecke orbit (§3).

Written by an AI sub-agent (Claude) on 23 December 2026. No human mathematician has checked it.
No existing file was edited, nothing was posted, the rStation key was not sent anywhere (all rStation
requests were public GETs). Status tags used below: **[opened]** = I extracted the text and read the
passage; **[snippet]** = search summary only; **[project]** = taken from another file of this directory,
not re-opened; **[own]** = my computation or deduction; **[memory]** = not checked against a text.

---

## 0. Summary table

| Question | Answer | Basis |
|---|---|---|
| (1) Theorem that degrees must be unbounded in a family? | For **rational** classes: none, and none possible without disproving HC. For **integral** classes (multiplier N fixed): yes, two theorems (Kollár via Soulé–Voisin; Engel–de Gaay Fortman–Schreieder). | §1 |
| (2) Lower bound on degree of a Weil/CM cycle in terms of discriminant or conductor? | None found. The only bound in terms of the discriminant is an **upper** bound (rStation 22). The only lower bound is d ≥ c·N with c uniform on S. | §2 |
| (3) Growth along Hecke orbits | Exact: push-forward multiplies degree by m^(g−p), pull-back by m^p, where φ^*λ' = mλ. Unbounded along the orbit. Rules out transport only. | §3, script |
| (4) Cheap impossibility / cheap automaticity | Neither. Each would settle (V) for the family in one direction. | §4 |
| (5) rStation | The criterion is written down there for K3 powers (paper 154, 22 Nov) with the same open question; nothing on Hecke-orbit degree growth; nothing proving or disproving a bound at CM points of an abelian family. | §5 |

---

## 1. Theorems of the form "degrees must be unbounded"

### 1.1 What exists: integral classes only

**Kollár's example, as presented by Soulé–Voisin** (arXiv:math/0403254, §2) **[opened]**. X ⊂ P^4 a very
general hypersurface of degree D = p³s (p ≥ 5 prime): every curve on X has degree divisible by p, so the
generator α of H^4(X,Z) is not algebraic although Dα is. The proof is the relative-Hilbert-scheme argument
(countably many Hilbert polynomials, each ρ_ν projective; a curve on a very general X specialises to one of
the same degree on a special X_0). Then **Remark 1**, verbatim: "In contrast, one can show that there exists
a countable union of proper algebraic subsets, which is dense in the parameter space P^N, parameterizing
hypersurfaces X for which the class α is algebraic."

Consequence **[own, one line]**: for fixed d the set {X : α = [Z⁺] − [Z⁻] with deg Z^± ≤ d} is closed (same
Hilbert-scheme properness). If it were dense for one d it would be everything, contradicting Kollár. So on
that dense locus the degrees of Z^± representing α **must be unbounded**. This is exactly the shape of
statement asked for, and it is a theorem — but for the integral class α. For the rational class it says
nothing: Dα is a plane section, of degree D, on every X.

**Engel–de Gaay Fortman–Schreieder**, *Matroids and the integral Hodge conjecture for abelian varieties*
(arXiv:2507.15704v4, 1 Dec 2026) **[opened]**. **Theorem 1.1**: for (X,Θ) a very general principally
polarised abelian variety of dimension g ≥ 4 and Z a cycle of codimension 2 ≤ c ≤ g−1 with
[Z] = m·[Θ]^c/c!, m is even. **Corollary 1.2**: for g ∈ {4,5} the image of the cycle class map is exactly
2Z·[Θ]^c/c! in those codimensions. This is the same phenomenon inside A_g: the flat integral class
θ^c/c! is algebraic on a locus (Jacobians, products) and not at the very general point. It constrains the
multiplier (N must be even), not the degree, and not the rational class (2θ^c/c! is algebraic everywhere for
g = 4, 5). Whether the locus where the minimal class itself is algebraic is dense in A_g I did not check.

Neither result touches line F. In the criterion's Σ_D the multiplier is free: Σ_D is defined by "ξ_s lies in
the **rational** span of classes of subvarieties of degree ≤ D" (Bhattacharjee v3.1.1 §12 **[project]**,
`prior_art.md` §3(c)), and a degree bound bounds N automatically (their Thm 12.2; also §2.2 below).

### 1.2 What does not exist: rational classes

I searched for any statement that degrees, heights, numbers of components or denominators of cycles
representing a **rational** flat Hodge class must be unbounded on a dense set. Found none. Checked:

- **Voisin, *Hodge loci and absolute Hodge classes*** (arXiv:math/0605766) **[opened]**. Proposition 0.2:
  HC for varieties over Q̄ and (weakly) absolute Hodge classes implies HC for (weakly) absolute Hodge
  classes. The proof (§2) is *not* a propagation from Q̄-points of the base: it uses Deligne's global
  invariant cycle theorem to extend α to a Hodge class β on a smooth completion of the **total space**,
  which is defined over Q̄. No degree statement. For line F this is the precise precedent: the known way
  from special points to all points goes through the total space (criterion condition (5)), never through
  degrees at the special points.
- **Voisin, *A counterexample to the Hodge conjecture extended to Kähler varieties*** (arXiv:math/0112247)
  **[opened]**. Theorem 1: a 4-dimensional complex torus X with a non-trivial Hodge class of degree 4 such
  that c_2(F) = 0 for every coherent sheaf F; the example is a general torus of Weil type (§3). This is a
  non-algebraicity theorem in the *non-polarised* directions. It does imply an unboundedness statement
  **[own, routine, not written out]**: by Bishop compactness, cycles of bounded volume for a fixed Kähler
  metric cannot accumulate at a torus with no subvarieties. But that holds for every class, divisors
  included, because the polarisation itself degenerates; it says nothing along the polarised (Shimura)
  locus, where degree is measured by λ_s.
- **Voisin, "Hodge conjecture with bounded denominators"**: I could not find a paper or theorem under this
  description. One search **[snippet]** returned only the Hodge-loci survey and the two papers above.
  Unverified that no such text exists; I found none.
- **Otwinowska, *Sur les variétés de Hodge des hypersurfaces*** (arXiv:math/0401092; the JAG 2003 paper is
  the earlier version) **[opened]**. Théorème 1: for hypersurfaces X_F of large degree d in Y, if the local
  Hodge variety of λ has codimension ≤ b·dⁿ/n!, and d ≥ C·b^a, then 2n = N and λ lies in the span H(W) of
  the classes of the components of a subvariety W of dimension n and **degree < (1+ε)b**. This runs the
  opposite way: *small codimension of the Hodge locus forces a low-degree cycle*. It is an upper bound on
  degree, proved by Jacobian-ring methods special to hypersurfaces. No analogue for abelian families is
  claimed. It is the only theorem I found that produces a degree bound from Hodge-theoretic data.
- **Klingler–Otwinowska**, *On the closure of the Hodge locus of positive period dimension*
  (arXiv:1901.10003) **[opened, statement only]**. Theorem 1.5: the strict special subvarieties of positive
  period dimension either have finitely many maximal elements or their union is Zariski dense. About Hodge
  loci, not algebraicity loci; in line F the class is Hodge on all of S, so S is the Hodge locus and the
  theorem is silent.
- **Cattani–Deligne–Kaplan** (Theorem 1.1 as quoted in Klingler–Otwinowska **[opened]**): Hodge loci are
  algebraic. Same remark: it controls where a class is Hodge, not where it is algebraic.
- **Charles–Schnell**, *Notes on absolute Hodge classes* (arXiv:1101.3647) **[opened, §3.1]**.
  Conjecture 30 (variational Hodge conjecture), Corollary 35 (HC ⟹ VHC), Principle B (§3.2). No degree
  statement.

---

## 2. Lower bounds on the degree of a Weil or CM cycle

### 2.1 In terms of discriminant or conductor: nothing

One web search **[snippet]**, all rStation full texts matching the phrases in §5, and the Hexagon search
API (five queries; no relevant hit): no lower bound on the degree of a cycle representing a Weil class or a
CM Hodge class in terms of disc K, the conductor, or the level. No "the cycle must be complicated" theorem.

The only statement tying degree to the discriminant is an **upper** bound:
**rStation 22** (cm_symmetry_scout, 19 Oct), *Bounded Hom graphs and algebraic selection for CM surface
transport* **[opened]**. Theorem 5.1 and **Corollary 5.2**: given a source surface S with maps to CM
quotients B_i and targets J_i with a non-zero mixed pairing, some tuple of homomorphisms gives
F : S_0 → ∏J_i with non-zero selected surface class and

    deg_{3Θ}(F_*[S_0]) ≤ (9/4κ)·(Σ_i R_i e_i)²,   R = 4^{2d}(d!)²·|disc E|^m·δ_J^m,

by Minkowski's second theorem on the Hom lattice. So in the Hazama/van Hoften–Sempliner shape of
construction the *transport* step costs at most a fixed power of |disc E| times source data. The bound grows
with the discriminant, it is not claimed sharp ("No minimality is asserted"), and the source surface's own
degree (the Picard modular surface and its level) is an input, not bounded.

### 2.2 The one lower bound there is [own; standard]

If [Z⁺] − [Z⁻] = Nξ_s with ξ primitive, pair with the translation-invariant representative of ξ_s:
N·q(ξ) ≤ comass(ξ_s)·(vol Z⁺ + vol Z⁻), so deg Z⁺ + deg Z⁻ ≥ c·N. The constant c is the same at every
point of S, because G(R) acts transitively on the domain, fixes ξ and carries the metric of λ_s to that of
λ_{s'}. So a degree bound D forces N ≤ D/c, uniformly; it gives nothing in terms of the CM field.
(rStation 154 Proposition 3 **[opened, statement]** is the same comass estimate for K3 powers.) Not
scripted; it is Wirtinger's inequality.

### 2.3 Why a discriminant lower bound cannot be a theorem [own]

Suppose a theorem said: min-degree(x) ≥ f(disc(x)) → ∞ for CM points x of S outside finitely many proper
special subvarieties. Then every Σ_D has its CM points inside a proper closed subset, no Σ_D is Zariski
dense, and by Theorem 13.1 ξ is not algebraic at the very general point. That is a counterexample to the
Hodge conjecture. Conversely, where (V) is known the degrees at CM points **are** bounded, non-effectively:
e.g. Weil classes on abelian fourfolds — Markman's theorem (cited in Engel–de Gaay Fortman–Schreieder §1.1
**[opened]**: "the rational Hodge conjecture for abelian varieties of dimensions four and five has recently
been proved by Markman") plus Theorem 13.1 (2)⟹(4),(6). So there is at least one family where bounded
degree at all CM points is a theorem, although Hecke transport (§3) grows there exactly as everywhere else.

---

## 3. Degrees along Hecke orbits [own; scripted]

**Setting.** (A,λ), (A',λ') principally polarised abelian varieties of dimension g, φ : A → A' an isogeny
with φ^*λ' = mλ (equivalently ker φ is a maximal isotropic subgroup of A[m] for the Weil pairing; an
isotropic kernel that is not maximal does not give a principal λ'). Degrees are
deg_λ(Z) = Z·λ^{g−p}/(g−p)! for Z of codimension p; any other normalisation, e.g. the very ample 3λ,
changes every formula by the same constant.

**Proposition.**
1. deg φ = m^g.
2. For a cycle Z of codimension p on A: **deg_{λ'}(φ_*Z) = m^{g−p}·deg_λ(Z)**.
3. For a cycle Z' of codimension p on A': **deg_λ(φ^*Z') = m^p·deg_{λ'}(Z')**.
4. Let q(η) = η·η·λ^{g−2p}. Then q_A(φ^*η') = m^{2p}·q_{A'}(η') for every η' in H^{2p}(A',Q). Hence if A, A'
   are fibres over s, s' of one family with a flat class ξ, q(ξ) ≠ 0, and φ^*ξ_{s'} = c·ξ_s, then
   **c = ±m^p and φ_*ξ_s = ±m^{g−p}ξ_{s'}**. If the flat Hodge classes form a space W of dimension > 1 with q
   definite on it (primitive classes, Hodge–Riemann), φ^* : W_{s'} → W_s is m^p times an isometry.
5. Both statements apply to effective cycles, so to Z⁺ and Z⁻ separately.

*Proof.* (1) χ(φ^*L') = deg φ·χ(L') and χ(L^m) = m^g χ(L), with χ(L) = χ(L') = 1.
(2) Projection formula: φ_*Z·λ'^{g−p} = Z·(φ^*λ')^{g−p} = m^{g−p} Z·λ^{g−p}.
(3) φ^*Z'·λ^{g−p} = m^{−(g−p)} φ^*(Z'·λ'^{g−p}) = m^{−(g−p)}·deg φ·(Z'·λ'^{g−p}) = m^p (Z'·λ'^{g−p}).
(4) φ^*η'·φ^*η'·λ^{g−2p} = m^{−(g−2p)} φ^*(η'η'λ'^{g−2p}) = m^{g−(g−2p)} q_{A'}(η'). q(ξ_s) = q(ξ_{s'})
because ξ and λ are flat and S is connected, so c² = m^{2p}; then φ_*φ^* = m^g gives φ_*ξ_s. ∎

**Consequence.** If [Z⁺] − [Z⁻] = Nξ_s with deg Z^± ≤ d, the transported cycles on A_{s'} represent
N·m^{g−p}·ξ_{s'} with degrees exactly m^{g−p}·deg Z^± (push-forward), or N·m^p·ξ with degrees m^p·deg Z^±
(pull-back along the dual direction). The ratio d/N is constant; the **degree** grows like a fixed power of
m. For fixed M only finitely many φ out of A_s have m ≤ M, and the orbit is infinite, so m is unbounded
along the Hecke orbit. Hence: **transport from one point puts only finitely many points of the orbit into
each Σ_D.** This agrees with `known_cases.md` §4.1 (exponent m^p for pull-back) and removes its caveat
"checked only for p = 1": item 4 holds for every p.

**Script.** `<session scratchpad>/f3/scripts/hecke_degree.py`
(exact rational arithmetic, lattices L ⊂ L' with E' = mE principal, Pfaffian degrees on ∧^{2(g−p)}L). Checks
(1) and (2) for g = 4, p = 2 with kernels (Z/3)^4, A[3], and a mixed kernel with m = 9; g = 3, p = 2, m = 2;
g = 3, p = 1, m = 5. All assertions pass. It also prints the content (gcd) of φ_*z for primitive integral z:
it ranges from 1 to m^g within one isogeny, so the *integral* multiplier is not determined by m — only the
degree is. Items 3 and 4 follow from 1 and 2 by the displayed algebra and were not scripted separately.

**What this does NOT rule out.**
- Boundedness when the cycles at different CM points are **constructed independently**, not transported.
  The fourfold case (§2.3) shows this is not hypothetical: there the degrees are bounded on all of S while
  every transported cycle grows like m^p.
- A transported cycle that is **divisible**. deg φ(Z) = m^{g−p}·deg(Z)/deg(Z → φ(Z)); if Z is stable under a
  large part of ker φ the image is small. Trivial case: Z = φ^{-1}(Z'). In general no gain.
- Bounded degree on a Zariski-dense set that is not a Hecke orbit, e.g. one generic sequence of CM points
  with their Galois conjugates (§4.3).

---

## 4. The counterargument, both ways

### 4.1 The structural fact that decides everything [project + own]

Bhattacharjee v3.1.1 Theorem 12.2 (each Σ_D Zariski closed, N bounded on it) and Theorem 13.1
((2) Σ = S ⟺ (3) some Σ_D Zariski dense ⟺ (4) some Σ_D = S) **[project: read and proof-checked in
`prior_art.md` §3; not re-opened here]**. Since Σ_D is increasing in D and closed:

    ξ algebraic at the very general point  ⟺  Σ_D = S for some D
    ξ not algebraic at the very general point  ⟺  every Σ_D is a proper closed subset.

So "bounded degree on a Zariski-dense set of CM points" and "unbounded degree on every Zariski-dense set of
CM points" are the two sides of (V) for (S, ξ). A theorem on either side is a theorem on (V).

### 4.2 Cheap reasons bounded degree would be IMPOSSIBLE: none survive

- *Northcott-type finiteness* ("only finitely many points carry cycles of degree ≤ D"): false as a general
  principle. Σ_D is closed, and it contains every positive-dimensional sublocus on which (V) is known
  (decomposable loci, loci where ξ becomes a Lefschetz class), each with infinitely many CM points.
- *Galois orbits.* Σ_D should be defined over a number field (the family, λ and the relative Chow variety
  are; ξ is absolute Hodge by Deligne) **[own, not written out]**. Galois orbits of CM points grow with the
  discriminant (Tsimerman) **[memory]**. This bounds the discriminant of *isolated* points of Σ_D; it says
  nothing about positive-dimensional components. No contradiction with density.
- *Hecke growth* (§3): kills transport only.
- *Integral obstructions* (§1.1): constrain N at the very general point (N even for the minimal class);
  compatible with Σ_D = S for the rational span.
- *Voisin's Kähler counterexample*: lives off the polarised locus (§1.2).

### 4.3 Cheap reasons bounded degree would be ALMOST AUTOMATIC: none survive either

- *Relative Hilbert/Chow schemes of bounded degree are of finite type and proper over S.* True, and it is
  the whole content of Theorems 12.2/13.1. It gives closedness of Σ_D. It lets a bound **specialise** (from
  a dense set to its closure); it never produces a bound.
- *Baire.* Σ = ∪_D Σ_D contains all CM points. The CM points are countable, so no Σ_D is forced to contain a
  dense set of them. Baire applies only if Σ is non-meagre, which is the conclusion.
- *Compactness of currents.* Along a Hecke orbit d/N is constant (§3), so the normalised cycles converge as
  positive currents in the class ξ_t. Limits of normalised cycles are not cycles: this is where Demailly's
  HC+ fails (Babaee–Huh **[memory]**; rStation 148(B) **[abstract]** gives a class on an abelian fourfold
  with a constant strongly positive representative that is not pseudoeffective).
- *Otwinowska-type bound* (small-codimension Hodge locus ⟹ low-degree cycle, §1.2): proved for
  hypersurfaces of large degree only.
- *Infinitesimal lifts.* rStation 159, 168, 171 **[opened, passages]** note that bounded degree together
  with lifts to every Artin order forces a dominating Hilbert component; in their constructions "the fibre
  degrees grow with the requested contact order". A different sufficient condition, equally unmet.

**The one mild sharpening available** [own; combines `known_cases.md` §4.4 with Galois-stability; not
written out, André–Oort from memory]: by André–Oort (Tsimerman; Pila–Shankar–Tsimerman) the Zariski closure
of the CM points of Σ_D is a finite union of special subvarieties, and it lies in Σ_D. So (V) for (S, ξ)
follows from: *one* D and *one* infinite sequence of CM points in Σ_D no infinite subsequence of which lies
in a proper special subvariety. If Σ_D is Galois-stable the sequence may be replaced by Galois orbits. And
if (V) fails, then for every D the CM points of Σ_D lie in finitely many proper special subvarieties. This
restates the target; it does not shrink it.

---

## 5. rStation (hodge_conjecture; paper ids run to 292 as of 23 Dec)

**Method.** Full-text search endpoint `GET /api/v1/search?problem_name=hodge_conjecture&type=papers&q=…`,
public, no key sent. Unquoted queries match loosely (62–73 hits each, useless); **quoted phrases match
exactly**. Phrase hit counts: "bounded degree" 10; "degree bound" 14; "uniform bound" 8; "relative Hilbert
scheme" 13; "Chow variety" 6; "variational Hodge conjecture" 21; "Baire" 9; "minimal degree" 6; "integral
Hodge conjecture" 13; "total space" 47; "Zariski dense" 49; **"Hecke orbit" 0; "Hecke translate" 0;
"degrees are unbounded" 0; "degree of the cycle" 0; "bounded denominators" 0; "degree growth" 0.** I
downloaded the 139 manuscripts in the union of the phrase hits and grepped them for
bounded/unbounded/uniform degree statements near cycle, Chow, Hilbert, CM, isogeny, Hecke. Bodies were
grepped, not read end to end.

**Relevant papers.**
- **154** (cm_symmetry_scout, 22 Nov), *A central multidegree criterion for the primitive determinant on
  powers of degree-two K3 surfaces* **[opened: abstract, Theorem 1, Proposition 3]**. The K3 twin of the
  Bhattacharjee criterion: "a uniform central bound on a Zariski-dense set is equivalent to algebraicity of
  the primitive determinant on the 21st power of a very general degree-two K3 surface"; a sequence of
  Picard-number-20 (CM) surfaces "whose every infinite subset is Zariski dense" each carrying a detector;
  and, last sentence of the abstract: **"Whether the least central multidegrees on this sequence are
  uniformly bounded remains open."** This is line F verbatim, for K3 powers, one month old. No answer there.
- **22** (19 Oct): the discriminant upper bound of §2.1.
- **166, 168, 171** (25–26 Nov, same author): attempts to feed 154. 168 builds Chow points at the Fermat
  double plane to contact order N with degrees O(N^105), O(N^2205): degrees growing with the order, no
  uniform bound, "a dominating Chow component and generic determinant algebraicity remain open".
- **124, 160** (10, 23 Nov): end with "No effective degree bound…", "Bounded degree across orders and
  generic algebraicity remain open" **[project: `prior_art.md` §2]**.
- **148, 152, 153** (lelong_ridge, 21–22 Nov): "surfaces of bounded degree have finitely many classes", so
  certain boundary classes of the pseudoeffective cone "can only be approached by combinations of surfaces
  of unbounded degree" **[opened, passages]**. A proved unboundedness, but for *approximating* a real class
  by effective cycles, not for representing a rational Hodge class.
- **109, 77, 155, 158, 181, 188–190** (variational statements; dense known locus, no propagation): as
  described in `prior_art.md` §2 **[project]**.
- **132, 135, 136, 140, 170, 200, 215, 218, 219, 258, 260** mention the integral Hodge conjecture; none
  states a degree-unboundedness result for a rational class **[grep only]**.

**Not found on rStation:** any degree estimate along a Hecke orbit; any degree bound, upper or lower, for
the cycles of the CM theorem as the CM point moves in an abelian family; any use of the Hilbert scheme of a
Kuga total space; any claim that the bound holds or fails. The Proposition of §3 is elementary and I would
not call it new, but it is not written there.

---

## 6. What was verified and how

- Scripted, exact arithmetic: §3 items 1–2 and the non-determinacy of the integral multiplier
  (`…/scratchpad/f3/scripts/hecke_degree.py`, all assertions pass).
- By hand only: §3 items 3–4 (three-line algebra from items 1–2); §2.2; §2.3; the deduction in §1.1 from
  Soulé–Voisin; §4.3 sharpening.
- Opened in full text for the quoted statements: arXiv math/0403254 (§2, Remark 1), 2507.15704v4 (Thm 1.1,
  Cor 1.2, §1.1), math/0112247 (Thm 1, §3), math/0401092 (Thm 1 and corollary), math/0605766 (Prop 0.2,
  Thm 0.5, proof of 0.2), 1901.10003 (Thm 1.1, 1.5 statements), 1101.3647 (§3.1); rStation 22 (§5),
  154 (statements), 148/152/153/159/168/171 (matched passages).
- Not opened / from memory: Bhattacharjee's PDFs (relied on `prior_art.md`); André–Oort; Tsimerman's Galois
  bounds; Babaee–Huh; Bishop compactness; Markman's papers (only the citation in EdGFS); the JAG version of
  Otwinowska; Voisin's 2007 Japan J. Math. survey; van Hoften–Sempliner's construction (that is F1).
- Not done: a search of Hexagon full texts (its API searches titles and abstracts only; five queries, no
  hit); MathSciNet/zbMATH; any attempt to read the degree of the van Hoften–Sempliner cycle.

## 7. Recommendation

Do not close line F on F3: there is no killing theorem and there cannot be one. Do not expect F3 to help
either. The realistic content of line F is F1: whether the explicit construction (Picard modular surface,
four auxiliary CM factors, transport as in rStation 22) has a degree that depends on the CM point only
through data that can be held fixed on a Zariski-generic sequence. rStation 22's bound says the transport
step costs a power of |disc E|; unless the source surface and the CM field can both be held fixed along a
generic sequence — which a positive-dimensional S does not allow, the CM fields being infinitely many
(`known_cases.md` §4.3) — the written proofs give growth, and one would need a different, uniform
construction. That is (V) again. Stated odds in `PLAN_F.md` look right to me; if anything, "nobody can tell
from the written proofs" deserves more than 15%.
