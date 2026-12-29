import Lean
/- Dennis Christian Großer · ORCID 0009-0001-0727-9505
   GT-EIGEN-2912-NEU · Zusatzalphabet · Intern · Bearbeitung Navi. -/
namespace GroAlphabet

theorem GroFinSchranke {m k : Nat} (f : Fin m → Fin k)
    (hf : ∀ a b, f a = f b → a = b) : m ≤ k := by
  have hn : ((List.finRange m).map f).Nodup := by
    change List.Pairwise (· ≠ ·) ((List.finRange m).map f)
    rw [List.pairwise_map]
    exact (List.nodup_finRange m).imp (fun hab he => hab (hf _ _ he))
  have hs : (List.finRange m).map f ⊆ List.finRange k := fun x _ => List.mem_finRange x
  simpa using hn.length_le_of_subset hs

-- R y i repräsentiert je einen verschiedenen Zielwert der Faser y.
-- Enumeration, Abdeckung und Eindeutigkeit sind explizite Voraussetzungen.
def Erhaelt {X Y Z : Type} (H : X → Y) (Q : X → Z) {k : Nat} (C : X → Fin k) : Prop :=
  ∀ a b, H a = H b → C a = C b → Q a = Q b

theorem GroAlphabetGrenze {X Y Z : Type} (H : X → Y) (Q : X → Z)
    (m : Y → Nat) (R : Y → Nat → X)
    (quelle : ∀ y i, i < m y → H (R y i) = y)
    (verschieden : ∀ y i j, i < m y → j < m y → Q (R y i) = Q (R y j) → i = j)
    (abdeckung : ∀ x, ∃ i, i < m (H x) ∧ Q (R (H x) i) = Q x)
    (k : Nat) : (∃ C : X → Fin k, Erhaelt H Q C) ↔ ∀ y, m y ≤ k := by
  classical
  constructor
  · rintro ⟨C, hC⟩ y
    apply GroFinSchranke (fun i : Fin (m y) => C (R y i.val))
    intro i j hc
    apply Fin.ext
    apply verschieden y i.val j.val i.isLt j.isLt
    apply hC (R y i.val) (R y j.val) _ hc
    rw [quelle y i.val i.isLt, quelle y j.val j.isLt]
  · intro hm
    let index : X → Nat := fun x => Classical.choose (abdeckung x)
    have hindex (x : X) : index x < m (H x) ∧ Q (R (H x) (index x)) = Q x :=
      Classical.choose_spec (abdeckung x)
    let C : X → Fin k := fun x => ⟨index x, Nat.lt_of_lt_of_le (hindex x).1 (hm (H x))⟩
    refine ⟨C, ?_⟩
    intro a b hab hc
    have hi : index a = index b := congrArg Fin.val hc
    calc
      Q a = Q (R (H a) (index a)) := (hindex a).2.symm
      _ = Q (R (H b) (index b)) := by rw [hab, hi]
      _ = Q b := (hindex b).2

theorem GroAlphabetMinimum {X Y Z : Type} (H : X → Y) (Q : X → Z)
    (m : Y → Nat) (R : Y → Nat → X)
    (quelle : ∀ y i, i < m y → H (R y i) = y)
    (verschieden : ∀ y i j, i < m y → j < m y → Q (R y i) = Q (R y j) → i = j)
    (abdeckung : ∀ x, ∃ i, i < m (H x) ∧ Q (R (H x) i) = Q x)
    (M : Nat) (maximal : ∀ y, m y ≤ M) (erreicht : ∃ y, m y = M) (k : Nat) :
    (∃ C : X → Fin k, Erhaelt H Q C) ↔ M ≤ k := by
  rw [GroAlphabetGrenze H Q m R quelle verschieden abdeckung k]
  constructor
  · intro h
    obtain ⟨y, hy⟩ := erreicht
    rw [← hy]
    exact h y
  · intro h y
    exact Nat.le_trans (maximal y) h

#print axioms GroFinSchranke
#print axioms GroAlphabetGrenze
#print axioms GroAlphabetMinimum
end GroAlphabet

/- Dennis Christian Großer · ORCID 0009-0001-0727-9505 · GT-EIGEN-2912-NEU · Intern, fachliche Abnahme offen. -/
