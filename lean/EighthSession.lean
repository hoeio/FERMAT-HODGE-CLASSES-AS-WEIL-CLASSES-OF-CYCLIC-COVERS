/- Eighth session: E68 has the same shape as E55.  The threefold character b = (1,9,13,49,64) of degree 68
   has Hodge type equal to the quadratic character of Q(sqrt(-17)) (discriminant -68), it is the only such
   5-tuple in degree 68 up to Galois conjugation, and it has a weight-1 multiple (a holomorphic 3-form). -/
def wt (m : Nat) (b : List Nat) (t : Nat) : Nat := (b.map (fun x => (t * x) % m)).sum / m
def units (m : Nat) : List Nat := (List.range m).filter (fun t => Nat.gcd t m == 1)
def isSq (p t : Nat) : Bool := (List.range p).any (fun x => x != 0 && (x * x) % p == t % p)
/-- chi_{-68}(t) = chi_{-4}(t) * (t/17) = +1 -/
def chi68 (t : Nat) : Bool := (t % 4 == 1) == isSq 17 t
def typeIs (q : List Nat) (s : Bool) : Bool :=
  (units 68).all (fun t => wt 68 q t == (if chi68 t == s then 2 else 3))
def b68 : List Nat := [1, 9, 13, 49, 64]

theorem b_sum : b68.sum % 68 = 0 := by decide
theorem b_type : typeIs b68 true = true := by native_decide
/-- 16*b = (16,8,4,36,4) = 4*(4,2,1,9,1): weight 1, a holomorphic 3-form -/
theorem b_form : wt 68 b68 16 = 1 ∧ (b68.map (fun x => (16 * x) % 68)) = [16, 8, 4, 36, 4] := by decide
def countType : Nat := Id.run do
  let mut n := 0
  for a in [1:68] do
    for b in [a:68] do
      for c in [b:68] do
        for d in [c:68] do
          let e := (272 - (a + b + c + d) % 68) % 68
          if e ≥ d && e != 0 then
            if typeIs [a, b, c, d, e] true || typeIs [a, b, c, d, e] false then n := n + 1
  return n
/-- exactly the 32 Galois conjugates of b -/
theorem unique68 : countType = 32 := by native_decide
/-- class-number count: four entries of order 68, each contributing h(-68) = 4, give phi(68)/2 = 16 -/
theorem count68 : 4 * 4 = 16 ∧ 3 * 4 < 16 := by decide

/- Tool 7 witnesses in the class's own degree (unglued pair: curve character x uniruled threefold character). -/
def hodge8 (m : Nat) (a : List Nat) : Bool := (units m).all (fun t => wt m a t == 4)
/-- E35 in degree 35: threefold (2,7,9,25,27) with the dual of the curve (1,3,31) -/
theorem e35_hodge : hodge8 35 [2, 7, 9, 25, 27, 34, 32, 4] = true := by decide
/-- same Hodge type: the threefold has weight 2 exactly where the curve has weight 1 -/
theorem e35_type : (units 35).all (fun t => wt 35 [2, 7, 9, 25, 27] t == wt 35 [1, 3, 31] t + 1) = true := by decide
/-- Farkas certificate (sum of weights 13/12 > 1): the Fine interior is empty for (2,7,9,25,27) mod 35 -/
theorem no_pluricanonical_35_T (n e0 e1 e2 e3 e4 : Nat)
    (hsum : e0 + e1 + e2 + e3 + e4 = 35 * n)
    (h0 : 4 * e0 + 1 * e4 ≥ 35 * n)
    (h1 : 5 * e1 ≥ 35 * n)
    (h2 : 2 * e2 + 1 * e3 + 1 * e4 ≥ 35 * n)
    (h3 : 7 * e3 ≥ 35 * n)
    (h4 : 1 * e1 + 1 * e2 + 2 * e4 ≥ 35 * n) : n = 0 := by omega
theorem e35_orth : [[4,0,0,0,1],[0,5,0,0,0],[0,0,2,1,1],[0,0,0,7,0],[0,1,1,0,2]].all
    (fun v => ((List.zip v [2, 7, 9, 25, 27]).map (fun p => p.1 * p.2)).sum % 35 == 0) = true := by decide
/-- E44 in degree 44: threefold (7,11,19,20,31) with the dual of the curve (1,5,38) -/
theorem e44_hodge : hodge8 44 [7, 11, 19, 20, 31, 43, 39, 6] = true := by decide
theorem e44_type : (units 44).all (fun t => wt 44 [7, 11, 19, 20, 31] t == wt 44 [1, 5, 38] t + 1) = true := by decide
theorem no_pluricanonical_44_T (n e0 e1 e2 e3 e4 : Nat)
    (hsum : e0 + e1 + e2 + e3 + e4 = 44 * n)
    (h0 : 11 * e3 ≥ 44 * n)
    (h1 : 4 * e1 ≥ 44 * n)
    (h2 : 3 * e2 + 1 * e4 ≥ 44 * n)
    (h3 : 1 * e0 + 1 * e2 + 2 * e4 ≥ 44 * n)
    (h4 : 2 * e0 + 1 * e1 + 1 * e2 ≥ 44 * n) : n = 0 := by omega
theorem e44_orth : [[0,0,0,11,0],[0,4,0,0,0],[0,0,3,0,1],[1,0,1,0,2],[2,1,1,0,0]].all
    (fun v => ((List.zip v [7, 11, 19, 20, 31]).map (fun p => p.1 * p.2)).sum % 44 == 0) = true := by decide

/- The Bloch-Srinivas reformulation: the automorphism that fixes the holomorphic 3-form moves only
   characters of weight 2 or 3 (level one).  Weight 1 or 4 = holomorphic or antiholomorphic 3-form. -/
def b55 : List Nat := [1, 16, 26, 31, 36]
def moved (m : Nat) (b : List Nat) (sub : Nat → Bool) : Bool :=
  (List.range m).all (fun k => k == 0 || !sub k || (b.any (fun x => (k * x) % m == 0)) ||
    (wt m b k == 2 || wt m b k == 3))
/-- degree 55: characters k*b with 11 not dividing k (those moved by the subgroup of order 11) -/
theorem moved55 : moved 55 b55 (fun k => k % 11 != 0) = true := by decide
/-- degree 68: characters k*b with k odd (those moved by the involution) -/
theorem moved68 : moved 68 b68 (fun k => k % 2 == 1) = true := by decide
/-- the 3-form characters are fixed: 11*b in degree 55, 16*b in degree 68 -/
theorem form55 : wt 55 b55 11 = 1 ∧ 11 % 11 = 0 := by decide
theorem form68 : wt 68 b68 16 = 1 ∧ 16 % 2 = 0 := by decide
/-- on the quintic sum u_j^3 u_{j+1}^2 the element diag(zeta^(1,4,5,9,3)), zeta^11 = 1, fixes the equation and has determinant 1 -/
theorem quintic_aut : ([(1,4),(4,5),(5,9),(9,3),(3,1)].all (fun p => (3 * p.1 + 2 * p.2) % 11 == 0)) = true
    ∧ (1 + 4 + 5 + 9 + 3) % 11 = 0 := by decide
