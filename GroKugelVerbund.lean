/- GroTeck Kugel-Verbund: Plus- und Minus-Kugel gemeinsam.
   Entwurf 29.12.2026: beide Welten auf Int, Dualität explizit.
   Kein sorry, nur omega / rfl / simp.
   Namespace GroKugelVerbund, damit nichts mit GroSchattenkugel kollidiert.
-/

namespace GroKugelVerbund

def licht (x : Int) : Prop := 1 ≤ x ∧ x ≤ 9
def schatten (x : Int) : Prop := -9 ≤ x ∧ x ≤ -1

def Slicht (x : Int) : Int := 10 - x
def Sschatten (x : Int) : Int := -10 - x

-- Die beiden Mitten
def kugelPlus : Int := 5
def kugelMinus : Int := -5

-- Beide ruhen
theorem GroKugelPlusRuht : Slicht kugelPlus = kugelPlus := rfl
theorem GroKugelMinusRuht : Sschatten kugelMinus = kugelMinus := rfl

-- Gegenstück: die Schattenwelt spiegelt das Entgegengesetzte
theorem GroGegenstueck (x : Int) : Sschatten (-x) = -Slicht x := by
  unfold Sschatten Slicht
  omega

-- Einzige Ruhestellen
theorem GroEinzigeRuhestellePlus (x : Int) (_h : licht x) (h : Slicht x = x) : x = kugelPlus := by
  unfold licht Slicht kugelPlus at *
  omega

theorem GroEinzigeRuhestelleMinus (x : Int) (_h : schatten x) (h : Sschatten x = x) : x = kugelMinus := by
  unfold schatten Sschatten kugelMinus at *
  omega

-- Rückwege
theorem GroRueckwegPlus (x : Int) (_h : licht x) : Slicht (Slicht x) = x := by
  unfold Slicht
  omega

theorem GroRueckwegMinus (x : Int) (_h : schatten x) : Sschatten (Sschatten x) = x := by
  unfold Sschatten
  omega

-- Die Ketten (endlich, zur Illustration)
def fibPlus : Nat → Int
  | 0 => 2
  | 1 => 3
  | n + 2 => fibPlus (n + 1) + fibPlus n

def fibMinus : Nat → Int
  | 0 => -2
  | 1 => -3
  | n + 2 => fibMinus (n + 1) + fibMinus n

-- Die Minus-Kette ist das exakte Spiegelbild
theorem GroKettenSpiegel : (n : Nat) → fibMinus n = -fibPlus n
  | 0 => rfl
  | 1 => rfl
  | n + 2 => by
    have h1 := GroKettenSpiegel (n + 1)
    have h0 := GroKettenSpiegel n
    simp only [fibMinus, fibPlus]
    omega

-- Naht-Bruch bleibt
theorem GroNahtBruch : Slicht 10 = 0 ∧ Sschatten (-10) = 0 := by
  exact ⟨rfl, rfl⟩

#print axioms GroKugelPlusRuht
#print axioms GroKugelMinusRuht
#print axioms GroGegenstueck
#print axioms GroEinzigeRuhestellePlus
#print axioms GroEinzigeRuhestelleMinus
#print axioms GroRueckwegPlus
#print axioms GroRueckwegMinus
#print axioms GroKettenSpiegel
#print axioms GroNahtBruch

end GroKugelVerbund
