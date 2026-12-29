import GroModulbauplan

/- 29.12.2026 | GroUniversalSelbstpruefung | Dennis C. Großer | GroTeckMathe | GT-UNIVERSAL-SELBST-01 -/
namespace GroUniversalSelbstpruefung

def Minimum {α : Type} (l : List α) (k : α → Nat) (x : α) : Prop :=
  x ∈ l ∧ ∀ y ∈ l, k x ≤ k y

theorem GroMinimumExistiert {α : Type} (l : List α) (k : α → Nat)
    (h : l ≠ []) : ∃ x, Minimum l k x :=
  GroModulbauplan.GroMinimum k l h

theorem GroLeereAuswahl {α : Type} (k : α → Nat) (x : α) :
    ¬ Minimum [] k x := by simp [Minimum]

theorem GroGleichwertigeMinima :
    Minimum [0,1] (fun _ : Nat => 0) 0 ∧
    Minimum [0,1] (fun _ : Nat => 0) 1 := by
  simp [Minimum]

def RestNeun (n : Nat) := n % 9

theorem GroInformationsverlust :
    RestNeun 8 = RestNeun 17 ∧ RestNeun 17 = RestNeun 26 ∧ 8 ≠ 17 := by decide

def Wechsel (b : Bool) := !b

theorem GroWiederholungOhneFixpunkt (b : Bool) :
    Wechsel (Wechsel b) = b ∧ Wechsel b ≠ b := by
  cases b <;> decide

-- Explizites, endliches Schrittbudget; keine Behauptung fachlicher Konvergenz.
def Prueflauf {α : Type} (f : α → α) : Nat → α → α
  | 0, x => x
  | n+1, x => Prueflauf f n (f x)

theorem GroStopp {α : Type} (f : α → α) (x : α) :
    Prueflauf f 0 x = x := rfl

theorem GroKriterienAbhaengigkeit :
    Minimum [0,1] (fun x : Nat => x) 0 ∧
    Minimum [0,1] (fun x : Nat => 1-x) 1 := by
  simp [Minimum]

#print axioms GroMinimumExistiert
#print axioms GroLeereAuswahl
#print axioms GroGleichwertigeMinima
#print axioms GroInformationsverlust
#print axioms GroWiederholungOhneFixpunkt
#print axioms GroStopp
#print axioms GroKriterienAbhaengigkeit
-- So wenig wie nötig, so viel wie benötigt.
-- Sinnhaftigkeit ist ein expliziter aufgabenbezogener Prüfer, nicht Weglänge.
theorem GroSinnVorMinimum {α : Type}
    (l : List α) (kosten : α → Nat) (sinn : α → Bool)
    (h : l.filter sinn ≠ []) :
    ∃ x, x ∈ l ∧ sinn x = true ∧
      ∀ y ∈ l, sinn y = true → kosten x ≤ kosten y := by
  obtain ⟨x, hx, hm⟩ := GroModulbauplan.GroMinimum kosten (l.filter sinn) h
  have hp := List.mem_filter.mp hx
  refine ⟨x, hp.1, hp.2, ?_⟩
  intro y hy hs
  exact hm y (List.mem_filter.mpr ⟨hy, hs⟩)

theorem GroLaengerKannNotwendigSein :
    ([1,3,5].filter (fun n : Nat => n ≥ 3)) = [3,5] ∧
    Minimum ([1,3,5].filter (fun n : Nat => n ≥ 3)) id 3 := by
  simp [Minimum]

#print axioms GroSinnVorMinimum
#print axioms GroLaengerKannNotwendigSein

end GroUniversalSelbstpruefung
/- 29.12.2026 | GroUniversalSelbstpruefung | Dennis C. Großer | GroTeckMathe | Compilerprüfung offen; keine universelle Gültigkeit behauptet -/
