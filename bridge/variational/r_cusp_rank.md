# Period rank of the G_27 and H_4 x mu_3 ten-point families at a maximal cusp

*Written by an AI sub-agent on 2026-12-28/29. No human mathematician has checked it.*
Script: `r_cusp_rank.py`. Output: `r_cusp_rank_output.txt`. Python 3.8, numpy, sympy. One process, about 12 minutes
(`python3 r_cusp_rank.py 420 150`, where the arguments are the search budgets in seconds for families A and B).

## 0. Answer

**Both families have generic period rank 7. Their images are hypersurfaces in the 8-dimensional Shimura variety.**
This holds for the Hurwitz component that contains the start tuple (section 5).

| family | group order (exact) | m | signature at the 4 embeddings | max Q-rank of span(N_e) | exact? |
|---|---|---|---|---|---|
| A: G_27, 10 reflections | 2160 | 4 | (2,2) at all four | **7** | yes, 8 distinct (tuple, tree) pairs |
| B: H_4 x mu_3, 8 refl. + omega g + omega^-1 g^-1 | 43200 | 4 | (2,2) at all four | **7** | yes, 16 distinct pairs, including the start tuple itself |

So the lower bound is 7. The base has dimension 7, so the bound is sharp and the period map is generically finite.

- **Family B** reaches rank 7 at the start tuple itself, (ra,ra,rb,rb,rc,rc,rd,rd,x1,x2), with no braid moves.
- **Family A** reaches rank 7 only rarely: 113 of about 2 million (tuple, tree) evaluations, and none in 7530 plain
  random walks, where the best was 6. The exact certificate (output, A #0) is the tuple
  (r,r,s,s,t,t,u,u,r,r) of four distinct reflections. The script also prints the braid word that carries the start
  tuple (r1,r1,r2,r2,r3,r3,r1,r1,r2,r2) to it and checks that word exactly.

**The missing direction ell.** Write ell(X) = Tr_{F+/Q} tr(Y X) with Y in Herm_2(F). In all 24 exact rank-7 cases
(8 for A, 16 for B), Y has signature (1,1) at both real places. Its determinant has the class of -1 in
F+^*/N(F^*): the Hilbert symbols (det Y, -3)_v are trivial at every finite place. By Landherr's theorem this means
Y is the hyperbolic plane, so ell is isotropic. In a suitable F-basis of W, ell is X -> Tr_{F/Q}(c x_12) for some c.

So all trees found give **the same ell up to GL_2(F) x Q^\***. They do not give the same ell literally: the
coordinate vectors differ, and different trees sit at different cusps with no common identification of W.
Comparing ell between cusps would need transport along the Hurwitz space, which I did not do.

In an earlier run (different random path, not in the final output), one G_27 rank-7 case had det Y = 0, i.e.
Y of rank 1. If that is right, a second GL_2(F)-orbit occurs. Treat it as unconfirmed.

## 1. Method

**Lower bound.** Take a maximally degenerate admissible cover over a stable 10-pointed tree T: 8 vertices and
7 internal edges. Suppose the sigma-part of the vanishing cycles has F-dimension 2 = m/2. Then the sigma-part of
H_1 degenerates to the 0-dimensional cusp of the U(2,2)^2 tube domain, and the unipotent radical is
U(Q) = Herm_2(F), of Q-dimension 8.

Near the boundary point, in the Hurwitz-space coordinates s_e, the period map is
sum_e (log s_e / 2 pi i) N_e + (holomorphic in s). Here N_e = sum over nodes eps over e of <., delta_eps> delta_eps
(Picard-Lefschetz). The N_e are rational, so the complex rank of z -> sum z_e N_e equals dim_Q span(N_e). Small
perturbations do not lower rank, so this dimension is a lower bound for the generic rank. Rescaling an N_e by a
positive constant (for example s_e^{ord} = t_e) changes neither the span nor ell.

**Conventions for the dual graph (the subtle part).**
- Put leaves 0..9 on a line with the base point above them, and use standard loops.
- For an interval I = [a,b], let g_I = g_a g_{a+1} ... g_b. A loop around a non-wrapping interval of points is this
  ordered product. For a wrapping arc, the product equals (g_{complement})^{-1} exactly, not just up to conjugacy,
  because g_1...g_10 = 1.
- Root the planar trivalent tree at a vertex whose three arcs [0,a], [a+1,b], [b+1,9] do not wrap. Such a vertex
  always exists: any vertex on the boundary path between leaves 9 and 0.
- Each internal edge is then a non-wrapping interval I, with G_e = <g_I>. A vertex with child arcs I1, I2 has
  G_v = <g_{I1}, g_{I2}>. The third half-edge is g_I^{-1}, or g_{arc3} at the root, which equals
  (g_{arc1} g_{arc2})^{-1}.
- With one common base point, G_e is a subgroup of G_v for both end vertices, with no conjugation. The dual graph
  of the admissible cover is then: vertices G/G_v, edges G/G_e, and the edge xG_e joins xG_v to xG_w.
- The 1430 planar trees (Catalan(8)) are enumerated and deduplicated by their set of splits.

**Reduction to a small twisted complex.** Frobenius reciprocity plus Schur orthogonality give:

    M := Hom_G(sigma, H_1(Gamma)) = { (alpha_e) in (+)_e sigma^{g_e} :  sum_{e at v} eps(v,e) alpha_e is h-orthogonal to sigma^{G_v} for every v }
    N_e restricted to M  =  |G| * |G_e| * Gram_h(alpha_e)      (h = G-invariant hermitian form on sigma)

Derivation. Write phi_a(u) = sum_{gH} h(u, g a) gH for a in sigma^H. The boundary of phi_a has vertex component
[G_v : G_e] P_v a, and <phi_a(u), phi_b(u')> = |G|/(n|H|) h(u,u') h(b,a). Then set alpha_e = a_e/|G_e|.

As a consequence, dim_F M = sum_e dim sigma^{g_e} - sum_v dim sigma^{G_v}, which is the multiplicity in the task.
The script checks that this formula agrees with the computed kernel dimension in every case. The Q-span is the
span of the 8-vectors of Q-coordinates of the 2x2 F-hermitian matrices, in the F-basis
(1, sqrt5, sqrt-3, sqrt-15). Numerically, it is the real span of the pairs (H_e at place 1, H_e at place 2), where
the two places are sqrt5 -> +sqrt5 and -sqrt5. The rank does not change if the basis of M is chosen independently
at each place.

**Independent check on Gamma itself.** For the test families and for G_27, the script builds Gamma explicitly from
cosets and the multiplication table. It projects C_1(Gamma) onto the sigma-isotypic part with the character
projector, takes the kernel of the boundary map, and forms the Gram matrices of q_e(c) = sum_{eps over e} c(eps)^2.
In every test family and in G_27, this agrees with the twisted complex in all checked cases. It gives the same rank
and the same space of linear relations among the N_e, so the index factors |G_e| are checked too. Before I added
the |G_e| factor, the relation spaces did not match.

## 2. Group constructions (all exact)

- **G_27** = <H_3, s_v>, with v = (1, e^{i pi/3}, 0). H_3 comes from its 15 root lines and has order 120.
  - The group has order 2160 and contains 45 reflections.
  - All generators are unitary for the standard form.
  - The character field is Q(sqrt5, sqrt-3): no nontrivial automorphism of F fixes every trace.
  - sum |chi|^2 = |G|, so sigma is irreducible.
  - v was found as follows. A new mirror of G_27 is fixed, as a line, by a 2-fold rotation in H_3, so v lies in
    e_3^perp. The angle conditions with the H_3 roots then force |t| = 1 and t = e^{i pi/3}.
- **W(H_4)**: generated by the 60 root lines of the 600-cell; order 14400.
  - g is an element of order 3 with trace -2, so its eigenvalues are omega, omega, omega^-1, omega^-1.
  - x1 = omega g and x2 = omega^-1 g^-1 each have a 2-dimensional fixed space.
  - The 10 local monodromies generate a group of order 43200 (exact closure).
  - The character field is Q(sqrt5, sqrt-3), and sigma is irreducible.
- **Chevalley-Weil data.** m = -2n + sum codim = 4 in both families. In both, h^{1,0} = h^{0,1} = 2 at all four
  complex embeddings. The ages come from numerical eigenvalues rounded to rationals with denominator at most 120.
  These eigenvalues are roots of unity, so the rounding is exact.
- Exact arithmetic: matrices are stored as integers times 1/16 in the basis (1, sqrt5, sqrt-3, sqrt-15), and the
  script asserts that every product stays on this lattice. The linear algebra uses Fraction 4-tuples, and Q-ranks
  are computed with sympy.

## 3. Sanity tests (known generic rank)

| test family | known rank | Herm dim | edges | found max | brute-force Gamma |
|---|---|---|---|---|---|
| hyperelliptic g=2, 3, 4 (Z/2, sign) | 3, 5, 7 = 2g-1 | 3, 6, 10 | 3, 5, 7 | 3, 5, 7 | 4/4 each |
| Z2xZ2, sigma(a)=-1, sigma(b)=1, 8a+2b (sigma-part = genus-3 hyperelliptic over the a-points) | 5 | 6 | 7 | 5 | 4/4 |
| Z2xZ2, 10a+2b (random trees) | 7 | 10 | 9 | 7 | not run |
| S_3 standard, 10 transpositions (trigonal genus 3 = all of M_3) | 6 | 6 | 7 | 6 | 4/4 |
| S_3 standard, 12 transpositions (genus 4, all trigonal) | 9 | 10 | 9 | 9 | not run |
| Z3xZ2, (w,w,w,z,w^-1,w^-1,w^-1,z), CM field Q(w) (depends on 6 points only) | <= 3 | 4 | 5 | 3 | 4/4 |

All tests pass. The two Z2xZ2 tests and the Z3xZ2 test have a ceiling: the true rank is below both the Herm
dimension and the edge count, and the method never exceeds it. S_3 tests the non-abelian coset bookkeeping. The
max-rank cases are rare in every family; for hyperelliptic genus 4, only 10 of the 1430 trees give 7.

## 4. What is proven and what is numerical

- **Exact (Fraction arithmetic in F).**
  - Group orders, generation, character fields, irreducibility.
  - dim_F M = 2 for the listed cases.
  - Q-rank 7 of the 7 matrices N_e. The matrices are printed for two cases per family, so anyone can re-check.
  - ell and Y.
  - The sum of the N_e is positive definite at both places, as it must be for a maximal cusp.
  - The braid words reproduce the certificate tuples from the start tuples.
  - The isotropy class of Y. The Hilbert symbols are computed exactly; the sign at the place (3) follows from
    the product formula.
- **Numerical.**
  - The search statistics and rank distributions (SVD; the smallest kept singular value is at least 1e-2 of the
    largest; every numerical 7 that was checked exactly was 7).
  - The brute-force Gamma cross-check.
  - The ages, which are rounded, but exact as explained above.
- **Standard theory used, not computed.**
  - Harris-Mumford admissible covers, giving the dual graph above and the fact that the boundary point lies in the
    closure of the Hurwitz component.
  - Picard-Lefschetz.
  - The nilpotent orbit / tube-domain form of the period map near a 0-dimensional cusp of U(2,2)^2.
  - Lower semicontinuity of rank.
  - Landherr's classification of hermitian forms, used only for the remark about ell.

## 5. Caveats

1. **Hurwitz components.** All tuples are braid walks from one start tuple, so the result is for that component.
   - A: the component of (r1,r1,r2,r2,r3,r3,r1,r1,r2,r2) for one generating triple of reflections (random, seed 7).
   - B: the component of (ra,ra,rb,rb,rc,rc,rd,rd,x1,x2) for one generating quadruple of H_4 reflections and one g.
   I did not decide whether the Hurwitz space has other components, or other choices of g up to conjugacy.
   Rank 7 on one component already shows that a hypersurface family exists.
2. "Hypersurface" means this: the sigma-part has an F-action with signature (2,2) at both places, so the period map
   lands in the 8-dimensional U(2,2)^2 Shimura variety, and rank 7 makes the image 7-dimensional there. I did not
   compute the generic Mumford-Tate group.
3. **Run-to-run variation.** The searches run on a time budget, so the counts change between runs. The printed
   certificates (start tuple, braid word, tree) are deterministic and checked exactly.
4. I did not contact or check against rStation 57 or 68, which use the same groups for other loci.
