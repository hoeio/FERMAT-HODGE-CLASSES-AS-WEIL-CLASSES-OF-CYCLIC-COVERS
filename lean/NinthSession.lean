/- Ninth session: arithmetic behind the symmetry group and the K3 fibrations of the quintic sum u_j^3 u_{j+1}^2. -/
/-- the cyclic shift conjugates g = diag(zeta^(1,4,5,9,3)) to g^4 -/
theorem shift_conj : [4, 5, 9, 3, 1] = ([1, 4, 5, 9, 3].map (fun x => (4 * x) % 11)) := by decide
/-- every monomial u_j^3 u_{j+1}^2 has weight 2 under diag(1,e,e^2,e^3,e^4): Heisenberg semi-invariance -/
theorem tau_weight : (List.range 5).all (fun j => (3 * j + 2 * ((j + 1) % 5)) % 5 == 2) = true := by decide
/-- base monomial of a K3 fibration: 4*b mod 55 = (4,9,49,14,34), i.e. (4,9,-6,14,-21); a circuit with 4+9+14 = 6+21 -/
theorem k3_base : ([1, 16, 26, 31, 36].map (fun x => (4 * x) % 55)) = [4, 9, 49, 14, 34] ∧ 4 + 9 + 14 = 6 + 21 := by decide
/-- Eulerian numbers for five free residues: weights 1..5 of a 6-tuple with integral weight occur as 1:26:66:26:1 -/
theorem eulerian5 : 1 + 26 + 66 + 26 + 1 = 120 := by decide
