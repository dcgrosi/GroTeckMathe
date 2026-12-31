/-
31.12.2026	GroKompletteKugel	Sunny (KI-Unterstützung)	GroTeckMathe	GT-KOMPLETTE-KUGEL-3112

Die komplette Kugel: die kleinste Verbindung zwischen den Zwischenketten,
den Spiegelachsen, dem 24er-Ring, dem 72er-Umlauf, der Lernspirale und dem Pendel.

Lesart Sunny, von Dennis zu bestätigen.

1. Der zweite Strang (1, 4), (6, 7) ist das Spiegelbild des paarweise
   umgedrehten ersten Strangs durch die Achse 4,5:
   spiegel45 von (8, 5) ist (1, 4), spiegel45 von (3, 2) ist (6, 7).
   Quelle: Vier Stränge, 10.12.2026. Die untere Außenzeile ist
   „erster Strang paarweise umgedreht“: 3 2 | 8 5.
   Die innere Zeile darunter ist der zweite Strang: 1 4 | 6 7.
   Die Spiegelung durch 5 und die durch 5,5 ergeben diese Paare nicht.

2. Im Ring bleibt die 9 bei der Spiegelung durch 4,5 stehen.
   9 − 9 = 0, und die 0 wird als 9 gelesen.
   Ringkompass: „Die 9 steht wieder der 9 gegenüber, die 4,5 der 4,5.“
   Nach 12 Schritten steht jeder Wert seinem Ergänzungswert zu 9 gegenüber.

3. Der 72er-Umlauf: die Bahn modulo 27 ist nach 72 Schritten wieder (2, 3).
   Dieselbe Bahn, modulo 9 gelesen, ist die 24er-Bahn.
   72 = 3 × 24, also drei Durchgänge über dem 24er-Schatten.
   Quellen: GroUniversalRingverbund.lean, GroRing72 und GroSchatten72;
   GroTeckRaetsel/72er-Umlauf-HH.md: Periode 18 und Periode 24, kgV 72.

4. Lernspirale: GroTeck-Lernspiralen.html.
   „Zwei Lernspiralen auf dem 24er-Ring.“
   „Die Achse 9 – 5 – 9 bleibt fest.“
   Von Position 10 läuft A vorwärts und B rückwärts bis Position 22.
   Position 10 und Position 22 tragen beide die 9.
   Die Winkel sind dort als Modellannahmen bezeichnet und werden hier nicht gerechnet.

5. Pendel, Zusatzband 07.12.2026: 2, 3, 3, 5, 5, 8, 8, 13, …
   Jede Kettenzahl zweimal. Das Pendel ist dieselbe Kette, jede Zahl doppelt.

Keine neuen Axiome, kein sorry.
-/

import GroZwischenketten
import GroSpiegelachsen
import GroUniversalRingverbund

namespace GroKompletteKugel

def D (x : Nat) : Nat := GroZwischenketten.D x

-- Ringwert an Stelle i, aus den Paaren der Zwischenkette.
def ring (i : Nat) : Nat := (GroZwischenketten.lauf i GroZwischenketten.start).1

def spiegel45Paar (p : Nat × Nat) : Nat × Nat :=
  (GroSpiegelachsen.spiegel45 p.1, GroSpiegelachsen.spiegel45 p.2)

-- Der paarweise umgedrehte erste Strang: (8, 5) und (3, 2).
-- Sein Spiegelbild durch 4,5 ist der zweite Strang (1, 4) und (6, 7).
theorem GroZweiterStrangIstSpiegel45 :
    spiegel45Paar (8, 5) = (1, 4) ∧ spiegel45Paar (3, 2) = (6, 7) := by
  decide

-- Dieselbe Spiegelung auf dem nicht umgedrehten ersten Strang ergibt (7, 6) und (4, 1),
-- nicht (1, 4) und (6, 7).
theorem GroOhneUmdrehenNicht :
    spiegel45Paar (2, 3) = (7, 6) ∧ spiegel45Paar (5, 8) = (4, 1) := by
  decide

theorem GroAndereAchsenNicht :
    (GroSpiegelachsen.spiegel5 8, GroSpiegelachsen.spiegel5 5) ≠ (1, 4) ∧
    (GroSpiegelachsen.spiegel55 8, GroSpiegelachsen.spiegel55 5) ≠ (1, 4) := by
  decide

-- Die 9 ruht im Ring unter der Spiegelung durch 4,5.
def spiegel45Ring (x : Nat) : Nat := D (9 - x)

theorem GroNeunRuhtBei45 : spiegel45Ring 9 = 9 := by decide

theorem GroAchse45RingPaare :
    spiegel45Ring 1 = 8 ∧ spiegel45Ring 8 = 1 ∧
    spiegel45Ring 2 = 7 ∧ spiegel45Ring 7 = 2 ∧
    spiegel45Ring 3 = 6 ∧ spiegel45Ring 6 = 3 ∧
    spiegel45Ring 4 = 5 ∧ spiegel45Ring 5 = 4 ∧
    spiegel45Ring 9 = 9 := by
  decide

-- Nach 12 Schritten steht jeder Ringwert seinem Ergänzungswert zu 9 gegenüber.
theorem GroGegenueberZwoelf :
    (List.range 24).all (fun i => ring ((i + 12) % 24) == spiegel45Ring (ring i)) = true := by
  decide

-- Die Achse der Lernspirale: Position 10 und Position 22 tragen die 9.
-- Die Zählung beginnt bei Position 1.
theorem GroAchseNeunFuenfNeun :
    ring 9 = 9 ∧ ring 21 = 9 := by
  decide

-- Die 5 steht im Ring, und gegenüber steht die 4.
theorem GroFuenfZwischenDenNeunen :
    ring 2 = 5 ∧ ring 14 = 4 := by
  decide

-- 72 = 3 × 24.
theorem GroDreiUmlaufe : 3 * 24 = 72 := GroZwischenketten.GroDreiMalVierundzwanzig

-- Der 72er-Umlauf kehrt nach 72 Schritten zurück, und sein Schatten ist der 24er.
theorem GroRing72UndSchatten24 :
    GroUniversalRingverbund.Bahn 27 72 = (2, 3) ∧
    (List.range 72).all (fun i =>
      ((GroUniversalRingverbund.Bahn 27 i).1 % 9, (GroUniversalRingverbund.Bahn 27 i).2 % 9)
        == GroUniversalRingverbund.Bahn 9 (i % 24)) = true :=
  ⟨GroUniversalRingverbund.GroRing72.1, GroUniversalRingverbund.GroSchatten72⟩

-- Drei Durchgänge: nach 24 und nach 48 Schritten ist der Schatten wieder der Anfang,
-- die Bahn modulo 27 selbst erst nach 72.
theorem GroDreiDurchgaengeImSchatten :
    GroUniversalRingverbund.Bahn 9 24 = GroUniversalRingverbund.Bahn 9 0 ∧
    GroUniversalRingverbund.Bahn 9 48 = GroUniversalRingverbund.Bahn 9 0 ∧
    GroUniversalRingverbund.Bahn 27 24 ≠ (2, 3) ∧
    GroUniversalRingverbund.Bahn 27 48 ≠ (2, 3) := by
  decide

-- Das Pendel: jede Kettenzahl zweimal.
def pendel (n : Nat) : Nat := ring ((n + 1) / 2)

theorem GroPendelAnfang :
    (List.range 9).map pendel = [2, 3, 3, 5, 5, 8, 8, 4, 4] := by
  decide

-- Solange die Kette noch nicht reduziert wird, ist das Pendel die ungekürzte Kette doppelt.
-- Ab 8, 4 weicht die reduzierte Kette ab, weil 13 zur Quersumme 4 wird.
theorem GroPendelBisAcht :
    pendel 0 = 2 ∧ pendel 1 = 3 ∧ pendel 2 = 3 ∧ pendel 3 = 5 ∧
    pendel 4 = 5 ∧ pendel 5 = 8 ∧ pendel 6 = 8 := by
  decide

#print axioms GroZweiterStrangIstSpiegel45
#print axioms GroOhneUmdrehenNicht
#print axioms GroAndereAchsenNicht
#print axioms GroNeunRuhtBei45
#print axioms GroAchse45RingPaare
#print axioms GroGegenueberZwoelf
#print axioms GroAchseNeunFuenfNeun
#print axioms GroFuenfZwischenDenNeunen
#print axioms GroDreiUmlaufe
#print axioms GroRing72UndSchatten24
#print axioms GroDreiDurchgaengeImSchatten
#print axioms GroPendelAnfang
#print axioms GroPendelBisAcht

end GroKompletteKugel
