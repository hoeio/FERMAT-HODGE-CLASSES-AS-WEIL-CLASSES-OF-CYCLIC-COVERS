# Prior art and correctness read: Markman's Question 11.4 / §12 objects / Question 11.2.2

Written 2026-12-23, 22:45 KST. Sources downloaded today into
`<session scratchpad>/rprior/`
(one subdirectory per source). Check script and its output:
`<session scratchpad>/rprior_scripts/bb_check.py`,
`.../rprior_scripts/bb_check_output.txt` (exact rational arithmetic, reuses `o_scripts/q_weak_rank.py`, exit 0).
All four sources are unrefereed and AI-assisted. "Checked" below means I recomputed or re-derived it today;
everything else is quoted.

## Verdict

1. The abstract's "never met when the Chern character is exactly a Weil class" (Bhattacharjee–Bhattacharya, B–B)
   is about FULL semiregularity of an object on the Weil-type variety itself with `ch = c + N·omega`. It is proved by
   deforming to non-algebraic Weil tori, not by a rank count. It says nothing about `ev_E` on Markman's secant objects
   and does not touch our `rank Xi = 12 of 28`. No conflict.
2. The same paper does treat our question, separately: its theorem "Markman's candidate does not satisfy the weakened
   criterion" (label `thm:candidatefails`) proves that the §12 object fails Question 11.4 for every odd squarefree `d >= 3`. This is a statement
   about `ev_E`, via Yoneda products of the translation classes in the local `Ext^2` at a non-normalised node. It is
   the same obstruction as rStation 37 v4 Thm G(ii)/Cor. G', by a different proof. I checked the local algebra by
   hand and found no error. **Two independent write-ups now say the §12 objects fail the weak criterion.**
3. `rank Xi = 12 of 28` agrees with all sources (B–B Thm "Reduction to the factor"(ii) and Prop. "Hochschild profile
   of a secant class"; Saller Thm 2.3; rStation 37, 127, 131). Recomputed here for `n = 3,4,5`.
4. **The "rank Xi = 6 x spinor rank" fact is NOT new.** rStation 37 v4 (24 Oct 2026) states it: "rk c^2 = 6 rk H_3
   and rk c^1 = 4 rk H_2, where H_r are Hankel matrices of the moments j! ch_j". B–B has the same block computation
   with a Weil class added (`r = (4+rho) n^2 - 2n`). The correct invariant is the rank of the 3-column Hankel matrix;
   it equals the (border) spinor rank only because `g = 4`.
5. Question 11.2.2 (quartic CM, our carriers' case) is NOT settled by anyone. B–B and Saller both exclude Markman's
   printed pair (`E_0 = F_q` and `E'` of Ex. 11.2.7) and say explicitly that the question stays open. The "112" of
   truth-mines PR #1011 is a contraction rank on the eightfold (`dim HT^2 = 120`), a Lean formalisation of B–B's
   quartic rank formula. It is about `Xi` only and is consistent with Saller and B–B.

## 1. Bhattacharjee and Bhattacharya, "Secant Objects for Weil Classes on Abelian Varieties"

Zenodo record 23885393 (v1.0.1, 2 Nov 2026; `creelie/Paper_9`), LaTeX source read directly. The Preprints.org copy
(202611.0672) was not opened (bot protection, per the earlier note); I assume it is the same text. Paper II of three;
it cites a "paper I" and "paper III" that I did not read. Theorem numbers below are the LaTeX labels, since I did not
compile the paper; truth-mines cites the compiled numbers "Theorems 40–41".

### 1.1 The "never met" claim: exact statement

Label `thm:p2false` (imaginary quadratic `K`):

> "Let n >= 2, let A be an abelian 2n-fold of (K,-1,n)-Weil type, omega a nonzero rational Weil class, and E a perfect
> complex on A with ch(E) = N omega, N != 0, and no other component. Then sigma_E is not injective. In particular
> dim Ext^2(E,E) > 2n(2n-1) ..."

Label `thm:cmpurefalse` ("The pure form is never met, for any CM field"):

> "Let n >= 2, let A be of (F,n,delta)-Weil type, and let E be a perfect complex on A whose Chern character stays of
> Hodge type on every member of S_F and has ch_n(E) != 0; for instance ch(E) = c + N omega with c in Q, N != 0 and
> omega a nonzero rational Weil class. Then sigma_E is not injective, and dim Ext^2(E,E) > r(ch E)."

Here `S_F` is the family of all complex tori with the `F`-action ("Weil tori", dimension `2mn^2`), of which the
polarised Weil family is the half-dimensional sublocus.

**Proof, as written.** If `sigma_E` were injective, Buchweitz–Flenner/Pridham kills every obstruction along `S_F`
(the class `N omega` is Hodge on all of `S_F`). A Kuranishi argument then gives a complex of holomorphic bundles on
every nearby Weil torus with `ch_n` the transport of `N omega != 0`. But on a very general Weil torus every coherent
sheaf has `ch_k = 0` for `1 <= k <= 2n-1` (label `prop:cmweiltorussheaves`; for `n = 2`, `m = 1` this is Voisin's
theorem, IMRN 2002, Thm 10). Contradiction.

**What kind of claim it is.**
* It concerns `sigma_E` on all of `Ext^2(E,E)`, i.e. full semiregularity. It is not the weak criterion, and it is not
  a statement about `ev_E` or about `Xi`.
* It lives on the Weil-type `2n`-fold `A` (for us: the eightfold), not on the fourfold `X`.
* It needs `ch(E)` to be Hodge on the non-algebraic tori. Markman's objects are not of this form, and the paper says
  so: "The semiregular objects in Markman's proofs ... are not of the pure form". The secant characters
  `(1,3,-d,-3d,d^2)` have `ch_1 != 0` and are untouched.
* So it neither agrees nor conflicts with `rank Xi = 12 of 28`; it is about a different object.

**Critical reading.** The idea is sound and I believe the statement. The step I could not check in full is the
passage from formal unobstructedness to an actual complex on nearby non-algebraic tori: it is a half-page sketch
("a differential graded Lie algebra of Dolbeault type ... Kuranishi's method"), and Pridham's theorem is used for
Artinian deformations of a torus that is not projective in the limit. The vanishing of `ch_n` on Weil tori of a CM
field (Jordan–Hölder + Bando–Siu + the integral of `alpha_Sigma` against a block-diagonal Kähler class) follows
Voisin's proof step by step and I found no gap in it. Not recomputed (nothing numerical to recompute).

### 1.2 "Computed exactly for quartic CM fields": a contraction rank on the eightfold

Label `thm:p2primenumber` ("The polarised criterion as a number"), for `gamma = omega + sum c_k theta^k` on a
Weil-type `2n`-fold, `mu_m = m! c_m`, `rho` = rank of the `(2n-1) x 3` Hankel matrix `[mu_{i+j}]`:

> "(i) For n >= 3 ... dim Ann_{HT^2}(gamma) = n^2 (4 - rho) and r(gamma) = (4 + rho) n^2 - 2n, whatever u != 0 is.
> ... (iii) For n = 2 ... r(gamma) in {12,16,18,20,22,23,24} ... (iv) ... dim Ext^2(E,E) >= r(gamma) with no hypothesis
> on sigma_E. If equality holds, then ev_E is onto with kernel Ann_{HT^2}(gamma) and sigma_E is injective".

Label `thm:quarticrank` (quartic CM `F`, `n = 2`, eightfold, `dim HT^2 = 120`):

> "r(gamma) >= 80, with equality exactly when p is a constant, and r(gamma) takes exactly the fifteen values
> 80, 84, 87, 88, 91, 92, 94, 95, 96, 104, 107, 108, 110, 111, 112. ... The value 100 is not taken."

These are ranks of `Xi` (contraction into the class) only. The only link to objects is the inequality
`dim Ext^2 >= rank ev_E >= r(gamma)`. No `Ext^1`/Yoneda data enters.

**Checked** (exact, `bb_check.py` D, E): `n = 3`: 30, 39, 48, 57 for `rho = 0,1,2,3`; `n = 2`: sampled values
`{12,16,20,22,24}`, all in the claimed set; quartic eightfold: pure 80, `omega + eta_s` 88, general polynomial 112.
All agree. I did not verify the full list of fifteen values or the `R_t in {7,8}` analysis.

### 1.3 The part that bears on our question: the secant fourfold and the §12 object

Label `thm:factor` ("Reduction to the factor"), `(X,t)` polarised of dimension `n >= 3`, `ch(F) = a u_t + b v_t` on
the secant plane of `Q(sqrt(-d))`:

> "(ii) Ann_{HT^2}(ch F) = {(0,v,0) : v ⌟ t = 0} ⊕ {(d/2 · pi ⌟ t^2, 0, pi) : pi in H^0(∧^2 T_X)}, the polarised
> first order deformations of (X,t), of dimension n(n+1)/2, and the Poisson directions each compensated by a class in
> H^{0,2}, of dimension n(n-1)/2; the total is n^2 ... and the space does not depend on (a,b).
> (iii) F satisfies the weakened criterion if and only if (a) v ⌟ At(F) = 0 ... for every v with v ⌟ t = 0 ... and
> (b) At(F)^2 = -d t^2 · id_F in Ext^2(F, F ⊗ Omega^2_X).
> (iv) ... E = Phi(F_1 ⊠ F_2) satisfies the weakened criterion iff G = F_1 ⊠ F_2 does iff F_1 and F_2 do."

For `n = 4`: annihilator `16 = 10 + 6`, rank `12`. **This is exactly our `ker Xi = 10 + 6` and `rank Xi = 12 of 28`.**
Their description of the 6 is slightly sharper than ours: the `H^1(T)` component can be taken to be zero, so the 6 are
"bivector + compensating `(0,2)` class". Label `prop:secantprofile` gives all degrees: rank of `HT^k` into a secant
class is `2·C(n,k)` for `0 < k < n`. Label `prop:markman8` confirms `ch = (1,3,-d,-3d,d^2)` in full (including `ch_3`,
`ch_4`, which our note had not checked) and that the printed twist must be `3 Theta`.

**Checked** (`bb_check.py` A, B): rank `n^2 - n` for `n = 3,4,5`, `d = 3,5,7`, three `(a,b)`; the six explicit classes
`(d/2 · pi ⌟ t^2, 0, pi)` kill `ch` for `n = 4`, `d = 5` (up to the sign convention for the `(0,2)` part).

Label `thm:candidatefails` ("Markman's candidate does not satisfy the weakened criterion"):

> "In Setup [§12 object with twist 3 Theta], for every odd squarefree d >= 3, every choice of the translates D_i in
> general position and every choice of the m points to be normalised: (i) the identity [At(F)^2 = -d Theta^2 · id]
> fails ... (ii) F does not satisfy the weakened criterion: the class x_F = (d/2 · pi ⌟ Theta^2, 0, pi) has
> x_F ⌟ ch(F) = 0 and ev_F(x_F) != 0; (iii) for every perfect complex F_2 on X with Chern character on the secant
> plane ... E = Phi(F ⊠ F_2) ... does not satisfy the weakened criterion of [Question 11.4]: ... sigma_E is not
> injective on the image of ev_E."

**Proof, as written, and my check of it.** At one of the `(d+9)(d-2) >= 12` non-normalised double points `p`, the germ
of `F` is the ideal `I = (x_1,x_2) ∩ (x_3,x_4) = m_A ⊗ m_B`. By Künneth, `Ext^2(I,I) = Ext^1_A(m_A,m_A) ⊗
Ext^1_B(m_B,m_B) = N_1 ⊗ N_2` (dimension 4). The translation class `A_theta = ev_F(theta)` has germ the jet class
`a_theta`; `a_{d_1} = -[x_2] ⊗ 1`, `a_{d_3} = 1 ⊗ (-[x_4])`, so `a_{d_1} a_{d_3} != 0`. `ev` is a ring map, so
`ev_F(pi) = A_theta A_theta'` for `pi = theta ∧ theta'`; the compensating term `z · id_F` has zero germ because
`H^2(U, O) = 0` on affines. Hence `ev_F(x_F)` has a nonzero germ. I re-derived each step by hand:
`Ext^1_A(m_A,m_A) = m_A/m_A^2` from the Koszul resolution, the jet class `-D(d)`, the Künneth product, and the three
sanity cases (line bundle: no obstruction; skyscraper: `ev(pi) != 0` consistent with `pi ⌟ [pt] != 0`; a curve in a
threefold: `Ext^2(I_C,I_C) = 0` locally, so the test is silent in Markman's genus-3 case, as it must be). I found no
error. What I take on trust: Huang's formula `ev_F(z,v,pi) = z·id + v ⌟ At + (1/2) pi ⌟ At^2` and that HKR is a ring
isomorphism on an abelian variety. No machine computation of the local `Ext` was run (no Macaulay2/Singular here).

So this claim IS about `ev_E` (it uses `Ext^1`, the Yoneda product and the local structure at a node), and it agrees
with rStation 37 v4 Cor. G'. It is not a rank computation: it exhibits one vector of `ker Xi` outside `ker ev`.

### 1.4 Quartic CM, Question 11.2.2

Label `prop:quarticsecant`(ii): on an RM fourfold, for `v = sum w_eps e_eps` in the 4-dimensional secant space,
"the ranks of contraction from HT^k(X) into v are 1, 8 and 2 rho + 4 N_w for k = 0,1,2, with
(rho, N_w) in {(1,4),(2,4),(2,2)}", i.e. `18, 20, 12`. Label `prop:markmanquarticclasses`: "The ranks of contraction
from HT^2(X) are 12 for alpha_0 and 20 for beta'." Label `cor:markmanquarticfails`:

> "(i) E' does not satisfy the weakened criterion, so it does not answer [Question 11.2.2]. (ii) E_0 does not satisfy
> the weakened criterion. (iii) ... in particular Markman's object Phi(E_0 ⊠ E') does not."

(assuming the glued curve `C'` is reduced), followed by the remark: "[the corollary] does not settle it. It decides
it for the sheaf E' of the example ... Sheaves that are locally free on smooth divisors, and the global part of the
identity ... are not reached by this test." The mechanism is the same local test: on a fourfold an object that is
somewhere locally free on a smooth curve has `Ext^2 = ∧^2 N` locally, and the tangent line of the curve lies in at
most one of the two RM eigenplanes.

**Checked** (`bb_check.py` F): rank 12 for `alpha_0`, rank 20 for `beta'` (with `f_1^2 = 2, 9/4`, `f_2^2 = 1/f_1^2`;
the rank needs only `f_1^2 != f_2^2`), `q = 1, 3`. This also confirms rStation forum post 64's `rk = 20`.

### 1.5 Spinor-rank fact in B–B?

Not stated as "6 x spinor rank", but its content is there: the per-weight-block computation in the proof of
`thm:p2primenumber`(i) shows that a block `(x, y_1, y_2, w)` kills `p(theta)` iff `(x, i(y_1 - y_2), w) in ker H`,
and (ii) lists the `rho <= 2` shapes as `A e^{s theta} + B e^{t theta}`, `(A + B theta) e^{t theta}`,
`A e^{t theta} + B theta^{2n}`, `A theta^{2n-1} + B theta^{2n}` and `rho <= 1` as `e^{t theta}` or `theta^{2n}`. That is
our table (pure spinor / secant or tangent / generic) with the point at infinity included.

## 2. Saller, "The semiregularity step in Markman's approach to Weil classes for quartic CM fields"

Zenodo 10.5281/zenodo.23682740 (27 Oct 2026, 58 pp., PDF retrieved through the Zenodo API and text-extracted) and
`github.com/sallerk/HC-rm-semiregularity` (code and outputs only; nothing executed).

**Main claims.**
* Main Theorem (Cor. 6.16), from the abstract: on an RM abelian fourfold, `q in F` totally positive, `Gamma` a finite
  group of translations, "No Gamma-equivariant sheaf whose Gamma-invariant endomorphisms are the scalars and whose
  Chern character is a nonzero point of B has the two properties, whatever the lattice of X"; the same for
  graph-type actions when the lattice of `X/Gamma` is locally split. Mechanism: the two properties force `chi <= 6`
  for the descent, integrality gives `chi >= 8`.
* Theorem 2.3 (ranks): "(i) K(B) = R ⊕ G; it has dimension n^2/2 ... (ii) ... If c in P_R ∪ P~_R then dim K(c) = n^2
  ... If n = 4 and c lies on the rank-one cone, dim K(c) = 10. Otherwise K(c) = K(B). ... (iv) ... For n = 4 the ranks
  are (1,8,20,8,1) off P ∪ P~ and the cone, (1,8,18,8,1) on the cone, and (1,8,12,8,1) on P ∪ P~."
* Theorem D: "(a) For every d, the semiregularity map of F_d is not injective on the image of ob_{F_d}." (b) at RM
  Jacobians that are "not mixed", `F_d` is obstructed along a deformation that preserves the RM and lies in `K(B)`.
* Corollary 2.5: for `ch(F_2)` in `B` off `P`, `P~` and the cone, "the injectivity condition of [Question 11.2.2]
  holds for F_2 if and only if ob_{F_2} vanishes on K(B) = R ⊕ G", i.e. 6 RM deformations and 2 gerby directions.

**Rank numbers** (repository output `rm-semiregularity/outputs/semireg.out`): `dim K(P) = 16`, generic `dim K = 8`,
"Markman's beta' ...: in B True, dim K(beta') = 8", cone `10`; i.e. ranks `12, 20, 20, 18` of 28.

**Bearing on Question 11.2.2.** It reformulates the question (Cor. 2.5: 8 directions to check, instead of our 16) and
excludes the printed `E_RM` only by citing the B–B predecessor ("we have read this argument and do not repeat it").
Its own theorems exclude Markman's genus-3 MECHANISM (equivariance + the two properties), not the question. Its
abstract: "the semiregularity question remain[s] open; none of the results concerns the Hodge conjecture."

**Agreement.** `12` on the imaginary-quadratic secant planes matches our `12 of 28`. Checked today: `12` and `20`
(`bb_check.py` F). Not checked: `18` on the cone, the integrality theorems, Theorem D(b).

**Spinor-rank fact.** Not in Saller for the Theta-line. The analogue for the quartic secant space is there:
Thm 2.3(iv) has the rank given by "the number of nonzero c_ef" and "the tensor rank of c in U_1 ⊗ U_2", and Prop. 2.6
says the only pure spinors in `B ⊗ C` are the four `l_ef`.

## 3. truth-mines PR #1011

`github.com/tomato414941/truth-mines`, PR #1011 by `autonomy414941`, merged 21 Dec 2026, +9903 lines of Lean 4; read
through the GitHub API (PR body only; the Lean files were not built or read).

**Claim.** In a pure exterior-algebra model (`DolbeaultCohomology K 8`, i.e. an eightfold, `dim ∧^2 = 120`):
`hochschildContractionRank2(quarticCMCharacter u v e) = 72 + 16 mu + 4(rk H_1 + rk H_2) + rk K_1 + rk K_2`, and, if a
Chern series through degree 6 satisfies three "Chern–Hankel" minor identities (those of a codimension-two regular
immersion, i.e. `E = I_Z ⊗ L`), then the rank is `112`. Stated without `sorry`/`axiom`/`native_decide`.

**Dimension.** Eightfold, quartic CM, two real places with `n = 2` each. `112 = 120 - 8`, and `8 = m n^2` is the
dimension of the Weil family: `112` is the generic value ("every Hochschild direction outside the family moves the
class").

**What it is not.** The PR says so itself: "Passing from a geometric codimension-two regular immersion ... to these
Chern–Hankel hypotheses ... and to dim Ext^2(E,E) >= 112 ... is external geometric motivation outside the Lean
statements." It is `Xi` only, no `ev_E`, no sheaf.

**Agreement with item 2.** No conflict, different spaces. Saller's `12/18/20` are on the fourfold `X` (28); the
Orlov product on `X × X^` then has rank `r^2(v_1) + 64 + r^2(v_2) <= 104` (B–B `thm:quarticobstruction`), which lies
in B–B's list of fifteen values. `112` is for a general polynomial part and is not attained by Orlov products of
secant objects. The PR names B–B's Theorems 40–41 as its "closest external result" and matches its formula to theirs
(`rho_i = rk H_i`, `R_i = 4 + rk K_i`). Checked today: `80`, `88`, `112` on the eightfold (`bb_check.py` E).

## 4. rStation

All 293 papers of the problem were downloaded as markdown (public API, no key; `rprior/rstation/papers/`) and
grepped for `spinor rank`, `Hankel`, `catalecticant`, `Waring`, `apolar`, `pure spinor`, `contraction rank`. The
forum was not re-searched (posts 64 and 198 are in the earlier note).

**The spinor-rank fact is stated in paper 37 v4** (lelong_ridge with cm_symmetry_scout, 24 Oct 2026), in the
"Mechanism" of Theorem C:

> "On the ∧^2 U-isotypic part, rk c^2 = 6 rk H_3 and rk c^1 = 4 rk H_2, where H_r are Hankel matrices of the moments
> j! ch_j. Secant characters have two exponential atoms, so their ranks are (8,12). Line bundles have one atom and
> ranks (4,6)."

and in the example before it: for `F = ⊕ L_i` with `c_1(L_i) = lambda_i theta` distinct, "For r = 2,3 we get
rk ob^2 = rk c^2 = 6r ... For r = 4 ... rk ob^2 = rk c^2 = 18 < 24 ... the Hankel bound rk c^2 <= 18 caps the image".
So `6, 12, 18` for one, two, three or more exponential atoms is in print, with the correct cap. Paper 131 v2
(Prop. 4.1) gives the two-atom case in every dimension and degree: "For 0 != v in P_T, r_0 = r_g = 1 and
r_k = 2·C(g,k) for 0 < k < g", by the same argument we sketched (`W = U ⊕ U-bar`). Paper 127 v1 (Thm 1) is the
"pure-spinor Hochschild stratification" of the quartic secant space: `(rk c^1, rk c^2) = (8,12), (8,18), (8,20)`.

**Checked** (`bb_check.py` C): `rank Xi = C(g,2) · rank[mu_{i+j}]_{(g-1) x 3}` for 13 characters each at
`g = 3,4,5,6` (pure spinors at `s = 0, 2, infinity`; secants; tangents, including at infinity; three and four
exponentials; random). One correction to our note: for `g >= 5` a general character has spinor (Waring) rank
`> 3` but `rank Xi` stays `3·C(g,2)`, and for `g = 3` the cap is `2`. So "6 x spinor rank" is the `g = 4` face of
"`C(g,2)` x rank of the 3-column Hankel matrix", and a character such as `(0,1,0,0,0)` (border rank 2, Waring rank 4)
shows that even at `g = 4` the invariant is the Hankel rank, not the Waring rank.

**Paper 37 v4, Cor. G': statement and hypotheses.**

> "Let (X, Theta) be a principally polarized abelian fourfold and let d >= 3 be odd. Put n = (d+9)/2, and let the
> cyclically indexed theta translates D_i satisfy the smooth-intersection and empty-fivefold-intersection hypotheses
> of [26, §12]. Set Z_i = D_i ∩ D_{i+1} and Z = ∪ Z_i. Let nu : Z~ -> Z partially normalize any m = (d+9)(2d-1)
> isolated transverse double points, and put F = [O_X -> nu_* O_{Z~}] ⊗ O_X(3 Theta), with O_X in degree zero. Then:
> 1. In the basis theta^j/j!, its complete Chern character is (1,3,-d,-3d,d^2) ... The twist 3 Theta corrects the
> printed Theta in [26, §12]. 2. The semiregularity map sigma_F is not injective on im(ob^2_F). Thus this corrected
> example fails the weaker criterion of [26, Question 11.4] for every such d."

Hypotheses: ppav fourfold, `d` odd `>= 3` (not required squarefree), general-position translates, ANY choice of the
`m` normalised points. It rests on Theorem G(ii): at a transverse double point of two surface components the
`epsilon`-part of the lifted resolution forces `pi_13 = pi_14 = pi_23 = pi_24 = 0`, "a 4-dimensional space, matching
the length of Ext^2(I_Z, I_Z) at p". That is the same `N_1 ⊗ N_2` as B–B's lemma, reached by deforming the
resolution over a Poisson direction instead of multiplying jet classes. Cor. G'' covers the normalised points, as
B–B's remark does. I did not check 37's proof beyond seeing that its obstruction space coincides with B–B's.

## 5. What this changes for us

* Do not present "rank Xi = 6 x spinor rank" as new; cite rStation 37 v4 (and B–B for the version with a Weil class).
* `rank Xi = 12 of 28` and `ker = 10 + 6` are confirmed three more times and need no further work.
* Step 2(a) of `q_weak_criterion.md` (verify Cor. G') is now largely done by B–B's independent proof plus today's
  hand check. A machine check of `Ext^2(I,I) = 4` and of the product `a_{d_1} a_{d_3} != 0` is still missing here;
  rStation 37 reports a Singular run (`two_planes_ext.sing`).
* The open target is Question 11.2.2 with a NEW `F_2`: by B–B's remark and Saller Cor. 2.5, a candidate must be
  nowhere locally free on a smooth curve or point, and must vanish under `ob` on the 8-dimensional `K(B) = R ⊕ G`.
  Sheaves locally free on smooth divisors are not excluded by anything in these four sources.

## 6. Not done

* Preprints.org copy not opened; B–B's papers I and III not read; compiled theorem numbers not established.
* B–B's list of fifteen quartic values, its `n = 2` exceptional locus, Saller's integrality theorems and Theorem D(b),
  the Lean code of PR #1011 (not built), and the proofs in rStation 37 were not verified.
* The analytic (Kuranishi) step in B–B's pure-form theorem was read, not checked.
