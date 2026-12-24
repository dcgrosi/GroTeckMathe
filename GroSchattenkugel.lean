/- GroTeck Schattenkugel-Sätze: die Negative Welt als Spiegelbild der Lichtwelt.
   Vierte Forschungseinheit: zwei Kugeln (+5 und -5), jede Welt spiegelnd in sich,
   und der Naht-Bruch: an der Grenze verlieren wir die Eindeutigkeit.
   Kompiliert mit Lean 4.37.1, nur Kern, keine Zusatzpakete. -/

def licht (x : Int) : Prop := 1 ≤ x ∧ x ≤ 9

def schatten (x : Int) : Prop := -9 ≤ x ∧ x ≤ -1

-- Lichtspiegelung und Schattenspiegelung
def Slicht (x : Int) : Int := 10 - x

def Sschatten (x : Int) : Int := -10 - x

-- GEGENSTÜCK: die Schattenwelt spiegelt überall das Entgegengesetzte
theorem GroGegenstueck (x : Int) : Sschatten (-x) = -Slicht x := by
  unfold Sschatten Slicht
  omega

-- Beide Kugeln ruhen
theorem GroKugelRuht : Slicht 5 = 5 := rfl

theorem GroSchattenkugelRuht : Sschatten (-5) = -5 := rfl

-- Jede Ruhestelle ist die einzige in ihrer Welt
theorem GroKugelEinzigeRuhestelle (x : Int) (_h : licht x) (h2 : Slicht x = x) :
    x = 5 := by
  unfold licht Slicht at *
  omega

theorem GroSchattenkugelEinzigeRuhestelle (x : Int) (_h : schatten x)
    (h2 : Sschatten x = x) : x = -5 := by
  unfold schatten Sschatten at *
  omega

-- Rückweg in beiden Welten
theorem GroRueckwegLicht (x : Int) (_h : licht x) : Slicht (Slicht x) = x := by
  unfold licht Slicht at *
  omega

theorem GroRueckwegSchatten (x : Int) (_h : schatten x) : Sschatten (Sschatten x) = x := by
  unfold schatten Sschatten at *
  omega

-- Erhaltung: die Summe ist je Welt plus oder minus zehn
theorem GroErhaltungLicht (x : Int) (_h : licht x) : Slicht x + x = 10 := by
  unfold licht Slicht at *
  omega

theorem GroErhaltungSchatten (x : Int) (_h : schatten x) : Sschatten x + x = -10 := by
  unfold schatten Sschatten at *
  omega

-- Kein Übergang: jede Zahl bleibt in ihrer Welt
theorem GroKeinUebergangLicht (x : Int) (h : licht x) : licht (Slicht x) := by
  unfold licht Slicht at *
  omega

theorem GroKeinUebergangSchatten (x : Int) (h : schatten x) : schatten (Sschatten x) := by
  unfold schatten Sschatten at *
  omega

-- NAHT-BRUCH: +10 und -10 spiegeln beide auf die Null
theorem GroNahtBruch : Slicht 10 = 0 ∧ Sschatten (-10) = 0 := by
  exact ⟨rfl, rfl⟩

-- DER BRUCH-SATZ: zwei verschiedene Zahlen, ein gemeinsames Spiegelbild
theorem GroEindeutigkeitBruch : Slicht 10 = Sschatten (-10) ∧ (10 : Int) ≠ -10 := by
  exact ⟨rfl, by omega⟩

-- DOPPELTÜR: die Null hat zwei widersprüchliche Spiegelpartner
theorem GroNullZweideutig : Slicht 0 = 10 ∧ Sschatten 0 = -10 ∧ (10 : Int) ≠ -10 := by
  exact ⟨rfl, rfl, by omega⟩

#print axioms GroGegenstueck
#print axioms GroKugelRuht
#print axioms GroSchattenkugelRuht
#print axioms GroKugelEinzigeRuhestelle
#print axioms GroSchattenkugelEinzigeRuhestelle
#print axioms GroRueckwegLicht
#print axioms GroRueckwegSchatten
#print axioms GroErhaltungLicht
#print axioms GroErhaltungSchatten
#print axioms GroKeinUebergangLicht
#print axioms GroKeinUebergangSchatten
#print axioms GroNahtBruch
#print axioms GroEindeutigkeitBruch
#print axioms GroNullZweideutig
