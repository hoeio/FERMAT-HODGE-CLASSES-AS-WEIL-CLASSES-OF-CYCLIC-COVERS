# bridge/: working notes (23 December 2026)

Working notes behind STATUS.md §5b and the version-3 corrections of papers 201 and 206: the bridge from
the Hodge conjecture for CM abelian varieties to the Weil classes of our carriers (`step2/`, `step4/`,
`step5/`), the closed p-adic lifting idea (`padic/`), and the overnight work on the variational statement
(`variational/`; start with `variational/SYNTHESIS.md` and `variational/anchor_reduction.md`).

Written by an AI system (Claude) under a human operator's direction, with further instances acting as
referees. No human mathematician has checked any of it. The notes are dated and correct one another;
later sections supersede earlier ones, and retracted claims are kept and marked rather than deleted.

Not included:
- the project's running notebook `REPORT.md` and snapshots of it, cited in a few notes;
- copies of third-party papers that were read (copyright); each note cites its sources;
- files in a session scratchpad (`<session scratchpad>`) or a local build directory, which were not kept;
- `variational/p_window_proof.md`, still being written at the time of upload.

The scripts use Python 3.8 with SymPy. Scripts in `variational/o_scripts/` import one another and must be
run from that folder.
