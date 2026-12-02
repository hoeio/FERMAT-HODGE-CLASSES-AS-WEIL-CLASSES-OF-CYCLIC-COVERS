/-
  Vanishing of all plurigenera, as honest theorems (proved by `omega`, no `native_decide`).

  CORRECTION (sixth session, 2026-11-29).  Read each theorem as: the Fine interior of the Newton
  simplex of the quotient has no rational point (y = e/(n*m), y.v_j >= 1 for the listed lattice
  vectors is impossible).  Kodaira dimension -infinity then follows from the Ishii-Batyrev theorem
  (arXiv:2008.05814), not from the monomial-by-monomial argument described below, which is not
  justified: sums of monomials can cancel modulo the Fermat equation.

  For a 5-tuple b of degree m, an invariant monomial n-canonical form on the Fermat threefold has
  exponents e_i = beta_i + n with  e_0 + ... + e_4 = n*m.  It extends over the exceptional divisor
  of a toric valuation v only if  e . v >= n*m.  Each theorem below takes the valuations of one
  certified model (the columns of its exponent matrix) and proves that these conditions force n = 0.
  So the threefold quotient has no pluricanonical forms: Kodaira dimension -infinity.
  (That the columns are valuations, i.e. orthogonal to b mod m with two zero entries, is checked in
  Sixfold.lean.  The geometric translation of "form" into these inequalities is not formalised.)
-/

-- degree 44, character [1, 5, 24, 37, 21]
theorem no_pluricanonical_44_0_b (n e0 e1 e2 e3 e4 : Nat)
    (hsum : e0 + e1 + e2 + e3 + e4 = 44 * n)
    (h0 : 2 * e0 + 1 * e1 + 1 * e3 ≥ 44 * n)
    (h1 : 4 * e1 + 1 * e2 ≥ 44 * n)
    (h2 : 11 * e2 ≥ 44 * n)
    (h3 : 3 * e3 + 1 * e4 ≥ 44 * n)
    (h4 : 2 * e0 + 2 * e4 ≥ 44 * n) : n = 0 := by omega

-- degree 44, character [9, 26, 33, 41, 23]
theorem no_pluricanonical_44_0_c (n e0 e1 e2 e3 e4 : Nat)
    (hsum : e0 + e1 + e2 + e3 + e4 = 44 * n)
    (h0 : 2 * e0 + 1 * e1 ≥ 44 * n)
    (h1 : 5 * e1 + 2 * e4 ≥ 44 * n)
    (h2 : 4 * e2 ≥ 44 * n)
    (h3 : 1 * e0 + 3 * e3 ≥ 44 * n)
    (h4 : 1 * e0 + 1 * e2 + 2 * e4 ≥ 44 * n) : n = 0 := by omega

-- degree 52, character [1, 4, 17, 50, 32]
theorem no_pluricanonical_52_1_b (n e0 e1 e2 e3 e4 : Nat)
    (hsum : e0 + e1 + e2 + e3 + e4 = 52 * n)
    (h0 : 2 * e0 + 1 * e3 ≥ 52 * n)
    (h1 : 2 * e1 + 3 * e4 ≥ 52 * n)
    (h2 : 1 * e0 + 3 * e2 ≥ 52 * n)
    (h3 : 1 * e1 + 2 * e3 ≥ 52 * n) : n = 0 := by omega

-- degree 52, character [21, 29, 41, 45, 20]
theorem no_pluricanonical_52_1_c (n e0 e1 e2 e3 e4 : Nat)
    (hsum : e0 + e1 + e2 + e3 + e4 = 52 * n)
    (h0 : 3 * e0 + 1 * e2 ≥ 52 * n)
    (h1 : 4 * e1 + 2 * e4 ≥ 52 * n)
    (h2 : 1 * e1 + 2 * e2 + 1 * e3 ≥ 52 * n)
    (h3 : 1 * e0 + 3 * e3 ≥ 52 * n)
    (h4 : 13 * e4 ≥ 52 * n) : n = 0 := by omega

-- degree 88, character [2, 10, 48, 74, 42]
theorem no_pluricanonical_88_2_b (n e0 e1 e2 e3 e4 : Nat)
    (hsum : e0 + e1 + e2 + e3 + e4 = 88 * n)
    (h0 : 2 * e0 + 1 * e1 + 1 * e3 ≥ 88 * n)
    (h1 : 4 * e1 + 1 * e2 ≥ 88 * n)
    (h2 : 11 * e2 ≥ 88 * n)
    (h3 : 3 * e3 + 1 * e4 ≥ 88 * n)
    (h4 : 2 * e0 + 2 * e4 ≥ 88 * n) : n = 0 := by omega

-- degree 88, character [18, 52, 66, 82, 46]
theorem no_pluricanonical_88_2_c (n e0 e1 e2 e3 e4 : Nat)
    (hsum : e0 + e1 + e2 + e3 + e4 = 88 * n)
    (h0 : 2 * e0 + 1 * e1 ≥ 88 * n)
    (h1 : 5 * e1 + 2 * e4 ≥ 88 * n)
    (h2 : 4 * e2 ≥ 88 * n)
    (h3 : 1 * e0 + 3 * e3 ≥ 88 * n)
    (h4 : 1 * e0 + 1 * e2 + 2 * e4 ≥ 88 * n) : n = 0 := by omega

-- degree 102, character [1, 7, 51, 78, 67]
theorem no_pluricanonical_102_3_b (n e0 e1 e2 e3 e4 : Nat)
    (hsum : e0 + e1 + e2 + e3 + e4 = 102 * n)
    (h0 : 3 * e0 + 3 * e1 + 1 * e3 ≥ 102 * n)
    (h1 : 5 * e1 + 1 * e4 ≥ 102 * n)
    (h2 : 2 * e2 ≥ 102 * n)
    (h3 : 17 * e3 ≥ 102 * n)
    (h4 : 3 * e0 + 3 * e4 ≥ 102 * n) : n = 0 := by omega

-- degree 102, character [55, 57, 68, 91, 35]
theorem no_pluricanonical_102_3_c (n e0 e1 e2 e3 e4 : Nat)
    (hsum : e0 + e1 + e2 + e3 + e4 = 102 * n)
    (h0 : 2 * e0 + 1 * e3 + 3 * e4 ≥ 102 * n)
    (h1 : 1 * e0 + 2 * e1 + 1 * e4 ≥ 102 * n)
    (h2 : 3 * e2 ≥ 102 * n)
    (h3 : 1 * e0 + 5 * e3 ≥ 102 * n) : n = 0 := by omega

-- degree 114, character [1, 27, 33, 110, 57]
theorem no_pluricanonical_114_4_b (n e0 e1 e2 e3 e4 : Nat)
    (hsum : e0 + e1 + e2 + e3 + e4 = 114 * n)
    (h0 : 4 * e0 + 1 * e3 ≥ 114 * n)
    (h1 : 3 * e1 + 1 * e2 ≥ 114 * n)
    (h2 : 1 * e1 + 3 * e2 + 3 * e3 ≥ 114 * n)
    (h3 : 2 * e4 ≥ 114 * n) : n = 0 := by omega

-- degree 114, character [13, 60, 103, 109, 57]
theorem no_pluricanonical_114_4_c (n e0 e1 e2 e3 e4 : Nat)
    (hsum : e0 + e1 + e2 + e3 + e4 = 114 * n)
    (h0 : 5 * e0 + 1 * e1 + 1 * e2 ≥ 114 * n)
    (h1 : 19 * e1 ≥ 114 * n)
    (h2 : 1 * e1 + 5 * e2 + 1 * e3 ≥ 114 * n)
    (h3 : 2 * e0 + 1 * e2 + 3 * e3 ≥ 114 * n)
    (h4 : 2 * e4 ≥ 114 * n) : n = 0 := by omega

-- degree 114, character [1, 43, 61, 66, 57]
theorem no_pluricanonical_114_5_b (n e0 e1 e2 e3 e4 : Nat)
    (hsum : e0 + e1 + e2 + e3 + e4 = 114 * n)
    (h0 : 5 * e0 + 1 * e1 + 1 * e3 ≥ 114 * n)
    (h1 : 5 * e1 + 1 * e2 + 1 * e3 ≥ 114 * n)
    (h2 : 2 * e0 + 1 * e1 + 3 * e2 ≥ 114 * n)
    (h3 : 19 * e3 ≥ 114 * n)
    (h4 : 2 * e4 ≥ 114 * n) : n = 0 := by omega

-- degree 114, character [13, 81, 92, 99, 57]
theorem no_pluricanonical_114_5_c (n e0 e1 e2 e3 e4 : Nat)
    (hsum : e0 + e1 + e2 + e3 + e4 = 114 * n)
    (h0 : 4 * e0 + 1 * e2 + 2 * e3 ≥ 114 * n)
    (h1 : 3 * e1 + 1 * e3 ≥ 114 * n)
    (h2 : 1 * e1 + 3 * e2 + 1 * e3 ≥ 114 * n)
    (h3 : 2 * e4 ≥ 114 * n) : n = 0 := by omega

-- degree 70, character [20, 24, 42, 62, 62]
theorem no_pluricanonical_70_threefold (n e0 e1 e2 e3 e4 : Nat)
    (hsum : e0 + e1 + e2 + e3 + e4 = 70 * n)
    (h0 : 7 * e0 ≥ 70 * n)
    (h1 : 1 * e0 + 5 * e1 ≥ 70 * n)
    (h2 : 5 * e2 ≥ 70 * n)
    (h3 : 1 * e1 + 3 * e3 ≥ 70 * n)
    (h4 : 1 * e1 + 3 * e4 ≥ 70 * n) : n = 0 := by omega
