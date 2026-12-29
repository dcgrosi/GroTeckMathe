import GroModulbauplan

/- 29.12.2026 | Sinn vor Kosten | Dennis C. Großer | GroTeckMathe | GT-SINN-05 -/
namespace GroModulbauplan

def GroMitSinn (e v z u sinn : Bool) : Bool :=
  GroZulaessig e v z u && sinn

theorem GroFuenfBedingungen (a b c d s : Bool) :
    GroMitSinn a b c d s = true ↔
      (a = true ∧ b = true ∧ c = true ∧ d = true) ∧ s = true := by
  unfold GroMitSinn
  rw [Bool.and_eq_true, GroVierBedingungen]

theorem GroMinimumMitSinn {α : Type} (l : List α) (kosten : α → Nat)
    (e v z u sinn : α → Bool)
    (h : l.filter (fun x => GroMitSinn (e x) (v x) (z x) (u x) (sinn x)) ≠ []) :
    ∃ m, m ∈ l ∧ ((e m = true ∧ v m = true ∧ z m = true ∧ u m = true) ∧ sinn m = true) ∧
      ∀ x ∈ l, GroMitSinn (e x) (v x) (z x) (u x) (sinn x) = true →
        kosten m ≤ kosten x := by
  obtain ⟨m, hm, hmin⟩ := GroMinimum kosten _ h
  have hp := List.mem_filter.mp hm
  refine ⟨m, hp.1, (GroFuenfBedingungen _ _ _ _ _).mp hp.2, ?_⟩
  intro x hx hz
  exact hmin x (List.mem_filter.mpr ⟨hx, hz⟩)

example : ([1,3,5].filter (fun n : Nat =>
    GroMitSinn true true true true (decide (n ≥ 3)))) = [3,5] := by decide
example : GroMitSinn true false true true true = false := by decide

#print axioms GroFuenfBedingungen
#print axioms GroMinimumMitSinn
end GroModulbauplan
/- GT-SINN-05 | GroTeckMathe | Dennis C. Großer | Fachkriterium extern festzulegen | 29.12.2026 -/
