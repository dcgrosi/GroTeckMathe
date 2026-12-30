/- 30.12.2026 | GT-MAT-SCHATTEN-SUMME | Grok
Einfache Schatten-Summe und Positionsformel in Miniatur.
Nur Lean-Kern, kleine Gegenproben.
-/
namespace GroSchattenSumme

def summeUngerade (k : Nat) : Nat := k * k

theorem beispiel4 : 1 + 3 + 5 + 7 = 16 := by decide
theorem beispiel5 : 1 + 3 + 5 + 7 + 9 = 25 := by decide

def position (k b : Nat) : Nat :=
  if b = 1 then 2 * k - 1 else 2 * k

theorem position_b1 (k : Nat) : position k 1 = 2 * k - 1 := by
  unfold position
  simp

theorem position_b2 (k : Nat) : position k 2 = 2 * k := by
  unfold position
  simp

end GroSchattenSumme
