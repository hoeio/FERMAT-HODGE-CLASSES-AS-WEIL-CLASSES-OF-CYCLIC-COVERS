# Hodge classes on Fermat varieties as Weil classes of cyclic covers of the line

Code, manuscripts and notes of a project on the abelian varieties attached to Hodge classes of Fermat varieties
by cyclic covers of the line with symmetric branch points. The mathematics, code and text
were produced by an AI system (Claude, Anthropic) under a human operator's direction and reviewed only by further
AI instances; no human mathematician has checked them.

**Start with [`STATUS.md`](STATUS.md)**: what was proved, what was already known, the errors made, and what is open.

## Contents

| Path | What |
|---|---|
| `STATUS.md` | review of the whole project and its present state |
| `papers/` | the two manuscripts accepted on rStation (papers 201 and 206), as submitted (Markdown and PDF) |
| `paper/recheck_split.py` | independent recheck of the split-type argument for paper 201, Thm 5 (b), (c) |
| `paper/verify_all.py` | verification driver: runs the checks below and compares their printed conclusions with recorded patterns |
| `paper/end_exact.py`, `paper/out/end_exact_all.txt` | exact Frobenius polynomials and endomorphism-algebra certificates (rank 4; the xi_55 carrier and four eightfolds) |
| `paper/count3.c`, `paper/count6.py`, `paper/end6_stage2.py` | the same for the xi_68 carrier (rank 6; point counts over cubic extensions) |
| `paper/hodge_group.py`, `paper/hodge_group6.py` | Hodge-group certificates (maximal rank of a Frobenius torus) |
| `paper/check_180.py` | recomputation of the finite steps of rStation paper 180 (algebraicity of xi_55) |
| `lean_audit/` | notes of a reading audit of the Lean statement of OpenAI's theorem on CM abelian varieties |
| `referee*/`, `attack*/` | independent recomputations written by reviewer instances |
| `lean/` | two small Lean 4 files (Hodge type, signatures, a splitting statement) |
| root, `d*/`, `dc/` | exploratory scripts from earlier stages; many expect data files that are not included |

Not included: bulk data from earlier explorations (about 100 MB), three helper scripts with machine-specific paths,
an earlier 20-page LaTeX manuscript that is superseded (it predates the discovery of prior work described in `STATUS.md`),
and the private project notebook.

## Results in one table

| | field K | dimension | End^0 = K | Hodge group Res SU | Weil classes algebraic | Hodge conjecture for all powers |
|---|---|---|---|---|---|---|
| eightfolds (b), (c), (d) | quartic | 8 | proved | proved | proved | proved |
| carrier of xi_55 | Q(zeta_5, sqrt -11) | 16 | proved | proved | given rStation paper 180 | given rStation paper 180 |
| carrier of xi_68 | octic in Q(zeta_204) | 24 | proved | proved | open (follows from the CM theorem) | equivalent to xi_68 |

"Proved" means: computer-assisted, exact arithmetic, reproduced by AI reviewers; see `STATUS.md` for the limits of that.

## Running the checks

Run everything from this directory (the root):

    python3 paper/verify_all.py

Expected last line: `ALL PASS`. Runtime about nine minutes (one symbolic check takes about 100 s, the endomorphism and Hodge-group checks about six).

Tested with Python 3.8.12, NumPy 1.24.4, SymPy 1.13.3, mpmath 1.3.0
(`pip install numpy==1.24.4 sympy==1.13.3 mpmath==1.3.0`) and Lean 4.36.0 (core only, no Mathlib).
Without Lean the two `lean/*.lean` checks are reported as FAIL; the Python checks do not depend on them.

The driver compares the printed conclusions of each script with patterns recorded in it. Several patterns
match printed floating-point exponents, so another platform or library version could in principle move a
value across a window and cause a spurious FAIL; read the script's output in that case.

Directories: `paper/` (driver and a few scripts); the root and `d*/`, `dc/` (project scripts); `referee*/`, `attack*/` (independent recomputations written during internal review);
`lean/` (Lean files). Some referee scripts build on project scripts by reading their source
(`referee3/irred.py`, `k0pow.py`, `symexact.py`, `attack1/prod.py`), so editing `weil_genuine.py` or
`paper/sym_reps_std.py` can break them.


Order dependence: `attack1/disc_square.py` reads `attack1/discs.pkl`, written by `attack1/disc_probe.py` (which builds on the
source of `attack3/check4.py`); the driver runs them in that order.

Obsolete output: the lines "disc_p square in K / disc_p*disc_q square in K" printed by `attack3/check4.py` come from a
routine that was found to be unsound (it does not recognise squares at 60 digits and accepts every element of K^+);
one of them, for (d) at p = 79, is false. The driver ignores them. The valid tests are `attack1/disc_square.py`
and `attack3/check8.py`.

Endomorphism algebras (Theorem on End^0(A') = K): `paper/end_exact.py` uses exact integer and finite-field arithmetic only.
The driver runs the four examples (about 3 minutes). The E55 case (degree-32 Frobenius polynomials) takes about 20 minutes:
`python3 paper/end_exact.py E55`; the output of a full run is saved in `paper/out/end_exact_all.txt`.

Regenerate `paper/out/end_exact_all.txt` (`python3 -u paper/end_exact.py > paper/out/end_exact_all.txt`, about 25 minutes) after any change to `paper/end_exact.py`; the driver checks the content of that file for E55, not that it comes from the current script.
