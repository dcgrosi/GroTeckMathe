/- GroTeck Weg-Sätze zu S(x) = 11 − x, Raum 1 bis 10.
   Vollständige Fassung: der Satz `abstand` ist bewiesen (kein sorry).
   Kompiliert mit Lean 4.37.1, nur Kern, keine Zusatzpakete. -/

def raum (x : Nat) : Prop := 1 ≤ x ∧ x ≤ 10

def S (x : Nat) : Nat := 11 - x

theorem GroGrenzen (x : Nat) (h : raum x) : 1 ≤ S x ∧ S x ≤ 10 := by
  unfold raum S at *
  omega

theorem GroRaumerhaltung (x : Nat) (h : raum x) : raum (S x) := by
  unfold raum S at *
  omega

theorem GroAktiverhaltung (x : Nat) (h : raum x) : S x + x = 11 := by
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
-- (in der alten Fassung hing dieser Satz an sorryAx)
theorem GroAbstand (x y : Nat) (_hx : raum x) (_hy : raum y) (h : x ≤ y) :
    S x - S y = y - x := by
  unfold raum S at *
  omega

theorem GroKeinFixpunkt (x : Nat) (_h : raum x) : S x ≠ x := by
  unfold raum S at *
  omega

theorem GroEindeutigkeit (x y : Nat) (hx : raum x) (hy : raum y) (h : S x = S y) :
    x = y := by
  unfold raum S at *
  omega

theorem GroGeschlossenerWeg (x : Nat) (h : raum x) : S (S x) = x := GroRueckweg x h

theorem GroErhaltung (x : Nat) (h : raum x) : S x + x = 11 := GroAktiverhaltung x h

theorem GroRichtungswechsel (x d : Nat) (_hx : raum x) (hd : x + d ≤ 10) :
    S x - S (x + d) = d := by
  unfold raum S at *
  omega

theorem GroSchrittweite (x : Nat) (_hx : raum x) (_hd : x + 1 ≤ 10) :
    S (x + 1) = S x - 1 := by
  unfold raum S at *
  omega

theorem GroPosition (x d : Nat) (_hx : raum x) (hd : x + d ≤ 10) :
    x + d = 11 - S (x + d) := by
  unfold raum S at *
  omega

theorem GroRekonstruktion (x y d e : Nat) (hx : raum x) (hy : raum y)
    (hd : x + d ≤ 10) (he : y + e ≤ 10)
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
#print axioms GroKeinFixpunkt
#print axioms GroEindeutigkeit
#print axioms GroGeschlossenerWeg
#print axioms GroErhaltung
#print axioms GroRichtungswechsel
#print axioms GroSchrittweite
#print axioms GroPosition
#print axioms GroRekonstruktion
