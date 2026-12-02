/-
  Machine-checked combinatorics behind the degree-70 exceptional class.

  A character of the Fermat variety of degree m is a list a of residues 0 < a_i < m.
  It is of Hodge type iff  sum_i (t * a_i mod m) = (length / 2) * m  for every unit t (Shioda).

  Main statement (degree 70).  Let N7(a) = number of entries of exact order 7, i.e. gcd(a_i,70) = 10.
    * N7 is even on every reflection pair, every Hodge 4-tuple, every standard (Hasse-Davenport)
      block for p = 5 and p = 7, and every Hodge 6-tuple other than the unit multiples of
      a0 = (1,20,24,42,61,62);
    * a0 is of Hodge type and N7(a0) = 1.
  N7 mod 2 is additive on concatenation, so a0 is not an integer combination of the others:
  no decomposition argument can reach it.

  Proofs are by exhaustive evaluation (`native_decide`, i.e. trusting the Lean compiler).
-/

def allBelow : Nat → (Nat → Bool) → Bool
  | 0, _ => true
  | n+1, p => p n && allBelow n p

def units (m : Nat) : List Nat := (List.range m).filter (fun t => Nat.gcd t m == 1)

def wsum (m : Nat) (a : List Nat) (t : Nat) : Nat := a.foldl (fun s x => s + (t * x) % m) 0

/-- Shioda's criterion: all entries nonzero mod m and constant weight length/2. -/
def isHodge (m : Nat) (a : List Nat) : Bool :=
  a.all (fun x => 0 < x && x < m) && (units m).all (fun t => 2 * wsum m a t == a.length * m)

/-- number of entries of exact order 7 in Z/70 -/
def n7 (a : List Nat) : Nat := (a.filter (fun x => Nat.gcd x 70 == 10)).length

def a0 : List Nat := [1, 20, 24, 42, 61, 62]

def sorted (a : List Nat) : List Nat := a.mergeSort (fun x y => x ≤ y)

/-- b is a unit multiple of a0 (as a multiset) -/
def inOrbit (b : List Nat) : Bool :=
  (units 70).any (fun t => sorted (a0.map (fun x => (t * x) % 70)) == sorted b)

theorem a0_hodge : isHodge 70 a0 = true := by native_decide
theorem a0_odd : n7 a0 = 1 := by decide

/-- reflection pairs (x, -x) -/
theorem pairs_even : allBelow 70 (fun x => x == 0 || n7 [x, 70 - x] % 2 == 0) = true := by native_decide

/-- every Hodge 4-tuple of degree 70 has N7 even -/
theorem hodge4_even :
    allBelow 70 (fun a => allBelow (a+1) (fun b => allBelow (b+1) (fun c => allBelow (c+1) (fun d =>
      !(isHodge 70 [a,b,c,d]) || n7 [a,b,c,d] % 2 == 0)))) = true := by native_decide

/-- standard blocks (x, x+m/p, ..., x+(p-1)m/p, -p x) for p = 5, 7 -/
def stdBlock (p x : Nat) : List Nat :=
  (List.range p).map (fun k => (x + k * (70 / p)) % 70) ++ [(70 * p - p * x) % 70]

theorem std_even :
    allBelow 70 (fun x => [5,7].all (fun p =>
      (stdBlock p x).any (· == 0) || (isHodge 70 (stdBlock p x) && n7 (stdBlock p x) % 2 == 0))) = true := by
  native_decide

/-- every Hodge 6-tuple of degree 70 has N7 even, except the unit multiples of a0.
    (The sixth entry is forced by the weight at t = 1.) -/
theorem hodge6_even_or_orbit :
    allBelow 70 (fun a => allBelow (a+1) (fun b => allBelow (b+1) (fun c => allBelow (c+1) (fun d =>
      allBelow (d+1) (fun e =>
        let s := a + b + c + d + e
        s ≥ 210 || 210 - s > e ||
        (let l := [a,b,c,d,e,210 - s]
         !(isHodge 70 l) || n7 l % 2 == 0 || inOrbit l)))))) = true := by native_decide

/-- the exceptional orbit really is exceptional for this invariant -/
theorem orbit_odd : (units 70).all (fun t => n7 (a0.map (fun x => (t * x) % 70)) % 2 == 1) = true := by
  native_decide
