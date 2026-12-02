# Hodge classes on Fermat varieties as Weil classes of cyclic covers of the line: code

Code accompanying the paper by Woobeen Back, "Hodge classes on Fermat varieties as Weil classes of cyclic covers of the line,
and their compression at symmetric branch configurations".

What is here: the Python scripts, C and Lean sources of the project, the verification driver `paper/verify_all.py`, the
independent recomputation scripts written during internal review (`referee*/`, `attack*/`), and the saved output of the
long E55 run (`paper/out/end_exact_all.txt`).

What is not here: the manuscript itself and the project notebook (`REPORT.md`), which are not yet public; bulk data files
produced by earlier explorations (about 100 MB; none is needed by the driver); three helper scripts with machine-specific
absolute paths. Some exploratory scripts in the root expect those data files and will not run without them.

The work was carried out with the assistance of an AI system (Claude, Anthropic), which wrote these scripts; see the paper.

Run everything from this directory (the root):

    python3 paper/verify_all.py

Expected last line: `ALL PASS`. Runtime about six to nine minutes (one symbolic check takes about 100 s, the endomorphism checks about five).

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
