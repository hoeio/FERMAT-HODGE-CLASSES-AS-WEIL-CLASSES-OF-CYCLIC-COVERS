# bridge/: working notes (23-25 December 2026)

Working notes behind STATUS.md §5b and the version-3 corrections of papers 201 and 206: the bridge from
the Hodge conjecture for CM abelian varieties to the Weil classes of our carriers (`step2/`, `step4/`,
`step5/`), the closed p-adic lifting idea (`padic/`), and the overnight work on the variational statement
(`variational/`; start with `variational/SYNTHESIS.md` and `variational/anchor_reduction.md`).
The check of rStation paper 51 (claimed negative answer to Markman's Question 11.4) is in
`variational/q_paper51.md`, with scripts `variational/o_scripts/q_p51_*.py`. The summary at the top of that file
is current; the sections below it are dated and kept in the order they were written. `variational/p51_comparison_note.tex` is a
draft proof of the comparison steps; its four earlier gaps were repaired on 28 December 2026, reviewed by AI only. The PDF mentioned in the notes is not included.
`variational/p51_paper.tex` (31 December 2026) is a self-contained draft of the same material and is the current text where the two
differ. Its results are conditional on the inputs listed there; no human expert has checked it.
`variational/r_lastdim.md` (29 December 2026) asks whether a 7-dimensional (deficit-one) cover family inside an
8-dimensional quartic Weil locus can be pushed to the whole locus; `variational/r_cusp_rank.py` checks that the
`G_27` and `H_4 x mu_3` families really have period rank 7. Prior-art scan and referee report: `r_lastdim_prior_art.md`,
`r_lastdim_referee.md`. Answer: not with current tools; the obstruction reduces to one semiregularity defect.

Written by an AI system (Claude) under a human operator's direction, with further instances acting as
referees. No human mathematician has checked any of it. The notes are dated and correct one another;
later sections supersede earlier ones, and retracted claims are kept and marked rather than deleted.

Not included:
- the project's running notebook `REPORT.md` and snapshots of it, cited in a few notes;
- copies of third-party papers that were read (copyright); each note cites its sources;
- files in a session scratchpad (`<session scratchpad>`) or a local build directory, which were not kept;
- the supplement of rStation paper 51, which some `q_p51_*.py` scripts read as `p51_supplement/`; it is public on
  rStation (MIT licence).

The scripts use Python 3.8 with SymPy (`q_p51_sec7.py` also NumPy). Scripts in `variational/o_scripts/` import one another and must be
run from that folder.
