/-
  Sixth session (2026-11-29): two finite facts, checked by native_decide.
  (1) The open sixfold class of degree 204 (coset of E68) is of Hodge type, its entries are exactly
      the squares mod 17, and it is invariant under multiplication by 13.
  (2) On the Calabi-Yau double cover  y^2 = sum x_i^3 x_{i+1}^7  (diagonal group cyclic of order
      17050, characters a_j = c * rho^j, a_5 = 8525), every anti-invariant character of Hodge type has
      degree 2, 62 or 110, and exactly 40 have degree 110 (the E55 orbit).
-/
def wsum (m t : Nat) (a : List Nat) : Nat := (a.map (fun x => t * x % m)).foldl (· + ·) 0
def hodge (m w : Nat) (a : List Nat) : Bool :=
  (List.range m).all fun t => Nat.gcd t m != 1 || wsum m t a == w * m

def e68 : List Nat := [1, 13, 53, 77, 157, 161, 169, 185]
theorem e68_hodge : hodge 204 4 e68 = true := by native_decide
theorem e68_squares_mod17 :
    (e68.map (· % 17)).mergeSort = (((List.range 17).drop 1).map (fun x => x * x % 17)).eraseDups.mergeSort := by
  native_decide
theorem e68_times13 : (e68.map (fun x => 13 * x % 204)).mergeSort = e68.mergeSort := by native_decide

def M : Nat := 17050
def rho : Nat := 5681
theorem rho_ok : (3 * rho + 7) % M = 0 ∧ rho ^ 5 % M = 1 := by native_decide
def chr (c : Nat) : List Nat := ((List.range 5).map (fun j => c * rho ^ j % M)) ++ [M / 2]
def valid (c : Nat) : Bool := (chr c).all (· != 0) && wsum M 1 (chr c) % M == 0
def deg (c : Nat) : Nat := M / (chr c).foldl Nat.gcd M
def red (c : Nat) : List Nat := (chr c).map (· / (M / deg c))
def isHodge (c : Nat) : Bool := valid c && hodge (deg c) 3 (red c)
theorem hodge_degrees : (List.range M).all (fun c => !isHodge c || deg c == 2 || deg c == 62 || deg c == 110) = true := by
  native_decide
theorem count110 : ((List.range M).filter (fun c => isHodge c && deg c == 110)).length = 40 := by native_decide
theorem e55_on_cover : (List.range M).any (fun c => isHodge c && (red c).mergeSort == [1, 31, 55, 71, 81, 91]) = true := by
  native_decide
#eval ((List.range M).filter isHodge).length
#eval ((List.range M).filter (fun c => isHodge c && deg c == 110)).length
#print axioms hodge_degrees
