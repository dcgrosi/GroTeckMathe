/- GroTeck Weg-Sätze zu S(x) = 11 − x, Raum 1 bis 10.
   Vollständige Fassung: der Satz `abstand` ist bewiesen (kein sorry).
   Kompiliert mit Lean 4.37.1, nur Kern, keine Zusatzpakete. -/

def raum (x : Nat) : Prop := 1 ≤ x ∧ x ≤ 10

def S (x : Nat) : Nat := 11 - x

theorem grenzen (x : Nat) (h : raum x) : 1 ≤ S x ∧ S x ≤ 10 := by
  unfold raum S at *
  omega

theorem raumerhaltung (x : Nat) (h : raum x) : raum (S x) := by
  unfold raum S at *
  omega

theorem aktiverhaltung (x : Nat) (h : raum x) : S x + x = 11 := by
  unfold raum S at *
  omega

theorem rueckweg (x : Nat) (h : raum x) : S (S x) = x := by
  unfold raum S at *
  omega

theorem ordnungsumkehr (x y : Nat) (_hx : raum x) (_hy : raum y) (h : x ≤ y) :
    S y ≤ S x := by
  unfold raum S at *
  omega

-- ABSTAND: der Abstand bleibt bei der Spiegelung erhalten
-- (in der alten Fassung hing dieser Satz an sorryAx)
theorem abstand (x y : Nat) (_hx : raum x) (_hy : raum y) (h : x ≤ y) :
    S x - S y = y - x := by
  unfold raum S at *
  omega

theorem kein_fixpunkt (x : Nat) (_h : raum x) : S x ≠ x := by
  unfold raum S at *
  omega

theorem eindeutigkeit (x y : Nat) (hx : raum x) (hy : raum y) (h : S x = S y) :
    x = y := by
  unfold raum S at *
  omega

theorem geschlossener_weg (x : Nat) (h : raum x) : S (S x) = x := rueckweg x h

theorem erhaltung (x : Nat) (h : raum x) : S x + x = 11 := aktiverhaltung x h

theorem richtungswechsel (x d : Nat) (_hx : raum x) (hd : x + d ≤ 10) :
    S x - S (x + d) = d := by
  unfold raum S at *
  omega

theorem schrittweite (x : Nat) (_hx : raum x) (_hd : x + 1 ≤ 10) :
    S (x + 1) = S x - 1 := by
  unfold raum S at *
  omega

theorem position (x d : Nat) (_hx : raum x) (hd : x + d ≤ 10) :
    x + d = 11 - S (x + d) := by
  unfold raum S at *
  omega

theorem rekonstruktion (x y d e : Nat) (hx : raum x) (hy : raum y)
    (hd : x + d ≤ 10) (he : y + e ≤ 10)
    (h1 : S x = S y) (h2 : S (x + d) = S (y + e)) :
    x = y ∧ d = e := by
  unfold raum S at *
  omega

#print axioms grenzen
#print axioms raumerhaltung
#print axioms aktiverhaltung
#print axioms rueckweg
#print axioms ordnungsumkehr
#print axioms abstand
#print axioms kein_fixpunkt
#print axioms eindeutigkeit
#print axioms geschlossener_weg
#print axioms erhaltung
#print axioms richtungswechsel
#print axioms schrittweite
#print axioms position
#print axioms rekonstruktion
