/-
Kennung: GT-MILL-DREI-3012
Herkunft: Forschungsauftrag Dennis; Ausarbeitung ChatGPT; Herauslösung als eigene Datei Sunny, 31.12.2026
Quelle: Forschungsverbund/Teilloesungen/GT-MILL-DREI-3012.md (Commit dfc932d48afa5dfcaec313eb54756a4308cc1a05)
DOI: https://doi.org/10.5281/zenodo.25808968
Modellaussagen, keine Lösung eines Millennium-Problems.
-/

import GroUniversalSelbstpruefung
import GroMengenerhaltung
namespace GroDrei
-- M01: Schnittstelle des vorhandenen Auswahlmoduls
theorem auswahl {α : Type} (l : List α) (k : α → Nat) (p : α → Bool)
    (h : l.filter p ≠ []) :
    ∃ x, x ∈ l ∧ p x = true ∧ ∀ y ∈ l, p y = true → k x ≤ k y :=
  GroUniversalSelbstpruefung.GroSinnVorMinimum l k p h
theorem leer : ([1,2,3].filter (fun n : Nat => n > 3)) = [] := by decide
-- M04: Indizes der Monome
theorem intervall (m n k i : Nat) :
    (∃ j : Nat, i ≤ m ∧ j ≤ n ∧ i+j=k) ↔
      k-n ≤ i ∧ i ≤ min m k := by
  rw [Nat.le_min]
  constructor
  · rintro ⟨j,h,g,e⟩
    omega
  · intro h
    exact ⟨k-i, by omega, by omega, by omega⟩
theorem dual (m n k i j : Nat) (a : i ≤ m) (b : j ≤ n) (c : i+j=k) :
    (m-i)+(n-j)=m+n-k ∧ m-(m-i)=i ∧ n-(n-j)=j := by omega
theorem voll {α : Type} (erfasst rest : List α) :
    (erfasst ++ rest).length = erfasst.length ↔ rest = [] := by
  rw [GroMengenerhaltung.gro_mengenerhaltung_laenge]
  simp
-- M06: positive rationale Modellwerte 1/N²
theorem positiv (n : Nat) (h : 3 ≤ n) : 0 < n*n :=
  Nat.mul_pos (by omega) (by omega)
theorem keineSchranke (a b : Nat) (ha : 0 < a) (_hb : 0 < b) :
    ∃ n : Nat, 3 ≤ n ∧ b < a*(n*n) := by
  let n := b+3
  have hn : 1 ≤ n := by unfold n; omega
  have h1 : n ≤ n*n := by simpa using Nat.mul_le_mul_left n hn
  have h2 : n*n ≤ a*(n*n) := by simpa using Nat.mul_le_mul_right (n*n) ha
  exact ⟨n, by unfold n; omega, by unfold n at *; omega⟩
#print axioms auswahl
#print axioms leer
#print axioms intervall
#print axioms dual
#print axioms voll
#print axioms positiv
#print axioms keineSchranke
end GroDrei
