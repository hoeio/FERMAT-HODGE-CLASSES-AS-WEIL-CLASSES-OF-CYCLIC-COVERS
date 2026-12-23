# Step 4 referee report: Fermat eigenclass => Weil classes on J^new => W_K(A'), and the converse

Scope: P201 (`paper/rstation_note.md`) Corollary 4 and the equivalence used in P206
(`paper/rstation_note2.md`) Theorem C(iii). Cases: xi_55 (m=110, n=4, N=5) and xi_68 (m=204, n=6, N=8).

## Verdicts

| statement | verdict |
|---|---|
| Implication: V(ua) algebraic for all units u => wedge^n_F H^1(J^new) algebraic, for every configuration of distinct points | **proved with stated inputs** (self-contained proof in §2; inputs are textbook) |
| Folding: => W_K(A') algebraic at the symmetric configuration | **proved with stated inputs** (needs the order-N lift sigma; checked) |
| Converse (P206 C(iii)): W_K(A') algebraic => V(a) algebraic | **proved with stated inputs**; the one-line sketch in P206 is incomplete as worded but repairable in two lines (§3) |
| Citation "Schoen" for the transfer | **citation gap, not a mathematical gap**: Schoen 1988 does not contain it and its Theorem 2.0 does not cover either tuple (§4) |

No mathematical gap was found in the step. What is conditional stays conditional: [P201 ref 6, Thm B] for xi_55, and xi_68 open.

## 1. Setting and notation

m >= 3, n even, a = (a_0..a_{n+1}), 0 < a_j < m, sum a_j = 0 mod m, gcd(m, a_0, .., a_{n+1}) = 1 (single entries
need not be coprime to m). p_j in P^1 distinct. C = smooth projective model of y^m = prod (t-p_j)^{a_j}
(irreducible because of the gcd condition), g(t,y) = (t, zeta y). X = Fermat n-fold of degree m,
A = mu_m^{n+2}/diag acting on X, V(b) the b-eigenline in H^n_prim(X, C).
H_u := zeta^u-eigenspace of g^* on H^1(C, C); L_u := wedge^n H_u.

(F1) dim H_u = n for every unit u, also when some a_j is not coprime to m: H_u = H^1(P^1 - S, rank one local
system with monodromy zeta^{u a_j} at p_j); every monodromy is != 1 because u a_j != 0 mod m (for a_j = 55,
m = 110 it is -1), and the monodromy at infinity is trivial because sum a_j = 0; so dim = (n+2) - 2.
Hence dim_F H^1(J^new, Q) = n and (wedge^n_F H^1(J^new, Q)) (x) C = (+)_u L_u.

(F2) H^n(X, C) = (C h^{n/2}) (+) (+)_b V(b), each V(b) one-dimensional, h^{n/2} A-invariant (standard).

(F3) The Q-space Alg(X) of algebraic classes is A-stable, so Alg(X) (x) C is a sum of eigenlines and is stable
under Aut(C) acting on coefficients; hence V(a) in Alg (x) C <=> V(ua) in Alg (x) C for all units u <=> the
rational span B_a (B_a (x) C = (+)_u V(ua)) lies in Alg(X). So "one eigenline" and "the rational span" are the
same statement. The same remark applies on C^n, J, A'.

## 2. Self-contained proof of the implication

**Step A (common quotient; no genericity).** Sym^n P^1 = P^n = P(binary forms Phi of degree n). The n+2 linear
forms L_j(Phi) = Phi(p_j) are in general position: any n+1 are independent because a non-zero form of degree n
has at most n zeros. So there is exactly one relation sum c_j L_j = 0 and all c_j != 0
(explicitly c_j = 1/prod_{i != j}(p_j - p_i) for finite points). This uses only that the points are distinct,
so it holds at the symmetric configuration, with a point at 0, and with a point at infinity.
Let G = N x| S_n, N = ker(sum: mu_m^n -> mu_m), acting on C^n, and K_a = ker(chi_a: A -> mu_m) acting on
Z_c = {sum c_j x_j^m = 0} (isomorphic to X by rescaling coordinates, compatibly with A).
Function fields: C(C^n)^G = C(P^n)(w), w = prod_i y_i / L^s, w^m = prod_j (L_j/L)^{a_j} (the sign
(-1)^{n sum a_j} is 1; L any linear form, s = sum a_j / m), and C(Z_c)^{K_a} = C(P^n)(w') with the same equation,
w' = prod x_j^{a_j}/L^s. The equation is irreducible of degree m by the gcd condition; degrees:
[C(C^n):C(P^n)] = n! m^n = |G| m, [C(Z_c):C(P^n)] = m^{n+1} = |K_a| m. Hence C^n/G = Z_c/K_a =: Y (normalisation
of P^n in that field), with finite maps p: C^n -> Y, q: Z_c -> Y, and the residual mu_m-actions agree
(g on one factor multiplies w by zeta; xi in A multiplies w' by chi_a(xi)).

**Step B (split correspondence).** Gamma := sum of the n-dimensional components of C^n x_Y Z_c, in
CH^n(C^n x Z_c). Because p and q are finite, every fibre product below is finite over Y, so all intersections in
the definition of composition are proper on the smooth ambient varieties, components not dominating Y have
dimension < n, and over the etale locus the multiplicities are 1. Therefore
  tGamma o Gamma = |K_a| sum_{g in G} Gamma_g,   Gamma o tGamma = |G| sum_{k in K_a} Gamma_k.
With R = tGamma/(|G||K_a|): R_* Gamma_* = id on H^*(C^n)^G and Gamma_* R_* = id on H^*(Z_c)^{K_a}.
So Gamma_*: H^n(C^n, Q)^G -> H^n(X, Q)^{K_a} is an isomorphism with inverse R_*, both induced by algebraic
cycles, both mu_m-equivariant.

**Step C (identify the pieces; signs).** By Kuenneth, the part of H^n(C^n, C)^N on which the residual mu_m acts by
zeta^u (u a unit) is H_u^{(x) n}: a character of mu_m^n trivial on N is (c,..,c), and H^0, H^2 carry the trivial
character. S_n permutes the factors of H^1(C)^{(x) n} with the Koszul sign, so the S_n-invariants of H_u^{(x) n}
are the antisymmetric tensors, i.e. L_u = wedge^n H_u (dimension 1 by F1). No sign problem arises: the Koszul
sign is exactly what turns invariants into the determinant.
On X: the characters of A trivial on K_a are the multiples of a, so the zeta^{+-u}-part of H^n(X)^{K_a} is
V(+-u a) (F2; h^{n/2} has trivial character). Hence Gamma_* L_u = V(eps u a), R_* V(eps u a) = L_u, eps = +-1 a
fixed convention sign.

**Step D (from X to C^n).** If B_a lies in Alg(X) then (+)_u L_u = R_*(B_a (x) C), i.e. the rational subspace
U := (wedge^n_F H^1(J^new,Q) viewed in H^1(C,Q)^{(x) n}) = R_* B_a lies in Alg(C^n).

**Step E (from C^n to J and J^new).** s: C^n -> J the sum of Abel-Jacobi maps. On wedge^n H^1(J) = H^n(J),
s^*(x_1 ^ .. ^ x_n) is the antisymmetrisation, so s^* is injective there and s^*(wedge^n_F H^1(J^new)) = U.
s_* s^* x = x . s_*[C^n] = x . n! [W_n] = (n!/(g-n)!) theta^{g-n} x (Poincare's formula). The inverse of
theta^{g-n}: H^n -> H^{2g-n} is algebraic on an abelian variety (Lieberman; this is exactly Schoen 1988,
proof of Cor. 3.1). So x = const * Lambda^{g-n} s_* (s^* x) is algebraic when s^*x is. (Paper 38 section 5
avoids Lieberman: push H^1(C)^{(x) n} to H^1(B)^{(x) n} by the Poincare correspondence and pull back by the small
diagonal of B.) Restriction along J^new -> J gives the classes on J^new.

**Step F (folding).** sigma: lift of t -> zeta_N t with sigma g sigma^{-1} = g^u, sigma^N = 1 (P201 Thm 1;
133 Prop 2.1; exponent identities u e_k = e_{k+1} and (u-1) a_* = 0 mod m verified exactly). V := H^1(J^new, C)
= (+)_t V_t; sigma^* maps V_t to V_{u^{+-1} t}; eps = (1/N) sum sigma^i; A' = image of N eps, i: A' -> J^new.
i^* identifies with eps: V -> V^sigma. For v in V_t, eps(v) = (1/N) sum sigma^i v has components in the N
distinct spaces V_{t u^i}, so eps: V_t -> (V^sigma)_{[t]} is injective, hence bijective (both of dimension n).
So i^*: wedge^n V_t -> wedge^n (V^sigma)_{[t]} is an isomorphism of lines for every t ("restriction to one
factor is an isomorphism on the relevant lines"), i^*(wedge^n_F V) (x) C = (+)_{[t]} wedge^n (V^sigma)_{[t]}
= W_K(A') (x) C, and since i^* is defined over Q, i^*(wedge^n_F H^1(J^new,Q)) = W_K(A'). Pull-back of
algebraic classes is algebraic. QED.

Points the brief asked about:
* special vs general configuration: Steps A-E use only distinctness of the points. Nothing is "very general".
* entries not coprime to m (55 mod 110): only gcd(m, all a_j) = 1 and u a_j != 0 mod m are used (F1, Step A).
  The fibre of C over t=0 has 55 points; this affects the genus (191) but not H_u for units u.
* irreducibility/normalisation: C irreducible by the gcd condition; C, Y are normalisations; Z_c is smooth.
* t = infinity: unramified since sum a_j = 0 mod m; in Step A the hyperplane "deg Phi < n" is not a branch
  hyperplane, and w is defined with a homogeneous denominator L^s.
* signs under S_n: Step C.
* rational span vs one eigenline: F3.
* restriction to one factor: Step F.

## 3. Converse (P206 C(iii))

Claim: W_K(A') in Alg(A') => V(a) in Alg(X) (x) C.
Proof. q := N eps: J^new -> A', and pi: J -> J^new. For w = v'_1 ^ .. ^ v'_n with v'_k = sum_i sigma^i v_k a basis
of (V^sigma)_{[t]} (v_k in V_t): q^* w = sum over (i_1..i_n) of sigma^{i_1}v_1 ^ .. ^ sigma^{i_n}v_n, whose
component in wedge^n V_{t u^i} is wedge^n sigma^i (v_1 ^ .. ^ v_n) != 0. So the algebraic classes
s^* pi^* q^* W_K(A') in H^n(C^n, Q) have non-zero (N-invariant, zeta^t) x S_n-invariant components L_t.
Apply the algebraic operator Gamma_* o (1/|G|) sum_g g_*: the result lies in Alg(X) and its complexification
has a non-zero component in V(eps t a) (Step B, C: Gamma_* is injective on G-invariants and equivariant).
Alg(X) (x) C is a sum of A-eigenlines (F3), so it contains V(eps t a), hence V(a). QED.

Remarks on the wording in P206 C(iii):
1. "apply the algebraic projector onto the F-determinant line": the projector onto (+)_t wedge^n V_t in
   wedge^n_Q V is a Q-combination of the operators [f]^*, f in F (the characters f -> prod tau_{t_i}(f) of F^x
   attached to distinct multisets {t_i} are distinct), so it is algebraic. But applied to q^* W_K(A') it gives only
   the sigma-invariant K-line (wedge^n_F V)^sigma, not all of wedge^n_F V. One must add "and take F-translates"
   (the characters f -> tau_t(f)^n are distinct) or, as above, project on the Fermat side. Harmless, but the
   sentence as written is one step short.
2. The Lefschetz standard conjecture is not needed in this direction (J -> C^n is a pull-back). It is needed
   (or the small-diagonal trick) in the forward direction, Step E.
So both directions hold and "W_K(A') algebraic <=> V(a_68) algebraic" is correct.

## 4. The cited sources

Opened and read:
* **rStation 38 (v7, markdown download)**: Theorem 1.1, section 3 (Thm 3.1) and section 5 (Lemma 5.0, Thm 5.1, Lemmas 5.2,
  5.3). Hypotheses: n = 2q >= 4, m >= 3, 0 < a_i < m, sum = sm, (E) gcd(m, a_0..a_{n+1}) = 1, (B) balance,
  (S) V(ta) algebraic for all units t; conclusion (1.5) for *every* b in M_{0,n+2} ("no genericity hypothesis").
  Both our tuples satisfy (E), (B) (script) and the shape conditions; single entries not coprime to m are allowed.
  I checked the proof of Thm 3.1 (properness of the intersections follows from finiteness of p, q, which the
  paper states only briefly) and of Thm 5.1; I found no error. Steps A-D above are that argument.
  Part 2 of Thm 1.1 (very general fibre) is not used and was not checked.
* **rStation 133 (v1, markdown download)**: Prop 2.1 and Lemma 2.2. Hypotheses: m >= 3, u of order d >= 2,
  -1 not in <u>, fixed weights with (u-1)a_0 = (u-1)a_inf = 0 mod m, gcd(S_u, m) | a_inf, exponents <u^j s> at
  zeta_d^j z. Ours: (m,u,d) = (110,31,5), seed 1, a_0 = 55, a_inf = 0; (204,53,8), seed 1, a_0 = a_inf = 0;
  -1 not in <u> in both (script). Lemma 2.2 is Step F; proof correct (kappa fixes B° pointwise).
  The introduction of 133 says m >= 12; section 2 says m >= 3; irrelevant here.
* **Schoen, Compositio 65 (1988) 3-32 (numdam PDF, text extracted)**: Thm 2.0 proves U in H^h(C^h) algebraic
  only when the branch tuple is *simple* (alpha_{2i} = -alpha_{2i-1}); Cor 3.1 moves this to B with Lieberman.
  Remark 1.10 only notes that balanced tuples are the Hodge characters of the Fermat variety. The paper does
  **not** state or prove "Fermat class algebraic => U algebraic", and neither a_55 nor a_68 is simple (script).
  So P201's "It is known ... (Schoen; ...)" and "the transfer of algebraicity are Schoen's" are not supported
  by this reference; the correct support is 38 Thm 3.1/5.1 (or the proof above). P206's use of
  "[9, Cor. 3.1]" for the Lieberman step is accurate, but that step belongs to the forward direction.

Not opened: Schoen's Addendum (Compositio 114, 1998; a search summary suggests it concerns Q(zeta_3) fourfolds,
not the Fermat transfer - unverified); aiXiv:2610.01020 Lemma 3.4; rStation 180 (xi_55), 187, 20; Lieberman /
Kleiman for the Lefschetz standard conjecture on abelian varieties (quoted via Schoen's proof of Cor. 3.1);
Fulton for composition of correspondences. P201's own sigma-lift script was not re-run.

Suggested rewording for P201 section 1/2: attribute the common-quotient transfer to [1, Thm 3.1, Thm 5.1], and cite
Schoen for the idea (C^h/G, Hodge structure U, the simple case, the Lieberman step), not for the general transfer.

## 5. External inputs of the proof and how each was checked

| input | status |
|---|---|
| dim H^1 of a rank-one local system on P^1 minus r points = r-2 | standard; cross-checked: sum over all characters gives 2g = 382, 1218 and matches Riemann-Hurwitz (script) |
| Fermat eigen-decomposition (F2) | standard (Katz, Shioda); not re-derived |
| composition of correspondences with proper intersections (Step B) | standard intersection theory; argument written out |
| Poincare's formula and Lieberman's theorem (Step E) | standard; quoted as in Schoen 1988 p. 25; avoidable by 38 section 5 |
| sigma of order N with sigma g sigma^{-1} = g^u (Step F) | 133 Prop 2.1 read; exponent identities checked exactly; Frobenius shadow checked (fold-invariance, below) |
| V(a_55) algebraic | external, unrefereed (P201 ref 6); not examined here |

## 6. Scripts (Python 3.8; both exit 0)

`check_combinatorics.py` (exact; output in `combinatorics_output.txt`)

| | xi_55 | xi_68 |
|---|---|---|
| m, n, u, ord u | 110, 4, 31, 5 | 204, 6, 53, 8 |
| sum a_j mod m; gcd(m, all a_j) | 0; 1 | 0; 1 |
| entries not coprime to m | 55 | none |
| genus (Riemann-Hurwitz = Chevalley-Weil sum) | 191 | 609 |
| dim H_u for all units u | 4 | 6 |
| signature for all units u | (2,2) | (3,3) |
| Hodge type of V(ua) for all u; matches (h^{0,1}_u) | 2; yes | 3; yes |
| dim J^new; [K:Q]; dim A'; dim_K H^1(A') | 80; 8; 16; 4 | 192; 8; 24; 6 |
| u permutes a; a = <u>-orbit of 1 (+ fixed 55); -1 not in <u> | yes | yes |
| Schoen-simple | no | no |

K: <31> is trivial mod 5 and equals the squares mod 11 (so K = Q(zeta_5, sqrt(-11))); <53> is trivial mod 4 and
consists of squares mod 17 (x^8 = 1), so K contains i and sqrt(17).
Negative controls (must fail, do fail): (1,31,81,91,72,54) mod 110: signatures (1,3),(2,2),(3,1), u does not
permute; xi_55 with u = 21: not a permutation; xi_68 with two entries changed: signatures (2,4),(3,3),(4,2).

`check_frobenius.py` (numerical, double precision; output in `frobenius_output.txt`; 6 s)
Tests the Frobenius form of the transfer, for all units u at once:
  det(Frob | H^1(C)_{chi^u}) = (-1)^n chi^u(prod_j prod_{i != j}(p_j-p_i)^{a_j}) (1/p) prod_j g(chi^{u a_j}),
left side from point counts over F_p, F_{p^2} (and F_{p^3} for n = 6) plus the functional equation, right side
= twist x Frobenius eigenvalue of V(ua). The formula was derived before running and matched with no convention
adjusted.

| run | max rel. error | without twist | fold defect |
|---|---|---|---|
| xi_55 symmetric, p=331 | 7e-12 | 2.0 | 6e-11 |
| xi_55 random 6 points, p=331 | 1e-11 | 2.0 | 46 |
| xi_55 symmetric, p=661 | 2e-12 | (twist trivial) | 2e-10 |
| xi_68 symmetric, p=409 | 5e-11 | (twist trivial) | 1e-8 |
| xi_68 random 8 points, p=409 | 3e-10 | 2.0 | 1.4e3 |
| xi_68 symmetric points, two exponents swapped | 3e-10 | (trivial) | 1.3e3 |

"fold defect" = max |e_i(chi^{u0 u}) - e_i(chi^u)|/sqrt(p): zero exactly at the symmetric configuration with
exponents in orbit order (the K-structure of Step F), large otherwise. Negative controls that must fail and do:
no twist at a random configuration (error 2.0), wrong tuple (1,31,81,91,72,54) on the Fermat side (error 1.9),
fold-invariance at random points / swapped exponents. In every positive run RHS/p^{n/2} is a root of unity to
1e-12 (Hodge character).
What this does and does not show: it confirms the bookkeeping of the isomorphism (+)_u V(ua) = wedge^n_F H^1
(characters, twist, the point at infinity, the non-coprime entry 55, every configuration) on Frobenius traces.
It is not evidence for algebraicity of anything; that is the proof in section 2.

## 7. Limits of this report

* The proof was written and checked by one model instance; not machine-checked, no Lean.
* Standard theorems are quoted from memory (F2, Lieberman, Poincare's formula), not from opened sources, except
  where Schoen's text quotes them.
* 38 and 133 are unrefereed; I rely on them only where I re-proved the statement (sections 2, 3).
