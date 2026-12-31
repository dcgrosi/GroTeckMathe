/-
31.12.2026	GroSpiegelachsen	Sunny (KI-Unterstützung)	GroTeckMathe	GT-SPIEGELACHSEN-3112

Spiegelachsen durch 5, durch 4,5 und durch 5,5.

Durch 5:   S(x) = 10 − x. Die 5 bleibt stehen. GroKugel.lean, GroWegsaetze.lean.
Durch 5,5: S(x) = 11 − x. Die lineare Umkehrung der acht Plätze 2 bis 9
           hat die Mitte 5,5. Goldener Blitz, 13.12.2026. GroMilmeinsyippi.lean.
Durch 4,5: Auf ganzen Zahlen paart die Spiegelung durch 4,5 die Nachbarn
           4 ↔ 5, 3 ↔ 6, 2 ↔ 7, 1 ↔ 8. Die Summe eines Paares ist 9.
           Als ganze Rechnung: S(x) = 9 − x.
           Im Ringkompass: „Nach 12 Schritten steht jeder Wert seinem
           Ergänzungswert zu 9 gegenüber. Die 9 steht wieder der 9 gegenüber,
           die 4,5 der 4,5.“

Halbe Achsen werden hier nicht als halbe Zahlen gerechnet.
Durch 4,5 heißt auf ganzen Zahlen: das Paar summiert sich zu 9.
Durch 5,5 heißt: das Paar summiert sich zu 11.
Durch 5 heißt: das Paar summiert sich zu 10.

Verschiebung um eins:
  Spiegelung durch 5,5 = Spiegelung durch 5, danach plus 1.
  Spiegelung durch 4,5 = Spiegelung durch 5, danach minus 1.
Das gilt, solange die Subtraktion aufgeht.

Keine neuen Axiome, kein sorry.
-/

import GroKugelbuendel

namespace GroSpiegelachsen

def spiegel5 (x : Nat) : Nat := 10 - x
def spiegel45 (x : Nat) : Nat := 9 - x
def spiegel55 (x : Nat) : Nat := 11 - x

-- Durch 5: die 5 ruht.
theorem GroAchse5Ruht : spiegel5 5 = 5 := by decide

theorem GroAchse5Paare :
    spiegel5 1 = 9 ∧ spiegel5 2 = 8 ∧ spiegel5 3 = 7 ∧ spiegel5 4 = 6 ∧
    spiegel5 6 = 4 ∧ spiegel5 7 = 3 ∧ spiegel5 8 = 2 ∧ spiegel5 9 = 1 := by
  decide

-- Durch 4,5: 4 ↔ 5, 3 ↔ 6, 2 ↔ 7, 1 ↔ 8. Die 9 bleibt, weil 9 − 9 = 0
-- und die 0 im Neunerraum als 9 gelesen wird. Das ist hier nur für 1 bis 8 gesetzt.
theorem GroAchse45Paare :
    spiegel45 4 = 5 ∧ spiegel45 5 = 4 ∧
    spiegel45 3 = 6 ∧ spiegel45 6 = 3 ∧
    spiegel45 2 = 7 ∧ spiegel45 7 = 2 ∧
    spiegel45 1 = 8 ∧ spiegel45 8 = 1 := by
  decide

theorem GroAchse45Summe (x : Nat) (h1 : 1 ≤ x) (h2 : x ≤ 8) :
    x + spiegel45 x = 9 := by
  unfold spiegel45
  omega

-- Durch 5,5: 5 ↔ 6, 4 ↔ 7, 3 ↔ 8, 2 ↔ 9. Kein Platz bleibt stehen.
theorem GroAchse55Paare :
    spiegel55 2 = 9 ∧ spiegel55 9 = 2 ∧
    spiegel55 3 = 8 ∧ spiegel55 8 = 3 ∧
    spiegel55 4 = 7 ∧ spiegel55 7 = 4 ∧
    spiegel55 5 = 6 ∧ spiegel55 6 = 5 := by
  decide

theorem GroAchse55KeinRuhepunkt :
    (List.range 8).all (fun i => spiegel55 (i + 2) != i + 2) = true := by
  decide

theorem GroAchse55Summe (x : Nat) (h1 : 1 ≤ x) (h2 : x ≤ 10) :
    x + spiegel55 x = 11 := by
  unfold spiegel55
  omega

-- Verschiebung um eins gegenüber der Spiegelung durch die 5.
theorem GroAchse55IstFuenfPlusEins (x : Nat) (h : x ≤ 10) :
    spiegel55 x = spiegel5 x + 1 := by
  unfold spiegel55 spiegel5
  omega

theorem GroAchse45IstFuenfMinusEins (x : Nat) (h : x ≤ 9) :
    spiegel45 x + 1 = spiegel5 x := by
  unfold spiegel45 spiegel5
  omega

-- Rückweg: zweimal spiegeln bringt zurück.
theorem GroAchse5Rueckweg (x : Nat) (h : x ≤ 10) : spiegel5 (spiegel5 x) = x := by
  unfold spiegel5
  omega

theorem GroAchse45Rueckweg (x : Nat) (h : x ≤ 9) : spiegel45 (spiegel45 x) = x := by
  unfold spiegel45
  omega

theorem GroAchse55Rueckweg (x : Nat) (h : x ≤ 11) : spiegel55 (spiegel55 x) = x := by
  unfold spiegel55
  omega

-- Anschluss an die vorhandene Kugel: dieselbe Spiegelung durch die 5.
theorem GroAchse5IstKugel (x : Nat) : spiegel5 x = GroKugel.S x := rfl

#print axioms GroAchse5Ruht
#print axioms GroAchse45Paare
#print axioms GroAchse55Paare
#print axioms GroAchse55IstFuenfPlusEins
#print axioms GroAchse45IstFuenfMinusEins
#print axioms GroAchse5IstKugel

end GroSpiegelachsen
