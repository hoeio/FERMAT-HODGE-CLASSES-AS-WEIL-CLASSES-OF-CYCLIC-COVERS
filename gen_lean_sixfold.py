# Generate lean/Sixfold.lean: data certificates for the tool-8 splittings in degrees 44, 52, 88.
from math import gcd
from functools import reduce
import split44
cases=[(44, [1, 5, 9, 24, 26, 33, 37, 41]), (52, [1, 4, 17, 21, 29, 41, 45, 50]), (88, [2, 10, 18, 48, 52, 66, 74, 82]), (102, [1, 7, 51, 55, 57, 68, 78, 91]), (114, [1, 13, 27, 33, 60, 103, 109, 110]), (114, [1, 13, 43, 61, 66, 81, 92, 99])]
L=['''/-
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
''']
for idx,(m,a) in enumerate(cases):
    r=split44.search(m,a); assert r and r[0]>1
    _,b,c,sb,sc,cb,cc=r
    L.append(f"\n-- degree {m}: a = {a},  b = {list(b)},  c = {list(c)}")
    L.append(f"theorem hodge_{m}_{idx} : isHodge {m} {a} = true := by native_decide")
    L.append(f"theorem split_{m}_{idx} : ((({list(b[:4])} ++ {list(c[:4])}).mergeSort (fun x y => x ≤ y) == {sorted(a)}) && (({b[4]} + {c[4]}) % {m} == 0)) = true := by native_decide")
    for name,ch,cols in (("b",b,cb),("c",c,cc)):
        vs=[v for v,_ in cols]; q=[x for _,x in cols]
        den=reduce(lambda x,y:x*y//gcd(x,y),[x.denominator for x in q]); w=[int(x*den) for x in q]; g=reduce(gcd,w); w=[x//g for x in w]; D=den//g
        E=[[vs[j][i] for j in range(len(vs))] for i in range(5)]
        L.append(f"theorem model_{m}_{idx}_{name} : modelOK {m} {list(ch)} {E} {w} {D} = true := by native_decide")
open('lean/Sixfold.lean','w').write("\n".join(L)+"\n")

