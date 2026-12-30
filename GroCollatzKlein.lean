/- 30.12.2026 | GT-MAT-COLLATZ-KLEIN | Grok
Collatz-Probe auf den ersten Zahlen.
Gerade halbieren, ungerade 3n+1. Keine allgemeine Vermutung.
Nur Lean-Kern.
-/
namespace GroCollatzKlein

def collatzSchritt (n : Nat) : Nat :=
  if n % 2 = 0 then n / 2 else 3 * n + 1

def wiederhole (f : Nat → Nat) : Nat → Nat → Nat
  | 0, x => x
  | n + 1, x => wiederhole f n (f x)

theorem weg_von_1 : wiederhole collatzSchritt 0 1 = 1 := by decide
theorem weg_von_2 : wiederhole collatzSchritt 1 2 = 1 := by decide
theorem weg_von_3 : wiederhole collatzSchritt 7 3 = 1 := by decide
theorem weg_von_4 : wiederhole collatzSchritt 2 4 = 1 := by decide
theorem weg_von_5 : wiederhole collatzSchritt 5 5 = 1 := by decide
theorem weg_von_6 : wiederhole collatzSchritt 8 6 = 1 := by decide
theorem weg_von_7 : wiederhole collatzSchritt 16 7 = 1 := by decide
theorem weg_von_8 : wiederhole collatzSchritt 3 8 = 1 := by decide

/-- Alle Startwerte 1..10 erreichen die 1 (Probe). -/
theorem alle_bis_10 :
    (List.range 10).all (fun k =>
      let n := k + 1
      ∃ m : Nat, m ≤ 50 ∧ wiederhole collatzSchritt m n = 1) := by
  decide

end GroCollatzKlein
