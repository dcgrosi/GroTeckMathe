import Lean
namespace GroInformationserhaltung72
def d (x : Int) : Nat := ((x - 1) % 9 + 1).toNat
def k (n : Nat) : Int := Int.ofNat ((n+1)/2)
def b (n : Nat) : Int := if n % 2 = 1 then 1 else 2
def p (n : Nat) := d (k n + b n)
def q (n : Nat) := d (b n - k n)
def fibPair (n : Nat) : Nat × Nat :=
  (List.range n).foldl (fun (a,c) _ => (c, (a+c)%9)) (0,1)
def s (n : Nat) := d (Int.ofNat (fibPair (n+2)).1 - 1)
def positions := (List.range 72).map (· + 1)
def bit (m n : Nat) := m.testBit (s (n+1)-1)
def count (v : Nat → Nat) (m : Nat) :=
  ((positions.map (fun n => (v n, s n, bit m n))).eraseDups).length
theorem old_count : ((positions.map (fun n => (p n,q n,s n))).eraseDups).length = 63 := by native_decide
theorem q_count : count q 208 = 72 := by native_decide
theorem p_count : count p 208 = 66 := by native_decide
theorem q_rules : ((List.range 512).filter (fun m => count q m == 72)) = [113,117,121,125,208,212,216,220,291,295,299,303,386,390,394,398] := by native_decide
theorem p_rules : ((List.range 512).filter (fun m => count p m == 72)).length = 0 := by native_decide
#print axioms old_count
#print axioms q_count
#print axioms p_count
#print axioms q_rules
#print axioms p_rules
end GroInformationserhaltung72
