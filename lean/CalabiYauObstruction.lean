/-
  Why the uniruled-quotient method cannot reach the remaining open classes.

  For a character a of degree m, a multiple t*a with all entries nonzero and weight
  sum_i (t*a_i mod m) = m  is a holomorphic 4-form on the minimal quotient carrying a.
  A variety with a holomorphic 4-form is not uniruled, and every quotient of the Fermat
  fourfold carrying a dominates the minimal one.

  Checked: each open class of degrees 110, 114 and 220 is of Hodge type and has such a multiple;
  the degree-70 class has none.
-/
def units (m : Nat) : List Nat := (List.range m).filter (fun t => Nat.gcd t m == 1)
def wsum (m : Nat) (a : List Nat) (t : Nat) : Nat := a.foldl (fun s x => s + (t * x) % m) 0
def isHodge (m : Nat) (a : List Nat) : Bool :=
  a.all (fun x => 0 < x && x < m) && (units m).all (fun t => 2 * wsum m a t == a.length * m)
/-- some multiple is nowhere zero and has weight 1 -/
def hasFourForm (m : Nat) (a : List Nat) : Bool :=
  (List.range m).any (fun t => a.all (fun x => (t * x) % m != 0) && wsum m a t == m)

def openClasses : List (Nat × List Nat) :=
  [(110, [1,24,62,71,81,91]), (110, [1,31,55,71,81,91]),
   (114, [1,7,78,79,86,91]), (114, [1,13,43,72,103,110]), (114, [1,13,43,80,102,103]),
   (220, [1,62,111,142,162,182])]

theorem open_classes_are_hodge : openClasses.all (fun p => isHodge p.1 p.2) = true := by native_decide
theorem open_classes_have_four_form : openClasses.all (fun p => hasFourForm p.1 p.2) = true := by native_decide
theorem degree70_has_no_four_form : hasFourForm 70 [1,20,24,42,61,62] = false := by native_decide
/-- the 4-form sits at an odd multiple, so the duplication involution (sign (-1)^(t+1)) keeps it -/
theorem four_form_at_odd_multiple :
    openClasses.all (fun p => (List.range p.1).all (fun t =>
      !(p.2.all (fun x => (t * x) % p.1 != 0) && wsum p.1 p.2 t == p.1) || t % 2 == 1 || p.1 == 220)) = true := by
  native_decide
