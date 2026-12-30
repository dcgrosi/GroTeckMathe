/- 30.12.2026 | GT-MAT-STILLER-FIXPUNKT | Grok
Abstrakter Restkreis auf Fin 9. 0 wird als 9 gelesen.
Passt thematisch zu GroDoppelspiegel und dem Neun-Rätsel.
-/
namespace GroStillerFixpunkt

def S (x : Fin 9) : Fin 9 := 1 - x
def dreh (x : Fin 9) : Fin 9 := x + 1

def wiederhole (f : Fin 9 → Fin 9) : Nat → Fin 9 → Fin 9
  | 0, x => x
  | n + 1, x => wiederhole f n (f x)

/-- Genau ein Fixpunkt: 5 bleibt stehen, und jeder Fixpunkt ist 5.
    (Ohne Mathlib ausgeschrieben statt ∃!.) -/
theorem genauEinFixpunkt : S 5 = 5 ∧ ∀ y : Fin 9, S y = y → y = 5 := by
  constructor
  · decide
  · decide

theorem drehungHatKeinenFixpunkt : ∀ x : Fin 9, dreh x ≠ x := by
  intro x
  revert x
  decide

theorem neunSchritteZurueck (x : Fin 9) : wiederhole dreh 9 x = x := by
  revert x
  decide

#print axioms genauEinFixpunkt
#print axioms drehungHatKeinenFixpunkt

end GroStillerFixpunkt
