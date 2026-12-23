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
theorem gegenstueck (x : Int) : Sschatten (-x) = -Slicht x := by
  unfold Sschatten Slicht
  omega

-- Beide Kugeln ruhen
theorem kugel_ruht : Slicht 5 = 5 := rfl

theorem schattenkugel_ruht : Sschatten (-5) = -5 := rfl

-- Jede Ruhestelle ist die einzige in ihrer Welt
theorem kugel_ist_einzige_ruhestelle (x : Int) (_h : licht x) (h2 : Slicht x = x) :
    x = 5 := by
  unfold licht Slicht at *
  omega

theorem schattenkugel_ist_einzige_ruhestelle (x : Int) (_h : schatten x)
    (h2 : Sschatten x = x) : x = -5 := by
  unfold schatten Sschatten at *
  omega

-- Rückweg in beiden Welten
theorem rueckweg_licht (x : Int) (_h : licht x) : Slicht (Slicht x) = x := by
  unfold licht Slicht at *
  omega

theorem rueckweg_schatten (x : Int) (_h : schatten x) : Sschatten (Sschatten x) = x := by
  unfold schatten Sschatten at *
  omega

-- Erhaltung: die Summe ist je Welt plus oder minus zehn
theorem erhaltung_licht (x : Int) (_h : licht x) : Slicht x + x = 10 := by
  unfold licht Slicht at *
  omega

theorem erhaltung_schatten (x : Int) (_h : schatten x) : Sschatten x + x = -10 := by
  unfold schatten Sschatten at *
  omega

-- Kein Übergang: jede Zahl bleibt in ihrer Welt
theorem kein_uebergang_licht (x : Int) (h : licht x) : licht (Slicht x) := by
  unfold licht Slicht at *
  omega

theorem kein_uebergang_schatten (x : Int) (h : schatten x) : schatten (Sschatten x) := by
  unfold schatten Sschatten at *
  omega

-- NAHT-BRUCH: +10 und -10 spiegeln beide auf die Null
theorem naht_bruch : Slicht 10 = 0 ∧ Sschatten (-10) = 0 := by
  exact ⟨rfl, rfl⟩

-- DER BRUCH-SATZ: zwei verschiedene Zahlen, ein gemeinsames Spiegelbild
theorem eindeutigkeit_bruch : Slicht 10 = Sschatten (-10) ∧ (10 : Int) ≠ -10 := by
  exact ⟨rfl, by omega⟩

-- DOPPELTÜR: die Null hat zwei widersprüchliche Spiegelpartner
theorem null_zweideutig : Slicht 0 = 10 ∧ Sschatten 0 = -10 ∧ (10 : Int) ≠ -10 := by
  exact ⟨rfl, rfl, by omega⟩

#print axioms gegenstueck
#print axioms kugel_ruht
#print axioms schattenkugel_ruht
#print axioms kugel_ist_einzige_ruhestelle
#print axioms schattenkugel_ist_einzige_ruhestelle
#print axioms rueckweg_licht
#print axioms rueckweg_schatten
#print axioms erhaltung_licht
#print axioms erhaltung_schatten
#print axioms kein_uebergang_licht
#print axioms kein_uebergang_schatten
#print axioms naht_bruch
#print axioms eindeutigkeit_bruch
#print axioms null_zweideutig
