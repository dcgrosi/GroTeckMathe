/-
31.12.2026	GroKugelbuendel	Sunny (KI-Unterstützung)	GroTeckMathe	GT-KUGELBUENDEL-3112

GroTeck Kugel-Bündel: die vorhandenen Kugel-Module zusammenführen.
Keine neuen Axiome, kein sorry. Die Originale bleiben unverändert.

Bündel heißt hier: vorhandene Sätze nebeneinander halten und zeigen,
wo sie dieselbe Mitte nennen. Es wird keine neue Verbindung erfunden.

Aufbau der vorhandenen Module:
- GroKugel und GroSchattenkugel liegen in GroAllesPro.lean, jeweils im eigenen Namensraum.
  Die Einzeldateien GroKugel.lean und GroSchattenkugel.lean haben beide den Namen GroKugelRuht
  ohne Namensraum. Deshalb bindet dieses Bündel die Fassung aus GroAllesPro ein.
- GroKugelVerbund.lean und GroUebergang.lean und GroDoppelspiegel.lean haben eigene Namensräume.

Kette in Dennis' Ordnung:
Kugel (Mitte 5) → Schattenkugel (+5 und −5) → Kugelverbund (Plus und Minus gemeinsam) → Übergang.

Grenze: GroCode/Kugelweg.gro ist eine Wegsuche im Beziehungsnetz, kein Satz über die Mitte 5.
Der Ring ist der flache Schnitt; im Zusatzband heißt es: Luopan, flache Scheibe mit Ring-Ebenen, blähbar zur Kugel.
Eine Lean-Verbindung von Ring oder Kugelweg zur Kugel auf der 5 ist nicht vorhanden und wird hier nicht ergänzt.
-/

import GroAllesPro
import GroKugelVerbund
import GroUebergang
import GroDoppelspiegel

namespace GroKugelbuendel

-- Kugel: die 5 ruht und ist die einzige Ruhestelle.
theorem GroBuendelKugelRuht : GroKugel.S GroKugel.kugel = GroKugel.kugel :=
  GroKugel.GroKugelRuht

theorem GroBuendelKugelEinzige (x : Nat) (h : GroKugel.raum x) (h2 : GroKugel.S x = x) :
    x = GroKugel.kugel :=
  GroKugel.GroKugelEinzigeRuhestelle x h h2

-- Wegsätze: dieselbe Mitte, in der Zehnerwelt.
theorem GroBuendelWegFixpunkt : GroWegsaetze.S 10 5 = 5 :=
  GroWegsaetze.GroFixpunkt 10 5 (by unfold GroWegsaetze.raum; omega) (by decide)

-- Schattenkugel: beide Kugeln ruhen, +5 und −5.
theorem GroBuendelSchattenRuhen :
    GroSchattenkugel.Slicht 5 = 5 ∧ GroSchattenkugel.Sschatten (-5) = -5 :=
  ⟨GroSchattenkugel.GroKugelRuht, GroSchattenkugel.GroSchattenkugelRuht⟩

-- Kugelverbund: Plus- und Minus-Kugel ruhen gemeinsam.
theorem GroBuendelVerbundRuhen :
    GroKugelVerbund.Slicht GroKugelVerbund.kugelPlus = GroKugelVerbund.kugelPlus ∧
    GroKugelVerbund.Sschatten GroKugelVerbund.kugelMinus = GroKugelVerbund.kugelMinus :=
  ⟨GroKugelVerbund.GroKugelPlusRuht, GroKugelVerbund.GroKugelMinusRuht⟩

-- Übergang: die Mitte 5 ruht auch dort, und sie ist die einzige.
theorem GroBuendelUebergangMitte : GroUebergang.spiegel 5 = 5 :=
  GroUebergang.GroMitte

theorem GroBuendelUebergangEinzige (x : Int) (h : GroUebergang.spiegel x = x) : x = 5 :=
  GroUebergang.GroEindeutigeMitte x h

-- Doppelspiegel: die 5 ruht auf dem Restkreis. Keine Raumgeometrie.
theorem GroBuendelDoppelspiegelFuenf : GroDoppelspiegel.S 5 = 5 :=
  GroDoppelspiegel.GroFuenfRuht

-- Naht: +10 und −10 spiegeln in Schattenkugel und Kugelverbund beide auf die Null.
theorem GroBuendelNaht :
    (GroSchattenkugel.Slicht 10 = 0 ∧ GroSchattenkugel.Sschatten (-10) = 0) ∧
    (GroKugelVerbund.Slicht 10 = 0 ∧ GroKugelVerbund.Sschatten (-10) = 0) :=
  ⟨GroSchattenkugel.GroNahtBruch, GroKugelVerbund.GroNahtBruch⟩

-- Gegenstück: die Schattenwelt spiegelt das Entgegengesetzte, in beiden Fassungen.
theorem GroBuendelGegenstueck (x : Int) :
    GroSchattenkugel.Sschatten (-x) = -GroSchattenkugel.Slicht x ∧
    GroKugelVerbund.Sschatten (-x) = -GroKugelVerbund.Slicht x :=
  ⟨GroSchattenkugel.GroGegenstueck x, GroKugelVerbund.GroGegenstueck x⟩

-- Die Kette: Kugel, Schattenkugel, Kugelverbund und Übergang nennen dieselbe ruhende Mitte.
theorem GroKugelKette :
    GroKugel.S GroKugel.kugel = GroKugel.kugel ∧
    GroSchattenkugel.Slicht 5 = 5 ∧
    GroSchattenkugel.Sschatten (-5) = -5 ∧
    GroKugelVerbund.Slicht GroKugelVerbund.kugelPlus = GroKugelVerbund.kugelPlus ∧
    GroKugelVerbund.Sschatten GroKugelVerbund.kugelMinus = GroKugelVerbund.kugelMinus ∧
    GroUebergang.spiegel 5 = 5 :=
  ⟨GroKugel.GroKugelRuht,
   GroSchattenkugel.GroKugelRuht,
   GroSchattenkugel.GroSchattenkugelRuht,
   GroKugelVerbund.GroKugelPlusRuht,
   GroKugelVerbund.GroKugelMinusRuht,
   GroUebergang.GroMitte⟩

#print axioms GroBuendelKugelRuht
#print axioms GroBuendelKugelEinzige
#print axioms GroBuendelWegFixpunkt
#print axioms GroBuendelSchattenRuhen
#print axioms GroBuendelVerbundRuhen
#print axioms GroBuendelUebergangMitte
#print axioms GroBuendelUebergangEinzige
#print axioms GroBuendelDoppelspiegelFuenf
#print axioms GroBuendelNaht
#print axioms GroBuendelGegenstueck
#print axioms GroKugelKette

end GroKugelbuendel
