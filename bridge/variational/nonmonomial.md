# Line E: can a non-monomial cover source dominate a Weil locus?

*Written by an AI sub-agent (line E, 23 December 2026). No human mathematician has checked any of it.*

Script: `e_count.py`, output `e_count_output.txt` (same directory; Python 3.8, standard library only, runs in
seconds). Every count quoted below is asserted in that script.

## 0. Answer

**For dominance: EXCLUDED where it would be new, and ALREADY DONE where it works. The door is not unopened.**

1. The premise of this line is wrong. The board's dominant sources are already non-monomial. G_34 (rStation 56),
   <W(E_8), i> (66, 67), G_31, G_24, G_29 (58), G_27 and scalar extensions of G_31, G_24, G_26, H_4 (57, 68) are
   primitive linear groups, and a primitive irreducible representation is not induced from any proper subgroup,
   so it is not monomial. Severn's "monomial representations are excluded for n >= 4" is the same statement as
   rStation 58's "dim Phi <= 3m for all imprimitive reflection groups".
2. For imaginary quadratic K the non-monomial case is classified on rStation: paper 75 (primitive monodromy
   containing a pseudo-reflection), 129 (several reflection-free classes), 115 (field descent). "Reflection-free"
   in 129 does **not** mean non-monomial; it means that no local monodromy is a pseudo-reflection.
3. For CM fields of degree >= 4 with balanced rank m >= 4 (the project's 8-dimensional quartic locus is
   2r = 4, m = 4) I found no statement on the board, and the count here says: **no primitive source containing a
   reflection dominates; the best ones miss by exactly one dimension** (G_27, and scalar extensions of H_4, G_31,
   G_32, G_33, G_34, W(E_8)). The reflection-free case needs degree >= 9 and is not closed here.
4. The obstruction that bites is still the dimension count. The endomorphism algebra does not bite (non-monomial
   representations with quartic CM character field exist, e.g. the Valentiner group G_27 over Q(sqrt5, sqrt-3)),
   and the signature does not bite (order-2 reflections are automatically balanced).

## 1. The dimension budget

**Chevalley-Weil on P^1.** G-cover X -> P^1 with local monodromies g_1..g_s (product one, generating G), sigma
irreducible and non-trivial of dimension n, M_sigma = Hom_G(sigma, H^1(X,C)). Write the eigenvalues of
sigma(g_i) as exp(2 pi i theta), theta in [0,1), c_i = codimension of the fixed space, age_i = sum of the theta.

    m := dim M_sigma = -2n + sum_i c_i
    h^{1,0}(sigma) = -n + sum_i age_i(sigma),   h^{0,1}(sigma) = h^{1,0}(sigma-bar) = -n + sum_i (c_i - age_i)

(up to the usual choice of which of sigma, sigma-bar is called holomorphic). Hand checks, all in the script:
Klein's quartic (PSL(2,7), signature (2,3,7), genus 3) gives (m, h10, h01) = (1,0,1) for one 3-dimensional
representation and (1,1,0) for its conjugate, as it must; A_5 with (2,3,5) (genus 0) gives m = 0; y^5 = x(x-1)
gives m = 1 for each of the four characters (genus 2).

**The abelian variety.** If F = Q(chi_sigma) and the Schur index is 1, the sigma-part defines an abelian
variety B_sigma with F inside End^0, dim_F H^1(B_sigma, Q) = m, and signature (h^{1,0}(sigma^tau), h^{0,1}(sigma^tau))
at the embedding tau of F.

**The target.** For a CM field K of degree 2r and a K-hermitian space of dimension d with signatures (p_j, q_j)
at the r places, the period domain is prod_j U(p_j,q_j)/(U(p_j) x U(q_j)); its tangent space is
sum_j Hom(V_j^{1,0}, V_j^{0,1}), so

    dim(locus) = sum_j p_j q_j,   = r (d/2)^2 in the balanced (Weil) case.

Imaginary quadratic K, d = 2n: n^2, so **9 for sixfolds**, 16 for eightfolds. "rk mu = n^2" is this complex
dimension. "2n^2" is either the real dimension or the quartic case r = 2 (our eightfolds: r = 2, d = 4, 2*2^2 = 8;
octic, d = 4: 16). The correct complex number for imaginary quadratic K is n^2.

To dominate the K-Weil locus one needs F = K exactly: if F is strictly larger than K the image lies in the
F-locus, of dimension r_F m^2/4 < r_K (m [F:K])^2/4.

**The inequality.** The base has dimension s - 3. Put rho_i = c_i - 1 >= 0 (zero exactly for pseudo-reflections).
Then s = 2n + m - sum rho_i and dominance of a balanced rank-m locus needs

    2n + m - 3 - sum_i rho_i  >=  r m^2 / 4.                                   (*)

Consequences: n >= (r m^2/4 - m + 3)/2, and almost all local monodromies must be reflections.
- r=1, m=6 (Weil sixfolds): n >= 3.   r=1, m=8: n >= 5.5 (this is the scouting report's (q^2-2q+3)/2).
- r=2, m=4 (our locus, dimension 8): n >= 3.5, and sum rho <= 2n - 7.
- r=2, m=6: n >= 7.5.  r=3, m=4: n >= 5.5.  r=4, m=4: n >= 7.5.
- no reflections at all (all c_i >= 2): n >= r m^2/4 + 3 - m/2, i.e. n >= 15 for (r,m) = (1,8), n >= 9 for (2,4).

(*) does not see monomial versus non-monomial. The monomial case has a second bound (section 3).

**Balance.** Balanced means sum_i age_i(sigma^tau) = (sum c_i)/2 for every tau. A reflection of order 2 has
age 1/2 = c/2, so a tuple of order-2 reflections is balanced at every embedding with no condition. This is why
G_34, G_27, G_31, G_24 (all reflections of order 2) work without any signature bookkeeping.

**Higher-genus base.** For base genus h >= 1: m = (2h-2)n + sum c_i and the moduli number is 3h-3+s. For n >= 2
and h >= 2, r m^2/4 >= (4(h-1)+s)^2/4 > 3(h-1)+s, so never; for h = 1 only s = 4 reflections, m = 4, r = 1.
So non-monomial sources over a base of positive genus reach at most Weil fourfolds. An imprimitive
sigma = Ind_H^G(tau) is the tau-part of X -> X/H, a sub-family of the (H, tau) Hurwitz family over the curve X/H,
so the same bounds apply and one may assume sigma primitive and the base P^1.

## 2. Groups with non-monomial irreducibles and their character fields

Monomial implies imprimitive (for dimension >= 2), so every primitive representation is non-monomial.
From memory of the standard character tables (only the two trace values marked * are checked in the script):

| G | non-monomial irreducibles | character field | CM? |
|---|---|---|---|
| SL(2,3) | the three 2-dim (no subgroup of index 2); this is G_4 | Q, Q(sqrt-3), Q(sqrt-3) | quadratic CM |
| A_5 | 3, 3' (no index-3 subgroup), 4 | Q(sqrt5)*, Q | real |
| SL(2,5) | 2, 2', 4', 6 | Q(sqrt5) or Q, quaternionic (Schur index 2) | real; gives Type III |
| PSL(2,7) | 3, 3-bar, 6 | Q(sqrt-7)*, Q | quadratic CM (G_24 = PSL(2,7) x 2) |
| A_6 | 5, 5', 8, 8', 9, 10 (some monomial) | Q or Q(sqrt5) | real |
| 3.A_6 | 3-dim Valentiner representation (G_27 = 3.A_6 x 2) | Q(sqrt5, sqrt-3) | **quartic CM** |
| rank-2 Shephard-Todd G_9..G_22 | 2-dim | Q(zeta_8), Q(zeta_12), Q(zeta_5), Q(i,sqrt5), ... | quartic CM and larger |
| any real primitive (G, tau) times mu_k | tau (x) chi | Q(chi_tau)(zeta_k) | CM of degree phi(k)[Q(chi_tau):Q] |

So a non-monomial sigma can carry a CM field of degree >= 4: the smallest genuine example is the Valentiner
group, and scalar extensions give Q(zeta_5), Q(zeta_8), Q(zeta_12), Q(i, sqrt5) on H_4, F_4, E_6, E_7, E_8,
S_{n+1}. The "endomorphism algebra too small" obstruction does not exist. rStation 57 and 68 already use exactly
these groups over quartic CM fields (for rank 3, unbalanced signatures, 4-dimensional loci).

## 3. Which obstruction bites

**Not the factorisation.** Severn's monomial bound: for sigma = Ind_H^G(lambda), M_sigma is the lambda-part of a
cyclic cover Z -> Y = X/H, the period map factors through the moduli of (Y, b branch points), of dimension
3g_Y - 3 + b, while m = 2g_Y - 2 + b. Then 3g_Y - 3 + b <= 3m/2, and 3m/2 >= r m^2/4 only for m <= 6/r: Weil
fourfolds and sixfolds over quadratic K (Schoen's etale triple covers of genus 3 and 4), nothing else. For
primitive sigma there is no such factorisation.

A warning that the right dividing line is not "monomial": sigma = std (x) chi on S_N x mu_k is primitive, but
sigma + (1 (x) chi) = Ind(chi), so it is a relative Prym of a cyclic cover and the factorisation still applies.
Example: S_15 x mu_5, ten transpositions and two elements zeta^{+-1}.(5,5,5): n = 14, m = 4, balanced, s = 12,
base 9 >= 8, so (*) passes over Q(zeta_5); but it is the family of etale Z/5-covers of genus-3 curves, 6 moduli.
In general, with b' scalar points, (*) and the factorisation bound together leave only r = 1, m <= 6 (argument:
for b' >= 4 Riemann-Hurwitz on Y gives s - 3 <= m + 3; for b' <= 3 the factorisation gives 3(m+1)/2 >= r m^2/4;
swept in part C of the script for N <= 40). rStation 75 and 115 call these "twisted deleted permutation modules"
and treat them for quadratic K.

**Not the endomorphism algebra, not the signature** (sections 1, 2).

**The dimension count (*) plus classification.** Suppose sigma is primitive and at least one g_i is a
pseudo-reflection (forced by (*) unless n is large, see below). Let R be the normal subgroup generated by the
reflections in sigma(G). Primitive implies sigma|R is isotypic (Clifford); a reflection cannot act on e copies
of a representation with e > 1; so R is an irreducible reflection group of rank n and G normalises it.
- For n >= 5 the imprimitivity system of G(m,p,n) is unique, so R is primitive: R = S_{n+1}, G_33, G_34,
  W(E_6), W(E_7), W(E_8), and G is contained in R.C^* (normaliser; from memory). S_{n+1} is the relative-Prym case above.
- An element zeta.r outside R has c = n - (multiplicity of zeta^{-1} in r) >= n - a(d), where d = ord(zeta) and
  a(d) = number of degrees of R divisible by d (Springer). Product one forces at least two such elements.
- Part B of the script runs this over all primitive Shephard-Todd groups of rank >= 3 and all scalar extensions
  with CM character field of degree <= 8. Rank 2 never satisfies (*) for r m^2/4 >= 8.

Result (deficit = target dimension minus s - 3, best case):

| target | dominant (deficit <= 0) | hypersurface (deficit 1) | next |
|---|---|---|---|
| quadratic K, m = 6 (dim 9) | G_24, G_25, G_26, G_29, G_31, G_32, G_33, G_34, F_4/E_6/E_7/E_8 . mu_3 or mu_4 | | |
| quadratic K, m = 8 (dim 16) | **G_34 only** | G_33, W(E_8).mu_3, W(E_8).mu_4 | |
| quadratic K, m = 10 (dim 25) | none | none | G_34: deficit 6 |
| **quartic K, m = 4 (dim 8)** | **none** | G_27; H_4.mu_k (k=3,4,5); G_31.mu_k (k=3,8); G_32.mu_4; G_33.mu_4; G_34.mu_4; W(E_8).mu_k (k=5,8,12) | deficit 3 |
| quartic K, m = 6 (dim 18) | none | none | deficit 9 |
| sextic K, m = 4 (dim 12) | none | none | deficit 7 |
| octic K, m = 4 (dim 16) | none | none | deficit 11 |

"Dominant" and "hypersurface" in this table mean only that the count allows it; balance (for groups with
reflections of order 3) and the actual period rank are further conditions that I did not check.

The m = 8 quadratic row reproduces the classification in the abstract of rStation 75 ("W(E_8).mu_k (k = 3, 4),
G_33 or G_34") and the branch data in the abstract of 67 (eighteen branch points, sixteen reflections, two
rank-four involutions); the script asserts this. I take that as a check of the method.

For quartic K, m = 4 the reflection case is complete without the normaliser fact: n = 3 gives sum rho <= -1;
n = 4 gives sum rho <= 1, and a single non-reflection equals the inverse of a product of reflections, so G = R,
a primitive rank-4 reflection group, none of which has a quartic CM field; n >= 5 is the list above.

**Reflection-free.** If no g_i is a reflection, n >= 15 for (r,m) = (1,8) and n >= 9 for (2,4), with all c_i
equal or close to 2. For quadratic K, rStation 75 (abstract) pushes this to degree >= 23 for m = 8 and >= 14 for
m = 6 "using a theorem of Guralnick and Tiep", and 129 excludes scalar twists of Specht modules (n-2,2),
(n-2,1,1), Weil representations of Sp and GU, and 600 character-table pairs. For degree >= 4 I did not do this.
Primitive groups generated by elements with fixed space of codimension 2 in degree >= 9 are, as far as I
remember (Huffman-Wales), essentially alternating and symmetric groups in the deleted permutation module, whose
field is Q; scalar twists are the relative-Prym case. I expect exclusion but have not proved it.

**Plainly:** non-monomial sources are not excluded by a structural obstruction and are not unexplored. They are
the board's main tool. They are limited by the same count as everything else, the count is sharp (G_34 realises
equality minus one at m = 8), and above it there is nothing: no group for quadratic K with m >= 10, and no
group for CM degree >= 4 with m >= 4.

## 4. One concrete attempt: the Valentiner group

G = G_27 = 3.A_6 x 2 (order 2160), sigma the 3-dimensional reflection representation, primitive.

| quantity | value |
|---|---|
| character field | F = Q(sqrt5, sqrt-3), quartic CM, r = 2 |
| branch data | 10 reflections of order 2; exists, e.g. (r1,r1,r2,r2,r3,r3,r1,r1,r2,r2) for generating reflections r1,r2,r3 |
| Hurwitz family | s - 3 = 7 |
| dim_F of sigma-part | m = -6 + 10 = 4; B_sigma is an abelian eightfold |
| signature | (2,2) at both places (each reflection has age 1/2) |
| generic endomorphism algebra | F, if the monodromy is Zariski dense in SU(2,2)^2 (not computed) |
| target Weil locus | 2 * 2^2 = 8 |
| deficit | 1: at best a hypersurface |

It does not dominate. The curve has genus 3241, so I did not attempt the rank of the period map.
This is the "smoothed ten-reflection cover" of rStation 57 (abstract), which uses its boundary to dominate
4-dimensional rank-3 loci over the same field; I did not find the eightfold family itself studied as a
hypersurface in the (2,2),(2,2) locus, on the evidence of abstracts only.

Two remarks on value. (a) With rStation 40 and the CM theorem, Weil classes are algebraic on every member, so if
the period map is generically finite this is a 7-dimensional family inside an 8-dimensional quartic Weil locus:
a positive-dimensional statement short of dominance, which is line C's question. But it is a countable-union
statement again: Hecke translates of a hypersurface are still meagre. rStation 67's transfer principle turns a
hypersurface in the (m,m) domain into the whole (m-1,m-1) domain; applied here it would only reach rank 2.
To get the full (2,2),(2,2) locus that way one needs a hypersurface source at quartic K, m = 6, where the best
deficit is 9. (b) None of these fields is ours. The hypersurface candidates live over Q(sqrt5, sqrt-3),
Q(i, sqrt5), Q(zeta_5), Q(zeta_8), Q(zeta_12); our eightfolds have K = Q(sqrt33, sqrt-3), Q(sqrt21, sqrt-3) and
the cyclic quartic field of conductor 13, which are not character fields of any group in the table.

## 5. Verdict and odds

**EXCLUDED** as a route to a new dominant family. Proof sketch: (*) in section 1; Clifford plus Shephard-Todd in
section 3; Springer's bound for scalar extensions; the finite check in the script; the relative-Prym
factorisation for S_N x mu_k. Gaps: the reflection-free case for CM degree >= 4 (degree >= 9, expected empty),
and the ingredients recalled from memory listed in section 7.

My odds:
- a non-monomial cover source dominates a Weil locus not already covered (quadratic K with m >= 8 other than
  Q(sqrt-3), m = 8; or any CM degree >= 4 with m >= 4): **under 2%** (it would have to be reflection-free of
  degree >= 9, respectively >= 23 by rStation 75).
- EXCLUDED, with the gaps closable by known classification theorems: **about 90%**.
- OPEN AND HARD (some reflection-free family survives the count but its period rank cannot be decided): **about 8%**.
- PROMISING for dominance: **under 2%**. For a hypersurface family in a quartic (2,2),(2,2) locus the count
  allows it (about 60% that G_27 x 10 has period rank 7), but I see no way to use it for (V), and it is not over
  our fields.

**Do rStation 58, 75, 129 cover the non-monomial case?**
- 58: yes for reflection groups, both sides: the 3m bound for imprimitive (monomial) groups and uniqueness of
  G_34 at m = 4 across the Shephard-Todd list. Quadratic K only.
- 75: yes, this is the paper that answers line E's question for quadratic K. Its hypothesis is "the primitive
  part of the monodromy contains a pseudo-reflection"; it reduces to primitive (non-monomial) monodromy and
  classifies.
- 129: "reflection-free" there means no pseudo-reflection in the primitive monodromy group. It is a different
  axis from monomial/non-monomial: G_34 is non-monomial and not reflection-free. 129 covers some reflection-free
  non-monomial classes and says itself that these are "exclusions within stated classes".
- 115: field descent (character field of the primitive piece larger than K), sixfolds, quadratic K.
- None of the four treats CM fields of degree >= 4 in the balanced case. That part of this report (the quartic
  row of the table: no dominance, deficit exactly one) I did not find on the board; it confirms and extends the
  scouting report's by-hand remark about G_27. It is a negative statement of the same kind as 75.

Recommendation: close line E. Correct PLAN.md's sentence that every construction on the board is monomial; ours
are, the board's dominant ones are not.

## 6. What was checked and how

- Chevalley-Weil formulas: three hand cases, in the script.
- (*) and all table entries: script part B; cross-checked against the abstracts of rStation 75 and 67.
- S_N x mu_k: inequality by hand, sweep N <= 40 in part C.
- Two character values (PSL(2,7) on order 7, A_5 on order 5): numerically.
- Not checked: any period-map rank; any monodromy group; balance for the scalar-extension hypersurface
  candidates other than G_27 (the count is a necessary condition only).

## 7. Taken from memory, and sources not reached

From memory, not from an opened text:
- Degrees and fields of definition of G_23..G_37 and the rank-2 fields in section 2 (Shephard-Todd tables);
  centre order = gcd of degrees; all reflections of G_24, G_27, G_29, G_31, G_33, G_34 have order 2.
- Springer's theorem (maximal eigenspace dimension a(d)).
- Imprimitive irreducible reflection groups are exactly G(m,p,n); uniqueness of the imprimitivity system for
  n >= 5; N_GL(R) = R.C^* for R = S_{n+1}, G_33, G_34, W(E_6,7,8).
- Clifford's theorem in the form "primitive implies quasi-primitive".
- Character tables behind section 2 (A_5, SL(2,3), SL(2,5), PSL(2,7), A_6, 3.A_6), monomiality claims included.
- Huffman-Wales on groups generated by elements with a codimension-2 fixed space; statement not verified.
- Schoen's Prym constructions for Weil fourfolds and sixfolds over Q(sqrt-3); Markman's results on Weil
  fourfolds and sixfolds (scope by discriminant not checked).
- No GAP, Sage or Magma on this machine; no character table was computed.

Read, but only as abstracts (public rStation API copies already in the session scratchpad, fetched by another
line; authors' claims, AI-reviewed only): 47, 53, 56, 57, 58, 66, 67, 68, 75, 115, 129, 277. No manuscript body
was read.

Not reached / not opened by me:
- Severn's two papers (aiXiv:2610.02400, 2610.02428; Zenodo 23422649, 23422651). The quotation from the scope
  section and the description of mechanism (L)+(D) are as reported by line C. I do not know which group Severn
  uses; if it is a primitive reflection group, his own source is non-monomial.
- The manuscripts of rStation 75, 129, 115 (the Guralnick-Tiep step and the exact definition of "primitive part").
- Shephard-Todd 1954, Springer 1974, Huffman-Wales, Guralnick-Tiep.
