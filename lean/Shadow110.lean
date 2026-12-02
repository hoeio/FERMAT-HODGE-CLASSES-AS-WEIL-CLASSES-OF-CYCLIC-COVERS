/-
  The "degree-10 shadow" invariant in degree 110.

  For a tuple a of residues mod 110 put
      F(a) = sum over entries x not divisible by 10 of ( 2*(11x mod 110) - 110 )      (an integer; 220 * the
  normalised weight defect of the degree-10 character 11*a).  F is additive and vanishes on reflection pairs.

  Checked exhaustively: every Hodge 6-tuple of degree 110 has F = 0, except the unit multiples of the two
  open classes, on which F is never 0.  So on fourfolds the exceptional class E55 is exactly the one whose
  degree-10 shadow is not of middle Hodge type; F = +-220*2 there means a holomorphic 4-form.
-/
set_option maxHeartbeats 0

def allBelow : Nat → (Nat → Bool) → Bool
  | 0, _ => true
  | n+1, p => p n && allBelow n p
def units (m : Nat) : List Nat := (List.range m).filter (fun t => Nat.gcd t m == 1)
def wsum (m : Nat) (a : List Nat) (t : Nat) : Nat := a.foldl (fun s x => s + (t * x) % m) 0
def isHodge (m : Nat) (a : List Nat) : Bool :=
  a.all (fun x => 0 < x && x < m) && (units m).all (fun t => 2 * wsum m a t == a.length * m)
/-- F(a) = 0, written in natural numbers: twice the weight sum of the shadow equals 110 times the
    number of entries not divisible by 10. -/
def shadowZero (a : List Nat) : Bool :=
  2 * (a.foldl (fun s x => if x % 10 == 0 then s else s + (11 * x) % 110) 0)
    == 110 * (a.filter (fun x => x % 10 != 0)).length
def sorted (a : List Nat) : List Nat := a.mergeSort (fun x y => x ≤ y)
def open1 : List Nat := [1, 24, 62, 71, 81, 91]
def open2 : List Nat := [1, 31, 55, 71, 81, 91]
def inOrbit (a b : List Nat) : Bool :=
  (units 110).any (fun t => sorted (a.map (fun x => (t * x) % 110)) == sorted b)

theorem open_classes_hodge : (isHodge 110 open1 && isHodge 110 open2) = true := by native_decide
theorem open_orbits_have_nonzero_shadow :
    (units 110).all (fun t => !(shadowZero (open1.map (fun x => (t * x) % 110))) &&
                              !(shadowZero (open2.map (fun x => (t * x) % 110)))) = true := by native_decide
theorem reflection_pairs_zero : allBelow 110 (fun x => x == 0 || shadowZero [x, 110 - x]) = true := by native_decide
theorem hodge4_shadow_zero :
    allBelow 110 (fun a => allBelow (a+1) (fun b => allBelow (b+1) (fun c => allBelow (c+1) (fun d =>
      !(isHodge 110 [a,b,c,d]) || shadowZero [a,b,c,d])))) = true := by native_decide
theorem hodge6_shadow_zero_or_open :
    allBelow 110 (fun a => allBelow (a+1) (fun b => allBelow (b+1) (fun c => allBelow (c+1) (fun d =>
      allBelow (d+1) (fun e =>
        let s := a + b + c + d + e
        s ≥ 330 || 330 - s > e ||
        (let l := [a,b,c,d,e,330 - s]
         !(isHodge 110 l) || shadowZero l || inOrbit open1 l || inOrbit open2 l)))))) = true := by native_decide
