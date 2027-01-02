import Lean

namespace GroSchattenZusatz

-- Anschluss an den schriftlichen Nullrestsatz; dieser bleibt explizite Voraussetzung.
theorem GroMehrdeutigkeit (j k : Nat) (a b c : Int)
    (hd : b-a=c)
    (hnull : c % (9*3^j : Int) = 0 ↔ k % (6*3^j) = 0) :
    a % (9*3^j : Int) = b % (9*3^j : Int) ↔ k % (6*3^j) = 0 := by
  rw [← hnull, ← hd]
  constructor
  · intro h
    exact Int.emod_eq_emod_iff_emod_sub_eq_zero.mp h.symm
  · intro h
    exact (Int.emod_eq_emod_iff_emod_sub_eq_zero.mpr h).symm

-- Wenn die Reste verschieden sind, reicht der beobachtete Rest zur Auswahl.
theorem GroAuswahl (a b r : Int) (h : a ≠ b)
    (hr : r = a ∨ r = b) : (r = a ∧ r ≠ b) ∨ (r = b ∧ r ≠ a) := by
  rcases hr with ha | hb
  · exact Or.inl ⟨ha, fun he => h (ha.symm.trans he)⟩
  · exact Or.inr ⟨hb, fun he => h (he.symm.trans hb)⟩

#print axioms GroMehrdeutigkeit
#print axioms GroAuswahl
end GroSchattenZusatz
