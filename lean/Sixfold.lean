/-
  Certificates for the sixfold classes settled by "two uniruled threefolds".

  An 8-tuple a of degree m is split into two 5-tuples  b = (b', beta),  c = (c', -beta)
  (b' and c' partition a, beta = -sum b').  For each 5-tuple we give a weighted hypersurface
  (exponent matrix with rows = terms, columns = variables, and integer weights) and check:
    * a is of Hodge type (weight 4 for every unit), b and c are characters (sum 0 mod m);
    * every column is orthogonal to the character mod m;
    * every row has the same weighted degree D, and the weights add up to more than D;
    * any all-but-one subfamily of the weights is coprime (well-formed);
    * every column has at least two zero entries (it is a toric valuation on a stratum);
    * no multiple of the 5-tuple is nowhere zero of weight 1 (no holomorphic 3-form).
  The geometry (negative canonical class => uniruled => H^3 supported on a divisor => the Hodge
  class is a (1,1)-class on a product of two surfaces) is not formalised.
-/
def units (m : Nat) : List Nat := (List.range m).filter (fun t => Nat.gcd t m == 1)
def wsum (m : Nat) (a : List Nat) (t : Nat) : Nat := a.foldl (fun s x => s + (t * x) % m) 0
def isHodge (m : Nat) (a : List Nat) : Bool :=
  a.all (fun x => 0 < x && x < m) && (units m).all (fun t => 2 * wsum m a t == a.length * m)
def dot (u v : List Nat) : Nat := (List.zipWith (· * ·) u v).foldl (· + ·) 0
def colOf (E : List (List Nat)) (j : Nat) : List Nat := E.map (fun r => r.getD j 0)
def dropNth (l : List Nat) (i : Nat) : List Nat := (l.take i) ++ (l.drop (i+1))
def noThreeForm (m : Nat) (c : List Nat) : Bool :=
  (List.range m).all (fun t => c.any (fun x => (t * x) % m == 0) || wsum m c t != m)
/-- all the numerical conditions for one weighted model -/
def modelOK (m : Nat) (c : List Nat) (E : List (List Nat)) (w : List Nat) (D : Nat) : Bool :=
  c.foldl (· + ·) 0 % m == 0 &&
  (List.range w.length).all (fun j => dot c (colOf E j) % m == 0) &&
  E.all (fun r => dot r w == D) && D < w.foldl (· + ·) 0 &&
  (List.range w.length).all (fun i => (dropNth w i).foldl Nat.gcd 0 == 1) &&
  (List.range w.length).all (fun j => ((colOf E j).filter (· != 0)).length + 2 ≤ c.length) &&
  noThreeForm m c

/-- Weak duality: with columns v_j, weights w_j and E w = D, any y with y.v_j >= 1 for all j
    satisfies  sum(y) * D = sum_j w_j (y.v_j) >= sum(w) > D, so sum(y) > 1.  A pluricanonical
    monomial form has sum(y) = 1 and y.v >= 1 for every stratum valuation v (each column has at least
    two zero entries, so it is one).  Hence no pluricanonical form exists: Kodaira dimension -infinity. -/
theorem weak_duality_note : True := trivial


-- degree 44: a = [1, 5, 9, 24, 26, 33, 37, 41],  b = [1, 5, 24, 37, 21],  c = [9, 26, 33, 41, 23]
theorem hodge_44_0 : isHodge 44 [1, 5, 9, 24, 26, 33, 37, 41] = true := by native_decide
theorem split_44_0 : ((([1, 5, 24, 37] ++ [9, 26, 33, 41]).mergeSort (fun x y => x ≤ y) == [1, 5, 9, 24, 26, 33, 37, 41]) && ((21 + 23) % 44 == 0)) = true := by native_decide
theorem model_44_0_b : modelOK 44 [1, 5, 24, 37, 21] [[2, 0, 0, 0, 2], [1, 4, 0, 0, 0], [0, 1, 11, 0, 0], [1, 0, 0, 3, 0], [0, 0, 0, 1, 2]] [2, 3, 1, 4, 5] 14 = true := by native_decide
theorem model_44_0_c : modelOK 44 [9, 26, 33, 41, 23] [[2, 0, 0, 1, 1], [1, 5, 0, 0, 0], [0, 0, 4, 0, 1], [0, 0, 0, 3, 0], [0, 2, 0, 0, 2]] [1, 1, 1, 2, 2] 6 = true := by native_decide

-- degree 52: a = [1, 4, 17, 21, 29, 41, 45, 50],  b = [1, 4, 17, 50, 32],  c = [21, 29, 41, 45, 20]
theorem hodge_52_1 : isHodge 52 [1, 4, 17, 21, 29, 41, 45, 50] = true := by native_decide
theorem split_52_1 : ((([1, 4, 17, 50] ++ [21, 29, 41, 45]).mergeSort (fun x y => x ≤ y) == [1, 4, 17, 21, 29, 41, 45, 50]) && ((32 + 20) % 52 == 0)) = true := by native_decide
theorem model_52_1_b : modelOK 52 [1, 4, 17, 50, 32] [[2, 0, 1, 0], [0, 2, 0, 1], [0, 0, 3, 0], [1, 0, 0, 2], [0, 3, 0, 0]] [1, 1, 1, 1] 3 = true := by native_decide
theorem model_52_1_c : modelOK 52 [21, 29, 41, 45, 20] [[3, 0, 0, 1, 0], [0, 4, 1, 0, 0], [1, 0, 2, 0, 0], [0, 0, 1, 3, 0], [0, 2, 0, 0, 13]] [5, 3, 7, 4, 1] 19 = true := by native_decide

-- degree 88: a = [2, 10, 18, 48, 52, 66, 74, 82],  b = [2, 10, 48, 74, 42],  c = [18, 52, 66, 82, 46]
theorem hodge_88_2 : isHodge 88 [2, 10, 18, 48, 52, 66, 74, 82] = true := by native_decide
theorem split_88_2 : ((([2, 10, 48, 74] ++ [18, 52, 66, 82]).mergeSort (fun x y => x ≤ y) == [2, 10, 18, 48, 52, 66, 74, 82]) && ((42 + 46) % 88 == 0)) = true := by native_decide
theorem model_88_2_b : modelOK 88 [2, 10, 48, 74, 42] [[2, 0, 0, 0, 2], [1, 4, 0, 0, 0], [0, 1, 11, 0, 0], [1, 0, 0, 3, 0], [0, 0, 0, 1, 2]] [2, 3, 1, 4, 5] 14 = true := by native_decide
theorem model_88_2_c : modelOK 88 [18, 52, 66, 82, 46] [[2, 0, 0, 1, 1], [1, 5, 0, 0, 0], [0, 0, 4, 0, 1], [0, 0, 0, 3, 0], [0, 2, 0, 0, 2]] [1, 1, 1, 2, 2] 6 = true := by native_decide

-- degree 102: a = [1, 7, 51, 55, 57, 68, 78, 91],  b = [1, 7, 51, 78, 67],  c = [55, 57, 68, 91, 35]
theorem hodge_102_3 : isHodge 102 [1, 7, 51, 55, 57, 68, 78, 91] = true := by native_decide
theorem split_102_3 : ((([1, 7, 51, 78] ++ [55, 57, 68, 91]).mergeSort (fun x y => x ≤ y) == [1, 7, 51, 55, 57, 68, 78, 91]) && ((67 + 35) % 102 == 0)) = true := by native_decide
theorem model_102_3_b : modelOK 102 [1, 7, 51, 78, 67] [[3, 0, 0, 0, 3], [3, 5, 0, 0, 0], [0, 0, 2, 0, 0], [1, 0, 0, 17, 0], [0, 1, 0, 0, 3]] [1, 3, 9, 1, 5] 18 = true := by native_decide
theorem model_102_3_c : modelOK 102 [55, 57, 68, 91, 35] [[2, 1, 0, 1], [0, 2, 0, 0], [0, 0, 3, 0], [1, 0, 0, 5], [3, 1, 0, 0]] [1, 3, 2, 1] 6 = true := by native_decide

-- degree 114: a = [1, 13, 27, 33, 60, 103, 109, 110],  b = [1, 27, 33, 110, 57],  c = [13, 60, 103, 109, 57]
theorem hodge_114_4 : isHodge 114 [1, 13, 27, 33, 60, 103, 109, 110] = true := by native_decide
theorem split_114_4 : ((([1, 27, 33, 110] ++ [13, 60, 103, 109]).mergeSort (fun x y => x ≤ y) == [1, 13, 27, 33, 60, 103, 109, 110]) && ((57 + 57) % 114 == 0)) = true := by native_decide
theorem model_114_4_b : modelOK 114 [1, 27, 33, 110, 57] [[4, 0, 0, 0], [0, 3, 1, 0], [0, 1, 3, 0], [1, 0, 3, 0], [0, 0, 0, 2]] [1, 1, 1, 2] 4 = true := by native_decide
theorem model_114_4_c : modelOK 114 [13, 60, 103, 109, 57] [[5, 0, 0, 2, 0], [1, 19, 1, 0, 0], [1, 0, 5, 1, 0], [0, 0, 1, 3, 0], [0, 0, 0, 0, 2]] [2, 1, 3, 7, 12] 24 = true := by native_decide

-- degree 114: a = [1, 13, 43, 61, 66, 81, 92, 99],  b = [1, 43, 61, 66, 57],  c = [13, 81, 92, 99, 57]
theorem hodge_114_5 : isHodge 114 [1, 13, 43, 61, 66, 81, 92, 99] = true := by native_decide
theorem split_114_5 : ((([1, 43, 61, 66] ++ [13, 81, 92, 99]).mergeSort (fun x y => x ≤ y) == [1, 13, 43, 61, 66, 81, 92, 99]) && ((57 + 57) % 114 == 0)) = true := by native_decide
theorem model_114_5_b : modelOK 114 [1, 43, 61, 66, 57] [[5, 0, 2, 0, 0], [1, 5, 1, 0, 0], [0, 1, 3, 0, 0], [1, 1, 0, 19, 0], [0, 0, 0, 0, 2]] [2, 3, 7, 1, 12] 24 = true := by native_decide
theorem model_114_5_c : modelOK 114 [13, 81, 92, 99, 57] [[4, 0, 0, 0], [0, 3, 1, 0], [1, 0, 3, 0], [2, 1, 1, 0], [0, 0, 0, 2]] [1, 1, 1, 2] 4 = true := by native_decide

-- degree 70, second derivation of the fourfold class (1,20,24,42,61,62):
-- curve character (1,61,8) tensor threefold character (20,24,42,62,62)
theorem split_70 : ((1 + 61 + 8) % 70 == 0 && (20 + 24 + 42 + 62 + 62) % 70 == 0 && (8 + 62) % 70 == 0) = true := by decide
theorem model_70_threefold : modelOK 70 [20, 24, 42, 62, 62] [[7, 1, 0, 0, 0], [0, 5, 0, 1, 1], [0, 0, 5, 0, 0], [0, 0, 0, 3, 0], [0, 0, 0, 0, 3]] [2, 1, 3, 5, 5] 15 = true := by native_decide
