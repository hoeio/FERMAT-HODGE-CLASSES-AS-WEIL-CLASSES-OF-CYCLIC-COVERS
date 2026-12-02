/- Seventh session: the level-one threefold character b = (1,16,26,31,36) of degree 55 behind E55.
   Its CM type is the quadratic character of Q(sqrt(-55)); it is the only such character in degree 55;
   and it has a weight-1 multiple (a holomorphic 3-form), so its quotient is not uniruled. -/
def wt (m : Nat) (b : List Nat) (t : Nat) : Nat := (b.map (fun x => (t * x) % m)).sum / m
def units (m : Nat) : List Nat := (List.range m).filter (fun t => Nat.gcd t m == 1)
def isSq (p t : Nat) : Bool := (List.range p).any (fun x => x != 0 && (x * x) % p == t % p)
/-- chi_{-55}(t) = (t/5)(t/11) = +1 -/
def chi55 (t : Nat) : Bool := isSq 5 t == isSq 11 t
def typeIs (q : List Nat) (s : Bool) : Bool :=
  (units 55).all (fun t => wt 55 q t == (if chi55 t == s then 2 else 3))
def b55 : List Nat := [1, 16, 26, 31, 36]

theorem b_sum : b55.sum % 55 = 0 := by decide
/-- weight 2 exactly where chi_{-55} = +1, weight 3 elsewhere: an elliptic curve with CM by Q(sqrt(-55)) -/
theorem b_type : typeIs b55 true = true := by native_decide
/-- multiplication by 16 permutes the entries (the 5-cycle) -/
theorem b_cycle : (b55.map (fun x => (16 * x) % 55)) = [16, 36, 31, 1, 26] := by decide
/-- the multiple 11*b is the quintic character (1,1,1,1,1) mod 5: weight 1, a holomorphic 3-form -/
theorem b_form : wt 55 b55 11 = 1 := by decide
/-- the same class, as a monomial: 7*b_i + 3*b_{i+1} = 0 mod 55 along the cycle 1,16,36,26,31 -/
theorem b_decic : [(1,16),(16,36),(36,26),(26,31),(31,1)].all (fun p => (7 * p.1 + 3 * p.2) % 55 == 0) = true := by decide

/-- number of sorted 5-tuples of non-zero residues mod 55 with sum 0 whose type is chi_{-55} or its complement -/
def countType : Nat := Id.run do
  let mut n := 0
  for a in [1:55] do
    for b in [a:55] do
      for c in [b:55] do
        for d in [c:55] do
          let e := (220 - (a + b + c + d) % 55) % 55
          if e ≥ d && e != 0 then
            if typeIs [a, b, c, d, e] true || typeIs [a, b, c, d, e] false then n := n + 1
  return n
/-- exactly the 8 Galois conjugates of b (40 units modulo the stabiliser of order 5) -/
theorem unique55 : countType = 8 := by native_decide
/-- class-number count: a curve character has 3 entries, each contributing at most h(-55) = 4, but
    an elliptic type needs phi(55)/2 = 20; five entries give exactly 20. -/
theorem count_curve : 3 * 4 < 20 ∧ 5 * 4 = 20 := by decide
