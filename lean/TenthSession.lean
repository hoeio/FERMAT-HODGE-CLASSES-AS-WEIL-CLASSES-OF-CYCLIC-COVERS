/- Tenth session: Aoki's generator for degree 69 and its cubic model; literature cross-checks. -/
def wt (m : Nat) (b : List Nat) (t : Nat) : Nat := (b.map (fun x => (t * x) % m)).sum / m
def units (m : Nat) : List Nat := (List.range m).filter (fun t => Nat.gcd t m == 1)
def a69 : List Nat := [1, 4, 13, 16, 25, 31, 49, 52, 55, 58, 64, 46]
/-- of Hodge type: weight 6 at every unit -/
theorem a69_hodge : (units 69).all (fun t => wt 69 a69 t == 6) = true := by decide
/-- the multiple 23 has weight 4 = 12/3: the Fano index of a cubic model cannot be beaten -/
theorem a69_bound : wt 69 a69 23 = 4 := by decide
/-- the twelve invariant cubic monomials (indices into a69) -/
def cubics69 : List (List Nat) :=
  [[0,1,10],[0,2,8],[0,3,7],[1,2,7],[1,3,6],[2,4,5],[3,9,10],[4,6,10],[4,8,9],[5,6,9],[5,7,8],[11,11,11]]
theorem cubics69_inv : cubics69.all (fun c => ((c.map (fun i => a69.getD i 0)).sum) % 69 == 0) = true := by decide
/-- Muskat's tuple (1,16,-17,-2,-32,34) mod 39 is the report's twin (1,7,16,22,34,37) -/
theorem muskat : [1 % 39, 16 % 39, (39 - 17) % 39, (39 - 2) % 39, (78 - 32) % 39, 34 % 39] = [1, 16, 22, 37, 7, 34] := by decide
/-- the MMRV representative (19,29,39,79,109) mod 110 is minus (91,81,71,31,1) -/
theorem mmrv55 : [19, 29, 39, 79, 109].map (fun x => 110 - x) = [91, 81, 71, 31, 1] := by decide
/-- Esnault-Levine-Viehweg for a cubic in P^11: C(3+l, l+1) <= 11 for l = 0,1,2 and not for l = 3 -/
theorem elv_cubic11 : 3 ≤ 11 ∧ 6 ≤ 11 ∧ 10 ≤ 11 ∧ ¬ (15 ≤ 11) := by decide
/-- the threefold character of E55: among the 54 multiples exactly one has weight 1 (t = 11), so the quotient has one
    holomorphic 3-form; weights 1,2,3,4 occur 1,26,26,1 times -/
def b55 : List Nat := [1,16,26,31,36]
def cnt55 (w : Nat) : Nat := (((List.range 55).drop 1).filter (fun t => wt 55 b55 t == w)).length
theorem b55_weights : [cnt55 1, cnt55 2, cnt55 3, cnt55 4] = [1, 26, 26, 1] ∧ wt 55 b55 11 = 1 := by decide
/-- Esnault-Levine-Viehweg for a cubic in P^6: l = 0,1 hold, l = 2 fails -/
theorem elv_cubic6 : 3 ≤ 6 ∧ 6 ≤ 6 ∧ ¬ (10 ≤ 6) := by decide
