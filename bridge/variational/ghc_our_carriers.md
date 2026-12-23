# The generalized Hodge conjecture for our five carriers (main session, 23 December 2026)

Written in the main session; no human mathematician has checked it. Status: the deduction below is routine —
a published theorem applied to varieties whose hypotheses we have already established — and it is the same
deduction that rStation paper 20 makes for its own eightfold, which says of it: "The argument of this section
is a direct application of published results and claims no new mechanism."

## What it closes

`STATUS.md` §6 lists "the generalized Hodge conjecture for the powers was not addressed" as open for our
carriers. It is not open: it follows for all five, with exactly the hypotheses of the classical statement.

## The deduction

Let A' be one of the five carriers of papers 201/206: the eightfolds (b), (c), (d) with quartic K, the
sixteenfold of xi_55, the twenty-fourfold of xi_68. We have proved (206, Thms A, B; 201, Thms 2, 5):

- A' is simple with End^0(A'_Qbar) = K, a CM field of degree 4 resp. 8;
- V = H^1(A',Q) has dim_K V = d (= 4 or 6), signature (d/2,d/2) at every embedding of K;
- Hg(A') = Res_{K^+/Q} SU_K(V,h).

Then, for X = A'^n:

1. **End^0(X) = M_n(K)** and H^1(X,Q) = V (x) Q^n, so Hg(X) is the diagonal copy of Hg(A'):
   the Hodge group of a direct sum of copies of one Hodge structure is the diagonal copy of its Hodge group.
2. **Lefschetz group.** The centralizer of End^0(X) in the symplectic group of the product polarization is the
   diagonal copy of Res_{K^+/Q} U_K(V,h) (the Rosati involution on M_n(K) is conjugate transpose). Its derived
   group is the diagonal copy of Res_{K^+/Q} SU_K(V,h), which by our Theorem B is Hg(X). So L(X)^der = Hg(X),
   that is, X is of PEL type in the sense used for Abdulali's theorem.
3. **Semisimple Hodge group:** Res_{K^+/Q} SU_K is semisimple (a Weil restriction of a special unitary group of a
   non-degenerate hermitian form).
4. **No Type III factor:** the only simple isogeny factor of X is A', whose endomorphism algebra is a CM field,
   hence Albert Type IV; Type III is a totally definite quaternion algebra.
5. **Classical Hodge conjecture for every power of X:** X^r = A'^{nr}, and 206 Thm C gives it for every power of
   A' (unconditionally for (b), (c), (d); for the sixteenfold and the twenty-fourfold under the same hypotheses
   as there, which the CM theorem supplies).

Abdulali's theorem (1997 Thm 5.1, in the corrected form of the 2016 volume, Thm 4.1, as used in rStation paper 20
§8) applies to an abelian variety of PEL type with semisimple Hodge group and no Type III factor whose every
self-power satisfies the classical Hodge conjecture, and gives the generalized Hodge conjecture. Hence the
generalized Hodge conjecture holds for every power of each of the five carriers, under the same hypotheses as the
classical statement of 206 Thm C.

## What is checked and what is not

- Steps 1-5 are checked here in the main session, and are the same steps as paper 20 §8 for its B_8, whose
  structure (simple, End^0 a quartic CM field, Hg = Res SU, signature (2,2)) is ours with d = 4.
- Abdulali's theorem was checked in `abdulali.md` from the author's own posted copy of the 2016 chapter
  (`myweb.ecu.edu/abdulalis/Vancouver.pdf`, Thm 4.1) and the identical statement in J. Pure Appl. Algebra 216
  (2012) 1164-1170 = arXiv:1203.4857, Thm 5. The hypotheses are exactly PEL type, semisimple Hodge group, no
  Type III factor, with no restriction on the endomorphism field; so they are ours.
- **The soft spot -- CLOSED 23 Dec 2026.** The corrected theorem has never been printed with a full proof in
  one place: the mechanism is Grothendieck's Prop. 3.2 plus "A is C-dominated by the set of its own powers", and
  for [K^+:Q] > 1 the only published argument is a three-line sketch (2012) tensoring per-place constructions.
  Every Type IV example Abdulali lists as covered has K imaginary quadratic; ours has degree 4 or 8. That step
  has now been re-derived from scratch for our cases in `cdomination.md`, independently of the sketch, and it
  holds: **A'^j is C-dominated by the single variety A'^{2j}**, for every r and every even d with balanced
  signature and Hodge group Res SU -- so in particular for (r,d) = (2,4) and (4,4) and (4,6), which covers all
  five of our carriers. The bound is sharp for d >= 4: A' does not dominate itself, the obstruction being
  Sym^2(V_sigma-bar), and this holds over Q as well as over C. Consequently the generalized Hodge conjecture for
  A'^j needs only the usual Hodge conjecture for A'^{3j}, which our Theorem C supplies for every power.
  Abdulali's sketch is sound; it is the Kunneth form of the same argument and gives the weaker bound 2jr. Two
  negative controls confirm that both hypotheses are used: with signature (3,1) seven of fifteen irreducibles are
  undominated by any power (three of them obstructing over Q), and with signature (2,2) but Hodge group GL_4
  instead of SL_4, six of fifteen fail. One premise of the task was wrong and was corrected by the check:
  signature (d-1,1) with Hodge group still SU cannot occur, since the Hodge cocharacter has determinant z^{p-q}.
  Not re-proved, taken from the opened text: the definitions of domination and "fully twisted" (Abdulali 2012
  Section 3) and the statement of Grothendieck's Prop. 3.2. Checked by no human.
- Note also that the 1997 and the 2012/2016 wordings differ in what is assumed (usual HC for A, or for all its
  powers). We have it for all powers, so the difference does not matter here.
- Nothing here is new mathematics. The one thing worth recording is that our papers' remaining "not addressed"
  item is closed by a citation, not by work.
