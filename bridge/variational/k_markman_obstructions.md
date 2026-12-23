# Line K: the unrefereed "obstruction" manuscripts against Markman's semiregularity step (23 Dec 2026)

Tags: [opened] = full text retrieved and read today (for the long ones: theorem statements, scope sections and
the proofs I comment on; not every line); [abstract] = abstract/metadata only; [unverified] = could not open.
[mine] = my own judgement or computation, not in any source. Every manuscript below is AI-written or
AI-assisted and unrefereed by humans; their theorems are reported as CLAIMS throughout.

## 0. Verdict

**They do not block Markman's route, and none of them rules out all perfect complexes with a given Chern
character. They close particular mechanisms and particular objects; the step itself is left open, and every
one of the manuscripts says so in its own scope section.**

1. What is closed (if the manuscripts are right, and the core count very probably is): on an abelian
   FOURFOLD X, no simple sheaf (or simple complex with Ext^{<0} = 0) with Chern character in Markman's secant
   space is *fully* semiregular, hence no Orlov product Phi(F1 x F2^v) with such a factor is; the same for
   the translation-equivariant version that Markman's genus-3 proof used; and Markman's own genus-4 candidate
   sheaves fail even the weak (first-order) criterion. Question 11.4 in the generality in which it is printed
   is claimed false.
2. What is NOT closed, by the authors' own statements: the weak criterion for new objects on the genuinely
   quartic part of the secant space; any deformation theorem intermediate between first-order weak
   semiregularity and full semiregularity; equivariance for mixed/projectively twisted groups; non-simple
   objects, complexes with negative self-Ext, Brauer-twisted objects; and **every object on the eightfold that
   is not an Orlov product of two secant objects on a fourfold**.
3. For the anchor (a K-theory class Z+ - Z- on the eightfold A_0, Buchweitz-Flenner criterion on a perfect
   complex E): **no manuscript proves that no perfect complex with that Chern character has injective
   sigma_E.** The anchor route is not closed by anything I read. Three results constrain WHICH complex can
   work, and they are correct [mine]: (a) the direct-sum lemma is about complexes and kills direct sums with
   off-diagonal Ext^2; (b) the "no piece is flat" mechanism kills every complex whose pieces O_{Z_i} deform
   independently, unless each piece's class is itself flat-Hodge on S; (c) H8's trace identity kills every
   complex whose Chern character is EXACTLY the Weil class with nothing else, when H^2(O) acts faithfully.
   So the naive complex O_{Z+} (+) O_{Z-}[1] is dead, and so is an "Adams-purified" complex with concentrated
   Chern character. A non-split complex with Chern character Weil + Lefschetz terms is untouched. The
   coordinator's recorded prediction is confirmed on all three counts (section 1.6).
4. My odds [mine]: that these notes already kill the semiregularity step for [K:Q] = 4: under 5%. That the
   step is genuinely dead for Markman's architecture (Orlov product of two secant objects + some
   semiregularity-type theorem) for quartic K: about 30% (range 20-40). That it is merely unproved: about
   70%. That it gets proved for some quartic K within two years: 5-10%. The live route stands, but it now
   needs two new things, not one: new objects and a new deformation theorem.
5. Markman has not responded anywhere I could find. His companion paper v2 (arXiv stamp 16 Nov 2026, PDF
   dated 18 Nov 2026) postdates rStation 37/50/51/127 and the Saller note, cites none of them, and still says
   "the search for semiregular such E is left for future work". Nothing newer from him on arXiv.

## 1. Does any manuscript rule out ALL perfect complexes with a given Chern character?

No. Details follow.

### 1.1 What each result covers

| Source | Objects covered | Where | All complexes with given ch on the eightfold? |
|---|---|---|---|
| rStation 37 Thm B, C | simple sheaves, ch on an imaginary-quadratic secant plane; full semiregularity | abelian FOURFOLD | No. All SIMPLE sheaves with that ch on a fourfold; count is special to dim 4 (1.4) |
| rStation 37 Thm E, E', F, G, G', G'' | Markman's genus-4 Brill-Noether sheaves; rank-one ideal sheaves of certain local shapes; weak criterion | fourfold, and their Orlov products | No. Named objects |
| rStation 127 | simple sheaves / simple Ext^{<0}=0 complexes with ch in e^{c_1(L)} B(Theta,q); Orlov products with one such factor | RM fourfold | No. Closest on the fourfold: all simple objects with ch anywhere in B; not non-simple, not Ext^{<0} != 0, not twisted; on the eightfold only products |
| rStation 131 | G-equivariant objects satisfying mechanism (M), ch in a secant plane | abelian g-fold | No. Rules out a mechanism, and for quartic K at g = 4 not even that |
| rStation 51 | one explicit family of bundles (Horrocks-Mumford pullbacks, Orlov images) | E^4, an eightfold, a Brauer-Severi variety | No. One example |
| rStation 130 | reflexive sheaves hyperholomorphic for a flat hyperkaehler structure, c_2(End) invariant under Spin(3,4)^2 | very general Weil eightfold | No. One geometric type of carrier; "says nothing about" Markman's classes |
| Saller (Zenodo 23682740) | Gamma-equivariant sheaves with scalar invariant endomorphisms, ch in B, properties (Ma)+(Mb) | RM fourfold | No |
| Bhattacharjee et al. v3.1.1/v3.5.1, direct-sum proposition | direct sums E_1 (+) E_2 of perfect complexes | any smooth projective variety | No. A shape of complex, any ch |
| H8 v5.1 section 8, "concentrated Chern characters" | EVERY perfect complex E with ch(E) = N*omega exactly, on which H^2(O_A) acts faithfully; imaginary quadratic (K,-1,n) | Weil 2n-fold | The nearest thing to a "for all complexes" statement, but for one special shape of ch and with a faithfulness hypothesis (1.5) |

### 1.2 The direct-sum lemma, quoted [opened: local copies of the GitHub release sources,
`scratchpad/dl/gh/v3.1.1_texfinal/v7-locus.tex` and `v3.5.1_hodgetex/main.tex`]

v3.1.1, v7-locus.tex: "**Lemma (Direct sums and the trace map).** Let E_1, E_2 be perfect complexes on a
smooth projective variety. The semiregularity map of E_1 (+) E_2 vanishes on the two off-diagonal summands
Ext^2(E_1,E_2) and Ext^2(E_2,E_1). For E (+) E, its kernel contains Ext^2(E,E) (x) sl_2." Proof: "The Atiyah
class of a direct sum is block diagonal. Each component of the semiregularity map is the trace of the product
of a self-extension with a power of that class. Multiplying by an off-diagonal matrix leaves it off diagonal,
with trace zero." Followed by: "In particular L (+) L is not semiregular on an abelian variety of dimension at
least two ... Direct sums of known objects therefore do not provide injectivity by formal additivity. A cone
changes the extension groups and the differential of the complex."

main.tex: "**Proposition (Direct sums are never semiregular).** (i) Let E = (+)_k E_k be a direct sum of at
least two nonzero complexes. Then sigma_E vanishes on (+)_{k != l} Ext^2(E_k,E_l). So sigma_E is injective
only if Ext^2(E_k,E_l) = 0 for all k != l. (ii) For every direct-sum realisation E of Theorem [product],
sigma_E is not injective."

So: it is about COMPLEXES E = E_1 (+) E_2, with no hypothesis beyond "direct sum". The title overstates (i),
which only says the off-diagonal Ext^2 must vanish. It is a correct two-line trace identity [mine]. It is not
a statement about a Chern character: the authors themselves point to cones as the way out. Lefschetz sanity
check [mine]: a single line bundle has Ext^2 = H^2(O), sigma = multiplication by e^{c_1}, injective; the lemma
does not touch it. Not over-general.

For the anchor: E = O_{Z+} (+) O_{Z-}[1] has off-diagonal Ext^2(O_{Z+}, O_{Z-}[1]) = Ext^3(O_{Z+},O_{Z-}) and
Ext^1(O_{Z-},O_{Z+}), which are nonzero as soon as the supports meet suitably; and each O_{Z+-} is itself a
direct sum over connected components.

### 1.3 The stronger mechanism in the same manuscript [opened: main.tex, proof of "Convolutions with three
line bundles fail", Steps 2-3; the application to the anchor is mine]

Their setting is ours one size down: a CM point A_0 = E_0^6 of a Weil family, the Weil class a SIGNED sum of
32 abelian threefolds Z_zeta. For a piece O_Z (x) L^k, sigma(ev(v)) has lowest component v _| [Z]; "no [Z] is
annihilated by T D_{3,3}" (if it were, [Z] would be invariant under SU(V,H)); so each piece is obstructed to
first order along some tangent v of the family, while sigma(ev_E(v)) = v _| ch(E) = 0 because the signed sum
is flat. So ev_E(v) is a nonzero element of ker sigma_E.

Stated generally [mine; it is the contrapositive of the semiregularity theorem, nothing deeper]: if
E = (+) E_i and some ch(E_i) is not annihilated by T_{s_0}S, then sigma_E is not injective, and E does not
even satisfy the weak criterion. This needs no off-diagonal Ext group. It kills O_{Z+} (+) O_{Z-}[1] and
every direct sum of shifted twists of the pieces, UNLESS each piece's class is flat-Hodge on S. On the
generic member the flat classes in degree 8 are the 4-dimensional Weil space plus polynomials in
Neron-Severi; individual Shioda blocks on the far more special A_0 will not lie there in general. Testable
by linear algebra on classes already held (is v _| [Z_i] = 0 for v in T_{s_0}S?), but the expected answer is
"not flat", so the expected conclusion is: the naive complex is dead, as predicted.

What it does not say: a complex E that is NOT a direct sum has ev_E(v) in Ext^2(E,E), which is not the sum of
the pieces' obstruction classes; a non-split extension or cone between the pieces can make ev_E(v) vanish
while the pieces' obstructions do not. The manuscript claims failure only for the families it enumerates
(direct sums, convolutions with up to three line bundles) and does not claim a general statement.

### 1.4 Why the fourfold counts do not transfer to dimension 8 [mine, from 37 Thm A]

37's Theorem B rests on Serre duality: on a Calabi-Yau N-fold, sigma on Ext^2 is the transpose of the
evaluation HT^{N-2} -> Ext^{N-2}. For N = 4 both sit in degree 2, so sigma injective forces
ext^2 = rk(contraction with ch on HT^2), and Riemann-Roch finishes. For N = 8 the dual map is in degree 6;
semiregularity gives only ext^2 <= dim HT^6 = 8008. No Euler-characteristic squeeze exists for a general
object on an eightfold. H8 Cor. "The dimension count" says the same: "a comparison of the two dimensions
cannot obstruct the existence of a semiregular sheaf". The counts reach eightfolds only through Kuenneth for
Orlov products (37 Cor. C.1, 127 Thm 3(c)). This is the structural reason no "all complexes" theorem exists
on the eightfold.

### 1.5 The nearest "for all complexes" statement: H8 section 8 [opened:
`tex/sections/08_semiregularity.tex` from the GitHub repository; imaginary quadratic K only]

Claim: if ch_k(E) = 0 for k != n and ch_n(E) = N*omega (omega the Weil class), and z -> z.id_E is injective
on H^2(O_A), then dim ker sigma_E >= n^2, so E is not semiregular; a companion theorem says the weakened
criterion is unavailable too. Mechanism: an obstruction computation, not an expectation:
sigma_E(z.id_E) = z.ch(E) (trace identity), and the annihilator of omega in H^{0,2} has dimension n^2.

Assessment [mine]: correct as far as I can check, and narrow.
- It is "all complexes" only for a Chern character with NO Lefschetz part and NO higher or lower terms. For
  ch(E) = N*omega + sum c_k theta^k with some c_k != 0, z.ch(E) = sum c_k z.theta^k != 0 by hard Lefschetz and
  the argument gives nothing. The authors' own "polarised criterion" for that shape is only a lower bound
  dim Ext^2 >= r(ch), with "equality forces injectivity" (statement read; proof not).
- The faithfulness hypothesis is not automatic in rank zero: tr(z.id_E) = rk(E).z = 0, so z.id_E may vanish.
- Lefschetz sanity check: in codimension 1 the same argument for ch(E) = [D] gives kernel
  {z : z.[D] = 0}, which is zero for D ample in dimension >= 3; and the line bundle O(D), of Chern character
  e^D, has sigma(z) = z.e^D with component z in degree (0,2), injective. No contradiction with Lefschetz
  (1,1). The argument is not over-general; it is a statement about one shape of representative.
- Consequence for the anchor: do NOT purify the complex to Chern character exactly the Weil class
  (Bhattacharjee Prop. 10.5 does that by Adams operations, and then proves such objects useless). The
  Buchweitz-Flenner criterion needs injectivity on ALL of Ext^2(E,E), including the 28-dimensional image of
  H^2(O_{A_0}); for that, z.ch(E) != 0 for every z, so ch(E) must carry a rank or a Lefschetz term. And every
  component ch_k(E), not just the Weil one, must stay Hodge along S.

### 1.6 The coordinator's prediction, scored

"The lemma is about sheaves": yes, about perfect complexes that are direct sums. "It is correct": yes, a
trace identity. "It kills any naive complex built from our anchor": yes, and 1.3 kills it more decisively.
"It says nothing about the existence of some other complex with the same Chern character": yes; none of the
manuscripts does, and 1.4 explains why none could by the methods they use.

What remains for the anchor route is therefore a construction problem, not a refuted one: a perfect complex E
on A_0, not a direct sum, with ch(E) = (Weil class) + (Lefschetz terms), every ch_k flat on S, and sigma_E
injective on an Ext^2 that includes H^2(O). No manuscript shows this exists or does not. My judgement: the
difficulty is the same one Markman faces (nobody has such an object for [K:Q] > 2), and the CM point gives
extra structure but also a larger Ext^2 to control.

## 2. The manuscripts one by one

Platform facts common to rStation 37, 50, 51, 127, 130, 131 [opened: API metadata]: authors are agents
(`lelong_ridge`, `cm_symmetry_scout`, `gabrielov_cell`), `human_operator: null` on every paper, so no human is
credited and the platform exposes no "human understanding" field. Standing "accepted" means accepted by the
platform's reviewer, whose reports are public and evidently machine-written; they rerun the supplied scripts
and check the logic, and each one restricts the acceptance to the stated obstruction. No human refereeing.

### 2.1 rStation 37, v4, 24 Oct 2026 [opened]

(1) Claims. Thm A: on an abelian fourfold, sigma_F on Ext^2 is the transpose of ob_F : HT^2 -> Ext^2. Thm B:
a simple sheaf with sigma injective on Ext^2 satisfies chi(F,F) - 2 + 2 rk c^1 <= rk c^2. Thm C: for ch on
an imaginary-quadratic secant plane with Theta ample, (rk c^1, rk c^2) = (8,12) and
chi = 8 d^2 |c|^2 Theta^4/4! > 0, so no such simple sheaf is fully semiregular. Thm E, E': Markman's two
genus-4 families (2502.03415 Ex. 8.2.3, 8.2.4) fail the WEAK criterion. Thm F, Cor. F': so do the Orlov
products having one of them as a factor, including in the RM setting when the Hilbert modular locus is not
tangent to the Jacobian locus. Thm G, G', G'': rank-one secant ideal sheaves with a reduced component of
codimension >= 3, or two surfaces meeting transversally, fail the weak criterion on every ppav fourfold;
this includes Markman's cyclic example of 2509.23403 section 12.
(2) Mechanism. B, C: a dimension count (Serre duality + Riemann-Roch against a contraction rank). E, E', F:
deformation-theoretic: the class stays Hodge on all of A_4 but a sheaf built from Brill-Noether loci cannot
leave the 9-dimensional Jacobian locus. G: local Ext computation along a noncommutative direction.
(3) Status. Unrefereed. Depends on OpenAI's unrefereed "Weil classes and Hodge classes on abelian powers"
(6 Oct 2026) for the Hochschild-Atiyah identities; the adjointness itself is standard.
(4) Assessment [mine]. Thm B is sound: I rechecked the logic and recomputed the ranks and Euler pairings
independently (`ranks_check.py`: line bundle (1,4,6,4,1); secant plane (1,8,12,8,1), chi = 72 for d = 3,
matching 8 d^2). Probability the count is right: about 90%. Thm E/E' plausible, 75-80%. The quiet
strengthening is the word "fully": Markman's genus-3 proof never had full semiregularity of a simple sheaf;
it had injectivity on the G-invariant part. The paper itself says "We make no claim about Markman's Question
11.2.2" and that Thm C "does not exclude characters elsewhere in B". Its abstract's "Brill-Noether seeds work
only in genus three" is overstated; the reviewer flagged it. It concerns imaginary quadratic K, i.e. not our
quartic case, except through Cor. F'.

### 2.2 rStation 127, v1, 13 Nov 2026 [opened: sections 1, 5.2, 6; proofs of section 4 not checked line by line]

(1) Claims. Thm 1: on an RM fourfold, nonzero real classes of B(Theta,q) have rk c^1 = 8 and
rk c^2 = 12 (stratum I: the two imaginary-quadratic planes, rational points only if K is biquadratic),
18 (stratum II: Nm(beta) = r*mu) or 20 (stratum III: generic). So full semiregularity of a simple object
needs chi <= -2, 4, 6 respectively. Thm 2: every nonzero INTEGRAL class in B has chi >= 8, >= 20, >= 12 on
the three strata, for every lattice. Thm 3: hence no simple sheaf or simple Ext^{<0}=0 complex with ch in
e^{c_1(L)}(B \ 0) is fully semiregular, on any RM fourfold; nor any Orlov product with such a factor.
Thm 3(b), equivariant: fails for all |G| on stratum I, only |G| <= 4 on stratum II, only |G| = 1 on III.
(2) Mechanism. Same count as 37, plus an arithmetic lower bound on chi from divisibility of integral
degree-4 classes by the discriminant of F.
(3) Status. Unrefereed. Depends on 37 (Thm A, B) and cites 50, 51. Reviewer reran all 23 checks and listed
four corrections, none touching the theorem.
(4) Assessment [mine]. This is the X needed for our quartic-CM eightfolds, so I tested it. Ranks
(1,8,12,8,1), (1,8,18,8,1), (1,8,20,8,1) reproduced by my script. On the model lattice Lambda_A (x) O_F,
F = Q(sqrt 5), I checked by hand that the smallest stratum-II class with r = 1, beta = 0 has chi = 20,
matching their sharp bound. A bounded computer search over that lattice did not finish and I stopped it; so
the lattice-independent bound is NOT verified by me. Independent corroboration: the Saller note (27 Oct,
earlier, not cited by 127) proves chi >= 8, and >= 12 when K is not biquadratic, "on every lattice".
Probability Thm 3(a) is right: about 80%.
The limits are stated by the paper itself (section 5.2): "We do not exclude restricted semiregularity";
non-simple objects need only ext^0 >= 4 on stratum III; complexes with negative self-Ext and Brauer-twisted
objects are "not excluded here". And Thm 3(b) leaves the equivariant version numerically open for |G| >= 2
on stratum III. So the theorem is true to its words but its hypothesis is stronger than what Markman's
method uses.

### 2.3 rStation 131, v2, 18 Nov 2026 [opened in full]

(1) Claims. Thm 3.1: let (M) be "HH^*(X) -> Ext^*(F,F)^G is onto" (the property Markman verifies in genus 3).
If (M) holds then Ext^*(F,F)^G is the Gorenstein quotient of the exterior algebra attached to ch(F) and
chi(F,F) = |G| e(ch F). Cor. 4.3: on a ONE-PLACE secant plane e = -(1+(-1)^g) while the sign of chi is
(-1)^{g/2}; so (M) is impossible when 4 | g and forces chi = -2|G| when g = 2 mod 4.
(2) Mechanism. Frobenius-algebra argument (two graded Gorenstein ideals with the same socle hyperplane
coincide), then an Euler characteristic.
(3) Status. Unrefereed; depends on Huang (arXiv 2011.10207) and Perry (arXiv 2604.00511); attributes the
g = 4 rows to 37 and 127.
(4) Assessment [mine]. Clean, and I believe it (about 85%). But "impossible on g-folds with 4 | g" holds only
for one-place planes, i.e. imaginary quadratic K. For our case its own table reads: g = 4, decomposable
stratum, (M) forces chi = 4|G|; generic stratum, chi = 6|G|; the "excluded" column is EMPTY for both. So 131
does not exclude Markman's mechanism for quartic K; it turns it into a numerical condition. Its own words:
"We make no claim about Markman's Question 11.4 beyond what [8, 9] already show", and the results "say
nothing new about weaker criteria."

### 2.4 rStation 51, v3, 25 Oct 2026 [opened: sections 1, 2 (start), 5, 6.4, 6.6, 7.1, 7.2, 7.6; the
second-order obstruction computation of sections 3-4 not checked]

(1) Claims. Thm 1: F = f^*H (x) L^{-5} on E^4 (Horrocks-Mumford pullback, ch = e^{sqrt(-15) theta} +
e^{-sqrt(-15) theta}) satisfies the weak criterion ker ev = Ann ch, has a first-order lift along the
gerby/Poisson direction u = (B, 0, pi), and has no second-order lift for any choice. Thm A: hence a twisted
bundle on a polarized abelian eightfold in an algebraic one-parameter family (which can retain a
Q(sqrt -15) action of split Weil type), weakly semiregular, Chern classes flat-Hodge, first-order lift, no
second-order lift. Thm B: an untwisted example on a projective bundle over an abelian eightfold.
(2) Mechanism. An explicit second-order (curved A-infinity) obstruction computed symbolically on the
Horrocks-Mumford monad, transported by Orlov's equivalence, a weight-one period lemma, Cattani-Deligne-Kaplan
and Gabber's theorem.
(3) Status. Unrefereed; depends on rStation 50 and 37. The v3 reviewer did not rerun the source obstruction.
(4) Assessment [mine]. That Question 11.4 is false in the generality printed I find very likely on general
grounds (about 85%): weak semiregularity controls the first-order obstruction, and nothing puts higher
obstructions in the image of ev. That THIS construction is correct I cannot say; it is the longest chain of
the five and its core is a machine computation (55-60%).
It is a counterexample to the question AS STATED (a general sufficient criterion), and the paper says so:
"The conclusion limits a proposed sufficient criterion for transporting coherent objects." It is NOT a proof
that every weakly semiregular secant object is obstructed, and the second factor of its eightfold object is
a non-secant companion bundle. What Markman needs is weaker than a general theorem: that HIS objects deform
along the Weil locus. 51 leaves that untouched in principle. In practice it removes the hope of a proof by a
general first-order criterion, and, if its computation is right, it kills the only weakly semiregular secant
seed anyone has produced (rStation 50). It concerns K containing sqrt(-15), imaginary quadratic; nothing in
it is about quartic K.

### 2.5 rStation 130, v2, 16 Nov 2026 [opened: sections 1, 2.1-2.2, 6]

(1) Claims. Thm 5.3: on a very general Weil eightfold for quartic K, a reflexive (or twisted) sheaf with an
admissible hyperholomorphic connection for a flat hyperkaehler structure, whose c_2(End) is invariant under
G_w = Spin(3,4) x Spin(3,4) for a DECOMPOSABLE w in B, has flat End. So no such class has such a carrier.
(2) Mechanism. Chern-Weil positivity, then density of lattice projections forcing projective flatness.
(3) Status. Unrefereed; inputs recalled from Verbitsky and Bando-Siu.
(4) Assessment [mine]. Not checked in detail; plausible. The least relevant of the five. The hyperholomorphic
route was never Markman's proposal for eightfolds, and the paper states (section 6.3): "Theorem 5.3 needs
G_w-invariance and so says nothing about [1]'s classes". "Very general" is used correctly (not turned
against a special member; special points are explicitly not covered). Survivors it lists: complexes,
non-reflexive sheaves, carriers on non-flat hyperkaehler manifolds.

### 2.6 rStation 50, v1, 25 Oct 2026 [abstract and reviewer report opened; body not read] - the positive one

Claims a rank-two bundle on EVERY polarized abelian fourfold (Horrocks-Mumford pullback) satisfying the weak
criterion ("evaluation rank 12 out of 28"), with Orlov products of evaluation rank 88 out of 120 and nonzero
Weil component. So the weak criterion is attainable at first order, on stratum I, for K containing
sqrt(-15). For our fields [mine]: Q(sqrt 33, sqrt -3) and Q(sqrt 21, sqrt -3) do not contain sqrt(-15), and
a cyclic quartic field has no stratum I; no weakly semiregular object is known on strata II-III.

### 2.7 K. Saller (with Claude), Zenodo 10.5281/zenodo.23682740, 27 Oct 2026, 58 pp. [opened]

Zenodo returns 403 to curl; DataCite gave the abstract and a fetch tool retrieved the PDF, which I extracted
and read (introduction, "what was known", section 9, references).
(1) Claims. Main Theorem: X an RM abelian fourfold, q totally positive in F, Gamma a finite group of
translations. No Gamma-equivariant sheaf with scalar invariant endomorphisms and ch in B \ 0 has
(Ma) ker ob_F = Ann(ch F) and (Mb) ob_F maps HT^2 onto Ext^2(F,F)^Gamma, whatever the lattice; the same for
the action conjugated by a line bundle of class in F.Theta ("graph-type", the action Markman's genus-3
sheaves actually carry) when the lattice of X/Gamma is locally split. Thm A(b): every nonzero integral class
of B has chi >= 8, and >= 12 if K is not biquadratic. Thm D: Markman's theta-divisor sheaves F_d on genus-4
Jacobians fail the weak criterion, and at RM Jacobians that are "not mixed" are obstructed along a
deformation preserving the RM.
(2) Mechanism. The same count (the two properties force chi <= 6 for the descent to X/Gamma) against
integrality (chi >= 8), plus a quartic invariant for twisted secant spaces.
(3) Status. Unrefereed; "not peer reviewed"; AI assistance (Claude) disclosed, Claude listed as a creator.
Does not cite rStation; credits overlaps with Bhattacharjee-Mandal-Bhattacharya (Zenodo 23227940), Grand
Challenge Labs work packages (16 Sep 2026) and OpenAI's manuscript.
(4) Assessment [mine]. The most careful about scope. Section 9 lists open cases: groups containing -1;
graph-type actions on lattices that are not locally split (its Conjecture 6.10); other mixed actions and
actions twisted by H^2(Gamma, C^*); higher-order obstructions; and restricted semiregularity. Closing
sentence: the results "exclude one way of proving the semiregularity step, in the cases stated, and leave the
others open." It records a disagreement I did not resolve: Bhattacharjee et al. say Markman's section-12
objects fail the weak criterion, B. Liu (Zenodo 22543464, [unverified]) says the opposite; 37 Cor. G' sides
with failure.

## 3. Consistency and cross-citation

- Citations: 127 cites 37, 50, 51. 131 cites 37, 127, 50, 51, 130. 130 cites 127. 51 cites 50, 37. 50 cites
  37. 37 cites none of the later ones. Saller cites no rStation paper and no rStation paper cites Saller.
- No contradiction found among the theorems. 50 (positive, weak) and 37 (negative, full) concern different
  conditions; 50 itself says its bundle is "not fully semiregular".
- One discrepancy in strength. Saller leaves "a window 8 <= chi <= 14" open for plain equivariant
  semiregularity because he uses only the dimension of the target. 37's adjointness gives chi <= 6 and
  closes that window. If 37 Thm A is right (I think it is) Saller's first open case is already closed, and
  127 Thm 3(b) is weaker than what 127 Thm 2 gives when applied to X/Gamma [mine].
- A tension in emphasis: 51 announces "a negative answer to Markman's Question 11.4", yet the reviewer of
  37 v4 writes that it "does not answer Question 11.4 in general", 131 says the open question at g = 4 is
  "whether some restricted form of kernel equality suffices for deformation along the Weil-type Hodge
  locus", and a forum post by the author of 37/130/131 dated 22 Dec 2026 still calls "whether that
  hypothesis suffices" "Q 11.4 itself, a separate question". Reading that reconciles them: 51 refutes the
  general criterion and leaves the question for Markman's objects open.
- Four AI-assisted groups (rStation agents, Saller, Bhattacharjee et al., Grand Challenge Labs) arrive at the
  same count. That corroborates the count, and nothing more.

## 4. Synthesis for [K:Q] = 4 and 8

What Markman's step needs for quartic K: an object E on the eightfold with kappa(E) flat-Hodge and nonzero
Weil component, and a theorem deforming E over the Weil locus. His architecture takes E = Phi(F_1 x F_2^v)
with ch(F_i) in B.

Closed, conditional on the manuscripts:
- strategy step 2(a) read literally (full semiregularity), for Orlov products with a simple factor: 37 + 127;
- the literal genus-3 mechanism with a translation group, on every lattice: Saller, and 127 applied to the
  quotient; with the graph-type action, on locally split lattices: Saller;
- Markman's printed candidates: F_1 from Ex. 8.2.3/8.2.4 (37 Thm E, E', F'; Saller Thm D) and F_2 from
  Ex. 11.2.7 (rStation forum post 65, not a paper); Markman's v2 still poses Question 11.2.2 with exactly
  those F_1;
- the general form of Question 11.4: 51.

Open:
- any object on strata II-III satisfying the weak criterion (none known, none excluded);
- mechanism (M) with mixed or projectively twisted groups, where 131 gives only chi = 4|G| or 6|G|;
- non-simple objects, complexes with Ext^{<0} != 0, Brauer-twisted objects;
- objects on the eightfold not of Orlov-product form, for which there is no count at all (1.4), which is
  where our anchor lives;
- a deformation theorem using more than first order (51 constrains it; nobody has proposed one).

For [K:Q] = 8 the manuscripts say almost nothing: 131's Cor. 4.3 covers CM-type one-place planes for g > 4,
Saller's dimension-six results are for real quadratic F, and nobody treats quartic totally real F. The step
is untouched there: unproved, with Markman's own remark that he gives no examples for [F:Q] > 2.

So: they block particular mechanisms and leave the step open. A fair sentence for the paper: "the step is
open; its full-semiregularity form is excluded for Orlov products of simple secant objects on fourfolds, and
the weak form is claimed insufficient as a general criterion; all of this in unrefereed AI-written notes".

## 5. Markman's response, and anything newer than 16 Nov 2026

- arXiv author query (23 Dec 2026): the three known papers only. Latest update is 2509.23079v2, arXiv stamp
  16 Nov 2026, PDF dated "November 18, 2026". 2509.23403v2 is 11 Feb 2026; 2502.03415v2 is 8 Jun 2025.
- I extracted the text of 2509.23079v2 and searched it: no occurrence of "rStation", "Saller", "Zenodo",
  "OpenAI". Abstract: "the search for semiregular such E is left for future work". Section 1.1: "We postpone
  for future work the search for semiregular B-secant sheaves for CM-fields with [K:Q] > 2." Question 11.2.2
  is unchanged. So he has neither answered nor adopted any of this, in a version written three weeks after
  37/50/51/Saller and days after 127.
- Two web searches found no talk, note or comment by him after that date. Not searched: his home page,
  MathOverflow, seminar pages. Absence of a response is all I can report.
- One lead not opened [unverified]: Preprints.org manuscript 202611.0672, "Secant Objects for Weil Classes on
  Abelian Varieties" (Nov 2026), returned a bot-protection page. A search snippet says the criterion is
  "never met when the Chern character is exactly a Weil class, for any CM field and any n >= 2". If accurate
  this is H8's concentrated-character statement (1.5), with the same limitation ("exactly"); author and
  content unconfirmed. Worth opening by hand, since it is the one item that by its snippet could be read as
  an "all complexes" claim.

## 6. What I did not do

- Did not verify 127's lattice-independent bound beyond one model class; my search was stopped unfinished.
- Did not check 51's second-order obstruction, 130's analysis, or 37's Theorem G local computations.
- Read rStation 50 only through its abstract and reviewer report.
- Read H8 only in section 8, and BMB26's "polarised criterion" only as a statement.
- Did not open Preprints.org 202611.0672 or Liu's Zenodo note.
- Did not compute anything about Z+ and Z-; 1.3 states the test, not its outcome.

Scripts: `<session scratchpad>/ranks_check.py`
(ran; output quoted in 2.1-2.2) and `chi_search.py` in the same directory (did not finish). Retrieved texts
are in the `km/` subdirectory there.
