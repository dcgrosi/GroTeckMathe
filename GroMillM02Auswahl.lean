/-
Kennung: GT-M02-LEAN-3012
Herkunft: Forschungsauftrag Dennis; Ausarbeitung ChatGPT; Herauslösung als eigene Datei Sunny, 31.12.2026
Quelle: Forschungsverbund/Teilloesungen/GT-M02-LEAN-3012.md (Commit dfc932d48afa5dfcaec313eb54756a4308cc1a05)
DOI: https://doi.org/10.5281/zenodo.25808890
Modellaussagen, keine Lösung eines Millennium-Problems.
-/

import GroMengenerhaltung
import GroUniversalSelbstpruefung
open GroUniversalSelbstpruefung
namespace M02
-- x = n/10, K = 100 (2x - 1)^2
def K (n : Nat) := (2*n - 10 + (10 - 2*n))^2
def alle := [1,2,3,4,5,6,7,8,9]
def ohne := alle.filter (fun n => n != 5)
theorem mitte : Minimum alle K 5 := by
  simp [Minimum, alle, K] <;> decide
theorem spiegelpaar : Minimum ohne K 4 ∧ Minimum ohne K 6 ∧ 5 ∉ ohne := by
  simp [Minimum, ohne, alle, K] <;> decide
theorem wechsel : Minimum alle (fun n => 100 - K n) 1 ∧ Minimum alle (fun n => 100 - K n) 9 := by
  simp [Minimum, alle, K] <;> decide
#print axioms mitte
#print axioms spiegelpaar
#print axioms wechsel
-- Beliebige Kandidatenmenge und natuerliche Fehlerkosten
theorem vollstaendig {α : Type} (Z : α → Prop) (k : α → Nat) :
    (∀ x, Z x → k x = 0) ↔ ¬ ∃ x, Z x ∧ 0 < k x := by
  constructor
  · rintro h ⟨x, hx, hp⟩
    rw [h x hx] at hp
    exact (Nat.lt_irrefl 0) hp
  · intro h x hx
    exact Nat.eq_zero_of_not_pos (fun hp => h ⟨x, hx, hp⟩)
#print axioms vollstaendig
theorem erhaltung {α : Type} (mitte rest : List α) :
    (mitte ++ rest).length = mitte.length ↔ rest = [] := by
  rw [GroMengenerhaltung.gro_mengenerhaltung_laenge]
  simp
#print axioms erhaltung
end M02
