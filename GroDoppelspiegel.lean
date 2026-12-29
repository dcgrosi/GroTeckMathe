/- 30.12.2026 | GT-MAT-FUENF-3012 | Dennis C. Großer / ChatGPT
Originale: GroKugelVerbund.lean, Millennium/GroNeunerachse.md,
Millennium/GroRingentfaltung.md. Abstrakter Restkreis, keine Raumgeometrie.
Die Restklasse 0 wird im Original als 9 angezeigt.
Ohne Mathlib: Der Restkreis ist Fin 9 aus dem Lean-Kern.
-/
namespace GroDoppelspiegel
def S (x : Fin 9) : Fin 9 := 1 - x
def R (x : Fin 9) : Fin 9 := -x
/-- n-faches Hintereinanderausführen (ersetzt f^[n] aus Mathlib). -/
def wiederhole (f : Fin 9 → Fin 9) : Nat → Fin 9 → Fin 9
  | 0, x => x
  | n + 1, x => wiederhole f n (f x)
theorem GroSpiegelRueckweg (x : Fin 9) : S (S x) = x ∧ R (R x) = x := by
  revert x
  decide
theorem GroVorwaerts (x : Fin 9) : S (R x) = x + 1 := by
  revert x
  decide
theorem GroRueckwaerts (x : Fin 9) : R (S x) = x - 1 := by
  revert x
  decide
theorem GroFuenfRuht : S 5 = 5 := by decide
theorem GroEinzigeFuenf (x : Fin 9) : S x = x ↔ x = 5 := by
  revert x
  decide
theorem GroNeunSchritte (x : Fin 9) : wiederhole (S ∘ R) 9 x = x := by
  revert x
  decide
theorem GroKeineFruehereRueckkehr (x : Fin 9) (n : Fin 9) :
    n.val ≠ 0 → wiederhole (S ∘ R) n.val x ≠ x := by
  revert x n
  decide
#print axioms GroSpiegelRueckweg
#print axioms GroVorwaerts
#print axioms GroRueckwaerts
#print axioms GroFuenfRuht
#print axioms GroEinzigeFuenf
#print axioms GroNeunSchritte
#print axioms GroKeineFruehereRueckkehr
end GroDoppelspiegel
