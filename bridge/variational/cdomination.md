**Written by an AI sub-agent (Claude), 2026-12-23. Checked by no human mathematician.**

# C-domination of A' by its own powers, for K of degree 4 and 8

## 0. Verdict

**VERIFIED for (r,d) = (2,4), (4,4), (4,6)**, and in fact for every r >= 1 and every even d >= 2 with
balanced signature and Hodge group Res SU. The proof is complete and elementary (sections 1-4); it does
not depend on Abdulali's sketch.

- For every j >= 1, **A'^j is C-dominated, hence dominated, by the single variety A'^{2j}**, and by A'^N
  for every N >= 2j. In particular A' is dominated by A'^2.
- The bound is sharp for d >= 4: A'^N with N < 2j does not dominate A'^j, over C or over Q. In
  particular **A' does not dominate itself**; the obstruction is Sym^2 of a d-dimensional piece (4.3).
- The bound does not depend on r. The tensor step across places needs no Kuenneth formula: the product
  of the per-place modules is a multidegree summand of the cohomology of the **same** power A'^N, so the
  power needed is the maximum over places, not the sum. The Kuenneth version in the task and in the 2012
  sketch is also correct; it gives the weaker bound N = 2jr.
- Consequence for `ghc_our_carriers.md`: the general Hodge conjecture for A'^j follows from Prop. 3.2 and
  the usual Hodge conjecture for A'^j x A'^{2j} = **A'^{3j}**.
- One premise of the task is wrong: with signature (d-1,1) the Hodge group is **not** SU (5.3). The
  negative control was run with the unitary group instead, and domination by powers fails there.

Scripts: `cd_check.py`; outputs `cd_check_output.txt` and `cd_check_big_output.txt` (the `--big` run adds
the brute-force (r,d) = (2,4) case). Both end with `ALL CHECKS PASSED`.

## 1. Setup and definitions

K is a CM field, [K:Q] = 2r, K^+ its real subfield, V = H^1(A',Q), dim_K V = d = 2m.
V_C = (+)_{sigma: K -> C} V_sigma, dim V_sigma = d. For each place alpha of K^+ fix one embedding sigma
above it. G = Hg(A') = Res_{K^+/Q} SU_K(V,h), so G_C = prod_alpha G_alpha with G_alpha = SL(V_sigma),
and h gives V_sigma-bar = V_sigma^* as G_alpha-modules. G_alpha acts trivially on V_tau for tau not above
alpha.

Hodge types. V_sigma = V_sigma^{1,0} (+) V_sigma^{0,1} with dimensions (m,m). Let mu: G_m -> GL(V_C) act
by z on V^{1,0} and 1/z on V^{0,1}; mu is the complexified restriction of the Hodge cocharacter to U(1)
and lies in G_C. Its component at alpha is chi = diag(z 1_m, z^{-1} 1_m) in SL(V_sigma), of determinant
z^{m-m} = 1, and it acts on V_sigma^* by the inverse transpose, so V_sigma-bar^{1,0} is the dual of
V_sigma^{0,1}, of dimension m. Choose a basis e_1..e_d of V_sigma with e_1..e_m of type (1,0), the
diagonal torus, and the upper triangular Borel subgroup. A vector of weight e in Z^d (taken in
V_sigma-tensors and their duals) lying in H^n has p - q = <e, chi>, chi = (1^m, (-1)^m), and p + q = n.

For A'^k: H^1(A'^k,Q) = V (x) Q^k, Hg(A'^k) = G acting diagonally, H^n(A'^k,C) = wedge^n(V_C (x) C^k).
Because mu lies in G_C, every G_C-submodule W of H^n is the sum of its W^{p,q}.

Definition used (Abdulali 2012, opened; text before his Lemma 2): A is k-dominated by a class if for every
irreducible G(A)_k-submodule V of H^*(A,k) there are B in the class and a G(B)_k-submodule V' of H^n(B,k)
with V, V' isomorphic as G(A x B)_k-modules and V'_C containing a non-zero (n,0)-form. Here A = A'^j,
B = A'^N, and all the groups are G.

**Level.** For a G_C-module W let l(W) be the largest eigenvalue exponent of mu on W. If W is irreducible
with highest weights lambda^alpha (each defined up to adding (c,...,c)), then

    l(W) = sum_alpha l(lambda^alpha),   l(lambda) = lambda_1 + ... + lambda_m - lambda_{m+1} - ... - lambda_d.

The largest value of <w.lambda, chi> over permutations w is at the dominant arrangement. l(lambda) is
unchanged by lambda -> lambda + (c^d) exactly because the signature is balanced. Since an isomorphic copy
W' of W in H^n has the same mu-eigenvalues,

> **(L)** W' in H^n(X,C) contains a non-zero (n,0)-form iff n = l(W).
> So C-domination of A'^j by A'^N says: every irreducible W in H^*(A'^j,C) also occurs in
> H^{l(W)}(A'^N,C).

## 2. Decomposition (task 1)

wedge^*(V_C (x) C^k) = (x)_sigma wedge^*(V_sigma (x) C^k) as graded G_C x GL_k-modules, so

    H^n(A'^k,C) = (+)_{(n_sigma), sum = n} (x)_sigma wedge^{n_sigma}(V_sigma (x) C^k),
    wedge^{a}(V_sigma (x) C^k) = (+)_{|mu| = a, mu in the d x k box} S_mu(V_sigma) (x) S_{mu'}(C^k).

So at place alpha, in bidegree (a,b) for (sigma, sigma-bar), the G_alpha-modules that occur are the
constituents of S_mu(V_sigma) (x) S_nu(V_sigma^*) with |mu| = a, |nu| = b, at most d rows, **at most k
columns**. A G_C-irreducible in H^n(A'^k) is an outer tensor product over alpha of such constituents, with
the degrees adding. Every tuple occurs (the summand is a tensor product over places).

- Every irreducible representation of prod_alpha SL_d occurs in H^*(A'^k) for k large.
- In H^*(A'^j): the highest weights, written as GL_d-weights lambda = mu + (a weight of S_nu(V^*)), have
  all entries in [-j, j] (weights of S_mu have entries in [0, mu_1]). Conversely every dominant lambda with
  entries in [-j, j] occurs: with lambda^+ and lambda^- its positive and negative parts, it is the Cartan
  component of S_{lambda^+}(V) (x) S_{(-lambda^-)^rev}(V^*).
- A module non-trivial only at alpha sits in the summand with n_tau = 0 for all tau not above alpha. That
  summand is wedge^*((V_sigma (+) V_sigma-bar) (x) C^k), inside the cohomology of A'^k itself. So "trivial
  at the other places" is achieved by degree 0 there, and no auxiliary variety appears.

Script check: section 2 of the output decomposes the full r-place character by brute force for
(r,d,k) = (2,2,1), (2,2,2), (3,2,1), (2,4,1), (2,4,2) and finds it equal, with multiplicities and degrees,
to the graded tensor product of the one-place decompositions.

## 3. Hodge types of the constituents (task 2)

The (1,0)-subspace is not G_C-stable, so the criterion is derived from the weights of mu.

**Proposition A.** Let W be an irreducible G_C-constituent of the multidegree summand
(x)_sigma S_{mu_sigma}(V_sigma) of H^n(A'^k,C), n = sum |mu_sigma|. Then W^{n,0} != 0 iff
(i) every mu_sigma has at most m = d/2 rows, and
(ii) at every place, W_alpha is the Cartan component of S_mu(V_sigma) (x) S_nu(V_sigma^*)
(mu = mu_sigma, nu = mu_sigma-bar), whose highest weight is (mu_1,...,mu_m, -nu_m,...,-nu_1).
Exactly one constituent of each such summand has this property, with multiplicity one.

Proof. The (n,0)-part of the summand is its mu-eigenspace of exponent n. On S_mu(V_sigma) the exponent of a
weight e (entries >= 0, sum |mu|) is <e,chi> <= |mu|, with equality iff e is supported on the first m
coordinates; such weights exist iff mu has at most m rows, and then they span S_mu(V_sigma^{1,0}). On
S_nu(V_sigma^*) the weights are -e and equality needs e supported on the last m coordinates, giving
S_nu((V_sigma^{0,1})^*). So the (n,0)-part is (x)_alpha S_mu(V^{1,0}) (x) S_nu((V^{0,1})^*), zero unless
(i), and under (i) an **irreducible** module for the Levi subgroup prod_alpha GL_m x GL_m (the centraliser
of mu). Each constituent W with W^{n,0} != 0 contributes a non-zero Levi-submodule, so there is exactly one
such W. The Cartan component has it: its highest weight vector v_mu (x) v_nu^* lies in
S_mu(V^{1,0}) (x) S_nu((V^{0,1})^*), equivalently l(mu_1..mu_m, -nu_m..-nu_1) = |mu| + |nu|. QED

Remaining Hodge numbers: W has h^{p,q} = dimension of the mu-eigenspace of exponent p - q, p + q = n,
readable from the character. All exponents have the parity of n and lie in [-l(W), l(W)].

Script check. For every case run, the script (a) computes h^{n,0} directly from the weights as
C(rdk, n); (b) checks, over all irreducible constituents with brute-force level equal to their degree n,
that the sum of mult x dim(Levi module of highest weight lambda) equals C(rdk, n); (c) checks that every
constituent sits in degree n >= l with n = l mod 2. (b) is a numerical test of Proposition A.

## 4. Domination (tasks 3, 4)

### 4.1 One place

**Proposition B.** Let lambda be a dominant weight of SL_d, d = 2m. For an integer c with
lambda_{m+1} <= c <= lambda_m put
mu = (lambda_1 - c, ..., lambda_m - c), nu = (c - lambda_d, ..., c - lambda_{m+1}). Then the Cartan component
of S_mu(V_sigma) (x) S_nu(V_sigma-bar) is isomorphic to the SL_d-module of highest weight lambda, lies in
H^{l(lambda)}(A'^N,C) for every N >= max(lambda_1 - c, c - lambda_d), in the multidegree concentrated above
alpha, and contains a non-zero (l(lambda),0)-form. Conversely, every fully twisted copy of this module in
the cohomology of a power arises so. Hence the least N is

    N_min(lambda) = min over c in [lambda_{m+1}, lambda_m] of max(lambda_1 - c, c - lambda_d).

Proof. mu and nu are partitions with at most m rows; (mu, -nu^rev) = lambda - (c^d);
|mu| + |nu| = l(lambda); S_mu(V) (x) S_{mu'}(C^N) != 0 iff N >= mu_1. Apply Proposition A; the converse is
A's "only if" together with (L). QED

The interval for c is never empty, so every irreducible representation of SL_d is dominated: the per-place
step holds without exception. Note that the fully twisted copy generally uses both V_sigma and
V_sigma-bar: S_lambda(V_sigma) alone is fully twisted only if lambda has at most m rows. Example: the
adjoint module is not fully twisted as S_{(2,1^{d-2})}(V_sigma) in H^d, but is as the trace-free part of
V_sigma (x) V_sigma-bar in H^2.

### 4.2 All places

Let W = (x)_alpha W_alpha be irreducible in H^*(A'^j,C). Take W'_alpha from Proposition B in
wedge^{a_alpha}(V_sigma (x) C^N) (x) wedge^{b_alpha}(V_sigma-bar (x) C^N), a_alpha + b_alpha =
l(W_alpha), with the same N >= max_alpha N_min(lambda^alpha) for all alpha. Then

    W' = (x)_alpha W'_alpha  inside  (x)_sigma wedge^{n_sigma}(V_sigma (x) C^N)  inside  H^n(A'^N,C),
    n = sum_alpha l(W_alpha) = l(W).

W' is a G_C-submodule isomorphic to W (G_C is the product and acts factorwise), and its (n,0)-part
contains the tensor product of the (l(W_alpha),0)-parts, so is non-zero; alternatively use (L). No
Kuenneth formula and no product of different powers is needed.

Checking the assertions sketched in the task:
- "a module non-trivial at alpha and trivial elsewhere exists in the multidegree over alpha": true (2).
- "by Kuenneth the exterior tensor product lives in the product of the powers, weight sum of w_alpha, top
  piece contains the product of top pieces": true, with G acting diagonally on
  H^*(A'^{N_1}) (x) H^*(A'^{N_2}) and W_1 (x) W_2 irreducible because the factors live at different places.
  It is unnecessary: the same module already lies in A'^{max N_alpha}.
- "is the resulting variety a power of A'": yes, both ways.

### 4.3 The bound

For W in H^*(A'^j) all lambda^alpha have entries in [-j,j] (section 2), and then every admissible c lies in
[-j,j], so N_min <= 2j. Hence:

> **Theorem.** For r >= 1, d = 2m >= 2 and j >= 1, A'^j is C-dominated by A'^N for every N >= 2j.
> For d >= 4 this fails for every N < 2j. For d = 2, N >= j suffices and is needed.

Sharpness (d >= 4): lambda = (j^{d-1}, -j) occurs in H^{dj}(A'^j,C), as the Cartan component of
S_{(j^{d-1})}(V_sigma) (x) Sym^j(V_sigma-bar). Here lambda_m = lambda_{m+1} = j forces c = j, mu = 0,
nu = (2j): the only fully twisted copy is Sym^{2j}(V_sigma-bar) in H^{2j}(A'^N), which is non-zero in
wedge^{2j}(V_sigma-bar (x) C^N) iff N >= 2j. For j = 1: Sym^2(V_sigma-bar) lies in
wedge^{d-1}V_sigma (x) V_sigma-bar in H^d(A') with level 2, and is not in H^2(A') because
wedge^2 V_sigma-bar has no Sym^2 part. The same holds over Q: a fully twisted rational copy V' of the
rational Hodge structure containing this module would have V'_C containing a copy of it in
H^{2j}(A'^N,C).

For the three cases: **(r,d) = (2,4), (4,4), (4,6): A'^2 dominates A'; A' alone does not; A'^{2j}
dominates A'^j.** The general Hodge conjecture for A'^j needs the usual Hodge conjecture for A'^{3j}.

### 4.4 From C to Q

Lemma 2 of the 2012 paper (C-dominated implies dominated) is short and I re-derived it: for an irreducible
rational Hodge structure U in H^n(A'^j,Q), take an irreducible W in U_C of level l = level of U and its
copy W' in H^l(A'^N,C); some Q-irreducible G-submodule U' of H^l(A'^N,Q) has U'_C containing a copy of W,
so Hom_G(U,U') (x) C = Hom_{G_C}(U_C,U'_C) != 0 and U = U' as G-modules. G-submodules are Hodge
substructures, U' has weight l and level l, n = l mod 2, and a G-isomorphism is an isomorphism of Hodge
structures U((n-l)/2) -> U'.

## 5. Numerical verification (task 5)

`cd_check.py` expands the torus character of wedge^*(V_C (x) C^k) as an integer array graded by degree,
extracts multiplicities of irreducibles of prod GL_d by Weyl alternation (no Cauchy or
Littlewood-Richardson rule is used), verifies the total dimension C(2rdk, n) in every degree, computes
levels by brute force over the Weyl orbit, and tests (L) directly.

### 5.1 Balanced signature, SU

| r | d | j | irreducibles in H^*(A'^j) | undominated by A'^N, N = 1, 2, ... | minimal N |
|---|---|---|---|---|---|
| 1 | 2 | 1, 2, 3 | 3, 5, 7 | 0 / 2,0 / 4,2,0 | 1, 2, 3 |
| 2 | 2 | 1, 2 | 9, 25 | 0 / 16,0 | 1, 2 |
| 3 | 2 | 1 | 27 | 0 | 1 |
| 1 | 4 | 1 | 10 | 2, 0, 0 | 2 |
| 1 | 4 | 2 | 35 | 27, 8, 2, 0, 0 | 4 |
| 1 | 4 | 3 | 84 | 76, 57, 20, 8, 2, 0, 0 | 6 |
| 1 | 6 | 1 | 21 | 6, 0, 0 | 2 |
| **2** | **4** | **1** | **100** | **36, 0** | **2** |

The last row is our case (r,d) = (2,4), by brute force on the full 32-dimensional H^1(A'^2,C) with no
factorisation over places. For d = 4, j = 1 the two modules undominated by A' are (2,0,0,0) and (2,2,2,0),
i.e. Sym^2 V and Sym^2 V^*, as predicted. In every case the set of undominated modules for each N equals
the prediction "max_alpha N_min(lambda^alpha) > N" of Proposition B (asserted in the script).

Not computed directly: (4,4) and (4,6) (the weight lattice is too large for brute force). They follow from
the one-place computations d = 4, 6 and the factorisation of section 2, which is an identity of graded
modules and was confirmed by brute force for r = 2, 3.

### 5.2 Negative control

Signature (3,1), d = 4, r = 1, group GL_4 (see 5.3), j = 1, N = 1, 2, 3: 7 of the 15 irreducibles of H^*(A)
have no fully twisted copy in any A^N. Three fail together with their complex conjugates, so they give
rational Hodge structures that powers of A do not dominate: (1,1,1,1) and (-1,-1,-1,-1) (the determinant
wedge^4 V_sigma, type (3,1), level 2), and (1,1,-1,-1) (in wedge^2 V_sigma (x) wedge^2 V_sigma-bar in H^4,
level 2). The rule here is: lambda has a fully twisted copy iff lambda_p >= 0 >= lambda_{p+1}, with no shift
available (asserted in the script). The other four fail only as C-modules: their conjugates pass, so they
are not obstructions over Q.

Second control: signature (2,2) but group GL_4 instead of SL_4: 6 of 15 fail, all together with their
conjugates, including the determinant. So the result uses both balance and Hg inside SU; the shift
lambda -> lambda + (c^d) in Proposition B is exactly what the determinant being trivial buys.

### 5.3 A wrong premise in the task

"A signature that is not balanced, say (d-1,1), where the Hodge group is still SU" cannot occur: the Hodge
cocharacter at the place has determinant z^{p-q}, so for p != q it is not in SL_d and the Hodge group
contains a central torus. This agrees with the quotation in `abdulali.md` ("our assumption that G is
semisimple implies that p = q"). The script prints: level of (1,0,0,0) is 1, level of (2,1,1,1) is 3, so
the level is not a function of the SL_4-class when p != q.

## 6. Comparison with Abdulali's texts (made after the derivation above)

- 2012, Theorem 5, sketch (opened, extracted text): W = (x) W_alpha; "W'_alpha in wedge^{n_alpha}
  V_{alpha,C}^{m_alpha} in H^{n_alpha}(A_0^{m_alpha},C) ... n = sum n_alpha, m = sum m_alpha,
  W' = (x) W'_alpha. Then W' in wedge^n V^m_C = H^n(A_0^m,C) is equivalent to W and contains a nonzero
  (n,0)-form." This is the Kuenneth form of 4.2 and it is correct. The step that looked thin is sound: the
  W'_alpha are built inside wedge^* of V_alpha (the part of V over the place alpha), so they are
  automatically trivial at the other places. My version differs only in using m = max m_alpha.
- The sketch leaves the per-place existence to 1997 Thm 5.1 Case 2 (G = SU(m,m), fundamental weights of
  sl_2m). The extracted text of that case is garbled in the formulas and I did not check it line by line.
  Proposition B replaces it, so nothing here depends on it.
- No explicit bound is printed in 1997/2012; the bound 2j and its sharpness are mine.
- The restriction of his listed type IV examples to imaginary quadratic K reflects no gap in the argument:
  r enters only through the factorisation of section 2.

## 7. What is proved, what is taken from a text, what is assumed

**Proved here (by me, with the numerical checks of section 5):**
- (L), Propositions A and B, the Theorem of 4.3 with sharpness, the tensor step 4.2, Lemma 2 (4.4).
- Numerically: the decomposition, the Hodge criterion, the per-module bound N_min, for the cases in 5.1,
  including (r,d) = (2,4) with j = 1 by brute force; the two negative controls.

**Taken from a text I opened (not re-proved):**
- The definition of k-domination and "fully twisted" (Abdulali 2012, section 3).
- Grothendieck's Proposition (2012 Prop. 1 = 2016 Prop. 3.2): dominated + usual Hodge conjecture for the
  products implies the general Hodge conjecture. I only read the statement; its proof is cited there to
  1997 Prop. 2.1, which I did not check.

**Assumed (from the task and `ghc_our_carriers.md`, not checked here):**
- A' simple, End^0 = K, signature (d/2,d/2) at every place, Hg(A') = Res_{K^+/Q} SU_K(V,h).
- G_C = prod SL(V_sigma) with V_sigma-bar dual to V_sigma, and Hg(A'^k) the diagonal copy.
- The usual Hodge conjecture for A'^{3j} (206 Thm C).

**Not done:** direct brute force for r = 4; a line-by-line check of 1997 Case 2; no Lean. Standard facts
used without proof: Cauchy's formula, weights of Schur functors, Weyl's character and dimension formulas,
irreducibility of outer tensor products.
