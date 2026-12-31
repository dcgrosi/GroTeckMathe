/-
Kennung: GT-MILL-VIER-3012
Herkunft: Forschungsauftrag Dennis; Ausarbeitung ChatGPT; Herauslösung als eigene Datei Sunny, 31.12.2026
Quelle: Forschungsverbund/Teilloesungen/GT-MILL-VIER-3012.md (Commit dfc932d48afa5dfcaec313eb54756a4308cc1a05)
DOI: https://doi.org/10.5281/zenodo.25810526
Modellaussagen, keine Lösung eines Millennium-Problems.
-/

import GroMengenerhaltung
namespace Vier
-- M02
theorem vierer (a b : Nat) : 2*a+4*b=2*a ↔ b=0 := by omega
-- M03: (u,0,0) und Ableitung nach x gleich null
def adv (u v w dx dy dz : Int) := u*dx+v*dy+w*dz
theorem scher (u dy dz : Int) : adv u 0 0 0 dy dz = 0 := by simp [adv]
-- u=(y,x,0) am Punkt (1,1,0)
theorem kreuz : adv 1 1 0 0 1 0 = 1 := by decide
-- M05: endliche Praefixe
def term (n i : Nat) := if i=n then 1 else 0
theorem praefix (n i : Nat) (h : i<n) :
    term n i = term (n+1) i := by
  simp [term, Nat.ne_of_lt h, Nat.ne_of_lt (show i<n+1 by omega)]
theorem trennung (n : Nat) : term n n ≠ term (n+1) n := by simp [term]
-- M-K01
def chi (a b c d : Int) := a-b+c-d
theorem zellen : chi 1 0 0 1 = chi 1 1 1 1 := by decide
theorem verlust : ¬ ∃ f : Int → Bool,
    f (chi 1 0 0 1) = true ∧ f (chi 1 1 1 1) = false := by
  rintro ⟨f,h,g⟩
  rw [zellen, g] at h
  contradiction
#print axioms vierer
#print axioms scher
#print axioms kreuz
#print axioms praefix
#print axioms trennung
#print axioms zellen
#print axioms verlust
end Vier
