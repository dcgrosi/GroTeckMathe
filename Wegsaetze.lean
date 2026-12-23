/- GroTeck Weg-Sätze zu S(x) = 10 − x, Raum 1 bis 9.
   Die Mitte ist die 5: sie bleibt bei der Spiegelung stehen.
   Vollständige Fassung: alle Sätze sind bewiesen (kein sorry).
   Kompiliert mit Lean 4.37.1, nur Kern, keine Zusatzpakete. -/

def raum (x : Nat) : Prop := 1 ≤ x ∧ x ≤ 9

def S (x : Nat) : Nat := 10 - x

theorem grenzen (x : Nat) (h : raum x) : 1 ≤ S x ∧ S x ≤ 9 := by
  unfold raum S at *
  omega

theorem raumerhaltung (x : Nat) (h : raum x) : raum (S x) := by
  unfold raum S at *
  omega

theorem aktiverhaltung (x : Nat) (h : raum x) : S x + x = 10 := by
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
theorem abstand (x y : Nat) (_hx : raum x) (_hy : raum y) (h : x ≤ y) :
    S x - S y = y - x := by
  unfold raum S at *
  omega

-- MITTE: die 5 bleibt stehen, und sie ist die einzige
theorem fixpunkt : S 5 = 5 := by
  unfold S
  omega

theorem nur_fixpunkt (x : Nat) (_h : raum x) (h : S x = x) : x = 5 := by
  unfold S at *
  omega

theorem eindeutigkeit (x y : Nat) (hx : raum x) (hy : raum y) (h : S x = S y) :
    x = y := by
  unfold raum S at *
  omega

theorem geschlossener_weg (x : Nat) (h : raum x) : S (S x) = x := rueckweg x h

theorem erhaltung (x : Nat) (h : raum x) : S x + x = 10 := aktiverhaltung x h

theorem richtungswechsel (x d : Nat) (_hx : raum x) (hd : x + d ≤ 9) :
    S x - S (x + d) = d := by
  unfold raum S at *
  omega

theorem schrittweite (x : Nat) (_hx : raum x) (_hd : x + 1 ≤ 9) :
    S (x + 1) = S x - 1 := by
  unfold raum S at *
  omega

theorem position (x d : Nat) (_hx : raum x) (hd : x + d ≤ 9) :
    x + d = 10 - S (x + d) := by
  unfold raum S at *
  omega

theorem rekonstruktion (x y d e : Nat) (hx : raum x) (hy : raum y)
    (hd : x + d ≤ 9) (he : y + e ≤ 9)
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
#print axioms fixpunkt
#print axioms nur_fixpunkt
#print axioms eindeutigkeit
#print axioms geschlossener_weg
#print axioms erhaltung
#print axioms richtungswechsel
#print axioms schrittweite
#print axioms position
#print axioms rekonstruktion
