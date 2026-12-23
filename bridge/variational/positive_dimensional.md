Written by an AI sub-agent (Claude) on 23 December 2026. No human mathematician has checked it.

# Line C: is a positive-dimensional statement reachable from our points?

Script: `v_posdim.py` (output saved in `v_posdim_output.txt`), same directory. Parts A–C and E are exact; part D is floating point.

## 0. Bottom line

- **Yes, positive-dimensional families exist, and no, they are not new and cannot be spread.** One- and two-parameter families of quartic-CM Weil eightfolds (rank 4, signature (2,2),(2,2)) with algebraic Weil classes at every member are obtained by folding cyclic covers with a rotational symmetry. This is already **rStation 133, Theorem 2** (18 November 2026): five two-parameter families, unconditional, with full Hodge group at the very general member.
- **The literal construction of the brief (keep our carrier, add one free orbit) leaves the locus.** The rank over K goes from 4 to 10, so the family lives in a 50-dimensional locus of abelian 20-folds (100-dimensional for the octic field), not in the 8-dimensional one. It is still of Weil type for the same K and its period does vary.
- **Inside the 8-dimensional locus** the rotation can have order 2 or 3 only, and the family has 1 or 2 moduli. The fields of our eightfolds (c) and (d) occur (m = 21, 13, order 3); the field of (b) and the octic field of ξ55 cannot occur.
- **Nothing propagates off such a family.** Every known way of reaching a whole locus (Severn; rStation 56, 66, 67) needs a period image that is open, or a hypersurface, in some unitary domain. Monomial (folded cyclic) families are too small by a wide margin; Severn's scope section says this in one paragraph. Line C is dead as a route to (V).
- Possible minor residue: the order-3 families for the fields of (c) and (d) are not in the list of 133 (which has order 2 only for quartic fields). That would be one more family of examples, which the scouting report advises against.

## 1. The coordinator's question on Severn

Opened: TeX sources of Zenodo 23422651 (transfer theorem) and 23422649 (sixfolds), abstracts of all three records.

- **Mechanism: dominance, then Baire.** Transfer theorem, hypothesis (D): "rk μ_{C_1} = n² at some C_1 ∈ S". The proof gets a Euclidean-open subset of the Weil moduli space inside the algebraic locus; that locus is a countable union of closed algebraic subsets (relative Hilbert schemes); Baire gives the whole space.
- Severn's own remark: "a class datum with (L) whose components all fail (D) carries cycles on a family too small to spread. The datum of G_25 … (L) holds, and its family has dimension 8 < 9."
- The "degeneration" in the sixfold paper only **certifies** (D) (nilpotent orbit theorem at a maximal degeneration). It does not replace dominance.
- **Compensation** (Schoen 1998, Prop. 10, generalised) is the one step that is not dominance: a decided cell of 2n-folds, n ≥ 4, decides all sixfold cells via A × (E × Ē)^k and contraction with divisor classes. It goes down from a cell already decided at every member. The proof looks field-independent, but for quartic K it would first need a dominant family onto a larger quartic cell.
- **Where it stops.** Scope section: "When the character field of σ is a CM field of higher degree … Definition does not apply." And: "Monomial representations are excluded for n ≥ 4, for any group, by dimension", because for σ induced from a linear character the period map factors through the moduli of the pointed quotient curve, of dimension at most 3n. Our folded carriers are monomial.
- rStation 67 weakens dominance to "a local hypersurface in the (m,m) domain" to reach every (m−1,m−1) target ("full sixteen-dimensional dominance is unnecessary"). Still codimension one in a larger domain; see §6.

## 2. Convention and controls (script part A)

Hodge character: a = (a_0,…,a_{n+1}), a_j ∈ Z/m nonzero, Σa_j = 0, and Σ_j ⟨t·a_j/m⟩ = (n+2)/2 for every unit t.

| tuple | result |
|---|---|
| a55 = (1,31,81,91,71,55) mod 110 | Hodge |
| a68 = (1,13,53,77,157,161,169,185) mod 204 | Hodge |
| control (1,1,1,1,1,105) mod 110 | not Hodge |
| control (1,31,81,91,73,53) mod 110 | not Hodge |
| our carriers (b), (c), (d) | Hodge, exponents permuted by u |

## 3. The literal construction: add one free orbit (part B)

Curve: the carrier's branch points, plus s·ζ_N^k with exponents b·u^k, plus ∞ if the exponent sum forces it. The rotation still lifts for every b, because the exponent at ζ_N·p is u times the exponent at p.

| carrier | m | N | [K:Q] | admissible b | new K-rank | dim A'_s | dim of its Weil locus | dim family |
|---|---|---|---|---|---|---|---|---|
| ξ55 | 110 | 5 | 8 | 41 | 10 | 40 | 100 | 1 |
| (b) | 66 | 5 | 4 | 41 | 10 | 20 | 50 | 1 |
| (c) | 84 | 6 | 4 | 57 | 10 | 20 | 50 | 1 |
| (d) | 39 | 6 | 4 | 26 | 10 | 20 | 50 | 1 |

"Admissible" means the extended tuple is a Hodge character, so the signature is (5,5) at every embedding.

- **Does it fold?** Yes. Same Morita argument; H¹(A'_s) is the space of σ-invariants, of K-dimension equal to the F-rank, which is (number of branch points) − 2.
- **Same K, Weil type?** Yes for the admissible b. For N = 5 a branch point at ∞ is forced (4 + 5 = 9 is odd).
- **Same locus?** No. The rank is 10, not 4. The old 8-dimensional locus is not the ambient space.
- **Does the family meet our point?** Not inside a common locus. When the free orbit collapses to 0 with Σ b·u^k ≡ 0, the main component of the limit is our carrier, so the limit of A'_s has A' as a factor next to the folded tail. That is a boundary or product point of the 50-dimensional locus. I did not work out the limit beyond this.
- **Algebraicity along the family.** The determinant lines are CM-supplied at every configuration (OpenAI Cor. 3.5, as described in our notes), so with (CM) the Weil classes are algebraic at every s. Without (CM) one needs the extended Fermat character to be algebraic.

## 4. Families inside the 8- and 16-dimensional loci (part C)

Rank 4 means six branch points. With a rotation of order N acting faithfully on exponents, 6 = N·k + e (k free orbits, e ∈ {0,1,2} fixed branch points). The quotient line carries 0, ∞ and k orbit images, so there are k − 1 moduli. At least one modulus forces (N,k,e) ∈ {(3,2,0), (2,2,2), (2,3,0)}.

So φ(m) = N·[K:Q] with N ∈ {2,3}. For quartic K (locus dimension 8), families up to multiplication by units:

| m | u | N | orbits, fixed | moduli | families | non-simple |
|---|---|---|---|---|---|---|
| 13 | 3 | 3 | 2, 0 | 1 | 1 | 0 |
| 21 | 4 | 3 | 2, 0 | 1 | 3 | 2 |
| 28 | 9 | 3 | 2, 0 | 1 | 2 | 1 |
| 36 | 13 | 3 | 2, 0 | 1 | 1 | 0 |
| 15, 16, 20, 24 | several | 2 | 2, 2 | 1 | 1 to 21 each | 0 to 12 |
| 15, 16, 20, 24 | several | 2 | 3, 0 | 2 | 1 to 12 each | 0 to 4 |

"Simple" means the tuple is closed under a ↦ −a. The full table, including octic K (m = 32, 35, 39, 40, 45, 48, 52, 56, 60, 72, 84; locus dimension 16), is in the output file.

- **Field of (d)**, the cyclic quartic subfield of Q(ζ13): one family, (1,3,9 | 12,10,4) mod 13, a simple tuple.
- **Field of (c)**, Q(√21,√−3) = Q(ζ21)^⟨4⟩: three families, e.g. (1,4,16 | 9,15,18) mod 21, non-simple.
- **Field of (b)**, Q(√33,√−3): needs 11 | m with φ(m) ∈ {8,12}. Impossible.
- **Field of ξ55**, Q(ζ5,√−11): needs 55 | m with φ(m) ∈ {16,24}. Impossible.

Dimensions for a quartic family: configurations with the symmetry 1 or 2; period image 1 or 2 (§5); Weil locus 8.

Not examined: non-cyclic symmetry groups of the configuration (dihedral etc.), rotations whose action on exponents is not faithful, base curves of positive genus.

Not computed: the hermitian discriminant of these families. So I do not know whether the m = 13 and m = 21 families lie in the same (split) cell as our points (d) and (c). There is no reason for our points to lie on these curves.

## 5. The period varies, and a fibre is simple (parts D, E)

- **Infinitesimal argument.** For a unit character with signature (p,q), p,q ≥ 1, the differential of the eigen-period map on M_{0,n+2} is dual to the multiplication H⁰(O(p−1)) ⊗ H⁰(O(q−1)) → H⁰(O(n−2)), which is surjective. So the period map of the full configuration space is an immersion, and a non-trivial family of configurations gives a non-constant J^new, hence non-constant A'_s (J^new ~ A'^N, countably many isogenies). Derived here from memory of the standard computation, not from an opened text.
- **For m = 13** there is a second argument: m is prime, J = J^new, and Torelli applies to the non-isotrivial family of curves.
- **Numerical check (float).** m = 13, tuple (1,3,9 | 12,10,4), Plücker ratios of the 2×4 period matrix on a fixed chain of segments: they change by 1.2 in absolute value between s = 2 and s = 2.2. Control: scaling all six points by 1.1 changes them by 3·10⁻³⁰.
- **Exact check at s = 2.** For m = 13 (primes 79, 157) and m = 21, tuple (1,4,16 | 9,15,18) (primes 43, 127): the Frobenius polynomial of A'_2 has degree 16, is irreducible over Q, has no root-of-unity ratio, and the two fields Q(π_p), Q(π_q) are not isomorphic. Hence End⁰(A'_2) over Q̄ is a field containing K of degree 4 or 8, and A'_2 is absolutely simple and not CM. I did not run the intermediate-field test, so End⁰ = K is not proved here.

Consequence: these families are not inside the trivial product sublocus of §6(b).

## 6. Is it new, and is it worth anything?

**Not new.**
- rStation 133, Theorem 2 (manuscript opened): "five two-parameter families of two-place quartic-CM Weil eightfolds", (m,d,u) = (15,2,4), (20,2,9), (24,2,5), (24,2,7), (24,2,11), three orbits, a_0 = a_∞ = 0. Weil space algebraic at every member by Fermat planes; very general member has End⁰ = F_0 and Hg = Res SU; all powers, classical and generalized. These are my rows (N,k,e) = (2,3,0).
- 133 states its limitation itself: "low-dimensional Fermat-dominated loci (dim U_r − 1 < q² − 1)" and lists complete moduli as open.
- rStation 150 has the analogous statement over an elliptic base, "within r-dimensional cover loci inside q²-dimensional PEL domains".
- rStation 40 with (CM) gives the determinant classes at every member of every Galois cover family, so every row of §4 has algebraic Weil classes given (CM).
- OpenAI Theorem 1.1 concerns Hodge-generic points of the full marked family. The symmetric subfamily is not Hodge-generic there, so it is not contained in that theorem; but it is the generic member of the metacyclic family and falls under 40 and 133.

**What a non-dominant family adds: nothing towards a locus.**
- The algebraic locus is a countable union of closed subvarieties. A curve or surface inside it says nothing about its complement.
- 56, 66 and Severn need an open period image. 67 needs a hypersurface in the next domain up. By the count of 67 (target fixed, one transverse Weil-surface direction), reaching a rank-4 quartic target from a rank-2m source needs a source of dimension about 8m − 8 in a domain of dimension 2m². A cyclic family of rank 2m has at most 2m − 1 moduli. The extension of 67's count beyond its own case is my extrapolation and is not checked; the gap is too wide for the details to matter.

**(b) Products and isogeny translates.**
- Isogeny translates of one point are points.
- Products do give a positive-dimensional sublocus for free: A = B × B' with B, B' of K-rank 2 and signature (1,1). Then W_K(A) = ∧²_K H¹(B) ⊗ ∧²_K H¹(B'), a product of (1,1)-classes, algebraic by Lefschetz. This sublocus has dimension 4 inside the 8-dimensional locus (when the form splits as a sum of two planes). So "positive-dimensional with algebraic Weil classes" is by itself worthless; the bar is a family whose general member has Hodge group Res SU, which is what 133 provides.

**(c) Hecke orbit.**
- Algebraicity is preserved by isogeny, so the Weil classes are algebraic on the whole Hecke orbit of each of our points.
- The orbit is countable. It is dense in its connected component (rational points of the simply connected group are dense in the real points), so its Zariski closure is the whole 8-dimensional locus.
- This gives nothing: a countable union of closed subvarieties can contain a dense countable set with every member a separate point. One would need the cycles at infinitely many orbit points to lie in one bounded family (bounded degree for a fixed polarization), and the degree of a transported cycle grows with the degree of the isogeny. This is form 2 of (V) in the scouting report.

## 7. Verdict

Mechanism (a) does not collapse: the signature stays balanced for many b, the folded variety is of Weil type for the same K, and the period moves. It fails for a different reason. Either the rank changes and the family leaves the locus (§3), or the rank is kept and one lands in the known metacyclic families of rStation 133 with at most 2 of 8 dimensions (§4). In both cases there is no mechanism to leave the family. I stop here.

## 8. From memory, and not reached

From memory, not from an opened text:
- the cup-product description of the differential of the eigen-period map and its duality with multiplication of sections (§5);
- density of Hecke orbits via real approximation for the simply connected group;
- the Lefschetz (1,1) argument for the product sublocus and its dimension count (§6b);
- the folding statement (K-rank of A' equals the F-rank), taken from our own notes 201/206 rather than from rStation 3 or [3] there;
- OpenAI Cor. 3.5 and Theorem 1.1, taken as described in our notes and in the scouting report; the OpenAI text was not reopened;
- Schoen 1988 (simple tuples) and Schoen 1998, known only through our notes and Severn's citations.

Opened in this session:
- Severn, Zenodo 23422651 `transfer-theorem.tex` (sections Dominance, Spreading, Transfer, Constraints, Scope) and 23422649 `weil-sixfolds-qsqrt3.tex` (Compensation, G34 datum, Scope); Zenodo abstracts of 23422649, 23377274, 23422651; the aiXiv page 2610.02400.
- rStation 133 manuscript (Theorem 2, table of §4, open problems); rStation 67 manuscript (grep for the hypersurface statement only); full abstracts of 20, 38, 40, 56, 58, 66, 67, 75, 129, 133, 150 through the public API.

Not reached or not done:
- hexagonmath.org; Severn's G32 paper body and all certificate archives; the PDFs.
- Bodies of rStation 40, 56, 58, 66, 75, 129, 150; I did not search all 292 rStation papers for the order-3 quartic families of §4, so their novelty is unknown.
- The hermitian discriminant of the families of §4; End⁰ = K for their fibres (only "a field of degree 4 or 8" at s = 2); non-cyclic symmetry groups.
- No Lean was built, no existing file was edited, nothing was posted.
