/-- Thirteenth session: complex conjugation (54 mod 55) is not in D_p * <31> for p = 2, 5, 11, where D_p is the
    decomposition group of p in (Z/55)^*; so every prime above 2, 5, 11 splits in Q(zeta_5, sqrt(-11)) over its real subfield. -/
def units55 : List Nat := (List.range 55).filter (fun u => Nat.gcd u 55 == 1)
def H31 : List Nat := [1, 31, 26, 36, 16]
def D2 : List Nat := (List.range 20).map (fun k => 2^k % 55)
def D5 : List Nat := units55.filter (fun u => (List.range 5).any (fun k => u % 11 == 5^k % 11))
def D11 : List Nat := units55.filter (fun u => u % 5 == 1)
def hit (D : List Nat) : Bool := D.any (fun d => H31.any (fun h => (d * h) % 55 == 54))
theorem split55 : hit D2 = false ∧ hit D5 = false ∧ hit D11 = false := by decide
/-- and without compression: 54 is in none of the three decomposition groups -/
theorem split55_full : D2.contains 54 = false ∧ D5.contains 54 = false ∧ D11.contains 54 = false := by decide
