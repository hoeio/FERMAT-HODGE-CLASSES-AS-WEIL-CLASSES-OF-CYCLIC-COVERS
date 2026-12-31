# Referee report 3: Section "The weak condition" (sec:weak) of p51_comparison_note.tex

Scope: Section `sec:weak` (lines 804–1006), plus the status box (lines 35–46), the abstract (48–62) and item 5 of the last section,
as far as they concern it. I did not edit the .tex. I acted as a hostile referee. The sources read: Markman arXiv:2509.23403v2, Perry arXiv:2604.00511v2 (the version paper 51 cites) and Huang
arXiv:2011.10207v3. I read the relevant sections in full. Small checks: `o_scripts/q_p51_gaps.py` was re-run and all
assertions pass. A new check, `o_scripts/q_p51_s1_from_s2.py` (adopted), also passes (see item 5a).

**Overall verdict.** I found no mathematical step that is wrong. Proposition W1 is correct as written. The lemmas and
Theorem `thm:weak` are correct given their inputs. The problems are about how the inputs are cited and stated:
- (S1) can be proved in a few lines from (S2) on abelian varieties, so it need not be cited.
- (T2) rests on a remark that Perry states without proof.
- (T2) on $P_0$ and (T1) for part (c) can be removed altogether.
- The status box and abstract leave out the input (V) and the construction inputs, and they call a 2026 arXiv preprint
  "published".

All of these are fixable. Confidence, given the inputs as they would stand after the fixes below:
- Prop. W1: ≈95%.
- Thm. `thm:weak`(a): ≈92%.
- Thm. `thm:weak`(b): ≈88%. The remaining risk is (T1)/(T2) for Orlov's equivalence.
- Thm. `thm:weak`(c): ≈92% if the classical argument of item 4(g) is adopted, ≈88% as written.

---

## 1. Definition of (W) against Markman — **correct paraphrase; fixable imprecision**

Verified against arXiv:2509.23403v2 (11 Feb 2026). Exact text, with spacing restored after PDF extraction:

- §2, p. 6: "Let $Y$ be an $N$-dimensional compact Kähler manifold and let $E$ be a coherent sheaf over $Y$. Denote by
  $at_E\in \mathrm{Ext}^1(E,E\otimes\Omega^1_Y)$ the Atiyah class of $E$. Let $\sigma_q$, $0\le q\le N-2$, be the composition
  $\mathrm{Ext}^2(E,E)\xrightarrow{at_E^q/q!}\mathrm{Ext}^{2+q}(E,E\otimes\Omega^q_Y)\xrightarrow{tr}H^{q,q+2}(Y)$. The semi-regularity
  map is $\sigma_E:=(\sigma_0,\dots,\sigma_{N-2}):\mathrm{Ext}^2(E,E)\to\oplus_{q=0}^{N-2}H^{q,q+2}(Y)$."
  The same section says that the Atiyah class and $\sigma$ extend to $\mu_r$-twisted sheaves ([Li], [M2, Def. 7.3.5, 7.3.6]).
- §11.4, p. 19: "The second Hochschild cohomology $HH^2(Y)$ of a smooth projective variety $Y$ consists of natural
  transformations from the identity endo-functor $id$ of $D^b(Y)$ to $id[2]$. Given a coherent sheaf $E$ over $Y$, let
  $ev_E: HH^2(Y)\to \mathrm{Hom}(E,E[2])$ be the evaluation of a natural transformation on the object $E$."
- Question 11.4, p. 20: "Is the surjectivity of $ev_E$ needed in Lemma 11.3? Does the Semi-regularity Theorem 2.1 hold
  under the weaker assumption that $\sigma_E$ restricts to the image of $ev_E$ as an injective map (considering also twisted
  sheaves as we did in Section 2)?"
- Lemma 11.3 proof, p. 20, which is the source of (S1): "[BF2, Prop. 6.2.1 and Cor. 6.3.2] … when $Y$ is an abelian
  variety the left arrow is the composition of $HKR$ … with contraction with $ch(E)$ … the equality
  $\sigma_E\circ ev_E=\lrcorner ch(E)\circ HKR$ implies that $\sigma_E$ is injective."

So the definition of (W) (line 819) is exactly the hypothesis of Q 11.4, and the section numbers are right. There are two
imprecisions:
- (a) Markman's objects are **coherent (possibly twisted) sheaves**. The note says "perfect complex … or a twisted one". The
  extension to perfect complexes is the note's own. It does no harm here, because every object to which (W) is applied is a
  (twisted) vector bundle: $F_g$, $V^\vee$, $Q'$, $Q$, $G$ (since $\mathcal B$ is a twisted vector bundle by Theorem A of
  paper 51), $\mathcal B$ and $E$. But this should be said.
- (b) Markman's $Y$ is compact Kähler in §2 and smooth projective in §11.4. The note's "smooth and projective" is fine.

**Fix (lines 810–812).** Replace "as recorded in our notes (an AI extraction …)" with the verified quotations above, or with a
precise paraphrase plus page numbers. Add: "Markman states (W) for coherent, possibly twisted, sheaves; all objects below are
(twisted) vector bundles, and the extension to perfect complexes is used only as a convenience."

## 2. Lemma W0 — **correct**

Given (S1), $\ker ev\subset\ker\Xi$, and (W) $\iff \ker(\sigma\circ ev)\subset\ker ev \iff \ker\Xi\subset\ker ev$. The
proof is complete.

There is one small gap in the clause "the last form is condition (1) of paper 51". Paper 51's (1) reads
$\ker ev_F=\mathrm{Ann}_{HH^2}\mathrm{ch}(F)$, for the module action of $HH^*$ on $HH_*$. Identifying that annihilator with
$\ker\Xi$, where $\Xi$ is contraction after HKR, uses the fact that the Kontsevich-twisted HKR maps respect the module
structures (Calaque–Rossi–Van den Bergh, Ann. Math. 176 (2012); this is the input Huang uses in §3.2). On abelian
varieties $\mathrm{td}=1$, so twisted and untwisted HKR agree. **Fix:** add one sentence with this citation.

## 3. Proposition W1, line by line — **correct**

- **(K$_0$), (K$_1$).** The $H^{0,1}$-component of $\Xi^1(\beta,D)$ is $2\beta$, since $\mathrm{ch}_1=0$. The $H^{1,2}$-component is
  $D\lrcorner\mathrm{ch}_2=-30\,\theta\wedge(D\lrcorner\theta)$, since $\theta^2$ is even, so contraction by $D$ acts as a derivation
  and gives $2\theta\wedge(D\lrcorner\theta)$. $D\lrcorner\theta\neq0$ because $\theta$ is ample. $L:H^1\to H^3$ is injective on a
  fourfold. The script confirms rank $\Xi^1=8$ (Part 4). One wording point: the $H^{1,2}$-component equals
  $D\lrcorner\mathrm{ch}_2$ for every $\beta$, not only for $\beta=0$.
- **The $H^{1,3}$-component.** The $H^{1,3}$-component of $\Xi(B,\kappa,\pi)$ is
  $B\wedge\mathrm{ch}_1+\kappa\lrcorner\mathrm{ch}_2+\pi\lrcorner\mathrm{ch}_3$, which is $\kappa\lrcorner\mathrm{ch}_2$ here. Hard
  Lefschetz $L:H^2\hookrightarrow H^4$ on a fourfold gives $\kappa\lrcorner\theta=0$ in $H^2(\mathcal O)$. This is checked in the
  script (rank 6, and the $(1,3)$-part sees only $\kappa$).
- **Extending $L$.** The obstruction to extending $L$ along $\kappa$ is $\pm\kappa\lrcorner c_1(L)$, and $c_1(L)=\theta$. I
  checked $\mathrm{ch}(F_g)$ by hand: $c_1(f^*H)=10\theta$, $c_2(f^*H)=40\theta^2$, and twisting by $L^{-5}$ gives $c_1=0$,
  $c_2=15\theta^2$, $\mathrm{ch}_2=-15\theta^2$, $\mathrm{ch}_3=0$, $\mathrm{ch}_4=225\theta^4/12$. This matches `chF` in the script.
- **Extending the sections and the map.** $H^1(L^2)=0$ by Kodaira/Mumford vanishing, so the five sections lift. They
  generate $L_\kappa^2$ by Nakayama on the square-zero thickening, so $f_\kappa$ exists and $f_\kappa^*H\otimes L_\kappa^{-5}$ lifts
  $F_g$. Note that $(g\circ f)^*\mathcal O(1)\cong L^2$ holds as an isomorphism, not only numerically, by the description of $f$ in
  the last section.
- **The obstruction.** The obstruction is $\kappa\lrcorner at$: Biswas, and Toda, as cited by Huang §1.1. With (S2) this gives
  $ev(0,\kappa,0)=0$. The argument does not depend on matching HKR with the commutative deformation, because (S2) and the
  obstruction are both expressed as $\kappa\lrcorner at$.
- **The determinant metric.** The determinant metric can be made flat: $\det F_g\cong\mathcal O$, so one rescales $h$ by a
  positive function. The Chern curvature is of type $(1,1)$ and represents $at$ (up to a universal factor). It is traceless.
  Its entries are even forms, hence commute.
- **Cayley–Hamilton.** For a traceless $2\times2$ matrix $M$ over a commutative ring, $M^2=\tfrac12\mathrm{tr}(M^2)\,I$ (checked
  in Part 4). Contraction by a constant $\pi$ commutes with multiplication by $\mathrm{id}$ and preserves $\bar\partial$-closedness.
  So $\pi\lrcorner at^2=\mu\,\mathrm{id}$.
- **The trace step.** $ev(z)=\lambda\,\mathrm{id}$. The $q=0$ component of $\sigma(ev\,z)=\Xi(z)=0$ gives
  $\mathrm{tr}(\lambda\,\mathrm{id})=2\lambda=0$. Only the $q=0$ component of (S1) is used here, and that component is elementary.
  This step is also insensitive to the normalisation of ch and to the constants $a,b,c$.

The verification claims at lines 875–877 hold: `q_p51_gaps.py` Part 4 was re-run, and the kernel has dimension 16, its
$\kappa$-part has rank 10 and is symmetric. I did not re-run `q_p51_sec66.py`.

## 4. Lemmas W2, W3, Wtwist, Wtransport, W6 and Theorem `thm:weak`

- **(a) Lemma W2 — correct.** Künneth for $HT$ and for $H^{*,*}$ holds, and contraction factorises. The summands with
  different $(a,b)$ land in independent Künneth pieces (bidegree with $q-p=a$). The identity
  $\ker(f\otimes g)=\ker f\otimes W+V\otimes\ker g$ is correct. For $ev$, use Huang's formula with
  $\exp(at_{E\boxtimes E'})=\exp(at_E)\boxtimes\exp(at_{E'})$, so that both sides are written in the same HT coordinates.
  **Minor fix:** cite this instead of "proof of Theorem product", so that the Künneth decomposition is visibly the same on both
  sides.
- **(b) Lemma W3 — correct.**
  - (i) $at_{\mathcal O}=0$, so $ev^j$ and $\Xi^j$ are both the projection to $H^j(\mathcal O)$.
  - (ii) Contraction with the top class is injective on $H^0(T)$. $\mathrm{Ext}^2(V',V')\cong\mathbf C$ by Serre duality, and the
    trace is an isomorphism because $\mathrm{tr}(\omega\,\mathrm{id})=2\omega$. On a surface $\sigma=\sigma_0$, so only the
    elementary $q=0$ case of (S1) is needed.
- **(c) Lemma Wtwist — correct.** $\exp(at_E+n)=\exp(at_E)e^n$ because $n\cdot\mathrm{id}$ is graded-central. Multiplication by
  $e^n$ is unipotent on $\oplus_q H^{q,q+2}$, and components above $N-2$ vanish. The image statement needs only that $-\otimes N$
  induces *some* isomorphism of $HH^2$; it does not need that isomorphism to be the identity, and the lemma correctly avoids
  claiming it is. For twisted $N$, the cocycle is a $\mu_r$ Kummer cocycle, hence locally constant, as Markman §2 says.
  **Minor fix:** "componentwise" should read "as elements of $\oplus_q H^{q,q+2}$". The identity mixes components, which is why
  unipotence is needed.
- **(d) Lemma Wtransport — correct** given (T1), Remark `rem:ident` and Prop. `prop:inv`(a). It also uses that the trace is
  invariant under conjugation by an isomorphism ($\tau_{M'}(exe^{-1})=\tau_{\Psi M}(x)$). That is part of (T1) (isomorphic
  objects in the same category) and should be stated there.
- **(e) Lemma W6 — correct.** It is more careful than paper 51: it uses naturality of the *unit*, while paper 51 says
  "counit". The derivation of (36) is complete. Injectivity of $\mathsf F_*$ comes from
  $(\mathsf R\mathsf F)_*=\mathrm{id}$ via $\eta$ and (T1).
- **(f) Theorem `thm:weak`(a), (b) — correct.**
  - (a): Lemma W2 is applied for $j=0,1,2$ to $V^\vee\boxtimes\mathcal O_S$, then for $j=2$ to $Q'$. Then Lemma W0 applies on
    $X\times X$, and Lemma Wtwist for $\mathrm{pr}^*M$. (V) gives the hypotheses for $V^\vee$, since $\mathrm{ch}_2(V^\vee)=\mathrm{ch}_2(V)$.
  - (b): (T2) on $X\times X$, then Lemma Wtransport for $[k]\circ\Phi_0$ (the shift acts by $\pm1$ on $HH_*$), then (T2) on $Y$,
    then Lemma Wtwist, then Lemma Wtransport for $\otimes\mathcal L^{-1}$. This matches Theorem A(1) of paper 51, whose clause
    is stated for $ev_{\mathcal B}:HH^2(Y)\to\mathrm{Ext}^2(\mathcal B,\mathcal B)$. The image is independent of the
    identification, as the note says.
- **(g) Theorem `thm:weak`(c) — correct as written; recommended simplification.** As written, part (c) needs (T1) for twisted
  kernels and (T2) on $P_0$. $P_0$ is not abelian, and there Perry's Remark 2.5 is the only support. Both can be avoided:
  1. Eq. (36) is purely categorical, so $\mathrm{im}\,ev_E\subset\mathsf F(\mathrm{im}\,ev_{\mathcal B})$ with no input at all.
  2. For $y\in\mathrm{Ext}^2(\mathcal B,\mathcal B)$ we have $\mathsf F(y)=\pi_0^*y\otimes\mathrm{id}$. The Atiyah class is
     functorial: $at_E=\pi_0^*at_{\mathcal B}+h\cdot\mathrm{id}$ with $h=at_{\mathcal O(1)}$, and $\pi_0^*at_{\mathcal B}$ is pushed
     along $\pi_0^*\Omega_Y\to\Omega_{P_0}$. So $\sigma_E(\mathsf F y)=e^{h}\cdot\pi_0^*\sigma_{\mathcal B}(y)$.
  3. $\pi_0^*$ is injective on $H^{q+2}(\Omega^q)$ (Leray–Hirsch, compatible with Hodge types), and $e^h$ is invertible.
  4. Hence (W) for $\mathcal B$ (Markman's twisted $\sigma$) implies (W) for $E$. This needs neither (T1) nor (T2), nor
     (W$^{\rm cat}$) for $\mathcal B$.

  The kernel argument for the unit is fine. It is simpler to note that $K_{\mathsf R}\circ K_{\mathsf F}=\Delta_*R\pi_{0*}\mathcal O_{P_0}=\Delta_*\mathcal O_Y$
  directly.

## 5. The cited inputs

- **(a) (S1) — cited correctly; it can be proved instead.** Markman cites [BF2, Prop. 6.2.1 and Cor. 6.3.2] for coherent
  sheaves. I could not check BF2 itself, which is not on arXiv in a form I fetched. The note writes "Buchweitz–Flenner" without
  saying which paper; it should say BF2 = Adv. Math. 217 (2008) 243–281.

  **Better:** on an abelian variety, (S1) follows from (S2) in five lines, for any perfect complex. Write
  $at=\sum_iA_i\,dz_i$ with $A_i=ev(D_i)\in\mathrm{Ext}^1(E,E)$. The $A_i$ lie in the image of $HH^1$, which is in the graded
  centre, so they graded-commute with each other. Contraction by a vector field is an odd derivation, so
  $\iota_i(at^{q+1}/(q+1)!)=\iota_i(at)\,at^q/q!$ and
  $\iota_j\iota_i(at^{q+2}/(q+2)!)=\iota_j\iota_i(at^2/2)\,at^q/q!$. Apply the trace (with $\mathrm{ch}_k:=\mathrm{tr}(at^k)/k!$) and
  Huang's Theorem A. The result is $\sigma_q(ev\,z)=\Xi(z)_q$ exactly.

  `o_scripts/q_p51_s1_from_s2.py` (adopted) checks the two contraction identities in the free supercommutative algebra ($n=4$,
  $q=0..2$): PASS. It models only the algebra, not the trace, which is linear and commutes with $\iota$. The step uses
  graded-centrality, and so would fail for non-central $at$ components; this is why the abelian hypothesis matters.

  The proof needs $\mathrm{ch}_k=\mathrm{tr}(at^k/k!)$ for perfect complexes (Illusie; Huybrechts–Lehn §10.1 for locally free
  resolutions). **Fix:** replace the citation in (S1) by this lemma. That removes one external input and the "perfect complex"
  worry.

  **Normalisation, a required remark.** If ch carries $(\pm2\pi i)^{-k}$ factors, then $\Xi$ changes by the automorphism
  $s:(B,\kappa,\pi)\mapsto(B,c\kappa,c^2\pi)$ of $HT^2$. Then (K$_j$) as literally defined changes. Define $\Xi$ with the Atiyah
  normalisation, so that (S1) is exact. Note also that the proofs of W1–W3 and the conclusion (W) are invariant under $s$.
- **(b) (S2) — exists, in a stronger form.** Huang, arXiv:2011.10207v3, **Theorem A**: $ev\circ I_{HKR}=(-)\lrcorner\exp(at_F)$
  with the untwisted $I_{HKR}$. The constants are therefore exact: $a=b=a'=b'=1$ and $c=1/2$, in Huang's contraction
  convention. Huang states it for a vector bundle $F$ (§1.1). His proof (§2, via Arinkin–Căldăraru's $T(T_X[-1])$ and
  $RHom(F,F)$) is formal in $D^b(X)$, so it applies to any object. That is a mild extrapolation. Every object to which (S2) is
  applied here ($F_g$, $V^\vee$, $\mathcal O_S$) is a vector bundle, so the extrapolation is never needed. (S2) is not used
  for twisted objects, which is correct. **Fix:** cite "Theorem A" and record the constants. Also note that Huang Thm B
  gives $\ker ev\subset\ker\Xi$, which is consistent with Lemma W0.
- **(c) (T1) — exists.** Perry v2, Remark 2.3 gives the commutative square $\sigma_{\Psi(E)}\circ\Psi=\Psi_*\circ\sigma_E$ for any
  functor $\Psi$ between $S$-linear categories, a setting that includes twisted categories and kernel functors. Functoriality
  of $HH_*$ is referred to [Per22, §3.1]. Perry's $\sigma^2_E:\mathrm{Ext}^2(E,E)\to HH_{-2}(\mathcal C)$ is the note's $\tau_E$;
  Perry's Remark 2.1 says $\sigma^0(\mathrm{id})=\mathrm{ch}$. **Fix:** remove "We have not read Perry's paper". The remark numbers
  and content are confirmed for v2 (24 Jun 2026).
- **(d) (T2) — weakly supported.** Perry v2, Remark 2.5, verbatim: "When $\mathcal C=D_{perf}(X)$ for a smooth proper complex variety
  $X$, then $\sigma^2_E$ can be identified (after applying an HKR isomorphism) with the semiregularity map of Buchweitz and
  Flenner [BF03]." This is a remark **with no proof**. It does not say which HKR, and its [BF03] is BF1 (Compositio 137), which
  is about modules. The weaker statement that is actually needed — $\sigma_E=I_E\circ\tau_E$ with $I_E$ injective — is
  standard folklore (Markarian; BF2; Ramadoss), but the note should either cite a theorem or say plainly that (T2) rests on an
  unproved remark.

  After the change in 4(g), (T2) is needed only on the abelian varieties $X\times X$ and $Y$, where $\mathrm{td}=1$. There one
  can prove it from Căldăraru's/Markarian's $I_{HKR}(\mathrm{ch}^{cat})=\mathrm{ch}$ together with the module compatibility
  of HKR (CRVdB) and (S1). This is a suggestion, not something I checked.
- **(e) "Published results" (line 807) — overclaim.** Perry 2604.00511 is a 2026 arXiv preprint, and Remark 2.5 is not a proved
  result. Huang (JPAA 2021) and BF2 (Adv. Math. 2008) are published.

## 6. Claims that exceed what is proved

1. **Status box (lines 43–45) and abstract (60–61).** They say "given four cited results (S1), (S2), (T1), (T2)". Theorem
   `thm:weak` also assumes **(V)**. It also uses the construction inputs of "What this rests on", item 3 (those of $V$, $F_2$,
   $\Phi_0$, $\mathcal L$, $\mathcal H$, $P_0$), and item 4 (standard deformation theory). **Fix:** "given (S1), (S2), (T1), (T2),
   the property (V) of the companion bundle, and the constructions of paper 51, §§6.4–7.5".
2. **Line 807, "These are published results".** See 5(e).
3. **Line 1001.** "neither the HKR signs nor the Todd normalisation in (T2) matter" is true for (W). It is false for the literal
   (K$_j$) if ch is mis-normalised (see 5(a)). Add the normalisation remark.
4. **Lines 873–874.** The guess about reference [2] is flagged as a guess, which is acceptable.
5. **Theorem `thm:weak`(b), "this is clause (1) of Theorem A".** This is correct for the twisted (Markman) form of clause (1).
   The categorical form (W$^{\rm cat}$) is extra.

No claim of a proved result goes beyond what is proved, apart from items 1–3.

## 7. Required changes, by priority

1. **Status box, abstract and line 1058:** list (V) and the construction inputs along with (S1)–(T2). Drop "published" for
   (T1)/(T2). State that (T2) rests on Perry's Remark 2.5, which has no proof.
2. **(S1):** replace the citation by the short proof from (S2) (item 5a). Fix the normalisation $\mathrm{ch}_k=\mathrm{tr}(at^k)/k!$
   and add the remark on invariance under $s$.
3. **Part (c):** replace the (T1)/(T2) route by the classical argument $\sigma_E\circ\mathsf F=e^h\pi_0^*\circ\sigma_{\mathcal B}$
   (item 4g). Keep Lemma W6 only for (W$^{\rm cat}$), or drop it.
4. **Markman paragraph:** replace the "AI extraction" disclaimer with the verified quotations (item 1). Say that Markman's (W)
   is for coherent, possibly twisted, sheaves, and that all objects used here are (twisted) vector bundles.
5. **(S2):** cite Huang **Theorem A**. The constants are exact, $(1,1,\tfrac12)$, for untwisted $I_{HKR}$. The statement there
   is for vector bundles, which covers every use here.
6. **(T1)/(T2) citations:** remove "We have not read Perry's paper" (lines 992 and 808). Quote Remarks 2.3 and 2.5 as verified
   in v2. Add the conjugation-invariance of the trace to (T1).
7. **Lemma W0:** add the CRVdB/td $=1$ sentence identifying $\ker\Xi$ with paper 51's $\mathrm{Ann}\,\mathrm{ch}$.
8. **Minor wording:** the $H^{1,2}$-component in (K$_1$) does not need $\beta=0$; "componentwise" in Lemma Wtwist; in Lemma W2,
   take the Künneth formula for $ev$ from Huang's $\exp(at_{E\boxtimes E'})$.

## Files
- Sources: arXiv:2509.23403v2, arXiv:2604.00511v2, arXiv:2011.10207v3 (not redistributed)
- New check: `o_scripts/q_p51_s1_from_s2.py`.
- Re-run: `o_scripts/q_p51_gaps.py`, ALL ASSERTIONS PASS.
