-- Nur der tatsächlich verwendete Minimierungssatz wird importiert.
-- Die übrigen Ringmodule werden im Gesamtprüflauf separat geprüft.
import GroModulbauplan

/- 29.12.2026 | GroUniversalRingverbund | Dennis C. Großer | GroTeckMathe | Prüfentwurf -/
namespace GroUniversalRingverbund

def Position (r q : Nat) := r + 24*q

theorem GroPositionRueckweg (r q : Nat) (hr : r < 24) :
    Position r q % 24 = r ∧ Position r q / 24 = q := by
  unfold Position
  omega

theorem GroPositionEindeutig (r q s p : Nat) (hr : r < 24) (hs : s < 24)
    (h : Position r q = Position s p) : r = s ∧ q = p := by
  unfold Position at h
  omega

def Schritt (m : Nat) (v : Nat × Nat) : Nat × Nat :=
  (v.2, (v.1 + v.2) % m)

def Bahn (m : Nat) : Nat → Nat × Nat
  | 0 => (2,3)
  | n+1 => Schritt m (Bahn m n)

theorem GroRing72 :
    Bahn 27 72 = (2,3) ∧
    (List.range 71).all (fun i => Bahn 27 (i+1) != (2,3)) = true := by decide

theorem GroSchatten72 :
    (List.range 72).all (fun i =>
      ((Bahn 27 i).1 % 9, (Bahn 27 i).2 % 9) == Bahn 9 (i % 24)) = true := by decide

theorem GroNeunRueckweg (a b : Int) (h : a+b=9) :
    2*a=9+(a-b) ∧ 2*b=9-(a-b) := by omega

-- Ziel und vorhandenes Wissen bestimmen die Kandidaten; Kosten und Zulässigkeit
-- bleiben explizite Eingaben, keine automatische globale Wegoptimierung.
theorem GroPunktMinimum {V W T C : Type}
    (kandidaten : V → W → T → List C)
    (kosten : V → W → T → C → Nat)
    (v : V) (w : W) (t : T)
    (h : kandidaten v w t ≠ []) :
    ∃ c, c ∈ kandidaten v w t ∧
      ∀ d ∈ kandidaten v w t, kosten v w t c ≤ kosten v w t d :=
  GroModulbauplan.GroMinimum (kosten v w t) _ h

#print axioms GroPositionRueckweg
#print axioms GroPositionEindeutig
#print axioms GroRing72
#print axioms GroSchatten72
#print axioms GroNeunRueckweg
#print axioms GroPunktMinimum
end GroUniversalRingverbund
/- 29.12.2026 | GroUniversalRingverbund | Dennis C. Großer | GroTeckMathe | Compilerprüfung offen; keine Gesamtabnahme -/
