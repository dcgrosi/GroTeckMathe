import Lean

namespace GroRingverteilung

def GroZustandszahl : Nat → Nat
  | 0 => 1
  | n + 1 => GroZustandszahl n + 8 * 9^n

theorem GroRingMengenerhaltung (n : Nat) :
    GroZustandszahl n = 9^n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [GroZustandszahl, ih, Nat.pow_succ]
    omega

end GroRingverteilung
