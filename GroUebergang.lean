/- GroUebergang – Dennis C. Großer, 29.12.2026.
   Anschluss an Millennium/Universalformel.md.
   01 und 10 sind Übergangsnotationen, keine zusätzlichen Rechenzustände.
   Formaler Modellvorschlag; Compilerprüfung ausstehend.
-/
namespace GroUebergang
def rechenraum (x : Int) : Prop := 2 ≤ x ∧ x ≤ 9
def spiegelraum (x : Int) : Prop := 1 ≤ x ∧ x ≤ 9
def spiegel (x : Int) : Int := 10 - x
def rueckfuehrung (n : Nat) : Nat := (n - 1) % 9 + 1
theorem GroAnfang : rueckfuehrung 1 = 1 := by decide
theorem GroNeuanfang : rueckfuehrung 10 = 1 := by decide
theorem GroMitte : spiegel 5 = 5 := rfl
theorem GroRueckweg (x : Int) : spiegel (spiegel x) = x := by
  unfold spiegel
  omega
theorem GroSpiegelraum (x : Int) (h : spiegelraum x) : spiegelraum (spiegel x) := by
  unfold spiegelraum spiegel at *
  omega
theorem GroInnereGrenze : rechenraum 9 ∧ ¬ rechenraum (spiegel 9) := by
  unfold rechenraum spiegel
  omega
theorem GroZweiDrei : rechenraum 2 ∧ rechenraum 3 ∧ (2 : Int) + 3 = 5 := by
  unfold rechenraum
  omega
theorem GroEindeutigeMitte (x : Int) (h : spiegel x = x) : x = 5 := by
  unfold spiegel at h
  omega
end GroUebergang
