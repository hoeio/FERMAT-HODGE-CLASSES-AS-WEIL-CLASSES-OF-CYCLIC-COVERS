# Markman's semiregularity step at dim(X) = 4: what blocks it, and what real quadratic RM buys

Date: 23 December 2026. Research sub-agent report.
Source marks: [R] = retrieved and read in this session (TeX source from arXiv e-print); [M] = from memory, unverified; "mine" = my own reasoning or computation.
Scratch (sources, scripts): `<session scratchpad>/M/`

## Verdict in six lines

1. The dim(X) <= 3 restriction is not a hypothesis of a lemma. It is the range in which Markman has an *example* of a semiregular secant sheaf. The example works because of Serre duality on a threefold: Ext^2(I_C,I_C) = Ext^1(I_C,I_C)^* and chi(F,F) = 0. Type (e), with (a) as the mechanism.
2. In dim 4 that mechanism is gone for a structural reason (mine, machine-checked): the Euler form chi(v,v) is positive definite on the secant space, so Ext^2 is strictly larger than Ext^1 allows, and the sufficient criterion he uses (ev surjective onto Ext^2) fails numerically for every class in his plane P_{K_0}.
3. Markman does not say the method breaks. He says the case is unfinished and names what would finish it: an affirmative answer to Question 11.4, plus a check on explicit genus 4 examples that "is yet to be checked".
4. Real quadratic RM buys one real thing (mine): classes in B that do not exist for F = Q, of Euler norm 4, for which the numerical window is exactly open (chi + 14 = 18 = rank of contraction). In the split case F = Q x Q the window is realised by I_p box I_p' on a product of two abelian surfaces. Whether it is realised for a field F is open. It buys none of: smaller Ext^2 by unit-equivariance, a lower-dimensional Fourier-Mukai partner, or a reduction to a factor of dimension <= 3.
5. Nobody has done dim(X) = 4. Perry (arXiv:2604.00511) proved an equivariant semiregularity theorem for finite groups and perfect complexes; it does not answer Question 11.4.
6. Question 5: the hypothesis is on the specific object E, not on the class. Any semiregular object plugs in, so the two routes combine in principle; but all Chern character components of the chosen object must stay Hodge, not only the codimension-2 one.

Odds that dim(X) = 4 is reached with structure now in print: about 5%. See the last section.

## Sources verified

All three via `https://export.arxiv.org/api/query` [R]:

- arXiv:2502.03415v2, E. Markman, "Cycles on abelian 2n-folds of Weil type from secant sheaves on abelian n-folds", published 5 Feb 2025, v2 8 Jun 2025. Cited as [Sixfolds].
- arXiv:2509.23079v2, E. Markman, "Secant sheaves on abelian n-folds with real multiplication and Weil classes on abelian 2n-folds with complex multiplication", published 27 Sep 2025, v2 16 Nov 2026. Cited as [RM].
- arXiv:2509.23403v2, E. Markman, "Secant sheaves and Weil classes on abelian varieties", published 27 Sep 2025, v2 11 Feb 2026. Cited as [ICM].
- arXiv:2604.00511v2, A. Perry, "The semiregularity theorem for equivariant noncommutative varieties", published 1 Apr 2026, v2 24 Jun 2026. Cited as [Perry].

Section and lemma numbers below are the ones used in cross-references inside the papers; in the TeX they appear as labels, so a number such as "Lem. 8.3.7" is taken from [ICM]'s citations of [Sixfolds], not from a compiled PDF.

## 1. What dim(X) <= 3 is used for

### The statement [R]

[ICM], opening of the section "A semi-regular sheaf over a sixfold of split Weil type":

> "We finally deal with the semi-regularity condition ... in the Strategy section ..., but we are currently able to handle it only for $\dim(X)\leq 3$, which forces $K=\QQ(\sqrt{-q})$ to be a quadratic imaginary number field."

(The prompt's "sqrt(-nu)" is "sqrt(-q)" in v2.) [RM] says the same from the other side, in the abstract:

> "Examples of such $F_1$ and $F_2$ are provided for $X$ the Jacobian with real multiplication by $F$ of a genus $4$ curve when $[F:\QQ]=2$ and $Gal(K/\QQ)\cong \ZZ/2\ZZ\times\ZZ/2\ZZ$, but the search for semiregular such $E$ is left for future work."

and in the introduction: "We postpone for future work the search for semiregular $B$-secant sheaves for CM-fields with $[K:\QQ]>2$."

So [RM] contains no semiregularity statement at all. The dimension restriction lives entirely in [Sixfolds] Section 8.3 ("Secant sheaves on abelian threefolds with a rank 6 obstruction map"), summarised in [ICM] as the proof sketch of the proposition that the descended sheaf is semiregular.

### The lemma chain that consumes dimension 3 [R]

X = Jacobian of a non-hyperelliptic genus 3 curve, C_j a translate of the Abel-Jacobi curve, F = ideal sheaf of n disjoint translates.

1. [Sixfolds], lemma labelled `lemma-dim-Ext-1-F-F-is-3n+3`: dim Ext^1(F,F) = 3n+3. The proof uses Noether's theorem (injectivity of the differential of Torelli for non-hyperelliptic C) and, in the induction, "where the first equality is by Serre's duality".
2. Lemma `lemma-rank-of-ob-F-is-at-least-6`: rank(ob_F) >= 6, because ker(ob_F) is contained in ker(contraction with ch(F)) by Huang's Theorem B and the contraction has rank 6.
3. Lemma `lemma-Ext-algebra-generated-by-Ext-1-when-n=1`, part 1, quoted:

> "This is the case $n=1$. In this case $\Ext^2(\Ideal{C_j},\Ideal{C_j})$ is $6$-dimensional, by Lemma ..., and so $ob_{\Ideal{C_j}}$ is surjective, by Lemma ...."

The 6 is dim Ext^1 = 3+3, transported to Ext^2 by Serre duality on a threefold. [ICM] makes the dependence explicit: "Serre's duality yields $\Ext^2(\Ideal{C_1},\Ideal{C_1})\cong \Ext^1(\Ideal{C_1},\Ideal{C_1})^*$. It follows that the rank of $ev_{\Ideal{C_1}}$ ... is $6$."
4. Lemma `lemma-criterion-for-semiregularity` ([ICM] cites it as [Sixfolds, Lem. 8.3.10]):

> "If the kernels of $ob_E$ and $\Contract ch(E)$ in $HT^2(M)$ are equal and $ob_E$ is surjective, then $E$ is semiregular."

5. Künneth to F_2 box F_1 on X x X, Orlov's equivalence to X x X^, descent by the finite translation group G to A = (X x X^)/G-bar.

Step 3 is the only place the dimension enters, and it enters as: on a threefold Ext^2 is dual to Ext^1, so a sheaf that is rigid modulo translations and twists has Ext^2 of exactly the size the contraction map can fill.

### Why the equivariance was needed even in dim 3 [R]

[ICM]: "The sheaf $\E$ ... cannot be semi-regular for all $q\geq 4$, since $\dim\Ext^2(\E,\E)$ grows quadratically with $q$ ... while the co-domain of $\sigma_\E$ is independent of $q$. Fortunately, $\sigma_\E$ restricts as an injective map to $\Ext^2(\E,\E)^{\bar{G}}$, which contains the image of $ev_\E$."

In dim 3 the cyclic group G of order q+1 permutes the q+1 curves, and the quotient carries a single curve, independent of q.

## 2. Wall or unfinished case

### What Markman says [R]

He never says the method breaks. [ICM] Section "What about Weil classes on abelian varieties of dimension >= 8?", in full substance:

> "We expect that an affirmative answer to Question ... would lead to a proof of the algebraicity of Weil classes on some higher dimensional abelian varieties, as well as for CM-fields $K$ with $[K:\QQ]>2$, using the strategy outlined in Section ... It would be interesting to find a systematic construction of examples of secant sheaves on abelian varieties with real multiplication by a totally real field $F$ satisfying the weaker criterion proposed in Question ...."

He then gives an explicit secant object on a principally polarised abelian fourfold (n = (d+9)/2 generic translates D_i of Theta, Z_i = D_i cap D_{i+1}, partial normalisation along (d+9)(2d-1) of the (d+9)(3d-3) isolated self-intersection points) and ends: "It is yet to be checked if these secant objects satisfy the weaker criterion in Question ...." That example is for imaginary quadratic K on an eightfold, not for quartic K.

Question 11.4 verbatim:

> "Is the surjectivity of $ev_E$ needed in Lemma ...? Does the Semi-regularity Theorem ... hold under the weaker assumption that $\sigma_E$ restricts to the image of $ev_E$ as an injective map (considering also twisted sheaves as we did in Section ...)?"

[RM] poses the matching question for our exact case (genus 4 Jacobian, F real quadratic, K biquadratic), and already phrases it with the weak criterion, i.e. he does not expect full semiregularity there:

> "Find a coherent sheaf $F_2$ on $X$ with Chern character $\beta$ in $B$, such that $\alpha_0$ and $\beta$ satisfy the condition of Lemma ..., and such that the semiregularity map restricts to the image of $at_{F_2}:HT^2(X)\rightarrow \Ext^2(F_2,F_2)$ as an injective map."

followed by: "We proceed to provide an example of a coherent sheaf $F_2$ verifying the hypotheses in the above question, except possibly for the condition on $at_{F_2}$."

What he does say about dim 4, in [Sixfolds] (genus 4 examples labelled `example-secant-sheaf-on-jacobian-of-genus-4-curve` and the one after; [RM] cites them as Examples 8.2.3 and 8.2.4):

> "However, $F_d:=\Ideal{Z}(\Theta)$ is unlikely to be semiregular, and the semiregularity map could restrict to $\Ext^2(F_d,F_d)^{G}$ as an injective map for at most finitely many values of $d$, since $\dim\Ext^2(F_d,F_d)=\int_X ch(F_d)ch(F_d^\vee)+2\dim\Ext^1(F_d,F_d)-2=8d(d+1)-2+2\dim\Ext^1(F_d,F_d)$ grows quadratically with $d$, while the order of $G$ is linear in $d$."

and for the torsion example with ch = Theta - d Theta^3/6:

> "Note that $\dim\Ext^2(F_d,F_d)=-\int_X\beta^2+2\dim\Ext^1(F_d,F_d)-2=8d+2\dim\Ext^1(F_d,F_d)-2$ grows linearly with $d$, and hence it can be semi-regular for at most finitely many values of $d$."

So he saw the Euler-characteristic obstruction and recorded it example by example.

### The obstruction made precise (mine; numerics machine-checked in `M/code/rank.py`, `rank2.py`, `rank3.py`)

On an abelian fourfold, for a simple object F: ext^0 = ext^4 = 1, ext^3 = ext^1, so

    ext^2(F,F) = chi(F,F) + 2 ext^1(F,F) - 2.

On a threefold chi(F,F) = 0 identically. On a fourfold chi(v,v) = int v^vee v is a symmetric form, and on the secant space it is positive definite:

- Imaginary quadratic K_0 = Q(sqrt(-d)), principal Theta, v = r alpha + s beta with exp(sqrt(-d) Theta) = alpha + sqrt(-d) beta: chi(v,v) = 8(d^2 r^2 + d s^2). Checked for d = 1,2,3,5; reproduces Markman's 8d(d+1) and 8d.
- Quartic K = F(sqrt(-q)), q in Q: the Gram matrix of chi on the four pure spinors exp(sqrt(-q)(+-Theta_1 +- Theta_2)) pairs each with its conjugate with value 16 q^2 and is zero otherwise, so chi(v,v) = 32 q^2 (|x_1|^2 + |x_2|^2) for a rational v. Checked for q = 1,2,3.

The other side of the ledger is r(v) := rank of contraction with v on HT^2(X) (28-dimensional). Huang's Theorem B gives ker(ob_F) inside ker(contraction), and sigma_F o ob_F = contraction, so

    rank(ob_F) >= r(ch F),  with equality iff sigma_F is injective on im(ob_F)  (this is exactly the weak criterion of Question 11.4).

Computed:

| class v | r(v) | 28 - r(v) | meaning of 28 - r |
|---|---|---|---|
| any nonzero v in P_{K_0} (alpha, beta, alpha+beta, ...) | 12 | 16 | = dim of the moduli of K_0-Weil eightfolds (U(4,4)) |
| generic v in B (quartic K) | 20 | 8 | = dim of the moduli of K-Weil eightfolds (U(2,2)^2) |
| common annihilator of all of B | - | 8 | same |
| Theta_1 Theta_2, and (alpha + alpha~)/2 | 18 | 10 | larger than the Weil family |
| generic v in Q[Theta] | 18 | | |
| generic v in the algebra generated by Theta_1, Theta_2 | 22 | | |
| sanity check: genus 3, ch(I_C) | 6 of 15 | 9 | matches [Sixfolds] rank 6 and 9-dimensional kernel |

Consequences.

(a) Markman's sufficient criterion needs ob surjective, hence ext^2 = r(v). If F has finite stabiliser in X x X^ (automatic for a non-semihomogeneous simple object when X is simple) then ev^1 is injective on the 8-dimensional HT^1(X), so ext^1 >= 8 and

    ext^2 >= chi(v,v) + 14.

For every v in P_{K_0}: chi >= 8, so ext^2 >= 22 > 12 = r(v). **The criterion of [Sixfolds, Lem. 8.3.10] can never be met by a K_0-secant object on an abelian fourfold.** This kills the factor alpha_0 = ch(E_0) in [RM]'s example outright, for every q.

(b) Full semiregularity needs at least ext^2 <= 28 = dim of the target of sigma. With chi = 8d this allows only d = 1 before any equivariance, and then sigma would have to be injective on a complement of im(ob) of dimension >= 10, for which no technique exists in these papers.

(c) Passing to G-invariants for a finite G of translations (and, by [Perry], of twists) divides chi by |G| but the invariant object lives on an isogenous (possibly twisted) abelian fourfold with the same kind of secant class, so the same inequality applies there. Equivariance moves the problem to another point of the same lattice; it does not remove the positive chi.

(d) [RM]'s F_2 = E' has ch = N beta' with beta' = g^*Theta - (q/6)(g^{-1})^*Theta^3 and N large. For the unit f = (1+sqrt 5)/2 I get chi(beta', beta') = 28q and r(beta') = 20, so ext^2(E',E') >= 28 q N^2 + 14, far above both 20 and 28. E' is not semiregular and its ob is not surjective. Only the weak criterion could apply to it, and that needs rank(ob_{E'}) = 20 exactly, which nobody has checked.

So: for the *proven* theorem with the *published* sheaves, dim 4 is a wall, and the lemma that makes it one is the identity ext^2 = chi + 2 ext^1 - 2 with chi > 0. For the method in general it is an unfinished case that waits on Question 11.4.

### Why Question 11.4 is not a formality (mine)

Under the weak hypothesis the first-order statement is immediate: if xi keeps ch(E) of Hodge type then sigma(ob(xi)) = 0, and ob(xi) lies in im(ob), so ob(xi) = 0. The gap is at higher order. The order-(k+1) obstruction to extending a chosen order-k lift lies in Ext^2(E,E) and in ker(sigma) (Buchweitz-Flenner, Pridham), but nothing places it in im(ev^2): it depends on the lift, through Massey-type products of classes in Ext^1. Injectivity of sigma on im(ev) says nothing about it. An affirmative answer would need either control of Ext^1 (e.g. Ext^1 = ev(HT^1), so all lifts come from the ambient deformation) together with a formality statement for the map HH^*(X) -> Ext^*(E,E), or a new idea. I did not find this argument anywhere in the four papers.

## 3. Does real quadratic RM on a fourfold buy anything

Item by item.

**A smaller Ext^2 via the F-action: no.** The units of O_F act on X by automorphisms g of infinite order. But g^* acts on Wedge^2_F H^1 = F.Theta by multiplication by f^2, so no nonzero class in H^2 is g-invariant, and [RM] shows B_{sqrt(-q) Theta} is moved to B_{sqrt(-q) f.Theta}, which meets it trivially in degree 2 + 6 for f not +-1 (lemma `lemma-Bs-intersect-trivially`). A secant object is never unit-equivariant. In addition an infinite cyclic group is outside [Perry], whose theorem is for finite G in X x X^.

**An F-linear splitting of HH^2 -> Ext^2: partly, and it is already used.** HT^2(X) = Wedge^2(W_1 + W_2) = Wedge^2 W_1 + Wedge^2 W_2 + W_1 tensor W_2 (6 + 6 + 16) under the two real places. The common annihilator of B is 8-dimensional and sits in the 12-dimensional F-linear part. This is what makes r(v) = 20 instead of 12, i.e. it is the statement that the Weil family is 8-dimensional. It reduces the number of directions one must deform in; it does not reduce Ext^2, which is where the obstruction sits.

**A Fourier-Mukai partner of lower dimension: no.** Derived-equivalent abelian varieties have the same dimension (Orlov [M]); the whole construction lives on X x X and X x X^.

**Reduction to a factor of dimension <= 3: no.** A fourfold with RM by a real quadratic field is generically simple (End tensor Q = F). If it is not simple, F-stable isogeny factors have even dimension, so the only reductions are to abelian surfaces or elliptic curves (S^2, E^4), never to a threefold. Markman's own example uses the Bring curve, whose Jacobian is isogenous to E^4 ([RM]: "$J_C$ is isogenous to the cartesian $4$-th power of an elliptic curve").

**New small classes in B: yes, and this is the one real lever (mine).** For F a real quadratic field B is 4-dimensional and contains classes that have no analogue over Q:

- Theta_1 Theta_2 (Markman notes that alpha - alpha~ = -2q Theta_1 Theta_2 "is an element of $B_{\sqrt{-q}\Theta}$ spanning a line which is independent of the choice of $\Theta$"). chi = 4, r = 18.
- the rank-one class (sum of the four pure spinors)/4 = 1 - (q/2)(Theta_1^2 + Theta_2^2) + ..., with chi = 4 Nm(q) and r = 18. For q = 1 this is chi = 4. For q in F totally positive of norm 1 it is again 4 (checked numerically at (q_1,q_2) = (2.618, 0.382)); whether such a class is rational and integral for a given K I have not checked.

For both, chi + 14 = 18 = r. So the necessary numerical condition ext^2 = r(v) with ext^1 = 8 is met *exactly*, and for the pair (rank-one class, Theta_1 Theta_2) the joint annihilator is the correct 8-dimensional space. This is the only place in B where Markman's proven criterion is not numerically excluded.

The window is not an accident. In the split case F = Q x Q, X = S x S' a product of abelian surfaces, take I_p box I_{p'}. By hand: ext^1(I_p) = 4, ext^2(I_p) = 1, so on the product ext^1 = 8, ext^2 = 1 + 16 + 1 = 18, chi = (-2)(-2) = 4, and ch = 1 - [p x S'] - [S x p'] + [pt] is the rank-one class above with Theta_i the factor polarisations. So the window is the Künneth product of two surface cases, where (as [ICM] recalls) every simple sheaf is semiregular.

What is not known, and what I could not settle in the budget:

- whether for a field F there is a simple object on X with ch equal to the rank-one class or to Theta_1 Theta_2, with ext^1 = 8 exactly. Integrality of (Theta_1^2 + Theta_2^2)/2 and Theta_1 Theta_2 is plausible (they are the trace and norm of the F-valued volume form) but unverified;
- that Theta_1 Theta_2 tensor Theta_1 Theta_2 gives nothing: its annihilator is 10-dimensional, larger than the Weil family, so its image must have zero Weil component. One factor has to be q-dependent;
- for the coordinator's fields q = 3 and q in Q gives chi = 36 for the rank-one class, far outside the window. One would need K = F(sqrt(-q')) with q' in F of norm 1. For Q(sqrt 21) and Q(sqrt 33) elements of norm +-3 exist (a^2 + ab - 5b^2 = -3 at (1,1); a^2 + ab - 8b^2 = 3 at (5,2)), so q' = 3 f^2 with Nm(f) = +-1/3 has norm 1. But [RM]'s explicit Section on the biquadratic case assumes q in Q, so this leaves its worked example.

A related remark (mine): at the points X = S tensor O_F the eightfold is A_0 tensor O_F with A_0 = S x S^ a K_0-Weil fourfold, and its K-Weil classes are K-translates of pull-backs of the Weil class of A_0, hence algebraic by the fourfold theorem. So anchors exist inside Markman's own family without any new construction. This agrees with the coordinator's statement that the anchor is not the missing piece.

## 4. Has anyone else done dim(X) = 4 or general n

Search performed: arXiv API full-text/abstract queries for secant sheaves, Weil classes, semiregularity (sorted by date); Semantic Scholar citations API. Semantic Scholar returned HTTP 429 twice for 2509.23079 and 2502.03415, so their citation lists were NOT obtained; it answered for 2509.23403 only. Google Scholar not attempted.

Found [R, abstracts only unless stated]:

- [Perry] arXiv:2604.00511 (source read: introduction and Section 2). Proves the semiregularity theorem for perfect complexes with Ext^{<0} = 0, with twists, and an equivariant version for finite G in X_0 x X_0^vee. "This answers a question of Markman \cite[Conjecture~7.3.9]{markman}". That is the conjecture on twisted sheaves in [Sixfolds], not Question 11.4. His two notions: "G-semiregular" (sigma injective on Ext^2(E,E)^G) and "weakly G-semiregular"; both are for a finite group. His worked application is the genus 3 sixfold case only. Nothing on dim(X) = 4, nothing on injectivity restricted to im(ev).
- Citing [ICM] per Semantic Scholar: arXiv:2612.31454 "Balanced varieties via the Lefschetz Standard Conjecture" (18 Dec 2026), 2609.06265 "The Tate conjecture for abelian fivefolds over finite fields", 2608.28651 "The Tate conjecture for abelian fourfolds over finite fields", 2605.20453, 2601.21052. Titles only; none is about semiregularity in dim 4.
- arXiv:2609.27916 (N. Li), abstract: proves the Hodge conjecture for powers of CM abelian fourfolds "using Markman's theorem on Weil classes and Milne's criterion". Uses the theorem; does not extend the semiregularity step.
- arXiv:2603.20268 (A. Mostaed), abstract only: about sixfolds, describes Weil classes "inaccessible to all existing algebraicity theorems". Unrefereed; not assessed, per instructions.

Conclusion: no paper found that handles dim(X) = 4 or general n for the semiregularity step. The search is incomplete for the two main papers' citation lists.

## 5. Does the argument need an anchor of a particular shape

The hypothesis is on the object, not on the class. [ICM], Semi-regularity Theorem (cited as Buchweitz-Flenner Th. 1.5):

> "Let $E$ be a semi-regular coherent sheaf over $Y_0$, such that $ch(E)$ remains of Hodge type over $B$. Then $E$ extends to a coherent sheaf over $\pi^{-1}(U)$ for some open analytic neighborhood $U$ of $0$ in $B$."

with "The sheaf $E$ is {\em semi-regular}, if $\sigma_E$ is injective", sigma_E defined on Ext^2(E,E) by powers of the Atiyah class of E. The Strategy section lists the three conditions on E: "(a) $E$ is semi-regular. (b) The class $\kappa(E):=ch(E)\exp(-c_1(E)/r)$ remains of Hodge type under all deformations ... (c) The class $\kappa_{d/2}(E)$ ... does not belong to the image of $\Sym^{d/2}(\A^2)$."

So:

- The theorem is indifferent to how E was built. Any coherent sheaf, or by [Perry] any perfect complex with Ext^{<0} = 0, possibly only weakly G-semiregular for a finite G in X_0 x X_0^vee, plugs in. The two routes combine in principle.
- Semiregularity is a property of the chosen representative. Two objects with the same class have unrelated Ext^2 and unrelated sigma. An arbitrary algebraic representative of the Weil class has no reason to satisfy it.
- The secant-sheaf construction is NOT designed to make sigma_E injective. It is designed to give (b) and (c): Orlov's equivalence applied to a box product of secant sheaves gives an object all of whose kappa-class is Spin(V)_{eta,B}-invariant. Semiregularity is then a separate property that held, in dim 3, for one fortunate choice (ideal sheaves of Abel-Jacobi curves). In dim 4 the secant condition actively works against it through chi > 0.
- One trap for an outside anchor (mine): condition (b) is on the whole Chern character. For a structure sheaf or ideal sheaf of a cycle Z from the Shioda push-forward, ch_2 is the Weil class plus a polynomial in A^2, but ch_3, ch_4, ... of that sheaf must also stay Hodge over the whole 8-dimensional family, i.e. lie in the algebra generated by A^2 and HW. That is not automatic. Bloch's original theorem for a local complete intersection subvariety needs only [Z] to stay Hodge, but needs Z to be an lci subvariety, not a cycle with signs. Whether the project's cycle is semiregular is the coordinator's question and I have not touched it.

## Odds, and what would change them

That Markman's semiregularity step is carried out for dim(X) = 4 with a real quadratic F using only what is in print (the theorem as proven by Buchweitz-Flenner, Pridham, Markman, Perry, and the published sheaves): **about 5%**. The published sheaves are numerically excluded from the proven criterion, and the one open window (chi = 4, ext^2 = 18) has no object in it yet for a field F and does not obviously contain the coordinator's fields with q = 3.

That it is carried out at all within a few years by this method: perhaps 15 to 20%.

The single thing that would change the first number: **an affirmative answer to Question 11.4**, a semiregularity theorem assuming only that sigma_E is injective on the image of ev_E. That would turn the problem into checking ker(ob_F) = ann(ch F) on explicit genus 4 sheaves, a finite first-order computation that Markman has already set up, and I would move to roughly 40%. The second-best change, and the one this project could test itself: exhibit, on an abelian fourfold with RM by a real quadratic field, a simple object with ch in B, chi(ch,ch) = 4 and Ext^1 exactly 8-dimensional. That puts an object in the window where the already-proven theorem applies.

## What I did not do

- Did not read [RM] Sections 2 to 10 or [Sixfolds] Sections 2 to 7 and 9 line by line; I read the abstracts, introductions, the semiregularity sections, the genus 4 examples, and [ICM] Sections 2, 4, 11, 12 in full.
- Did not verify integrality of the small classes, nor the multiplicativity of sigma under box products outside Markman's criterion (used in 2(c) as a plausibility argument, marked there).
- Citation lists for 2509.23079 and 2502.03415 not retrieved (two failed fetches each).
- Numerical ranks are floating-point matrix ranks at tolerance 1e-9 on exact small-integer or simple algebraic inputs, cross-checked against the genus 3 values in [Sixfolds] and against the expected moduli dimensions 16 and 8.

---

# Addendum (23 December 2026): the window with q' = eps of norm one

Coordinator's follow-up: for F = Q(sqrt 21) and Q(sqrt 33), pi^2 = 3 eps with eps a totally positive unit of norm 1, so K = F(sqrt(-3)) = F(sqrt(-eps)). Does the chi = 4 window open? I re-verified pi^2 = 3 eps and Nm(eps) = 1 in exact arithmetic in my own script (assertion in `M/code/lattice.py`).

**Verdict: no. The chi = 4 class is rational but not integral. On the principally polarised fourfold with RM by O_F its denominator is exactly the discriminant (21, resp. 33); the smallest integral multiple has chi = 4 D^2 = 1764, resp. 4356. The true minimum of chi on integral classes of B is 20 for Q(sqrt 21) and 24 for Q(sqrt 33), attained by odd classes (c_1 plus a curve class), and that forces ext^2 >= 34 > 28. The window is closed on every O_F-stable lattice I scanned.** Items 1 and 2 come out as you expected; item 3 fails; item 4 therefore has no object to specify.

## A1. Does the setup allow q in F: yes [R]

The general construction of 2509.23079 takes q in F. Abstract: "associated to a choice of a polarization $\Theta$ in $\wedge^2_FH^1(X,\QQ)$ and an element $q\in F$, such that $K=F(\sqrt{-q})$". Section on examples: "via cup product with $\exp(\sqrt{-q}\Theta)$, where $q$ is an element of $F$ such that $K=F[\sqrt{-q}]$." The restriction to rational q is announced as a special case: "In this subsection we consider the special case where the element $q$ of $F$ actually belongs to $\QQ$ (and is positive as $K$ is totally complex)".

What is proved only for q in Q: the explicit criterion for a class alpha_0 tensor beta to give a nonzero Weil class (the lemma using the planes P_{K_0}, P_{K_1}) and the worked sheaf E'. The secant space B, its dimension 4, and the general proposition on the kappa-class are for q in F. With q' = eps there is no plane "P_{K_0} spanned by exp(+-sqrt(-q) Theta) with Theta ample"; the gamma-invariant pair is exp(+-sqrt(-3) H) with H = (pi/3).Theta, which is a rational but indefinite class (pi has conjugates of opposite sign).

One simplification (mine): B depends only on mu := q lambda^2 in F, where Theta_F = lambda E and E is a fixed F-valued symplectic form. Changing the polarization and q together with mu fixed gives the same four pure spinors. So "q = 3 versus q' = eps" on a fixed fourfold is a change of B (mu differs by (pi/3)^2), not a relabelling.

## A2. Recomputed chi and ranks for q' = eps (mine, exact arithmetic)

Model: Lambda = O_F^4 with coordinates (x1,x2,y1,y2), E = x1^y1 + x2^y2, principal polarization Theta = Tr(E / sqrt D) (this is the lattice O_F^2 + (O_F^dual)^2). Check: int Psi_1^2 Psi_2^2 / 4 = D^2 (441, 1089), so int Theta_1^2 Theta_2^2 / 4 = 1.

| field | class | chi | contraction rank on HT^2 |
|---|---|---|---|
| both | v0 = (sum of the four pure spinors)/4 = 1 - Tr(eps Theta_F^2)/2 + [pt], q' = eps | 4 | 18 |
| both | Theta_1 Theta_2 | 4 | 18 |
| both | same v0 with q = 3 | 36 | 18 |

So your expectation chi = 4 Nm(q') = 4 is right, and the ranks are unchanged (they do not depend on the lattice; the earlier floating-point run at (q_1,q_2) = (2.618, 0.382) already had norm one). The joint annihilator of v0 and Theta_1 Theta_2 is 8-dimensional as before.

## A3. Rationality yes, integrality no (mine, exact; `M/code/lattice.py`, `M/code/scan.py`)

Rational: v0, Theta_1 Theta_2 and the odd classes w_m = m.Theta - (1/2) Theta_1 Theta_2 ((mu conj(m)).Theta) are Galois-invariant; the script asserts every coordinate has zero sqrt(D)-part.

Integral: I take the lattice of Chern characters on a complex torus to be H^ev(X,Z) [M: K-theory of a torus is an exterior algebra and ch is integral on it]. The script writes the four rational basis vectors of B in the integral basis of Wedge^ev Lambda^*, saturates (column Hermite form), and enumerates short vectors of the resulting rank 4 lattice B cap H^ev(X,Z). Even and odd parts cannot glue (different degrees).

Principal lattice, q' = eps:

| | F = Q(sqrt 21) | F = Q(sqrt 33) |
|---|---|---|
| smallest integral multiple of v0 | 21 v0, chi = 1764 | 33 v0, chi = 4356 |
| generator completing the even part | 8 v0 - Theta_1Theta_2-type, chi = 260 | chi = 258068 in the raw basis |
| integral basis Gram, even part | [[1764, 672],[672, 260]] | [[4356, -33528],[-33528, 258068]] |
| integral basis Gram, odd part | [[420, 252],[252, 152]] | [[6072, 3564],[3564, 2092]] |
| minimum of chi on B cap H^ev(X,Z) | **20** (4 vectors, odd) | **24** (2 vectors, odd) |

Same lattice, q = 3 (Markman's B): minimum 24 in both fields, attained by beta = Theta - Theta^3/2 in P_{K_0}, as in the main report.

Why (mine): values of Theta_F^2/2 on Wedge^4 Lambda generate the ideal D^{-2}, where D = (sqrt D_F) is the different. Tr(mu' . D^{-2}) lies in Z only if mu' lies in D. For the rank-one direction on a lattice O_F e1 + c1 f1 + O_F e2 + c2 f2 this gives chi = 4 Nm(J) with J = mu c1 c2 D an integral ideal, and J = O_F would need mu D to be the square of an ideal. Here (mu) = (3)(f)^2 = p_3^2 (f)^2 and D = p_3 p_7 (resp. p_3 p_11), which is not a square. So the obstruction is the different of F, at the primes ramified in F. Replacing 3 by eps does not touch it: eps is a unit.

Does another O_F-lattice in the isogeny class fix it: not among those scanned. I ran all lattices O_F^4 with E = x1^y1 + c x2^y2 for c in {1, eps, pi, rho, pi rho, a prime above 2, eps pi} and mu = 3 f^2 with f = pi^a rho^b two^e, a in [-3,1], b in [-2,1], e in [-2,1] (rho a generator of the prime above 7, resp. an element of norm 22). This family contains q = 3 and q' = eps on the principal lattice and the Serre tensor lattice S tensor O_F.

- Q(sqrt 21): 557 cases computed, 3 skipped. Minima found: 20, 24, 56, 72, 80, 84, ... The global minimum 20 occurs only at the principal lattice with q' = eps (and its c = eps twin).
- Q(sqrt 33): 425 cases computed, **135 skipped** (the definiteness check, done in floating point, failed; I did not debug this, so the Q(sqrt 33) scan is materially incomplete). Minima found: 28, 56, 84, 88, 96, ...

No case has chi <= 6, which is what the window needs (chi <= r - 14 with r <= 20 on B).

Not covered: lattices stable only under a non-maximal order of F; the twisted abelian fourfolds that arise as G-invariant categories in Perry's theorem; and a proof, as opposed to a scan, that no O_F-lattice works outside the rank-one direction.

## A4. What this leaves

There is no object to specify, because the class it would have to carry is not integral. Stated precisely, what one would need instead is one of:

1. A lattice in the isogeny class, necessarily not of the scanned O_F-module type, on which B contains an integral class with chi in {2, 4, 6}. I have no candidate and the local obstruction at the ramified primes suggests there is none for RM by the maximal order.
2. The smallest classes that do exist: on the principally polarised X with RM by O_F, q' = eps, the odd classes with chi = 20 (Q(sqrt 21)) or 24 (Q(sqrt 33)). A simple object with such a Chern character and ext^1 = 8 has ext^2 = 34 or 38. That exceeds 28, so sigma cannot be injective on Ext^2, and exceeds 20, so ev cannot be surjective. Only Question 11.4 could use it.

So the conclusion of the main report stands and is slightly stronger than before: for these two fields the proven criterion is excluded by an integrality obstruction (the different of F), not merely by the choice q = 3. My 5% is unchanged; if anything the "second-best" route I named at the end of the main report should be struck for RM by the maximal order of Q(sqrt 21) or Q(sqrt 33).

Caveats specific to this addendum: integrality of ch on tori is from memory; the minimum search uses exact Gram matrices with a float-guided enumeration box; the Q(sqrt 33) scan lost 135 of 560 cases.

---

# Addendum 2 (23 December 2026): F = Q(sqrt 13), carrier (d), and a correction to Addendum 1

**Verdict: the window is closed for Q(sqrt 13) too. The rank-one class IS integral this time, but its chi is 52, not 4. The minimum of chi on B cap H^ev(X,Z) is 52 = 4 D_F, on the principal lattice and on all 560 O_F-lattices scanned. A simple object with that class and ext^1 = 8 would have ext^2 = 66, against a contraction rank of 18 and a target of dimension 28.**

## Correction: my formula in Addendum 1 was wrong by a factor D_F

In A3 I wrote "chi = 4 Nm(J) with J = mu c1 c2 D an integral ideal". The correct statement is

    chi(rank-one class) = 4 Nm(mu) Nm(c1 c2) D_F^2 = 4 D_F Nm(J),   J = mu c1 c2 D.

I dropped one factor of D_F = Nm(D). The square-ideal test in the coordinator's table was built on my wrong formula and should be discarded. The corrected consequence is stronger and simpler:

**For an O_F-lattice, an integral class in the rank-one direction has chi >= 4 D_F, with equality iff J = O_F.** The window needs chi <= 6, so it needs D_F = 1, i.e. F = Q x Q, the split case where I found I_p box I_{p'}. No real quadratic field passes.

Check against the data: Q(sqrt 21) and Q(sqrt 33) had rank-one minima 84 and 132 in the scan lists (= 4 D_F), and the numbers 1764, 4356 in A3 are 4 D_F^2 for the non-optimal mu = eps/D_F. The tables and minima of Addendum 1 were computed, not derived from the formula, and stand. In the corrected form, J = O_F requires mu to generate D^{-1} and be totally positive, which needs a unit of norm -1 and mu in q F^{x2}. For Q(sqrt 21), Q(sqrt 33) there is no unit of norm -1.

## Q(sqrt 13), q = (13 + 3 sqrt 13)/2 (mine, exact; `M/code/lattice.py 13`, `M/code/scan13.py`)

Verified in the script: Nm(q) = 13, and q/13 = u/sqrt 13 with u = (3 + sqrt 13)/2 the fundamental unit, Nm(u) = -1. So on the principal lattice O_F^2 + (O_F^dual)^2 (Theta = Tr(E/sqrt 13)) the parameter is mu = q/13 = u/sqrt 13, a totally positive generator of D^{-1}. This is exactly the case J = O_F.

Rational structure: K is cyclic, so there are no planes P_{K_0}, P_{K_1}, but B is still spanned over Q by v0 = c_1 c_2, Theta_1 Theta_2 and the two odd classes w_m. sqrt(Nm mu) Theta_1 Theta_2 is an irrational multiple of the rational class Theta_1 Theta_2, so the line is rational; the script asserts all coordinates are rational.

1. chi and rank.

| class | integral? | chi | contraction rank |
|---|---|---|---|
| v0 = 1 - Tr(q Theta_F^2)/2 + 13 [pt] | **yes** | **52** = 4 Nm(q) | 18 |
| Theta_1 Theta_2 | no, denominator 13 | 4 | 18 |
| 13 Theta_1 Theta_2 (primitive integral) | yes | 676 | 18 |

Ranks are lattice-independent and were computed before; I did not rerun them for these embeddings, but they depend only on mu_1, mu_2 > 0.

2. Minimum of chi on B cap H^ev(X,Z), principal lattice: **52**. Saturation is trivial in the even part (basis v0, 13 Theta_1Theta_2; Gram diag(52, 676)); odd part Gram [[676, 416],[416, 260]]. Short vectors: chi = 52 (6 vectors: +-v0 and four odd), 104 (12), 156 (8). Every value is a multiple of 52.

Scan: E = x1^y1 + c x2^y2 on O_F^4, c in {1, u, sqrt 13, (1+sqrt 13)/2, 2, u sqrt 13, (1 - sqrt 13)/2}, mu = q f^2, f = sqrt13^a ((1+sqrt 13)/2)^b 2^e over the same grid: 560 cases, 0 skipped, minima 52, 104, 156, 208, ... Never below 52.

3. Not applicable: chi = 4 is not attained integrally.

4. Which step fails. The integrality step now succeeds, and the failure moves to the size of chi. With a principal polarization int Theta_1^2 Theta_2^2 / 4 = 1, the rank-one class has ch_4 = Nm(q) [pt] and chi = 4 Nm(q). The coordinator's own observation is the obstruction: Nm(q) = 13 = D_F is forced. Integrality needs q/D_F in D^{-1}, hence Nm(q) >= D_F. Lowering Nm(q) (as q' = eps did for the other two fields) destroys integrality by the same factor. The two requirements "chi small" and "integral" trade off exactly against the discriminant, and their product is bounded below by 4 D_F.

Consequence for the method: on the fourfold, ext^2 >= chi + 14 = 66 for carrier (d). Markman's proven criterion (ev surjective, needs ext^2 = 18) and even bare semiregularity on X (needs ext^2 <= 28) are both excluded. Only Question 11.4 could apply. (The identity ext^2 = chi + 2 ext^1 - 2 is used on the fourfold X only.)

## Status of the scans after this round

- I replaced the floating-point definiteness check by exact leading minors. The Q(sqrt 33) scan now runs all 560 cases with none skipped; minimum 28 on that grid. That grid does not contain the principal lattice with q' = eps (my element "rho" there has norm 22, not 11), whose minimum 24 was computed separately in A3. So for Q(sqrt 33) the smallest value found overall is 24.
- Summary of minima of chi on B cap H^ev(X,Z) over everything computed: Q(sqrt 21): 20; Q(sqrt 33): 24; Q(sqrt 13): 52. Needed: at most 6.
- Still not covered: lattices stable only under non-maximal orders, twisted invariant categories, and a proof (rather than a scan) for directions other than rank one. The 4 D_F bound is proved only for the rank-one direction on lattices of the form O_F e1 + c1 f1 + O_F e2 + c2 f2; for Q(sqrt 21) and Q(sqrt 33) smaller values (20, 24) occur in odd directions, so 4 D_F is not a bound for all of B.
- The Chern-character lattice of a torus being H^ev(X,Z) remains from memory, uncited.

Odds unchanged at about 5%, and the "second-best" route (an object in the chi = 4 window) is now struck for all three carriers.

---

# Addendum 3 (23 December 2026): the integrality assumption, and the eightfold count

## The Chern-character lattice of a torus

Not settled by a citation; settled, I believe, by a short standard argument. Status: argument mine, ingredients from memory [M], no counterexample found, no reference retrieved.

What my verdicts actually use is only one direction: **ch(E) lies in H^ev(X,Z) for every topological (hence every algebraic) class on a complex torus.** Every integrality conclusion I reported is of the form "this class is not integral, so no object carries it" or "the minimum of chi over integral classes of B is m, so any object has chi >= m". None uses surjectivity of ch onto H^ev(X,Z), and none uses that an integral Hodge class is algebraic. (The remark that the rank-one class is integral for Q(sqrt 13) is not used for anything.)

Argument for that direction. X is homeomorphic to (S^1)^{2g}. The Z/2-graded Chern character ch: K^*(Y) -> H^*(Y,Q) is multiplicative for external products, and K^*(Y x S^1) = K^*(Y) tensor K^*(S^1) (Künneth for a factor with free K-theory; Atiyah's K-theory book has this, cited from memory). On S^1, ch is an isomorphism of K^*(S^1) = Z + Z onto H^*(S^1,Z). By induction ch maps K^*((S^1)^n) isomorphically onto H^*((S^1)^n, Z). So the image is exactly the integral lattice, which is more than I need. The coordinator's argument (torsion-free K-theory plus degeneration of Atiyah-Hirzebruch) gives an abstract isomorphism of K^0 with H^ev(X,Z) but not by itself that ch has no denominators; the product structure is what gives that.

Consistency checks against retrieved text [R], which support but do not prove it:
- 2502.03415 calls H^ev(X,Z) the half-spin representation and works with "alpha, beta in H^ev(X,Z)", stating "and $\alpha,\beta\in H^{ev}(X,\ZZ)$. Furthermore, $\span_\ZZ\{\alpha,\beta\}$ is saturated in $H^{ev}(X,\ZZ)$ when $q=1$" for his basis alpha, beta of a K-secant on a generic ppav (a parametrisation in rho, tau, q, d of that section, not the one used above). So Markman treats H^ev(X,Z) as the lattice in which Chern characters of his sheaves live.
- His computed characters are integral: ch(O_{W_1}) = Theta^3/6 - 3[pt], ch(O_{W_2}) = Theta^2/2 - Theta^3/3 + 3[pt] on a genus 4 Jacobian, where Theta^k/k! are the integral generators.

Recommendation: mark the integrality verdicts as resting on "ch is integral on tori", proved above modulo two textbook facts quoted from memory. I would be surprised if it were false.

## Eightfold: is ext^2(E,E) <= 8008 numerically obstructed?

**For a general simple object on the eightfold: nothing does.** Nothing I computed bounds ext^2 from below there; all my bounds come from the fourfold identity ext^2 = chi + 2 ext^1 - 2, which I have not used on the eightfold.

For objects of Markman's product form E = Phi(F_1 box F_2), two separate statements:

- The bare count is not obstructed either. Ext^2(E,E) = Ext^2(F_1) + Ext^1(F_1) tensor Ext^1(F_2) + Ext^2(F_2), so with ext^1 >= 8 and ext^2(F_i) >= chi_i + 14 the forced lower bound is about 2(chi + 14) + 64: 132 for chi = 20, 196 for chi = 52. Far below 8008.
- What does obstruct product objects is not the count but the factorisation: on the summand Ext^2(F_1) tensor 1 the semiregularity map should be sigma_{F_1} tensor ch(F_2), whose rank is at most 28, while ext^2(F_1) >= 34, 38, 66 for the three carriers. This rests on multiplicativity of sigma under box products, which I assumed and did not prove (Markman proves the corresponding statement only under his criterion). So: product-type objects are excluded conditionally on that; non-product objects are not excluded by anything here.

This line is finished.
