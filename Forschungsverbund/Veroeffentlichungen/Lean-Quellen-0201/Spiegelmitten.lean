import Std
namespace Spiegelmitten

-- Doppelte Koordinaten für ganz- und halbzahlige Mitten.
def d : Nat → Int
  | 0 => 2
  | 1 => 3
  | n+2 => d n + d (n+1)

theorem positiv : ∀ n : Nat, 0 < d n
  | 0 => by decide
  | 1 => by decide
  | n+2 => by rw [d]; exact Int.add_pos (positiv n) (positiv (n+1))

def x (m : Int) (p : Bool) (n : Nat) := if p then m + 2*d n else m - 2*d n

theorem kette (m : Int) (p : Bool) (n : Nat) :
    x m p (n+2) = x m p n + x m p (n+1) - m := by
  cases p <;> simp [x, d] <;> omega

theorem rueckweg (m a b c : Int) (h : c = a+b-m) : a = c-b+m := by omega

theorem paar (m : Int) (n : Nat) :
    x m true n + x m false n = 2*m ∧
    x m true n - x m false n = 4*d n ∧
    x m true n * x m false n = m*m - 4*d n*d n := by
  simp [x]
  grind

theorem verhaeltnis (m : Int) (p : Bool) (n : Nat) :
    x m p n ≠ m ∧
    (x m p (n+1)-m)*d n = (x m p n-m)*d (n+1) := by
  have := positiv n
  cases p <;> simp [x] <;> grind

def fehler (n : Nat) := d (n+1)^2 - d (n+1)*d n - d n^2
theorem gold (n : Nat) : fehler n = (-1 : Int)^(n+1) := by
  induction n with
  | zero => decide
  | succ n ih =>
    rw [Int.pow_succ, ← ih]
    unfold fehler
    simp only [d]
    grind

-- Normale Koordinaten, beliebiger Mittelpunkt.
abbrev Punkt := Fin 3 → Int
def spiegel (c v : Punkt) : Punkt := fun i => 2*c i - v i
def radius2 (c v : Punkt) :=
  (v 0-c 0)^2 + (v 1-c 1)^2 + (v 2-c 2)^2

theorem mitte (c v : Punkt) : spiegel c v = v ↔ v = c := by
  constructor
  · intro h
    funext i
    have := congrFun h i
    simp [spiegel] at this
    omega
  · rintro rfl
    funext i
    simp [spiegel]
    omega

theorem kugel (c v : Punkt) : radius2 c (spiegel c v) = radius2 c v := by
  unfold radius2 spiegel
  grind

#print axioms positiv
#print axioms kette
#print axioms rueckweg
#print axioms paar
#print axioms verhaeltnis
#print axioms gold
#print axioms mitte
#print axioms kugel
end Spiegelmitten
