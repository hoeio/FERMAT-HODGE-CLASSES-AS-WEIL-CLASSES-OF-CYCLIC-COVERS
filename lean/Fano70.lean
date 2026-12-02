/-
  Data of the weighted Fano model carrying the degree-70 exceptional class
      a0 = (1, 20, 24, 42, 61, 62)   (exponents of the six terms t0..t5).

  Variables y1..y6 of weights (8, 3, 3, 6, 3, 10); the six terms are the monomials
      t0 = y1^3 y3^2          t1 = y2^7 y3 y5^2      t2 = y1 y3^2 y5^2 y6
      t3 = y4^5               t4 = y1^3 y5^2         t5 = y6^3
  and  W = t0 + t1 + t2 + t3 + t4 + t5  is weighted homogeneous of degree 30.

  Checked here (plain evaluation, no axioms beyond `decide`):
    * every column of the exponent matrix is orthogonal to a0 modulo 70, so the hypersurface
      {W = 0} is a quotient of a Fermat fourfold on which the class a0 lives;
    * W is homogeneous of degree 30 for the weights, and the weights add up to 33 > 30,
      so the canonical class is O(30 - 33) = O(-3);
    * the weighted projective space is well-formed (any five weights are coprime);
    * the exponent matrix is nonsingular (E * adj = 2100 * I).
-/

def a0 : List Nat := [1, 20, 24, 42, 61, 62]
def wts : List Nat := [8, 3, 3, 6, 3, 10]

/-- rows = terms t0..t5, columns = variables y1..y6 -/
def E : List (List Nat) :=
  [[3,0,2,0,0,0],
   [0,7,1,0,2,0],
   [1,0,2,0,2,1],
   [0,0,0,5,0,0],
   [3,0,0,0,2,0],
   [0,0,0,0,0,3]]

def dot (u v : List Nat) : Nat := (List.zipWith (· * ·) u v).foldl (· + ·) 0
def col (j : Nat) : List Nat := E.map (fun r => r.getD j 0)

theorem columns_orthogonal : (List.range 6).all (fun j => dot a0 (col j) % 70 == 0) = true := by decide
theorem homogeneous : E.all (fun r => dot r wts == 30) = true := by decide
theorem fano_index : wts.foldl (· + ·) 0 = 33 := by decide
theorem negative_canonical : 30 < wts.foldl (· + ·) 0 := by decide

def dropNth (l : List Nat) (i : Nat) : List Nat := (l.take i) ++ (l.drop (i+1))
theorem well_formed : (List.range 6).all (fun i => (dropNth wts i).foldl Nat.gcd 0 == 1) = true := by decide

def adj : List (List Int) :=
  [[420, 0, -420, 0, 420, 140], [120, 300, -270, 0, -30, 90], [420, 0, 630, 0, -630, -210],
   [0, 0, 0, 420, 0, 0], [-630, 0, 630, 0, 420, -210], [0, 0, 0, 0, 0, 700]]
def EI : List (List Int) := E.map (fun r => r.map Int.ofNat)
def mulRowCol (i j : Nat) : Int :=
  ((List.range 6).map (fun k => (EI.getD i []).getD k 0 * (adj.getD k []).getD j 0)).foldl (· + ·) 0
theorem nonsingular :
    (List.range 6).all (fun i => (List.range 6).all (fun j => mulRowCol i j == (if i == j then 2100 else 0))) = true := by
  decide

/-- Necessary Hodge-theoretic condition for uniruledness: no multiple t*a0 with all entries
    nonzero has weight 1 (no holomorphic 4-form on the quotient). -/
theorem no_holomorphic_4form :
    (List.range 70).all (fun t =>
      a0.any (fun x => (t * x) % 70 == 0) || (a0.map (fun x => (t * x) % 70)).foldl (· + ·) 0 != 70) = true := by
  decide
