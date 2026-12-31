/- GT-ATG-02 | GroTeck KiBi Spezial | 31.12.2026
Ganzzahlige Tensor-Koeffizienten. A und C bleiben unverändert.
Zwei unabhängige Kanten A--B und B--C tragen je eine Kopie
des Gleichheitsindex. B hat zwei Eingänge und einen Ausgang. -/
namespace GroATG02

def mitte {I : Type} (f : I → I → Int) (y : I) : Int := f y y

theorem linear {I : Type} (r s : Int) (f g : I → I → Int) :
    mitte (fun i j => r * f i j + s * g i j) =
    (fun y => r * mitte f y + s * mitte g y) := rfl

variable {I : Type} [DecidableEq I]

def kanten (x z i j : I) : Int :=
  (if x = i then 1 else 0) * (if j = z then 1 else 0)

def ziel (x y z : I) : Int := if x = y ∧ y = z then 1 else 0

theorem exakt (x y z : I) : mitte (kanten x z) y = ziel x y z := by
  by_cases h : x = y <;> by_cases k : y = z <;>
    simp [mitte, kanten, ziel, h, k] <;> subst_vars <;> simp_all

theorem andereMitte (x y z : I) :
    mitte (kanten y z) x = ziel x y z ∧
    mitte (kanten x y) z = ziel x y z := by
  rw [exakt, exakt]
  unfold ziel
  have p : (y = x ∧ x = z) ↔ (x = y ∧ y = z) :=
    ⟨fun h => ⟨h.1.symm, h.1.trans h.2⟩,
     fun h => ⟨h.1.symm, h.1.trans h.2⟩⟩
  have q : (x = z ∧ z = y) ↔ (x = y ∧ y = z) :=
    ⟨fun h => ⟨h.1.trans h.2, h.2.symm⟩,
     fun h => ⟨h.1.trans h.2, h.2.symm⟩⟩
  simp only [p, q, and_self]

-- Die lokale Abbildung verwirft außerdiagonale Einträge.
theorem verlust : ∃ f g : Bool → Bool → Int, f ≠ g ∧ mitte f = mitte g := by
  refine ⟨fun i j => if i = j then 0 else 1, fun _ _ => 0, ?_, ?_⟩
  · intro h
    have e := congrFun (congrFun h false) true
    exact (by decide : (1 : Int) ≠ 0) e
  · funext y
    simp [mitte]

-- Umfang U = 2H. Direkte Rechnung mit derselben Minimumformel wie GT-ATG-01.
theorem rueckweg (a b c : Nat) (hab : a ≤ b) (hbc : b ≤ c) :
    min (a+b) (min (a+c) (b+c)) = a+b+c-c ∧
    (3 * min (a+b) (min (a+c) (b+c)) = 2 * (a+b+c) ↔ a=b ∧ b=c) := by
  omega

#print axioms linear
#print axioms exakt
#print axioms andereMitte
#print axioms verlust
#print axioms rueckweg
end GroATG02
