/- GroTeck Weg-Sätze zu S(x) = 10 − x, Raum 1 bis 9.
   Die Mitte ist die 5: sie bleibt bei der Spiegelung stehen.
   Vollständige Fassung: alle Sätze sind bewiesen (kein sorry).
   Kompiliert mit Lean 4.37.1, nur Kern, keine Zusatzpakete. -/

def raum (x : Nat) : Prop := 1 ≤ x ∧ x ≤ 9

def S (x : Nat) : Nat := 10 - x

theorem GroGrenzen (x : Nat) (h : raum x) : 1 ≤ S x ∧ S x ≤ 9 := by
  unfold raum S at *
  omega

theorem GroRaumerhaltung (x : Nat) (h : raum x) : raum (S x) := by
  unfold raum S at *
  omega

theorem GroAktiverhaltung (x : Nat) (h : raum x) : S x + x = 10 := by
  unfold raum S at *
  omega

theorem GroRueckweg (x : Nat) (h : raum x) : S (S x) = x := by
  unfold raum S at *
  omega

theorem GroOrdnungsumkehr (x y : Nat) (_hx : raum x) (_hy : raum y) (h : x ≤ y) :
    S y ≤ S x := by
  unfold raum S at *
  omega

-- ABSTAND: der Abstand bleibt bei der Spiegelung erhalten
theorem GroAbstand (x y : Nat) (_hx : raum x) (_hy : raum y) (h : x ≤ y) :
    S x - S y = y - x := by
  unfold raum S at *
  omega

-- MITTE: die 5 bleibt stehen, und sie ist die einzige
theorem GroFixpunkt : S 5 = 5 := by
  unfold S
  omega

theorem GroNurFixpunkt (x : Nat) (_h : raum x) (h : S x = x) : x = 5 := by
  unfold S at *
  omega

theorem GroEindeutigkeit (x y : Nat) (hx : raum x) (hy : raum y) (h : S x = S y) :
    x = y := by
  unfold raum S at *
  omega

theorem GroGeschlossenerWeg (x : Nat) (h : raum x) : S (S x) = x := GroRueckweg x h

theorem GroErhaltung (x : Nat) (h : raum x) : S x + x = 10 := GroAktiverhaltung x h

theorem GroRichtungswechsel (x d : Nat) (_hx : raum x) (hd : x + d ≤ 9) :
    S x - S (x + d) = d := by
  unfold raum S at *
  omega

theorem GroSchrittweite (x : Nat) (_hx : raum x) (_hd : x + 1 ≤ 9) :
    S (x + 1) = S x - 1 := by
  unfold raum S at *
  omega

theorem GroPosition (x d : Nat) (_hx : raum x) (hd : x + d ≤ 9) :
    x + d = 10 - S (x + d) := by
  unfold raum S at *
  omega

theorem GroRekonstruktion (x y d e : Nat) (hx : raum x) (hy : raum y)
    (hd : x + d ≤ 9) (he : y + e ≤ 9)
    (h1 : S x = S y) (h2 : S (x + d) = S (y + e)) :
    x = y ∧ d = e := by
  unfold raum S at *
  omega

#print axioms GroGrenzen
#print axioms GroRaumerhaltung
#print axioms GroAktiverhaltung
#print axioms GroRueckweg
#print axioms GroOrdnungsumkehr
#print axioms GroAbstand
#print axioms GroFixpunkt
#print axioms GroNurFixpunkt
#print axioms GroEindeutigkeit
#print axioms GroGeschlossenerWeg
#print axioms GroErhaltung
#print axioms GroRichtungswechsel
#print axioms GroSchrittweite
#print axioms GroPosition
#print axioms GroRekonstruktion
