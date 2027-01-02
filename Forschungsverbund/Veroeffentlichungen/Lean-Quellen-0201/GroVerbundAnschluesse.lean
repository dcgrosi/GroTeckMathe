/- 30.12.2026 | GT-MAT-VERBUND-3012-LEAN | Dennis C. Großer / Navi / Sunny
Lean-Fassung der drei Rätselanschlüsse aus GT-MAT-VERBUND-3012 (Navi):
1. GroNeunRaetsel: Neunerrest aus 26er-Rest und Umlaufzähler.
2. R-01 / U02: Mengenerhaltung mit Überschneidung (Ein- und Ausschluss), Zählmodell.
3. R-03 / U03: Summe 9 und gerichteter Unterschied geben beide Zahlen zurück.
Nur Lean-Kern, kein Mathlib. Enges Modell, keine Lösung eines Großproblems.
-/
namespace GroVerbundAnschluesse

-- 1. GroNeunRaetsel: x = 26q + r  ⇒  x mod 9 = (r − q) mod 9
theorem GroNeunAus26 (q r : Int) : (26 * q + r) % 9 = (r - q) % 9 := by
  omega

theorem GroNeunBeispiel137 : (137 : Int) = 26 * 5 + 7 ∧ (137 : Int) % 9 = (7 - 5) % 9 := by
  decide

-- 2. R-01 / U02: Zählen mit Überschneidung.
-- Für jede Liste von Dingen und zwei Eigenschaften A, B:
-- Anzahl(A oder B) + Anzahl(A und B) = Anzahl(A) + Anzahl(B).
def anzahl {α : Type} (p : α → Bool) : List α → Nat
  | [] => 0
  | x :: xs => (if p x then 1 else 0) + anzahl p xs

theorem GroEinAusschluss {α : Type} (a b : α → Bool) (l : List α) :
    anzahl (fun x => a x || b x) l + anzahl (fun x => a x && b x) l
      = anzahl a l + anzahl b l := by
  induction l with
  | nil => rfl
  | cons x xs ih =>
    simp only [anzahl]
    have hp : ∀ u v : Bool,
        (if (u || v) = true then 1 else 0) + (if (u && v) = true then 1 else 0)
          = (if u = true then 1 else 0) + (if v = true then 1 else 0) := by decide
    have := hp (a x) (b x)
    omega

theorem GroEinAusschlussBeispiel :
    anzahl (fun n => decide (n < 5) || decide (3 ≤ n ∧ n < 9)) (List.range 9) = 5 + 6 - 2 := by
  decide

-- 3. R-03 / U03: A + B = 9, D = A − B.
theorem GroSummeNeunRueckweg (A B : Int) (h : A + B = 9) :
    2 * A = 9 + (A - B) ∧ 2 * B = 9 - (A - B) := by
  omega

theorem GroVierAB (A B : Int) (h : A + B = 9) :
    4 * A * B = 81 - (A - B) * (A - B) := by
  have hB : B = 9 - A := by omega
  subst hB
  grind

theorem GroSpiegelBeispiel : (6 : Int) + 3 = 9 ∧ 4 * 6 * 3 = 81 - (6 - 3) * (6 - 3) := by
  decide

#print axioms GroNeunAus26
#print axioms GroEinAusschluss
#print axioms GroSummeNeunRueckweg
#print axioms GroVierAB

end GroVerbundAnschluesse
