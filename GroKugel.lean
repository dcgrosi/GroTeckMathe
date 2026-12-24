/- GroTeck Kugel-Sätze zu S(x) = 10 − x, Raum 1 bis 9.
   Zweite Forschungseinheit: die Kugel liegt auf der 5, der Mitte.
   Alle Sätze sind bewiesen (kein sorry).
   Kompiliert mit Lean 4.37.1, nur Kern, keine Zusatzpakete. -/

def raum (x : Nat) : Prop := 1 ≤ x ∧ x ≤ 9

def S (x : Nat) : Nat := 10 - x

def kugel : Nat := 5

-- Die Kugel liegt auf der Mitte
theorem GroKugelLiegtAufDerMitte : kugel = 5 := rfl

-- Spiegelt man die Kugel, bleibt sie liegen
theorem GroKugelRuht : S kugel = kugel := by
  unfold kugel S
  omega

-- Nur die Kugel bleibt liegen, jede andere Zahl wandert
theorem GroKugelEinzigeRuhestelle (x : Nat) (_h : raum x) (h : S x = x) :
    x = kugel := by
  unfold raum kugel S at *
  omega

-- Links der Kugel: der Abstand zur Kugel bleibt, die Seite wechselt
theorem GroWeiteLinks (x : Nat) (_h : raum x) (h : x ≤ kugel) :
    kugel - x = S x - kugel := by
  unfold raum kugel S at *
  omega

-- Rechts der Kugel: ebenso, der Abstand bleibt, die Seite wechselt
theorem GroWeiteRechts (x : Nat) (_h : raum x) (h : kugel ≤ x) :
    x - kugel = kugel - S x := by
  unfold raum kugel S at *
  omega

-- Jeder Weg von einer Zahl zu ihrer Spiegelung führt über die Kugel
theorem GroUeberDieKugel (x : Nat) (_h : raum x) :
    (x ≤ kugel ∧ kugel ≤ S x) ∨ (S x ≤ kugel ∧ kugel ≤ x) := by
  unfold raum kugel S at *
  omega

-- Die Kugel liegt genau in der Mitte: Zahl und Spiegelbild teilen sich die Strecke
theorem GroKugelInDerMitte (x : Nat) (_h : raum x) : S x + x = 2 * kugel := by
  unfold raum kugel S at *
  omega

-- Ankunft: wer nach der Spiegelung noch dort liegt, wo er war, ist die Kugel
theorem GroAnkunft (x : Nat) (h : raum x) : S x = x ↔ x = kugel := by
  unfold raum kugel S at *
  omega

#print axioms GroKugelLiegtAufDerMitte
#print axioms GroKugelRuht
#print axioms GroKugelEinzigeRuhestelle
#print axioms GroWeiteLinks
#print axioms GroWeiteRechts
#print axioms GroUeberDieKugel
#print axioms GroKugelInDerMitte
#print axioms GroAnkunft
