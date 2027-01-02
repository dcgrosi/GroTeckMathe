import Lean

namespace GroABCOffsetStabilitaet

-- Die drei Offsets unterscheiden sich um höchstens zwei.
theorem offset_stabil (g a b : Int) (hg : 3 ≤ g)
    (ha : 3 ≤ a ∧ a ≤ 5) (hb : 3 ≤ b ∧ b ≤ 5)
    (h : g ∣ a-b) : a=b := by
  obtain ⟨k,hk⟩ := h
  by_contra hn
  have hk0 : k ≠ 0 := by
    intro hz
    subst k
    simp at hk
    omega
  rcases lt_or_gt_of_ne hk0 with hneg | hpos
  · have hh : g*k ≤ -g := by
      have hh := Int.mul_le_mul_of_nonneg_left (show k ≤ -1 by omega) (show 0 ≤ g by omega)
      simpa using hh
    omega
  · have hh : g ≤ g*k := by
      have hh := Int.mul_le_mul_of_nonneg_left (show 1 ≤ k by omega) (show 0 ≤ g by omega)
      simpa using hh
    omega

theorem gegenfall : (5 : Int) ∣ (8-3) := by decide
#print axioms offset_stabil
end GroABCOffsetStabilitaet
