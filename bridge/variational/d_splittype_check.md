# Split type of carrier (d) (degree 39): what the project files say

Date: 23 December 2026. Read-only check of our own files; no mathematics re-derived, no existing file edited.

## Verdict
Split Weil type for (d) is established in the project, as far as the files go. Claim B (the "not established" row and its "Correction made while drafting") is out of date. It was superseded the same day by the mathematical referee's note, and `split_type2.py` now reports degree 39 as split type. The published Theorem 5 therefore does not claim more than the files support. One caveat on how independently it was checked: see "Residual weakness".

## Evidence

1. `split_type2.py` run from the project root. Literal output for degree 39:
   `degree 39 | |H| = 6 | [(2, 'inert', 'unit (p does not divide m: unimodular by descent along the unramified F/K)'), (3, 'split'), (13, 'ramified')] => split type (single ramified prime, product formula)`
   The same run gives degree 78a and 126 as NOT ESTABLISHED, 78b as NOT ESTABLISHED (2 ramified primes), and 33, 66, 84 as split type. The script's tuple for 39 is (1,14,16,22,29,35) (line 24), the same multiset as the paper's (d).

2. Later correction that supersedes Claim B. Ordering: `REPORT.md` is newest-first (line 5: "The newest material is ... Each corrects earlier statements"). Claim B's text sits at `REPORT.md` ~690-720 (identical copy in `bridge/REPORT_before_v3_drafts.md`, table row line 661, correction at line 681). The superseding text is higher up, in the section "0000000000. Wrap-up (2026-12-01 ...)", at line 270 of `REPORT.md`, sub-sections 2 and 3:
   - Sub-section 3 "Mathematical referee" (`REPORT.md` ~line 305): "split type confirmed for E55, E68, E69, degrees 33, 66, 84, 39, with gaps at 78 and 126".
   - Same sub-section: "degree 39 is fine (2 does not divide 39, so the lattice is unimodular at 2, and 13 is the single ramified prime) -- my `split_type2.py` was too pessimistic there; degree 78 with the cyclic field has a real gap at 2 ...; degree 126 is not established."
   - Sub-section 2 (line ~315) is more ambiguous. It reads "Split type: established for E55, E68, E69 and degrees 33, 66, 84 only (`split_type2.py`)". It is the pre-referee list and was itself overtaken by the referee entry just below it.
   - The same section also records: "the cyclic quartic field at degrees 39 and 78 is the quartic subfield of Q(zeta_13), conductor 13, not 39".

   Why B's objection fails for 39 only: B says "2 is inert in K but splits further up, so two unknown symbols". The referee/script reasoning is that for degree 39, 2 does not divide m = 39, so the form is unimodular at 2 by étale descent along the unramified F/K. That leaves 13 as the only open prime, which the product formula settles. For 78 the prime 2 does divide m, so the gap there is real, and `split_type2.py` still says "undetermined" for 78a.

3. Paper 201v3, `paper/rstation_201v3/paper.md`.
   - Theorem 5 (line 31 onward): (d) `a=(1,29,22,14,16,35) (mod 39), u=29, K` the cyclic quartic subfield of Q(zeta_13), "unconditional".
   - Section 3, after Theorem 3 (line ~81): "(d): 3 splits, 2∤39, and one ramified prime of Q(sqrt 13) above 13 remains (step iv)." This is exactly the referee's argument, with the 2-primary part handled by step (ii) and the last prime by the product formula (iv).
   - Section 7 (lines 129-131) names `split_type.py`, `attack3/check3.py` and `paper/verify_all.py` for "the splitting of primes". It names no script that settles the split type of (d) specifically.

4. Normalisation and u. No difference. The 6-tuples are identical multisets. Check: multiplying the table's (1,14,16,22,29,35) by u=29 mod 39 gives {1,14,16,22,29,35} again (computed), so 29 is a symmetry of the tuple and the paper's ordering (1,29,22,14,16,35) is just a reordering along the u-orbit. Same hermitian form, same K.

## Residual weakness (not a contradiction, but the thing to know)
- The only check of (d) split type that the files show is the sub-agent referee's hand argument (`REPORT.md` line ~305) plus the paper's own paragraph, plus `split_type2.py` output (which encodes that argument: it classifies 2 as "unit (p does not divide m)", 13 as ramified, and applies the product formula). No Lean or independent exact computation of (d)'s discriminant is recorded.
- `paper/recheck_split.py` ("independent recheck", `REPORT.md` line 3494, `STATUS.md` line 107) covers only (b) and (c). Its header reads "paper 201, Thm 5 (b), (c)". So (d) was not part of the 6 December independent recheck. `STATUS.md` line 107 says (b), (c) only.
- `split_type.py` (the script §7 cites) has no degree-39 line in its output; it prints E55, E68, E69 and degree 33 only.
- Section 7 of the paper lists no script that settles (d)'s split type; it should either cite `split_type2.py` or the claim stays a hand argument.
- `STATUS.md` line 26 lists (d) together with (b), (c) as "unconditional ... split Weil type" with no caveat. `STATUS.md` has no later note about 39.
- The stale "not established" table row and correction are still in `REPORT.md` as history, uncorrected in place. Anyone reading them without the section at line 270 will see the apparent contradiction.

## Bottom line
- Established or not? Established, on the hand argument in the paper (section 3, step iv) and the referee note, and consistent with `split_type2.py`'s current output. It is not independently machine-rechecked the way (b) and (c) were.
- Does the Theorem 5 claim exceed the files? No contradiction found. The "unconditional" for (d) rests on one argument that has not had the independent recheck that (b) and (c) had. A correction notice is not indicated by the files. A cheap hardening would be to extend `paper/recheck_split.py` to (d) and cite it in section 7.
- Superseding file: `REPORT.md`, section "0000000000. Wrap-up (2026-12-01)", referee entry, line ~305-317. Claim B is `bridge/REPORT_before_v3_drafts.md` lines 661 and 681-690, a frozen copy of the older text.
