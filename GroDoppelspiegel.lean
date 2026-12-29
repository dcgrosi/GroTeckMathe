import Mathlib
/- 30.12.2026 | GT-MAT-FUENF-3012 | Dennis C. Großer / ChatGPT
Originale: GroKugelVerbund.lean, Millennium/GroNeunerachse.md,
Millennium/GroRingentfaltung.md. Abstrakter Restkreis, keine Raumgeometrie.
Die Restklasse 0 wird im Original als 9 angezeigt.
-/
namespace GroDoppelspiegel
def S (x : ZMod 9) : ZMod 9 := 1 - x
def R (x : ZMod 9) : ZMod 9 := -x
theorem GroSpiegelRueckweg (x : ZMod 9) : S (S x) = x ∧ R (R x) = x := by
  constructor <;> unfold S R <;> ring
theorem GroVorwaerts (x : ZMod 9) : S (R x) = x + 1 := by
  unfold S R
  ring
theorem GroRueckwaerts (x : ZMod 9) : R (S x) = x - 1 := by
  unfold S R
  ring
theorem GroFuenfRuht : S 5 = 5 := by decide
theorem GroEinzigeFuenf (x : ZMod 9) : S x = x ↔ x = 5 := by
  revert x
  decide
theorem GroNeunSchritte (x : ZMod 9) : (S ∘ R)^[9] x = x := by
  revert x
  decide
theorem GroKeineFruehereRueckkehr (x : ZMod 9) (n : Fin 9) :
    n.val ≠ 0 → (S ∘ R)^[n.val] x ≠ x := by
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
